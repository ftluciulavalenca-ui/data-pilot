# Data Pilot

Painel de vendas em Python que também responde perguntas em português. O Python calcula as métricas, e o modelo de IA só escolhe qual função chamar.

## Dados
- `data/raw/sales.csv`: planilha original de vendas.
- `data/processed/sales_clean.csv`: dados limpos (datas convertidas, status padronizado, duplicados removidos e coluna de receita), salvos com `;` como separador e vírgula como decimal.

## Instalação
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Configuração
Copie `.env.example` para `.env` e preencha sua chave do OpenRouter:
```
OPENROUTER_API_KEY=sua_chave
OPENROUTER_MODEL=openrouter/free
```

## Como rodar
- Painel: `streamlit run app.py`
- Chat: `python -m src.chat`

## Ferramentas que o modelo pode chamar
- `receita_total`: receita de pedidos concluídos.
- `total_pedidos`: quantidade de pedidos concluídos.
- `ticket_medio`: receita dividida pelos pedidos.
- `receita_por_mes`: receita mensal.
- `clientes_unicos`: clientes com pelo menos um pedido concluído.
- `taxa_cancelamento`: percentual de pedidos cancelados.
- `receita_media_por_cliente`: receita dividida pelos clientes únicos (melhoria escolhida).

## Prints
![Painel](prints/painel.png)
![Conversa](prints/chat.png)