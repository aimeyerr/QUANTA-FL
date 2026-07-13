# QUANTA-FL

**Quantified Uncertainty & Adaptive Noise Treatment for Aggregation in Federated Learning**

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.20+-red.svg)](https://streamlit.io/)

---

## À propos

QUANTA-FL est un framework open-source dédié à la **simulation**, l'**analyse** et l'**optimisation** du Federated Learning sous chiffrement homomorphe CKKS. Il intègre des contributions théoriques originales pour modéliser la propagation du bruit homomorphe et optimiser l'agrégation des modèles.

### Fondations scientifiques

| Contribution | Description |
|-------------|-------------|
| **Processus stochastique $\{\mathcal{E}_t\}_{t=0}^T$** | Modélisation dynamique de la propagation du bruit CKKS au fil des tours d'agrégation. |
| **Pondération BLUE $\beta_k \propto 1/\sigma_k^2$** | Minimisation de la variance de l'erreur agrégée via un estimateur optimal (théorème de Gauss-Markov). |
| **Score de pertinence $\mathcal{Q}_k$** | Intégration de la qualité intrinsèque des données locales dans les poids d'agrégation. |
| **Compromis $\gamma \in [0,1]$** | Arbitrage paramétrique entre représentativité statistique ($n_k/n$) et qualité du chiffrement ($1/\sigma_k^2$). |

