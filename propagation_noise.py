import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme

apply_theme()

st.logo("logo.png")

st.title("Propagation du Bruit")
st.caption("Analysez l'évolution du bruit à travers les rounds de FL")
st.write("")

# Filtres du haut
f1, f2, f3 = st.columns(3)
f1.selectbox("Sélectionner la simulation", ["Sim_2026_05_12_15h30"])
f2.selectbox("Métrique", ["Bruit relatif L2"])
f3.selectbox("Lissage", ["Moyenne globale"])

st.write("---")

col1, col2 = st.columns([2.5, 1.5])

with col1:
    st.subheader("Évolution du bruit au cours des rounds")
    rounds = np.arange(1, 101)
    bruit_ckks = 1e-2 / (rounds ** 0.5)
    bruit_simule = bruit_ckks * np.random.uniform(0.9, 1.1, size=100)
    bruit_sgd = bruit_ckks * 0.4
    
    chart_data = pd.DataFrame({
        "Bruit CKKS (théorique)": bruit_ckks,
        "Bruit CKKS (simulé)": bruit_simule,
        "Bruit SGD (est.)": bruit_sgd
    }, index=rounds)
    
    st.line_chart(chart_data, height=250)
    
    # Indicateurs clés bas
    st.write("#### Indicateurs clés")
    ki1, ki2, ki3 = st.columns(3)
    ki1.metric("Bruit initial (Round 0)", "2.11e-03")
    ki2.metric("Bruit final (Round 100)", "2.31e-06")
    ki3.metric("Facteur d'augmentation", "109.0x")

with col2:
    st.subheader("Décomposition du bruit (Round 100)")
    
    # Simulation graphique camembert via graphique à barres horizontal pour la décomposition
    breakdown_data = pd.DataFrame({
        "Source de Bruit": ["Bruit CKKS", "Quantification", "Agrégation FL", "Autres"],
        "Pourcentage (%)": [68.7, 18.5, 7.8, 5.0]
    }).set_index("Source de Bruit")
    st.bar_chart(breakdown_data, horizontal=True, height=180)
    
    st.write("---")
    st.markdown("""
    **Valeurs précises (Round 100) :**
    * Bruit CKKS : `1.58e-06`
    * Bruit Quantification : `4.27e-07`
    * Bruit Agrégation : `1.79e-07`
    * **Bruit Total : `2.31e-06`**
    """)
    st.info("Profondeur effective du circuit : ~43 opérations homomorphes consécutives.")
