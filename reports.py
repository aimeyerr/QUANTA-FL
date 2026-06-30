import streamlit as st
import pandas as pd
from theme import apply_theme, card_open, card_close

apply_theme()

st.logo("logo.png")

st.title("Rapports")
st.caption("Consultez et téléchargez les rapports générés pour vos simulations")
st.write("")

card_open("Rapports disponibles")
df = pd.DataFrame(
    {
        "Rapport": [
            "Rapport_FL_CIFAR10_CKKS_Study_100rounds.pdf",
            "Rapport_Sensibilite_Parametres.pdf",
            "Rapport_Comparatif_Scenarios.pdf",
        ],
        "Date": ["Aujourd'hui 14:32", "27/06/2026", "20/06/2026"],
        "Taille": ["1.2 Mo", "850 Ko", "2.1 Mo"],
    }
)
st.dataframe(df, use_container_width=True, hide_index=True)
card_close()

card_open("Générer un nouveau rapport")
c1, c2 = st.columns(2)
c1.selectbox("Simulation source", ["Sim_2026_05_12_15h30"])
c2.multiselect(
    "Sections à inclure",
    ["Métriques clés", "Propagation du bruit", "Convergence", "Sensibilité", "Recommandations"],
    default=["Métriques clés", "Propagation du bruit", "Convergence"],
)
if st.button("📄 Générer le rapport", type="primary"):
    st.success("Le rapport a été généré et ajouté à la liste ci-dessus.")
card_close()
