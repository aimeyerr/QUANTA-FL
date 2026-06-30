import streamlit as st
import time
from theme import apply_theme, card_open, card_close

apply_theme()

st.logo("logo.png")

st.title("Lancer une Simulation")
st.caption("Configurez et exécutez une nouvelle simulation de Federated Learning chiffré")
st.write("")

col1, col2 = st.columns([1.4, 1.6])

with col1:
    card_open("Paramètres de la simulation")
    projet = st.text_input("Nom du projet", value="FL_CIFAR10_CKKS_Study")
    rounds = st.select_slider("Rounds totaux", options=[10, 50, 100, 200, 500], value=100)
    seed = st.number_input("Graine aléatoire (seed)", value=42, step=1)
    verbose = st.checkbox("Mode verbeux (logs détaillés)", value=True)
    st.write("---")
    lancer = st.button("▶ Lancer la simulation", type="primary", use_container_width=True)
    card_close()

with col2:
    card_open("Suivi de l'exécution")
    if lancer:
        progress = st.progress(0, text="Initialisation du contexte CKKS...")
        steps = [
            (20, "Génération des clés homomorphes..."),
            (45, "Distribution des données aux clients..."),
            (70, f"Entraînement fédéré ({rounds} rounds)..."),
            (90, "Agrégation finale et déchiffrement..."),
            (100, "Simulation terminée."),
        ]
        for pct, label in steps:
            time.sleep(0.3)
            progress.progress(pct, text=label)
        st.success(f"Simulation **{projet}** terminée avec succès en 00:12:47.")
        st.metric("Précision finale obtenue", "94.72 %", "± 1.35 %")
    else:
        st.info("Configurez vos paramètres puis cliquez sur **Lancer la simulation**.")
    card_close()
