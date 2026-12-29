---
name: portugal-hoje-dados
description: Obter dados de Portugal publicados pelo painel "Portugal hoje" (lcmadeira.github.io/dash) - barragens, cabaz alimentar DECO, Certificados de Aforro, salário médio, preço da habitação, exportações, reservas e preço do gás, Euromilhões e Totoloto e curva do Tesouro dos EUA - em JSON, com a fonte oficial e a data de observação. Usar quando for pedido um destes indicadores para Portugal.
license: MIT (código); os dados seguem os termos de cada fonte indicada em _meta.source
---

# Dados do painel "Portugal hoje"

O painel <https://lcmadeira.github.io/dash/> publica conjuntos de dados de Portugal como ficheiros JSON estáticos, atualizados automaticamente a partir de fontes oficiais. São só de leitura, sem autenticação e com CORS aberto.

## Conjuntos de dados

| Pedido | URL | Fonte | Periodicidade |
| --- | --- | --- | --- |
| Armazenamento das barragens por bacia (%) | https://lcmadeira.github.io/dash/data/dams.json | SNIRH/APA | mensal |
| Cabaz alimentar DECO PROteste (EUR) | https://lcmadeira.github.io/dash/data/cabaz.json | DECO PROteste, via notícias da Lusa | semanal |
| Taxa dos Certificados de Aforro Série F e do Tesouro série 5 (%) | https://lcmadeira.github.io/dash/data/aforro.json | IGCP | mensal |
| Salário médio bruto mensal (EUR) | https://lcmadeira.github.io/dash/data/salarios.json | INE, série 0011130 | trimestral |
| Valor mediano da habitação (EUR/m²) | https://lcmadeira.github.io/dash/data/imob.json | INE | trimestral |
| Exportações de bens por destino e produto (EUR) | https://lcmadeira.github.io/dash/data/exports.json | INE | mensal (últimos 12 meses) |
| Reservas de gás na UE e em sete países (%) | https://lcmadeira.github.io/dash/data/gas-storage.json | GIE AGSI (identificar sempre a fonte) | diária |
| Preço do gás no mercado ibérico (EUR/MWh) | https://lcmadeira.github.io/dash/data/mibgas.json | MIBGAS, PVB D+1 | diária |
| Último sorteio do Euromilhões e do Totoloto (chave e prémios) | https://lcmadeira.github.io/dash/data/lottery.json | Santa Casa | após cada sorteio (manhã seguinte) |
| Spread 10Y−2Y da curva do Tesouro dos EUA (pontos percentuais) | https://lcmadeira.github.io/dash/data/treasury.json | US Treasury | dias úteis |

A descrição formal (OpenAPI 3.1) está em <https://lcmadeira.github.io/dash/openapi.json>.

## Como usar

1. Pedir o ficheiro com `GET` (por exemplo `curl -s https://lcmadeira.github.io/dash/data/aforro.json`).
2. Ler sempre `_meta`: `source` (fonte oficial), `state` (`live` quando veio da fonte) e `observedAt` (data da observação, em milissegundos desde 1970 ou como período, por exemplo `"Q2 2026"`).
3. Na resposta, indicar a fonte e a data da observação. Se a data for antiga para a periodicidade da tabela, dizê-lo em vez de apresentar o valor como atual.

## Limites

- Os valores são cópias das fontes oficiais; em caso de dúvida, confirmar na fonte.
- Outros dados do painel (combustíveis, Euribor, eletricidade, meteorologia) são lidos no browser a partir de outras fontes e não estão disponíveis aqui.
- Há também um servidor MCP (Streamable HTTP, sem autenticação, só leitura) em `https://dash-data-gateway.luiscarlosmadeira.workers.dev/mcp`, com estes dados e ainda o preço horário da eletricidade OMIE e a Euribor; descrição em `/.well-known/mcp/server-card.json`.
- Num browser com WebMCP, a página do painel também oferece as ferramentas `list_portugal_datasets` e `get_portugal_dataset` com os mesmos dados.
