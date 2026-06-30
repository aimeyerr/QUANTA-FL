import streamlit as st
import pandas as pd
from theme import apply_theme

apply_theme()

st.logo("logo.png")

st.title("Recommandations")
st.caption("Obtenez des recommandations pour optimiser la précision et l'efficacité de vos entraînements")
st.write("")

# Métriques du haut
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Précision cible", "1e-6")
m2.metric("Précision actuelle", "3.2e-6", delta="Écart", delta_color="inverse")
m3.metric("Facteur multiplicateur", "3.2x")
m4.metric("Budget de bruit restant", "62.4%")
m5.metric("Niveau de confiance", "Moyen")

st.write("---")

col1, col2 = st.columns([2.2, 1.8])

with col1:
    st.subheader("Actions recommandées")
    
    # Action 1
    with st.expander("Augmenter l'échelle initiale (Δ)", expanded=True):
        st.write("Augmenter l'échelle de 2^40 à 2^42 pour stabiliser la précision des premiers rounds sans impacter la sécurité.")
        st.button("Appliquer cette modification", key="act_1")
        
    # Action 2
    with st.expander("Allonger la chaîne de modules (q)"):
        st.write("Ajouter un module de 40 bits pour augmenter le budget de bruit d'environ 18%.")
        st.button("Appliquer cette modification", key="act_2")
        
    # Action 3
    with st.expander("Réduire la profondeur du modèle"):
        st.write("La profondeur actuelle (43 opérations) est proche de la limite. Réduire d'une couche CNN stabilise la convergence.")
        st.button("Appliquer cette modification", key="act_3")

with col2:
    st.subheader("Impact estimé des recommandations")
    
    # Simulations d'impact avant/après
    st.markdown("**Précision finale estimée :**")
    st.markdown("<span style='color:#64748b;'>Actuelle :</span> `91.2%` ➔ <span style='color:#10b981;'>Après recommandations :</span> `93.9%` (+2.7% meilleur)", unsafe_allow_html=True)
    
    st.markdown("**Budget de bruit restant :**")
    st.markdown("<span style='color:#64748b;'>Actuel :</span> `62.4%` ➔ <span style='color:#10b981;'>Après recommandations :</span> `78.5%` (+16.1% de marge)", unsafe_allow_html=True)
    
    st.markdown("**Coût de calcul :**")
    st.markdown("<span style='color:#64748b;'>Actuel :</span> `Élevé` ➔ <span style='color:#f59e0b;'>Après recommandations :</span> `Optimisé` (-12% de temps de calcul)", unsafe_allow_html=True)
    
    st.write("---")
    if st.button("Appliquer et réexécuter toutes les recommandations", type="primary", use_container_width=True):
        st.success("Toutes les optimisations cryptographiques ont été injectées dans le code source de l'expérience.")
