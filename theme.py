"""
QUANTA-FL — Thème visuel partagé et composants réutilisables.

Importé en tête de chaque page (`from theme import apply_theme` puis
`apply_theme()`) pour garder une identité graphique cohérente sur
l'ensemble de l'application, calquée sur la maquette du Dashboard.
"""

import streamlit as st

# ----------------------------------------------------------------------------
# PALETTE — reprend les couleurs déjà utilisées dans le projet d'origine
# ----------------------------------------------------------------------------
BG = "#040814"
CARD_BG = "#0b1329"
CARD_BG_ALT = "#090d1a"
BORDER = "#1e293b"
TEXT = "#f3f4f6"
MUTED = "#94a3b8"
MUTED_DARK = "#64748b"

BLUE = "#3b82f6"
GREEN = "#10b981"
ORANGE = "#f59e0b"
PURPLE = "#a855f7"
CYAN = "#06b6d4"
RED = "#ef4444"

PLOTLY_DARK = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=MUTED, size=11, family="Inter, sans-serif"),
    margin=dict(l=10, r=10, t=10, b=10),
)


# ----------------------------------------------------------------------------
# STYLE GLOBAL
# ----------------------------------------------------------------------------
def apply_theme():
    """À appeler tout en haut de chaque page, juste après les imports."""
    st.markdown(
        f"""
        <style>
            #MainMenu, footer {{visibility: hidden;}}
            .stApp {{ background-color: {BG}; color: {TEXT}; }}
            .block-container {{ padding-top: 2.2rem; padding-bottom: 2rem; }}

            /* ---- cartes génériques ---- */
            .qf-card {{
                background-color: {CARD_BG};
                border: 1px solid {BORDER};
                border-radius: 10px;
                padding: 20px;
                height: 100%;
                margin-bottom: 18px;
            }}
            .qf-card-alt {{ background-color: {CARD_BG_ALT}; }}
            .qf-card-title {{
                color: {TEXT};
                font-size: 16px;
                font-weight: 700;
                margin-bottom: 14px;
            }}

            /* ---- cartes de métriques (KPI) ---- */
            .metric-card {{
                background-color: {CARD_BG};
                border: 1px solid {BORDER};
                border-radius: 8px;
                padding: 16px;
                text-align: center;
            }}
            .metric-title {{ color: {MUTED}; font-size: 13px; margin-bottom: 6px; }}
            .metric-value {{ font-size: 22px; font-weight: 700; }}
            .metric-foot {{ font-size: 11px; margin-top: 2px; }}

            /* ---- blocs de configuration ---- */
            .config-section {{
                color: {BLUE};
                font-weight: 700;
                font-size: 12.5px;
                letter-spacing: 0.5px;
                text-transform: uppercase;
                margin-top: 14px;
                margin-bottom: 6px;
            }}
            .config-row {{ display: flex; justify-content: space-between; padding: 3px 0; }}
            .config-label {{ color: {MUTED_DARK}; font-size: 13px; }}
            .config-val {{ color: {TEXT}; font-size: 13px; font-weight: 600; }}

            /* ---- boîtes de recommandation ---- */
            .rec-box {{ border-radius: 10px; padding: 14px 16px; margin-bottom: 14px; }}
            .rec-title {{ font-size: 13.5px; font-weight: 700; margin-bottom: 4px; }}
            .rec-text {{ font-size: 12.5px; color: {MUTED}; line-height: 1.5; }}

            /* ---- widgets natifs ---- */
            div[data-testid="stMetricValue"] {{ color: {TEXT}; }}
            div[data-testid="stMetricLabel"] {{ color: {MUTED}; }}
            div[data-testid="stMetric"] {{
                background-color: {CARD_BG};
                border: 1px solid {BORDER};
                border-radius: 8px;
                padding: 12px 14px;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ----------------------------------------------------------------------------
# COMPOSANTS RÉUTILISABLES
# ----------------------------------------------------------------------------
def metric_card(title, value, value_color, footer="", footer_color=None):
    """Carte de métrique façon dashboard (icône omise, juste titre/valeur/pied)."""
    footer_color = footer_color or MUTED_DARK
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-title">{title}</div>
            <div class="metric-value" style="color:{value_color};">{value}</div>
            <div class="metric-foot" style="color:{footer_color};">{footer}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def card_open(title=None, alt=False):
    """Ouvre une carte ; à fermer avec card_close()."""
    cls = "qf-card qf-card-alt" if alt else "qf-card"
    st.markdown(f'<div class="{cls}">', unsafe_allow_html=True)
    if title:
        st.markdown(f'<div class="qf-card-title">{title}</div>', unsafe_allow_html=True)


def card_close():
    st.markdown("</div>", unsafe_allow_html=True)


def config_section(title):
    st.markdown(f'<div class="config-section">{title}</div>', unsafe_allow_html=True)


def config_row(label, value):
    st.markdown(
        f'<div class="config-row"><span class="config-label">{label}</span>'
        f'<span class="config-val">{value}</span></div>',
        unsafe_allow_html=True,
    )


def gauge_figure(value, height=190):
    """Jauge circulaire (vert → jaune → orange → rouge) pour le budget de bruit."""
    import plotly.graph_objects as go

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number={"suffix": " %", "font": {"size": 28, "color": TEXT}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 0, "showticklabels": False},
                "bar": {"color": "rgba(0,0,0,0)"},
                "bgcolor": "rgba(0,0,0,0)",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 25], "color": GREEN},
                    {"range": [25, 55], "color": "#a3e635"},
                    {"range": [55, 75], "color": ORANGE},
                    {"range": [75, 100], "color": RED},
                ],
                "threshold": {
                    "line": {"color": "white", "width": 4},
                    "thickness": 0.75,
                    "value": value,
                },
            },
        )
    )
    fig.update_layout(**PLOTLY_DARK, height=height, margin=dict(l=10, r=10, t=10, b=0))
    return fig


def _lerp_color(c1, c2, t):
    """Interpole linéairement entre deux couleurs hex."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    mix = [int(a[i] + (b[i] - a[i]) * t) for i in range(3)]
    return f"#{mix[0]:02x}{mix[1]:02x}{mix[2]:02x}"


def gradient_shades(n, c1=PURPLE, c2=CYAN):
    """Génère n couleurs en dégradé entre c1 et c2 (pour les barres de sensibilité)."""
    if n == 1:
        return [c1]
    return [_lerp_color(c1, c2, i / (n - 1)) for i in range(n)]
