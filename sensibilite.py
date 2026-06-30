import streamlit as st
import pandas as pd
from theme import apply_theme, card_open, card_close, gradient_shades, PURPLE, CYAN

apply_theme()

st.logo("logo.png")

st.title("Analyse de Sensibilité")
st.caption("Identifiez les paramètres qui influencent le plus la précision finale du modèle")
st.write("")

col1, col2 = st.columns([2, 1.4])

with col1:
    card_open("Influence des paramètres sur la précision (Δ Acc.)")
    labels = [
        "Δ (échelle)",
        "Taille du ring (N)",
        "Nombre de levels",
        "Fraction de clients",
        "Rounds",
        "Batch size (local)",
    ]
    values = [38, 30, 21, 14, 9, 5]
    chart_data = pd.DataFrame({"Influence (%)": values}, index=labels)
    st.bar_chart(chart_data, horizontal=True, height=320, color=PURPLE)
    card_close()

with col2:
    card_open("Paramètre le plus sensible")
    st.metric("Δ (échelle initiale)", "38 % d'influence")
    st.write(
        "Une variation de Δ a l'impact le plus marqué sur la précision finale. "
        "Privilégiez des tests de sensibilité fins sur ce paramètre avant toute "
        "modification de la chaîne de moduli."
    )
    card_close()

    card_open("Recommandation")
    st.markdown(
        """
        <div class="rec-box" style="background:rgba(168,85,247,0.08); border:1px solid rgba(168,85,247,0.3);">
            <div class="rec-title" style="color:#a855f7;">🎯 Prioriser le tuning de Δ</div>
            <div class="rec-text">
                Concentrez vos efforts d'optimisation sur l'échelle initiale (Δ) et la taille
                du ring (N) : ils expliquent à eux seuls 68 % de la variance de précision observée.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    card_close()
