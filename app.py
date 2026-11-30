import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv('vehicles_us.csv')

st.header('Painel de anúncios de venda de carros')
st.write('Explore os anúncios de carros usados com gráficos interativos.')

if st.checkbox('Criar histograma da quilometragem (odometer)'):
    st.write('Histograma da coluna odometer')
    fig = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig, width='stretch')

if st.checkbox('Criar gráfico de dispersão (odometer x price)'):
    st.write('Relação entre quilometragem e preço')
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, width='stretch')
