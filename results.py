import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme, card_open, card_close, GREEN, BLUE

apply_theme()

st.logo("logo.png")

st.title("Résultats")
st.caption("Consultez le détail des résultats de votre dernière simulation")
st.write("")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Précision finale", "94.72 %", "± 1.35 %")
m2.metric("Bruit total final", "2.31e-06", "Sous le seuil")
m3.metric("Rounds exécutés", "100 / 100")
m4.metric("Statut", "✅ Terminé")

st.write("---")

col1, col2 = st.columns([2.3, 1.7])

with col1:
    card_open("Historique de précision")
    rounds = np.arange(0, 101)
    acc = 94.72 * (1 - np.exp(-rounds / 18))
    df = pd.DataFrame({"Précision (%)": acc}, index=rounds)
    st.line_chart(df, height=300, color=GREEN)
    card_close()

with col2:
    card_open("Résumé de la simulation")
    st.markdown(
        """
        <div class="config-row"><span class="config-label">Projet</span><span class="config-val">FL_CIFAR10_CKKS_Study</span></div>
        <div class="config-row"><span class="config-label">Modèle</span><span class="config-val">CNN (4 couches)</span></div>
        <div class="config-row"><span class="config-label">Dataset</span><span class="config-val">CIFAR-10</span></div>
        <div class="config-row"><span class="config-label">Clients</span><span class="config-val">20</span></div>
        <div class="config-row"><span class="config-label">Algorithme</span><span class="config-val">FedAvg</span></div>
        <div class="config-row"><span class="config-label">Durée</span><span class="config-val">00:12:47</span></div>
        """,
        unsafe_allow_html=True,
    )
    card_close()

    if st.button("📄 Générer le rapport PDF", use_container_width=True):
        st.success("Le rapport a été généré avec succès !")

st.write("---")
st.subheader("Historique des simulations")
hist = pd.DataFrame(
    {
        "Simulation": ["Sim_2026_05_12_15h30", "Sim_2026_05_10_09h12", "Sim_2026_05_08_18h45"],
        "Précision": ["94.72 %", "92.10 %", "90.85 %"],
        "Bruit final": ["2.31e-06", "3.04e-06", "4.12e-06"],
        "Statut": ["✅ Terminé", "✅ Terminé", "⚠️ Seuil dépassé"],
    }
)
st.dataframe(hist, use_container_width=True, hide_index=True)
