# Minhas Finanças

App de finanças pessoais (PWA) que classifica os teus gastos com IA. Escreves "café 3,50" e ele trata do resto.

**Experimentar sem conta (demo):** https://finan-as-pessoais-ia.novopcf.workers.dev/#demo

A demo usa dados fictícios e não chama a IA nem o servidor. Para usar a sério, cria conta no [site](https://finan-as-pessoais-ia.novopcf.workers.dev).

![Demo do app](docs/demo.gif)

<p>
  <img src="docs/demo-gastos.png" alt="Lista de gastos" width="230">
  <img src="docs/demo-resumo.png" alt="Resumo por período" width="230">
  <img src="docs/demo-escuro.png" alt="Tema escuro" width="230">
</p>

## O que faz

- Classificação automática de gastos por IA (a categoria a partir da descrição)
- Painel e resumo por período, com orçamentos por categoria
- Gastos fixos e recorrentes (semanal, mensal, anual)
- Várias moedas
- Funciona offline: os gastos ficam numa fila e sincronizam sozinhos quando há rede, sem duplicar
- Instalável no telemóvel (PWA), com tema claro e escuro
- Notificações push
- Exportação de dados e lixeira para recuperar gastos apagados

## Como funciona

| Parte | Tecnologia |
|---|---|
| Frontend | HTML e JavaScript simples (`index.html`), PWA com service worker |
| Backend | FastAPI (`api.py`) + SQLAlchemy |
| Base de dados | Postgres (Neon) |
| IA | OpenAI (limite diário por utilizador e global) |
| Email e push | Brevo e Web Push |

## Testes

```
pytest -q
```

Corre também no GitHub Actions a cada envio.

## Estado

Em beta. Feito por Lucas.
