import pandas as pd


def _concluidos(df):
    """Só pedidos concluídos entram nas métricas de venda."""
    return df[df["status"] == "concluido"]


def receita_total(df):
    return float(_concluidos(df)["receita"].sum())


def total_pedidos(df):
    return int(_concluidos(df)["pedido_id"].nunique())


def ticket_medio(df):
    pedidos = total_pedidos(df)
    return receita_total(df) / pedidos if pedidos else 0.0


def receita_por_mes(df):
    d = _concluidos(df).copy()
    d["mes"] = d["data"].dt.to_period("M").astype(str)
    return d.groupby("mes")["receita"].sum().reset_index()


def clientes_unicos(df):
    return int(_concluidos(df)["cliente"].nunique())


def taxa_cancelamento(df):
    """Percentual de pedidos cancelados sobre o total de pedidos."""
    total = df["pedido_id"].nunique()
    cancelados = df.loc[df["status"] == "cancelado", "pedido_id"].nunique()
    return round(cancelados / total * 100, 2) if total else 0.0


def receita_media_por_cliente(df):
    concluidos = _concluidos(df)
    clientes = concluidos["cliente"].nunique()
    return round(float(concluidos["receita"].sum()) / clientes, 2) if clientes else 0.0