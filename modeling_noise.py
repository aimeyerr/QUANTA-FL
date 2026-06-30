import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme, card_open, card_close

apply_theme()

st.logo("logo.png")

st.title("Modélisation du Bruit")
st.caption("Modèle mathématique du bruit CKKS et de son accumulation au fil des opérations homomorphes")
st.write("")

col1, col2 = st.columns([1.4, 1.6])

with col1:
    card_open("Paramètres du modèle")
    profondeur = st.slider("Profondeur du circuit (opérations homomorphes)", 5, 60, 43)
    sigma = st.number_input("Écart-type du bruit initial (σ)", value=3.2, format="%.2f")
    methode = st.selectbox("Modèle de propagation", ["Linéaire", "Quadratique", "Empirique (simulé)"])
    card_close()

    card_open("Formule utilisée")
    st.latex(r"\sigma_{\text{total}}^2 \approx \sigma_0^2 \cdot \sum_{i=1}^{d} \alpha_i^2")
    st.caption("où *d* est la profondeur du circuit et αᵢ le facteur d'amplification à l'étape i.")
    card_close()

with col2:
    card_open("Bruit estimé en fonction de la profondeur du circuit")
    depth = np.arange(1, 61)
    noise = sigma * np.sqrt(depth) * 1e-7
    df = pd.DataFrame({"Bruit estimé": noise}, index=depth)
    st.line_chart(df, height=300)
    card_close()

    card_open("Estimation au point courant")
    b1, b2 = st.columns(2)
    b1.metric("Profondeur sélectionnée", f"{profondeur} ops")
    b2.metric("Bruit estimé", f"{sigma * np.sqrt(profondeur) * 1e-7:.2e}")
    card_close()
