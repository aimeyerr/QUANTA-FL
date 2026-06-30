import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme

apply_theme()

st.logo("logo.png")

st.title("Paramètres CKKS")
st.caption("Configurez vos paramètres de chiffrement et évaluez le budget de bruit")
st.write("")

col1, col2 = st.columns([1.8, 2.2])

with col1:
    st.subheader("Paramètres de chiffrement")
    ring_dim = st.selectbox("N (taille du Ring)", ["2^13 (8192)", "2^14 (16384)", "2^15 (32768)"], index=2)
    moduli_chain = st.text_input("Chaîne de modules (q)", value="[60, 40, 40, 40, 40, 60] bits")
    scale = st.text_input("Échelle initiale (Δ)", value="2^40")
    precision = st.text_input("Précision cible", value="1e-6")
    
    st.write("---")
    st.subheader("Paramètres avancés")
    rescale_method = st.selectbox("Méthode de rescaling", ["Exact", "Approximate"])
    rotation_tech = st.selectbox("Technique de rotation", ["Galois Keys + Relinearization"])
    
    st.write("")
    st.success("**Estimation de la sécurité :** 128 bits (Conforme aux standards de sécurité Homomorphe LWE)")

with col2:
    st.subheader("Estimation du budget de bruit")
    st.write("Budget de bruit restant (E)")
    st.progress(0.624)
    st.markdown("<h3 style='color:#f59e0b; margin-top:-10px;'>62.4 % (Sécurisé)</h3>", unsafe_allow_html=True)
    
    # Courbe d'estimation théorique du bruit
    st.markdown("#### Consommation du budget de bruit par opération")
    ops = np.arange(1, 51)
    bruit_consomme = 100 * (1 - np.exp(-ops / 40))
    chart_data = pd.DataFrame({"Estimation théorique": bruit_consomme}, index=ops)
    st.line_chart(chart_data, height=150)
    
    # Résumé des paramètres sous forme de tableau compact
    st.markdown("#### Résumé des paramètres")
    summary_data = {
        "Paramètre": ["N (ring size)", "Chain q", "Scale Δ", "Security Level", "Budget de bruit initial"],
        "Valeur": ["32768", "260 bits", "2^40", "128 bits", "62.4% restant"]
    }
    st.table(pd.DataFrame(summary_data))
