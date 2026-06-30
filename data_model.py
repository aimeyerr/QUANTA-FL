import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme, card_open, card_close

apply_theme()

st.logo("logo.png")

st.title("Données & Modèle")
st.caption("Sélectionnez le dataset, le modèle et la stratégie de partitionnement fédéré")
st.write("")

col1, col2 = st.columns([1.4, 1.6])

with col1:
    card_open("Dataset")
    dataset = st.selectbox("Dataset", ["CIFAR-10", "FMNIST", "MNIST", "CIFAR-100"])
    repartition = st.selectbox("Répartition entre clients", ["IID", "Non-IID (Dirichlet)"], index=1)
    if repartition == "Non-IID (Dirichlet)":
        alpha = st.slider("Paramètre α (hétérogénéité)", 0.1, 2.0, 0.5)
    card_close()

    card_open("Modèle")
    modele = st.selectbox("Architecture", ["CNN (4 couches)", "CNN (6 couches)", "ResNet-8", "MLP"])
    batch_size = st.select_slider("Batch size (local)", options=[16, 32, 64, 128], value=32)
    lr = st.number_input("Taux d'apprentissage local", value=0.01, format="%.4f")
    card_close()

with col2:
    card_open("Répartition des classes par client (aperçu)")
    chart_data = pd.DataFrame(
        np.random.randint(10, 100, size=(10, 3)),
        columns=["Classe A", "Classe B", "Classe C"],
    )
    st.bar_chart(chart_data, height=260)
    card_close()

    card_open("Résumé")
    st.markdown(
        f"""
        <div class="config-row"><span class="config-label">Dataset</span><span class="config-val">{dataset}</span></div>
        <div class="config-row"><span class="config-label">Répartition</span><span class="config-val">{repartition}</span></div>
        <div class="config-row"><span class="config-label">Modèle</span><span class="config-val">{modele}</span></div>
        <div class="config-row"><span class="config-label">Batch size</span><span class="config-val">{batch_size}</span></div>
        """,
        unsafe_allow_html=True,
    )
    card_close()
