import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import seaborn as sns
from functions import calcula_media

st.title("Magma: Exemplo de página Dinâmica")

with st.sidebar:
    uploaded_file = st.sidebar.file_uploader("Faça upload de um arquivo CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/iris.csv")

x = st.selectbox("Selecione uma coluna", df.columns)

fig, ax = plt.subplots()
sns.histplot(df, x=x, ax=ax)
st.pyplot(fig)

media = calcula_media(df, x)
st.write(f'A média é {media:.2f}.')