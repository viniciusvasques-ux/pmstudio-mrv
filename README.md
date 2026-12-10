# Testes de navegador

Rodam contra o build offline (`VITE_AUTH=off`, dados de demonstração no navegador) com Playwright para Python.
Não dependem dos nomes do seed: escolhem a primeira iniciativa, alavanca ou KR disponível.

| Teste | Cobre |
|---|---|
| `smoke.py` | Todas as rotas e as abas da primeira iniciativa; falha com erro de página ou de console |
| `onboarding.py` | Workspace vazio: Primeiros passos, ambição, primeira iniciativa, vínculo de alavanca, barra de progresso |
| `wizard.py` | Assistente da primeira iniciativa, rascunho restaurado e tour de entrega (Esc e Como fazer) |
| `flow.py` | Estúdio, medição pelo cartão do KR, iniciativa com objetivo e KR, pastas da esteira, Configuração para quem não é dono |

```bash
pip install playwright && python3 -m playwright install chromium   # uma vez
app/e2e/run.sh                 # todos
app/e2e/run.sh wizard.py       # um só
```

Variáveis: `PM_URL` (servidor já no ar), `PM_PORT` (padrão 4173), `CHROME` (caminho de um Chrome instalado; sem ela, o Chromium do Playwright) e `PM_SHOTS` (capturas, padrão `/tmp/pm-shots`). Cada teste termina com código 1 se alguma verificação falhar.
