import pandas as pd
import plotly.express as px
import streamlit as st

st.header("Panel de anuncios de vehículos")

car_data = pd.read_csv("vehicles_us.csv")

build_hist = st.checkbox("Construir un histograma")
if build_hist:
    st.write("Histograma para la columna odómetro")
    fig_hist = px.histogram(car_data, x="odometer", title="Distribución del odómetro")
    st.plotly_chart(fig_hist, use_container_width=True)

build_scatter = st.checkbox("Construir un gráfico de dispersión")
if build_scatter:
    st.write("Gráfico de dispersión entre odómetro y precio")
    fig_scatter = px.scatter(
        car_data,
        x="odometer",
        y="price",
        title="Odómetro vs. Precio",
    )
    st.plotly_chart(fig_scatter, use_container_width=True)