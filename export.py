import streamlit as st
from theme import apply_theme, card_open, card_close

apply_theme()

st.logo("logo.png")

st.title("Export")
st.caption("Exportez vos résultats, configurations et rapports dans le format de votre choix")
st.write("")

col1, col2 = st.columns(2)

with col1:
    card_open("Exporter les données")
    st.selectbox("Contenu à exporter", ["Résultats de simulation", "Configuration CKKS", "Historique complet du projet"])
    fmt = st.radio("Format", ["CSV", "JSON", "PDF"], horizontal=True)
    if st.button("⬇ Exporter", type="primary", use_container_width=True):
        st.success(f"Export au format {fmt} généré avec succès.")
    card_close()

with col2:
    card_open("Exporter la configuration")
    st.write("Sauvegardez l'intégralité de la configuration du projet (CKKS, scénario FL, modèle) pour la réutiliser ou la partager.")
    st.code(
        '{\n  "ckks": {"N": 32768, "scale": "2^40"},\n  "federation": {"clients": 20, "rounds": 100},\n  "model": "CNN (4 couches)"\n}',
        language="json",
    )
    st.download_button(
        "⬇ Télécharger config.json",
        data='{"ckks": {"N": 32768, "scale": "2^40"}, "federation": {"clients": 20, "rounds": 100}, "model": "CNN (4 couches)"}',
        file_name="quanta_fl_config.json",
        mime="application/json",
        use_container_width=True,
    )
    card_close()
