import streamlit as st
from metrics import REGIONS, kpis, by_month

st.title("Ingresos netos")
st.caption("No incluye reembolsos. Importes en euros.")

with st.container(horizontal=True):
    region = st.selectbox("Región", REGIONS)
    quarter = st.segmented_control(
        "Cuarto", ["Q1", "Q2", "Q3", "Q4"],
        default="Q3", required=True,
    )

k = kpis(region, quarter)
grid = st.grid(3, border=True)
grid.metric("Ingresos", k.revenue, k.revenue_delta)
grid.metric("Pedidos", k.orders, k.orders_delta)
grid.metric("Pedido promedio", k.aov, k.aov_delta)

st.bar_chart(by_month(region), x="month", y="revenue")
