import streamlit as st
import pandas as pd
import numpy as np
from datetime import date, timedelta

# ==========================================
# 1. Configuração da Página
# ==========================================
st.set_page_config(page_title="Dashboard Gerencial - Protótipo", layout="wide")

st.title("📊 Painel de Inteligência de Negócios")
st.markdown("""
Este protótipo foi desenvolvido como parte do projeto de extensão universitária para 
demonstrar como a estruturação de dados apoia a tomada de decisão em pequenos negócios.
""")

# ==========================================
# 2. Simulação de Banco de Dados (Mock Data)
# ==========================================
@st.cache_data
def carregar_dados_simulados():
    """
    Gera dados fictícios de vendas para os últimos 30 dias.
    Na vida real, esta função faria uma consulta SQL (ex: PostgreSQL) no ERP da loja.
    """
    datas = [date.today() - timedelta(days=i) for i in range(30)]
    produtos = ["Arduino Uno", "Resistor 1k (Lote)", "Capacitor 10uF", "Módulo Relé", "Ferro de Solda"]
    
    dados = []
    # Simulando 150 transações de vendas
    for _ in range(150):
        produto = np.random.choice(produtos)
        data = np.random.choice(datas)
        quantidade = np.random.randint(1, 15)
        
        # Tabela de preços fictícia
        precos = {"Arduino Uno": 65.0, "Resistor 1k (Lote)": 5.0, 
                  "Capacitor 10uF": 2.50, "Módulo Relé": 18.0, "Ferro de Solda": 45.0}
        preco_unitario = precos[produto]
        
        dados.append([data, produto, quantidade, preco_unitario])
        
    df = pd.DataFrame(dados, columns=["Data", "Produto", "Quantidade", "Preço Unitário"])
    
    # Criando a coluna de faturamento (Regra de Negócio)
    df["Faturamento"] = df["Quantidade"] * df["Preço Unitário"]
    return df

df = carregar_dados_simulados()

# ==========================================
# 3. Indicadores Chave de Desempenho (KPIs)
# ==========================================
st.header("📈 Resumo Financeiro e Operacional")

# Calculando métricas
total_faturamento = df["Faturamento"].sum()
total_itens_vendidos = df["Quantidade"].sum()
ticket_medio = total_faturamento / len(df)

# Exibindo métricas em colunas
col1, col2, col3 = st.columns(3)
col1.metric("Faturamento Mensal", f"R$ {total_faturamento:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
col2.metric("Itens Vendidos", f"{total_itens_vendidos}")
col3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

st.divider()

# ==========================================
# 4. Visualização de Dados (Gráficos)
# ==========================================
col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    st.subheader("Faturamento por Produto")
    # Agrupando dados por produto
    faturamento_produto = df.groupby("Produto")["Faturamento"].sum().sort_values(ascending=False)
    st.bar_chart(faturamento_produto, color="#1f77b4")

with col_graf2:
    st.subheader("Tendência de Vendas (Últimos 30 dias)")
    # Agrupando dados por data
    vendas_tempo = df.groupby("Data")["Faturamento"].sum()
    st.line_chart(vendas_tempo, color="#ff7f0e")

st.divider()

# ==========================================
# 5. Tabela de Dados Brutos (Transparência)
# ==========================================
st.subheader("📋 Registros Recentes de Vendas")
st.markdown("Visualização da base de dados estruturada que alimenta este painel.")
# Exibe os 10 registros mais recentes
st.dataframe(df.sort_values(by="Data", ascending=False).head(10), use_container_width=True)
