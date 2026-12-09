# PMForge

Sistema SaaS B2B de gestão estratégica de portfólio: liga ambições e alavancas de valor às iniciativas, aos OKRs, às entregas e ao valor capturado. O repositório se chama `pmstudio` porque o produto se chamava PMStudio até 03/12/2026.

**App publicado:** https://pmforge-studio.web.app

## Situação em 09/12/2026

| Frente | Situação |
| :--- | :--- |
| App | Protótipo funcional publicado, com login Google e dados no Firestore. Cobre o MVP (R1) e os itens de R2 e R3 do roadmap; R4 não iniciado. Deploy automático a cada push em `main`. |
| Testes | 43 testes de regra de negócio (Vitest) e testes de navegador (Playwright) independentes dos dados de demonstração. Build e checagem de tipos sem erro. |
| Esteira (discovery e especificação) | Módulo 4 em andamento: checagem de viabilidade técnica pendente e nenhum módulo aprovado. O apontamento R-01 foi aceito como risco (RA-01). |
| PRD | [PRD vivo](https://claude.ai/artifact/3VgCbAD26ozBy5UZWG7CiW) e cópia em `docs/prd.md` (09/12/2026). |

O app foi construído antes da checagem técnica e da aprovação dos módulos. Ele serve de protótipo navegável; não fecha escopo nem estimativas.

### O que o app entrega

| Release | Itens |
| :--- | :--- |
| R1 (MVP) | Acesso por perfil (FF-01), configuração do workspace (FF-25), cascata de ambições, alavancas, iniciativas, objetivos e KRs (FF-02, FF-03), medição e status de KR (FF-05), painel do portfólio (FF-04), roadmap em matriz (FF-06), captura de valor (FF-12), dados de demonstração (FF-07) |
| R2 | Filtros (FF-08), Histórico (FF-09), progresso agregado por alavanca e ambição (FF-10), importação CSV com validação (FF-14), lembretes de medição (FF-15) |
| R3 | Modo apresentação (FF-11), capacidade e alocação ativável no workspace (FF-13), riscos e planos de ação (FF-16), planejamento de valor (FF-17), Gantt por sprint (FF-20) |
| Além do roadmap | Painel inicial (`/inicio`) com mini dashboard de entrada, Modal de boas-vindas com carrossel de features, versão bilíngue (PT/EN), jornadas configuráveis (`Produtos Digitais · Features` e `Projetos · Iniciativas`), catálogo de Produtos/Projetos com 7 abas, Squads com `ActionBar` e `TagSelector`, Aprovações e bloqueios, Matriz RACI integrada com notificações, Business Case, Relatórios com seleção por linha e modal de exportação (CSV, PDF e Reporte Executivo em HTML), importação CSV/Excel (medições, valores, Produtos/Projetos e Squads), medição em lote, Estúdio com os agentes da esteira, primeiro acesso, tours guiados (`Tutorial rápido`), Glossário atualizado, presença em tempo real e Microsoft Clarity |

### Pendências que afetam o app

Detalhadas na seção 2 do PRD. As principais:

- **Viabilidade técnica:** designar o Tech Lead e fazer a checagem (D8); validar a stack adotada e definir o isolamento entre empresas. Hoje cada usuário tem o próprio workspace (`workspaces/{uid}`); o workspace compartilhado por empresa está em aberto (D6, D24).
- **Segurança:** restringir as regras do Firestore de presença e de e-mail (hoje qualquer usuário autenticado lê a presença de todos e pode gravar e-mails para qualquer destinatário) e publicar as regras pelo pipeline, que hoje publica só o Hosting.
- **Escopo:** decidir o escopo de notificações RACI, visão Por Sprint, Squads, Escalation e Relatórios (D22, D23, D25); limite de capacidade (D21).
- **Regras e dados:** limites de desempenho e saúde (D16), donos das ambições e do valor financeiro (D3, D17), ligação da ambição (D14), OKRs em projetos (D18), dados pessoais (D9).

## Estrutura

| Caminho | Conteúdo |
| :--- | :--- |
| `app/` | App React, Vite e TypeScript. Como rodar e testar: [`app/README.md`](app/README.md) |
| `docs/prd.md` | Cópia do PRD vivo. Mudança de produto entra primeiro no PRD vivo e no registro de decisões (seção 14) |
| `docs/design-system/` | Página única do Design System (`index.html`) e gerador. Cópia do [artifact do Design System](https://claude.ai/artifact/P4UVg1meb62k2YB8NZa2hf) |
| `iniciativas/pmstudio/` | Artefatos da Esteira de Produto AI-Enhanced (Módulos 1 a 4), evidências, revisões e aprovações |
| `firebase.json`, `firestore.rules` | Hosting e regras do Firestore |
| `.github/workflows/firebase-hosting.yml` | Testes, build e deploy do app |

Canvas de apoio: [Proposta visual](https://claude.ai/artifact/M7SFgx8J5toZjnKmBwNZYA) e [Jornada e telas](https://claude.ai/artifact/XDPQqMXF7k4FahqFBwkgX4).

## Relação com o repositório Discovery

A iniciativa segue a Esteira de Produto AI-Enhanced do repositório `discovery`. Modelos, skills e scripts ficam lá. Com os dois repositórios lado a lado:

```bash
python3 ../discovery/scripts/iniciativa.py verificar iniciativas/pmstudio
python3 ../discovery/scripts/iniciativa.py exportar-pmstudio iniciativas/pmstudio --checar
```

Resultado de `verificar` em 04/12/2026: 24 erros, 1 aviso e 4 lacunas de dado. Os erros são itens da Matriz CSD e dores do `01-discovery.md` (C1 a C14, S1, S2, S8 a S12, P1, P3, P4) sem evidência citada nem marca `[inferência]`; a base de evidências tem 0 itens. As lacunas são dados pendentes nos Módulos 2 a 4 e 6 dúvidas abertas no `contexto.md`.
