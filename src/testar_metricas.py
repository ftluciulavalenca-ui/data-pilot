import pandas as pd
from src import metricas

df = pd.read_csv("data/processed/sales_clean.csv", sep=";", decimal=",", parse_dates=["data"])

print("Receita total:", metricas.receita_total(df))
print("Pedidos:", metricas.total_pedidos(df))
print("Ticket médio:", metricas.ticket_medio(df))
print(metricas.receita_por_mes(df).head())
