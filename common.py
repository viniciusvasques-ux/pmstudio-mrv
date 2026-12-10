"""Ajudantes comuns dos testes de navegador (build offline: VITE_AUTH=off)."""
import os

URL = os.environ.get('PM_URL', 'http://localhost:4173').rstrip('/') + '/#/'
CHROME = os.environ.get('CHROME') or None  # None: Chromium do Playwright
SHOTS = os.environ.get('PM_SHOTS', '/tmp/pm-shots')
os.makedirs(SHOTS, exist_ok=True)
ALL_TOURS = ['iniciativa', 'objetivo', 'kr', 'medicao', 'entrega', 'business', 'squad', 'raci', 'escalation', 'decisao', 'valor', 'sprint']


def launch(p):
    return p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])


def skip_tours(pg, ids=ALL_TOURS):
    """Marca tours como vistos para que não cubram a tela."""
    pg.add_init_script(f"localStorage.setItem('mrvco:tours', JSON.stringify({ids!r}))")


def open_acct(pg):
    """Abre o popover da conta se os seletores de workspace e usuário não estiverem visíveis."""
    if pg.locator('#ws').count() == 0 or not pg.locator('#ws').first.is_visible():
        b = pg.locator('button.whoami')
        if b.count(): b.first.click(); pg.wait_for_timeout(200)


def pick(pg, trigger, text):
    """Escolhe uma opção num Dropdown do Design System."""
    pg.locator(trigger).first.click(); pg.wait_for_timeout(120)
    pg.locator('.pm-menu [role=option]').filter(has_text=text).first.click(); pg.wait_for_timeout(150)


def empty_workspace(pg):
    """Troca para o workspace vazio (Nova empresa)."""
    pg.goto(URL + 'portfolio'); pg.wait_for_timeout(300)
    pg.evaluate("localStorage.removeItem('mrvco:state:novo')")
    open_acct(pg); pick(pg, '#ws', 'Nova empresa (vazia)'); pg.wait_for_timeout(300)


class Checks:
    def __init__(self): self.fails = []

    def __call__(self, name, ok, detail=''):
        print(('ok   ' if ok else 'FAIL ') + name + (f' · {detail}' if detail else ''))
        if not ok: self.fails.append(name)

    def done(self):
        print('FALHAS:', self.fails or 'nenhuma')
        raise SystemExit(1 if self.fails else 0)
