"""Workspace vazio: roteiro de Primeiros passos, ambição, primeira iniciativa e vínculo de alavanca."""
from playwright.sync_api import sync_playwright
from common import URL, SHOTS, launch, skip_tours, empty_workspace, open_acct, pick, Checks

ck = Checks()
with sync_playwright() as p:
    b = launch(p); pg = b.new_page(viewport={'width': 1440, 'height': 900}); skip_tours(pg)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    empty_workspace(pg)
    pg.goto(URL); pg.wait_for_timeout(400)
    ck('workspace vazio abre em Primeiros passos', pg.url.endswith('/primeiros-passos'), pg.url)
    pg.screenshot(path=f'{SHOTS}/ob_passos.png', full_page=True)
    pg.goto(URL + 'config'); pg.wait_for_timeout(300); pg.click('text=Confirmar configuração'); pg.wait_for_timeout(200)
    pg.goto(URL + 'ambicoes'); pg.wait_for_timeout(300)
    pg.get_by_role('button', name='Nova ambição').first.click(); pg.wait_for_timeout(500)
    pg.get_by_label('Título').fill('Crescer a receita em 15%'); pg.click('text=Criar ambição'); pg.wait_for_timeout(300)
    ck('ambição criada', pg.locator('text=Crescer a receita em 15%').count() > 0)
    pg.goto(URL + 'iniciativa/nova'); pg.wait_for_timeout(300)
    pg.get_by_label('Nome').first.fill('Onboarding digital'); pg.click('text=Criar e definir OKRs'); pg.wait_for_timeout(400)
    ck('primeira iniciativa criada', '/iniciativa/i-' in pg.url, pg.url)
    pg.click("button.ob-item:has-text('Alavanca')"); pg.wait_for_timeout(300)
    lev = pg.locator('label.pm-choice').first
    ck('vínculos listam alavancas', lev.count() > 0)
    lev.click(); pg.wait_for_timeout(200)
    pg.goto(URL + 'portfolio'); pg.wait_for_timeout(300)
    ring = pg.locator('.ob-bar .ob-ring span')
    ck('barra de progresso avança', ring.count() > 0 and not ring.inner_text().startswith('0/'), ring.inner_text() if ring.count() else '')
    open_acct(pg); pick(pg, '#ws', 'Demonstração'); pg.goto(URL + 'portfolio'); pg.wait_for_timeout(300)
    ck('demonstração sem barra de onboarding', pg.locator('.ob-bar').count() == 0 and pg.locator('button.icard').count() > 0)
    ck('sem erros de página', not errs, '; '.join(errs[:3]))
    b.close()
ck.done()
