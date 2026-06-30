import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme

apply_theme()

st.logo("logo.png")

st.title("Scénario FL")
st.caption("Lancez et configurez vos simulations FL chiffrées")
st.write("")

# Barre de progression d'étapes (Simulation)
st.progress(0.2, text="Étape 1: Scénario de FL ➔ Étape 2: Configuration ➔ Étape 3: Modèle & Données")
st.write("")

col1, col2 = st.columns([1.5, 2.5])

with col1:
    st.subheader("Configuration du scénario")
    nom_scenario = st.text_input("Nom du scénario", value="Scenario_FMNIST_CKKS")
    desc_scenario = st.text_area("Description (optionnel)", value="Simulation FL sur FMNIST avec CKKS, FedAvg, 20 clients.")
    
    algo = st.selectbox("Algorithme d'agrégation", ["FedAvg", "FedProx", "FedAdam"])
    nb_clients = st.select_slider("Nombre de clients", options=[5, 10, 20, 50, 100], value=20)
    fraction_clients = st.slider("Fraction de clients par round", 0.1, 1.0, 0.5)
    rounds = st.select_slider("Rounds totaux", options=[10, 50, 100, 200, 500], value=100)
    
    st.write("")
    if st.button("Suivant ➔", type="primary", use_container_width=True):
        st.toast("Scénario enregistré !")

with col2:
    st.subheader("Aperçu du scénario")
    # Grille de résumé rapide
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Clients", f"{nb_clients}")
    m2.metric("Rounds", f"{rounds}")
    m3.metric("Fraction", f"{fraction_clients}")
    m4.metric("Algo", algo)
    
    st.write("---")
    
    # Simulation de la topologie réseau
    st.markdown("#### Topologie du réseau fédéré")
    st.info("Visualisation de la topologie en étoile : 1 Serveur d'agrégation central ➔ 20 Nœuds clients actifs.")
    
    # Simulation du graphique de répartition des données
    st.markdown("#### Répartition des données (Non-IID)")
    chart_data = pd.DataFrame(
        np.random.randint(10, 100, size=(10, 3)),
        columns=['Classe A', 'Classe B', 'Classe C']
    )
    st.bar_chart(chart_data, height=180)
