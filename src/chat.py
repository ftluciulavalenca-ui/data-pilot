import json
import os

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

from src import metricas

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)
MODELO = os.getenv("OPENROUTER_MODEL", "openrouter/free")

df = pd.read_csv(
    "data/processed/sales_clean.csv",
    sep=";",
    decimal=",",
    parse_dates=["data"],
)

# Nome que o modelo vê -> função Python que de fato calcula
FERRAMENTAS = {
    "receita_total": metricas.receita_total,
    "total_pedidos": metricas.total_pedidos,
    "ticket_medio": metricas.ticket_medio,
    "receita_por_mes": metricas.receita_por_mes,
    "clientes_unicos": metricas.clientes_unicos,
    "taxa_cancelamento": metricas.taxa_cancelamento,
    "receita_media_por_cliente": metricas.receita_media_por_cliente,
}

# Descrição que o modelo lê para decidir qual função chamar
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "receita_total",
            "description": "Receita total somada de todos os pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "total_pedidos",
            "description": "Quantidade de pedidos concluídos (pedidos únicos).",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "ticket_medio",
            "description": "Ticket médio: receita total dividida pelo número de pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "receita_por_mes",
            "description": "Receita concluída agrupada por mês (colunas: mes e receita).",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
        {
        "type": "function",
        "function": {
            "name": "clientes_unicos",
            "description": "Quantidade de clientes diferentes que fizeram pelo menos um pedido concluído.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "taxa_cancelamento",
            "description": "Percentual de pedidos cancelados em relação ao total de pedidos, em porcentagem.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
        {
        "type": "function",
        "function": {
            "name": "receita_media_por_cliente",
            "description": "Receita média por cliente: receita total de pedidos concluídos dividida pelo número de clientes únicos.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
]

SYSTEM = (
    "Você responde perguntas sobre vendas em português. "
    "Para qualquer número, use uma das ferramentas disponíveis. "
    "Nunca invente valores."
)


def _para_json(resultado):
    if isinstance(resultado, pd.DataFrame):
        resultado = resultado.to_dict(orient="records")
    return json.dumps(resultado, ensure_ascii=False, default=str)


def perguntar(pergunta):
    mensagens = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": pergunta},
    ]

    resposta = client.chat.completions.create(
        model=MODELO, messages=mensagens, tools=TOOLS
    )
    msg = resposta.choices[0].message

    # Se o modelo não pediu nenhuma função, a resposta já está pronta
    if not msg.tool_calls:
        return msg.content

    mensagens.append(msg.model_dump(exclude_none=True))
    for chamada in msg.tool_calls:
        funcao = FERRAMENTAS[chamada.function.name]
        resultado = funcao(df)
        mensagens.append({
            "role": "tool",
            "tool_call_id": chamada.id,
            "content": _para_json(resultado),
        })

    final = client.chat.completions.create(
        model=MODELO, messages=mensagens, tools=TOOLS
    )
    return final.choices[0].message.content


if __name__ == "__main__":
    while True:
        pergunta = input("\nPergunta (Enter vazio para sair): ").strip()
        if not pergunta:
            break
        print(perguntar(pergunta))