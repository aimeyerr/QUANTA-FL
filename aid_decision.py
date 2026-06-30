import streamlit as st
from theme import apply_theme, card_open, card_close, MUTED, BLUE, GREEN, ORANGE

apply_theme()
st.logo("logo.png")

st.title("Aide à la Décision")
st.caption("Comparez vos options de configuration et laissez QUANTA-FL vous guider vers le meilleur compromis")
st.write("")

col1, col2 = st.columns([1.4, 1.6])

with col1:
    card_open("Vos priorités")
    st.write("Classez l'importance relative de chaque critère pour votre projet.")
    poids_precision = st.slider("Précision du modèle", 0, 100, 60)
    poids_securite = st.slider("Marge de sécurité (bruit)", 0, 100, 70)
    poids_cout = st.slider("Coût de calcul", 0, 100, 35)
    st.write("---")
    objectif = st.radio(
        "Objectif principal",
        ["Maximiser la précision", "Maximiser la sécurité", "Équilibre"],
        index=2,
    )
    if st.button("Calculer la meilleure configuration", type="primary", use_container_width=True):
        st.toast("Recommandation recalculée selon vos priorités !")
    card_close()

with col2:
    card_open("Comparatif des scénarios")
    st.write("Trois configurations possibles, évaluées selon vos priorités actuelles.")

    scenarios = [
        ("Scénario A — Conservateur", "92.1 %", "81 % de marge", GREEN, "Recommandé pour la sécurité"),
        ("Scénario B — Équilibré", "94.7 %", "62 % de marge", BLUE, "Bon compromis global"),
        ("Scénario C — Performance", "96.3 %", "38 % de marge", ORANGE, "Risque de dépassement du budget"),
    ]
    for name, acc, marge, color, note in scenarios:
        st.markdown(
            f"""
            <div class="qf-card" style="margin-bottom:12px; padding:14px 16px;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-weight:700; font-size:14px;">{name}</span>
                    <span style="color:{color}; font-weight:700;">{acc}</span>
                </div>
                <div style="color:{MUTED}; font-size:12.5px; margin-top:4px;">
                    Budget de bruit : {marge} &nbsp;·&nbsp; {note}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    card_close()

st.info("💡 D'après vos priorités actuelles, le **Scénario B — Équilibré** offre le meilleur compromis global.")
