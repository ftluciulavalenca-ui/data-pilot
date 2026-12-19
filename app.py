import pandas as pd
import plotly.express as px
import streamlit as st
from src import metricas
from src.chat import perguntar

st.set_page_config(page_title="Data Pilot", layout="wide")


def brl(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


@st.cache_data
def carregar():
    return pd.read_csv("data/processed/sales_clean.csv", sep=";", decimal=",", parse_dates=["data"])


df = carregar()

menu = st.sidebar.radio("Menu", ["Painel", "Conversa com os dados"])

if menu == "Painel":
    st.title("Data Pilot: painel de vendas")

    categorias = ["Todas"] + sorted(df["categoria"].dropna().unique())
    escolha = st.selectbox("Categoria", categorias)
    dados = df if escolha == "Todas" else df[df["categoria"] == escolha]

    c1, c2, c3 = st.columns(3)
    c1.metric("Receita total", brl(metricas.receita_total(dados)))
    c2.metric("Pedidos", metricas.total_pedidos(dados))
    c3.metric("Ticket médio", brl(metricas.ticket_medio(dados)))

    mensal = metricas.receita_por_mes(dados)
    fig = px.bar(mensal, x="mes", y="receita", title="Receita por mês")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.title("Conversa com os dados")
    pergunta = st.chat_input("Pergunte sobre as vendas")
    if pergunta:
        st.chat_message("user").write(pergunta)
        with st.spinner("Consultando os dados..."):
            resposta = perguntar(pergunta)
        st.chat_message("assistant").write(resposta)