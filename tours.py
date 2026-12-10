"""Verifica os tours novos: escalation, decisão (escalation e business case), valor por alavanca e feature por sprint."""
from playwright.sync_api import sync_playwright
from common import URL, SHOTS, launch, Checks

URL = URL.rstrip('/').rstrip('#').rstrip('/') + '/#'
BASE = URL[:-1]
errs = []
ck = Checks()


def walk(pg, name):
    b = pg.locator('.tour-bubble')
    b.wait_for(timeout=3000)
    titles = []
    while True:
        titles.append(b.locator('.tour-title').inner_text())
        kicker = b.locator('.tour-kicker').inner_text()
        hole = pg.locator('.tour-hole').bounding_box()
        if not hole or hole['width'] < 20:
            errs.append(f'{name}: destaque vazio em "{titles[-1]}"')
        if len(titles) == 1:
            pg.screenshot(path=f'{SHOTS}/tour_{name}.png')
        nxt = b.locator('.tour-next-wrap button')
        if nxt.inner_text() == 'Entendi':
            nxt.click(); break
        nxt.click(); pg.wait_for_timeout(150)
    pg.wait_for_timeout(200)
    print(f'{name}: {kicker} ->', ' | '.join(titles))
    return titles


with sync_playwright() as p:
    br = launch(p)
    pg = br.new_page(viewport={'width': 1440, 'height': 900})
    pg.on('pageerror', lambda e: errs.append(f'pageerror: {e}'))

    # 1. abrir escalation
    pg.goto(URL + '/escalation'); pg.wait_for_timeout(700)
    pg.get_by_role('button', name='Novo escalation').first.click()
    t = walk(pg, 'escalation')
    ck('tour de escalation com 6 passos', len(t) == 6, str(len(t)))
    # reabre pelo "Como fazer"
    pg.locator('.pm-drawer button.howto').click(); pg.locator('.tour-bubble').wait_for(timeout=2000)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)

    # 2. decisão de escalation (precisa de um aguardando decisão)
    pg.goto(URL + '/escalation'); pg.wait_for_timeout(700)
    if pg.get_by_role('button', name='Aprovar / Resolver').count() == 0:
        pg.get_by_role('button', name='Enviar para decisão').first.click(); pg.wait_for_timeout(300)
    pg.get_by_role('button', name='Aprovar / Resolver').first.click()
    t = walk(pg, 'decisao_escalation')
    ck('tour de decisão do escalation com 3 passos', len(t) == 3, str(len(t)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)

    # 3. valor por alavanca: primeira iniciativa monetária com alavanca
    pg.goto(URL + '/portfolio'); pg.wait_for_timeout(700)
    pg.locator('button.icard').first.wait_for(timeout=3000)
    hrefs = []
    for k in range(min(6, pg.locator('button.icard').count())):
        pg.goto(URL + '/portfolio'); pg.wait_for_timeout(400)
        pg.locator('button.icard').nth(k).click(); pg.wait_for_timeout(300)
        pg.get_by_role('link', name='Abrir iniciativa').or_(pg.get_by_role('button', name='Abrir iniciativa')).first.click(); pg.wait_for_timeout(300)
        hrefs.append('#/iniciativa/' + pg.url.split('/iniciativa/')[1].split('?')[0])
    done = False
    for h in hrefs:
        pg.goto(BASE + h.split('?')[0] + '?tab=valor'); pg.wait_for_timeout(900)
        if pg.locator('[data-tour="val-tabela"]').count():
            t = walk(pg, 'valor'); ck('tour de valor com 4 passos', len(t) == 4, str(len(t))); done = True; break
    ck('iniciativa com aba Valor editável', done)

    # 4. decisão de business case: abre uma versão nova, envia e aprova
    found = False
    for h in hrefs:
        pg.goto(BASE + h + '?tab=business'); pg.wait_for_timeout(700)
        rev = pg.get_by_role('button', name='Revisar (nova versão)')
        if not rev.count(): continue
        rev.first.click(); pg.wait_for_timeout(800)
        if pg.locator('.tour-bubble').count(): pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        pg.get_by_role('button', name='Salvar nova versão').click(); pg.wait_for_timeout(700)
        pg.get_by_role('button', name='Enviar para aprovação').first.click(); pg.wait_for_timeout(700)
        pg.get_by_role('button', name='Aprovar', exact=True).first.click(); pg.wait_for_timeout(900)
        if not pg.locator('.tour-bubble').count():  # já visto na decisão do escalation: reabre pelo Como fazer
            pg.locator('.pm-alert button.howto').click()
        t = walk(pg, 'decisao_bc'); found = True
        ck('tour de decisão do business case com 3 passos', len(t) == 3, str(len(t)))
        ck('diálogo de decisão continua aberto', pg.locator('.pm-alert').count() == 1)
        break
    ck('business case aprovado para revisar', found)

    # 5. feature por sprint
    pg.goto(URL + '/roadmap'); pg.wait_for_timeout(700)
    pg.get_by_text('Por Sprint', exact=True).first.click(); pg.wait_for_timeout(500)
    nb = pg.get_by_role('button', name='Nova feature')
    (nb if nb.count() else pg.get_by_role('button', name='Nova feature por sprint')).first.click()
    t = walk(pg, 'sprint')
    ck('tour de feature por sprint com 5 passos', len(t) == 5, str(len(t)))

    # 6. celular: balão vira folha na base
    m = br.new_page(viewport={'width': 390, 'height': 844})
    m.goto(URL + '/escalation'); m.wait_for_timeout(700)
    m.evaluate('localStorage.clear()'); m.reload(); m.wait_for_timeout(700)
    m.get_by_role('button', name='Novo escalation').first.click()
    m.locator('.tour-bubble').wait_for(timeout=3000)
    m.screenshot(path=f'{SHOTS}/tour_escalation_mobile.png')
    br.close()

ck('destaques presentes e sem erros de página', not errs, '; '.join(errs[:3]))
ck.done()
