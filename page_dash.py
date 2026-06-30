import streamlit as st
import pandas as pd
import numpy as np
from theme import apply_theme, metric_card, card_open, card_close, gauge_figure, gradient_shades
from theme import GREEN, BLUE, ORANGE, PURPLE, CYAN, MUTED

apply_theme()

st.logo("logo.png")

# Titre de la page
st.title("Dashboard")
st.caption("Vue d'ensemble du projet et métriques clés")
st.write("")

# ==========================================
# 2. LES 5 METRIQUES DU HAUT
# ==========================================
m_col1, m_col2, m_col3, m_col4, m_col5 = st.columns(5)

with m_col1:
    metric_card("Précision prédite", "94.72 %", GREEN, "± 1.35 %")
with m_col2:
    metric_card("Bruit total final", "2.31e-06", BLUE, "Sous le seuil", GREEN)
with m_col3:
    metric_card("Budget de bruit utilisé", "62.4 %", ORANGE, "Sécurisé", GREEN)
with m_col4:
    metric_card("Rounds de FL", "100", PURPLE, "20 clients / round")
with m_col5:
    metric_card("⏱ Temps simulation", "00:12:47", CYAN, "Terminé")

st.write("")

# ==========================================
# 3. BLOC CENTRAL : GRAPHIQUE ET CONFIGURATION
# ==========================================
body_col1, body_col2 = st.columns([2.5, 1.5])

with body_col1:
    card_open("Propagation du bruit au cours des rounds")

    rounds = np.arange(1, 101)
    bruit_theorique = 1e-2 / (rounds ** 0.5)
    bruit_simule = bruit_theorique * np.random.uniform(0.8, 1.2, size=100)

    chart_data = pd.DataFrame(
        {
            "Bruit CKKS (théorique)": bruit_theorique,
            "Bruit CKKS (simulé)": bruit_simule,
        },
        index=rounds,
    )

    st.line_chart(chart_data, height=260)
    card_close()

with body_col2:
    card_open("Aperçu de la configuration")

    st.markdown('<div class="config-section">CKKS</div>', unsafe_allow_html=True)
    st.markdown('<div class="config-row"><span class="config-label">N (taille du ring)</span><span class="config-val">2^15 (32768)</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="config-row"><span class="config-label">Précision cible</span><span class="config-val">~ 1e-6</span></div>', unsafe_allow_html=True)

    st.markdown('<div class="config-section">Fédération</div>', unsafe_allow_html=True)
    st.markdown('<div class="config-row"><span class="config-label">Nombre de clients</span><span class="config-val">20</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="config-row"><span class="config-label">Rounds totaux</span><span class="config-val">100</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="config-row"><span class="config-label">Algorithme</span><span class="config-val">FedAvg</span></div>', unsafe_allow_html=True)

    st.markdown('<div class="config-section">Modèle & Données</div>', unsafe_allow_html=True)
    st.markdown('<div class="config-row"><span class="config-label">Modèle</span><span class="config-val">CNN (4 couches)</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="config-row"><span class="config-label">Dataset</span><span class="config-val">CIFAR-10</span></div>', unsafe_allow_html=True)

    card_close()

# ==========================================
# 4. BLOC : CONVERGENCE / BUDGET / SENSIBILITÉ
# ==========================================
footer_col1, footer_col2, footer_col3 = st.columns([2, 1.1, 1.4])

with footer_col1:
    card_open("Impact sur la convergence (Précision vs Rounds)")

    acc_ideal = 100 * (1 - np.exp(-rounds / 15))
    acc_chiffre = acc_ideal - np.random.uniform(2, 5, size=100)

    conv_data = pd.DataFrame(
        {
            "Idéal (sans bruit)": acc_ideal,
            "FL chiffré (simulé)": acc_chiffre,
        },
        index=rounds,
    )

    st.line_chart(conv_data, height=230)
    card_close()

with footer_col2:
    card_open("Utilisation du budget")
    st.plotly_chart(gauge_figure(62.4, height=170), use_container_width=True, config={"displayModeBar": False})
    st.progress(0.624)
    st.markdown(
        f'<div style="text-align:center; font-size:12px; color:{GREEN}; margin-top:4px;">'
        f"Marge disponible : 37.6%</div>",
        unsafe_allow_html=True,
    )
    card_close()

with footer_col3:
    card_open("Analyse de sensibilité")
    labels = ["Δ (échelle)", "Taille du ring (N)", "Nombre de levels", "Fraction de clients", "Rounds"]
    values = [38, 30, 21, 14, 9]
    sens_data = pd.DataFrame({"Influence (%)": values}, index=labels)
    st.bar_chart(sens_data, horizontal=True, height=230, color=PURPLE)
    card_close()

# ==========================================
# 5. BARRE DE STATUT BASSE
# ==========================================
st.write("---")
b_col1, b_col2 = st.columns(2)
b_col1.caption("📁 Projet actuel : **FL_CIFAR10_CKKS_Study**  ·  📅 Dernière simulation : **Aujourd'hui 14:32**")
if b_col2.button("⬇ Exporter le rapport complet", use_container_width=True, type="primary"):
    st.success("Le rapport de simulation a été généré avec succès !")
