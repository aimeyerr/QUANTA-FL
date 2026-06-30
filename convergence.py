import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme, card_open, card_close, GREEN, BLUE, RED

apply_theme()

st.logo("logo.png")

st.title("Convergence")
st.caption("Comparez la convergence du modèle avec et sans chiffrement homomorphe")
st.write("")

f1, f2 = st.columns(2)
f1.selectbox("Sélectionner la simulation", ["Sim_2026_05_12_15h30"])
f2.selectbox("Métrique affichée", ["Précision (Acc.)", "Loss"])

st.write("---")

col1, col2 = st.columns([2.5, 1.5])

with col1:
    card_open("Précision vs Rounds")
    rounds = np.arange(0, 101)
    ideal = 92 * (1 - np.exp(-rounds / 14))
    fl_clear = 87 * (1 - np.exp(-rounds / 16))
    fl_enc = 84 * (1 - np.exp(-rounds / 19)) - 0.6 * np.sin(rounds / 7)
    target = np.full_like(rounds, 90, dtype=float)

    chart_data = pd.DataFrame(
        {
            "Idéal (sans bruit)": ideal,
            "FL non chiffré": fl_clear,
            "FL chiffré (simulé)": fl_enc,
            "Précision cible": target,
        },
        index=rounds,
    )
    st.line_chart(chart_data, height=320)
    card_close()

with col2:
    card_open("Indicateurs de convergence")
    st.metric("Précision finale (chiffré)", "94.72 %", "−2.5 pts vs idéal")
    st.metric("Round de stabilisation", "Round 68", "")
    st.metric("Écart-type inter-rounds", "1.35 %", "")
    card_close()

    card_open("Analyse")
    st.markdown(
        f"""
        <div class="rec-text">
        La courbe <span style="color:{BLUE}; font-weight:600;">FL chiffré</span> suit fidèlement
        la courbe <span style="color:{GREEN}; font-weight:600;">FL non chiffré</span> jusqu'au round ~40,
        puis un écart croissant apparaît à mesure que le bruit CKKS s'accumule.
        La précision cible (<span style="color:{RED}; font-weight:600;">90 %</span>) reste atteignable
        avec la configuration actuelle.
        </div>
        """,
        unsafe_allow_html=True,
    )
    card_close()
