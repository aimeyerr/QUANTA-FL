import streamlit as st

st.set_page_config(
    page_title="QUANTA-FL",
    page_icon=":material/grain:",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.logo("logo.png")

home = st.Page("home.py", title="Home", icon=":material/home:", default=True)
dashboard = st.Page("page_dash.py", title="Dashboard", icon=":material/dashboard:")


ckks_settings = st.Page("ckks_settings.py", title="CKKS Parameters", icon=":material/settings:")
fl_scenario = st.Page("fl_scenario.py", title="FL Scenario", icon=":material/network_node:")
topologie = st.Page("topologie.py", title="Topology", icon=":material/hub:")
data_model = st.Page("data_model.py", title="Data & Models", icon=":material/graph_5:")

modeling_noise = st.Page("modeling_noise.py", title="Noise Modeling", icon=":material/blur_on:")
propagation_budget = st.Page("propagation_noise.py", title="Noise & Propagation", icon=":material/grain:")
convergence = st.Page("convergence.py", title="Convergence", icon=":material/monitoring:")
sensibilite = st.Page("sensibilite.py", title="Sensitivity", icon=":material/tune:")

recommandation = st.Page("recommandation.py", title="Recommandation", icon=":material/prescriptions:")
recherche_parametre = st.Page("recherche_parametre.py", title="Parameter Research", icon=":material/search_gear:")
aid_decision = st.Page("aid_decision.py", title="Aid-Decision", icon=":material/adjust:")

run_simulation = st.Page("run_simulation.py", title="Run Simulation", icon=":material/play_arrow:")
results = st.Page("results.py", title="Results", icon=":material/lab_profile:")

reports = st.Page("reports.py", title="Reports", icon=":material/description:")
Export = st.Page("export.py", title="Export", icon=":material/download:")


pg = st.navigation(
        {
            "MAIN": [home, dashboard],
            "CONFIGURATION": [ckks_settings, fl_scenario, topologie, data_model],
            "ANALYSE": [modeling_noise, propagation_budget, convergence, sensibilite],
            "OPTIMISATION": [recommandation, recherche_parametre, aid_decision],
            "SIMULATION": [run_simulation, results],
            "DOCUMENTATION": [reports, Export],
        }
    )
pg.run()