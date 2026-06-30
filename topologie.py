import streamlit as st
from theme import apply_theme, card_open, card_close

apply_theme()

st.logo("logo.png")

st.title("Topologie")
st.caption("Visualisez la structure du réseau fédéré de votre simulation")
st.write("")

col1, col2 = st.columns([1.6, 1.4])

with col1:
    card_open("Topologie du réseau")
    mode = st.selectbox("Type de topologie", ["Étoile (serveur central)", "Hiérarchique", "Pair-à-pair"])
    st.info(
        "Visualisation : 1 Serveur d'agrégation central ➔ 20 Nœuds clients actifs, "
        "communiquant exclusivement via le serveur (topologie en étoile)."
    )
    nb_clients = st.slider("Nombre de clients affichés", 5, 50, 20)
    st.write(f"**{nb_clients} clients** connectés au serveur d'agrégation central.")
    card_close()

with col2:
    card_open("Caractéristiques réseau")
    st.metric("Latence moyenne client → serveur", "42 ms")
    st.metric("Bande passante moyenne", "85 Mb/s")
    st.metric("Clients actifs par round", "50 % (10 / 20)")
    card_close()
