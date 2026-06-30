import streamlit as st
from theme import apply_theme

apply_theme()

# 1. Styles CSS localisés pour soigner la présentation
st.markdown("""
<style>
    /* Style de base pour toutes les cartes de la page */
    .dashboard-card {
        border: 1px solid #1e293b;
        border-radius: 8px;
        padding: 22px;
        margin-bottom: 20px;
    }
    
    /* Textes de description */
    .text-light {
        color: #94a3b8;
        font-size: 21px;
        line-height: 1.5;
    }
    .main-title {
        color: #f3f4f6;
        font-size: 36px;
        font-weight: bold;
        margin-bottom: 5px;
    }
    .highlight {
        color: #3b82f6;
    }
</style>
""", unsafe_allow_html=True)
st.logo("logo.png")
st.image("logo.png", width=500)

# 2. Carte 1 : En-tête de bienvenue et concept global
st.markdown("""
<div class="dashboard-card">
    <div class="main-title">Bienvenue sur <span class="highlight">QUANTA-FL</span></div>
    <div style="color: #cbd5e1; font-size: 20px; font-weight: 500; margin-bottom: 15px;">
        L'assistant intelligent pour concevoir et optimiser vos déploiements de <i>Federated Learning</i> Chiffré.
    </div>
    <div class="text-light">
        <b>QUANTA-FL</b> (<i>Quantitative Analysis & Noise-aware Tuning for Encrypted Federated Learning</i>) 
        est une plateforme d'ingénierie et d'aide à la décision. Elle permet aux chercheurs et développeurs 
        de surmonter le défi majeur de l'apprentissage fédéré sécurisé : le compromis entre la sécurité des données 
        (via le chiffrement homomorphe) et la précision des modèles (dégradée par le bruit de chiffrement).
    </div>
</div>
""", unsafe_allow_html=True)

# Note de bas de page native
st.info("**Conseil :** Commencez par l'onglet **CKKS Parameters** pour initialiser le contexte cryptographique de votre projet.")
