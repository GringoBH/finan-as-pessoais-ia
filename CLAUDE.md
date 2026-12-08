# Minhas Finanças (nome provisório)

App de finanças pessoais (PWA) com classificação de gastos por IA. Dono: Lucas, iniciante em programação; quer respostas curtas e objetivas, em português europeu.

## Como trabalhar aqui
- Eu (Claude) altero o código, testo e envio **para um ramo `claude/...`** com pull request. Nunca enviar direto para o ramo principal: o Render publica sozinho a partir dele e os clientes veem tudo.
- Lucas só aprova o pull request (Merge). Não pedir comandos de terminal.
- Mudanças pequenas e testadas. Dizer no pull request, em 2 ou 3 linhas, o que mudou e como testar.
- Nunca escrever chaves, senhas ou tokens no código. Tudo vai em variáveis de ambiente no Render.

## Stack
- Frontend: um único `index.html` em JavaScript simples (sem framework), `manifest.json`, `service-worker.js`. Hospedagem grátis (GitHub Pages hoje; Cloudflare Pages em preparação).
- Backend: FastAPI (`api.py`) no Render grátis, SQLAlchemy (`session.query`), Postgres no Neon. Migração automática em `database.py` (`_migrar`, só `ALTER TABLE`).
- IA: OpenAI em `ia.py` (limite de 30 pedidos por dia por utilizador e 500 no total, ajustáveis com `IA_LIMITE_USUARIO` e `IA_LIMITE_GLOBAL`). Email: Brevo por HTTPS (`seguranca.py`). Push: `push.py` (VAPID).
- Segurança: `seguranca.py` (limite de tentativas em memória, códigos de 6 dígitos com hash, 15 min, 5 tentativas).

## Funciona assim (não quebrar)
- Offline: o service worker guarda a página (rede primeiro); os dados ficam em `localStorage` (`c:/despesas` etc.); gastos adicionados offline entram numa fila (`fila`) com uma `chave` única, enviada depois sem duplicar (`Despesa.chave_cliente`, índice único por utilizador).
- Variáveis no Render: `DATABASE_URL`, `OPENAI_API_KEY`, `BREVO_API_KEY`, `EMAIL_REMETENTE`, `ADMIN_LOGIN`, `VAPID_*`, `IA_LIMITE_USUARIO`, `IA_LIMITE_GLOBAL`, `ORIGENS_EXTRA` (sites autorizados a chamar a API, além do GitHub Pages).

## Testes
- `pytest -q` na raiz (corre também no GitHub Actions a cada envio). Verifica datas de gastos fixos, segurança e erros de sintaxe do JavaScript.
- Antes de abrir um pull request: `python -m py_compile` nos `.py` alterados e `pytest -q`. Para mudanças no `index.html`, testar com Playwright em 375, 414 e 1280 px, tema claro e escuro, e o modo offline.

## Planos futuros (ainda não feito)
Planos pagos (campo `plano` + feature flags, tudo aberto durante o beta), lembretes de contas a pagar (pago), receita mensal e saldo, onboarding guiado, importar CSV, hash dos tokens de login, Play Store (TWA/AAB com PWABuilder, `assetlinks.json`).

## Modo demo
`/#demo` abre o app com dados fictícios (servidor falso em `chamarDemo`, em `index.html`). Não chama a API nem a IA. Ao criar rotas novas na API, tratar também em `chamarDemo` ou deixar cair no "Indisponível na demonstração".
