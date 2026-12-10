"""Fluxo principal sem depender dos nomes do seed: Estúdio, medição, nova iniciativa com objetivo e KR, pastas e troca de usuário."""
from playwright.sync_api import sync_playwright
from common import URL, launch, skip_tours, open_acct, Checks

check = Checks()


with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={'width': 1440, 'height': 900})
    skip_tours(pg)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))

    # 1. Estúdio: mensagem com anexo gera proposta
    with open('/tmp/entrevista-teste.txt', 'w') as f: f.write('Entrevista de teste: o time acha a meta alta.')
    pg.goto(URL + 'estudio/conversa/cv-1'); pg.wait_for_timeout(400)
    pg.fill('#cmp', 'O time comercial acha a meta do KR alta para o ciclo.')
    pg.set_input_files('input[type=file] >> nth=0', '/tmp/entrevista-teste.txt'); pg.wait_for_timeout(300)
    pg.click("button[aria-label='Enviar']"); pg.wait_for_timeout(500)
    check('estúdio responde à mensagem', pg.locator('text=O time comercial acha a meta do KR alta').count() > 0)

    # 2. Métricas: registrar medição pelo cartão do KR
    pg.goto(URL + 'metricas'); pg.wait_for_timeout(500)
    reg = pg.locator("button[aria-label^='Registrar medição de']")
    check('cartões de KR com registrar', reg.count() > 0, f'{reg.count()} KRs')
    if reg.count():
        reg.first.click(); pg.wait_for_timeout(500)
        dr = pg.locator('.pm-drawer')
        dr.get_by_label('Realizado').fill('30,2')
        dr.get_by_role('button', name='Salvar medição').click(); pg.wait_for_timeout(500)
        check('medição salva fecha o drawer', pg.locator('.pm-drawer').count() == 0)

    # 3. Nova iniciativa, objetivo e KR
    pg.goto(URL + 'iniciativa/nova'); pg.wait_for_timeout(400)
    pg.click('text=Criar e definir OKRs'); pg.wait_for_timeout(200)
    check('validação do nome', pg.locator('text=Informe o nome da iniciativa.').count() > 0)
    pg.get_by_label('Nome').first.fill('Marketplace de Parceiros'); pg.click('text=Criar e definir OKRs'); pg.wait_for_timeout(500)
    check('iniciativa criada', '/iniciativa/i-' in pg.url and 'Marketplace de Parceiros' in pg.locator('h1').first.inner_text(), pg.url)
    pg.click('text=Novo objetivo'); pg.wait_for_timeout(500)
    pg.locator('.pm-drawer').get_by_label('Título').fill('Validar demanda de parceiros')
    pg.click('text=Salvar e adicionar KR'); pg.wait_for_timeout(700)
    pg.locator('.pm-drawer').get_by_label('Descrição').first.fill('Parceiros cadastrados')
    pg.click('text=Salvar Key Result'); pg.wait_for_timeout(500)
    check('KR criado', pg.locator('text=Parceiros cadastrados').count() > 0)

    # 4. Pastas da iniciativa nova
    ini = pg.url.split('/iniciativa/')[1].split('?')[0]
    pg.goto(URL + f'estudio/pastas?ini={ini}'); pg.wait_for_timeout(500)
    check('pastas da esteira criadas', pg.locator('.tree button').count() > 0, f"{pg.locator('.tree button').count()} pastas")

    # 5. Troca de usuário: outro perfil abre o Portfólio sem erro
    pg.goto(URL + 'portfolio'); pg.wait_for_timeout(300); open_acct(pg)
    pg.locator('#as-user').first.click(); pg.wait_for_timeout(150)
    opts = pg.locator('.pm-menu [role=option]')
    n = opts.count()
    if n > 1:
        name = opts.nth(n - 1).inner_text(); opts.nth(n - 1).click(); pg.wait_for_timeout(400)
        pg.goto(URL + 'config'); pg.wait_for_timeout(400)
        check('não dono não edita a Configuração', pg.locator('text=Confirmar configuração').count() == 0 and pg.locator('text=Nova fase').count() == 0, name)
        check('sem erros de página', not errs, '; '.join(errs[:3]))
    b.close()

check.done()
