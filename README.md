# Minhas Finanças

App de finanças pessoais (PWA) que classifica os teus gastos com IA. Escreves "café 3,50" e ele trata do resto.

**Experimentar:** https://finan-as-pessoais-ia.novopcf.workers.dev

<!-- DEMO: capturas de ecrã e GIF entram aqui -->

## O que faz

- Classificação automática de gastos por IA (categoria, valor e data a partir de uma frase)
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
| IA | OpenAI (limite de pedidos por dia por utilizador) |
| Email e push | Brevo e Web Push |

## Testes

```
pytest -q
```

Corre também no GitHub Actions a cada envio.

## Estado

Em beta. Feito por Lucas.
