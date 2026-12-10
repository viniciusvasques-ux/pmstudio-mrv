"""Abre todas as rotas e as abas da primeira iniciativa do seed; falha com erro de página ou console."""
from playwright.sync_api import sync_playwright
from common import URL, SHOTS, launch, skip_tours, Checks

ROUTES = ['', 'primeiros-passos', 'portfolio', 'cascata', 'roadmap', 'metricas', 'metricas/lote', 'valor', 'relatorios',
          'decisoes', 'escalation', 'raci', 'squads', 'iniciativa/nova', 'ambicoes', 'config', 'usuarios', 'estudio',
          'estudio/pastas', 'estudio/agente/pm']
TABS = ['geral', 'business', 'vinculos', 'okrs', 'valor', 'escalation', 'historico']
ck = Checks()
with sync_playwright() as p:
    b = launch(p); pg = b.new_page(viewport={'width': 1440, 'height': 900}); skip_tours(pg)
    errs = []
    pg.on('pageerror', lambda e: errs.append(f'pageerror: {e}'))
    pg.on('console', lambda m: m.type == 'error' and errs.append(f'console: {m.text}'))
    for r in ROUTES:
        pg.goto(URL + r); pg.wait_for_timeout(400)
        pg.screenshot(path=f"{SHOTS}/smoke_{r.replace('/', '_') or 'home'}.png", full_page=True)
        ck(f'rota /{r}', pg.locator('main').count() > 0, pg.locator('h1').first.inner_text() if pg.locator('h1').count() else 'sem título (perfil sem acesso)')
    pg.goto(URL + 'portfolio'); pg.wait_for_timeout(400)
    pg.locator('button.icard').first.click(); pg.wait_for_timeout(300)
    pg.get_by_role('link', name='Abrir iniciativa').or_(pg.get_by_role('button', name='Abrir iniciativa')).first.click(); pg.wait_for_timeout(400)
    ini = pg.url.split('/iniciativa/')[1].split('?')[0] if '/iniciativa/' in pg.url else ''
    ck('abre a iniciativa pelo card', bool(ini), pg.url)
    for t in TABS:
        pg.goto(URL + f'iniciativa/{ini}?tab={t}'); pg.wait_for_timeout(400)
        ck(f'aba {t}', pg.locator('main').count() > 0)
    ck('sem erros de página ou console', not errs, '; '.join(errs[:3]))
    b.close()
ck.done()
