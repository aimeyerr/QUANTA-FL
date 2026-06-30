import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme, card_open, card_close, GREEN

apply_theme()

st.logo("logo.png")

st.title("Recherche de Paramètres")
st.caption("Explorez l'espace des paramètres CKKS pour trouver la configuration optimale")
st.write("")

col1, col2 = st.columns([1.3, 2.7])

with col1:
    card_open("Espace de recherche")
    n_min, n_max = st.select_slider(
        "Plage de N (taille du ring)",
        options=["2^13", "2^14", "2^15", "2^16"],
        value=("2^14", "2^15"),
    )
    scale_range = st.slider("Plage de Δ (puissance de 2)", 36, 44, (38, 41))
    n_levels = st.slider("Nombre de levels à tester", 3, 8, 5)
    methode = st.selectbox("Méthode de recherche", ["Grid Search", "Random Search", "Bayesian Optimization"])
    if st.button("Lancer la recherche", type="primary", use_container_width=True):
        st.toast("Recherche de paramètres lancée !")
    card_close()

with col2:
    card_open("Résultats de la recherche")
    rng = np.random.default_rng(42)
    n_points = 30
    df = pd.DataFrame(
        {
            "Précision (%)": rng.normal(93, 1.8, n_points).clip(85, 97),
            "Budget de bruit utilisé (%)": rng.normal(58, 12, n_points).clip(20, 95),
        }
    )
    st.scatter_chart(df, x="Budget de bruit utilisé (%)", y="Précision (%)", height=320, color=GREEN)
    card_close()

    card_open("Meilleure configuration trouvée")
    b1, b2, b3, b4 = st.columns(4)
    b1.metric("N", "2^15")
    b2.metric("Δ", "2^40")
    b3.metric("Précision", "96.1 %")
    b4.metric("Budget utilisé", "54 %")
    card_close()
