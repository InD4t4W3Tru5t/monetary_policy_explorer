"""
Monetary Policy & Inflation Explorer
=====================================
Entry point — sidebar navigation to all concept pages.
"""
import streamlit as st

st.set_page_config(
    page_title="Monetary Policy & Inflation",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.hero {
    background: linear-gradient(135deg, #1a0005, #3d0010, #6b0020);
    border-radius: 16px;
    padding: 2.5rem 2rem;
    margin-bottom: 1.5rem;
    text-align: center;
}
.hero h1 { color: #e63946; font-size: 2.6rem; margin: 0; }
.hero p  { color: #ffb3bc; font-size: 1.1rem; margin-top: .5rem; }

.concept-card {
    background: #1a1f2e;
    border: 1px solid #e6394633;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-bottom: .6rem;
}
.tool-card {
    background: linear-gradient(135deg, #1a1f2e, #2a1520);
    border: 1px solid #e6394655;
    border-radius: 12px;
    padding: 1.2rem;
    text-align: center;
    margin-bottom: .5rem;
}
div[data-testid="metric-container"] {
    background: #1a1f2e;
    border: 1px solid #e6394633;
    border-radius: 12px;
    padding: .8rem;
}
[data-testid="stSidebar"] { background: #0d1117; }
</style>
""", unsafe_allow_html=True)

PAGES = {
    "🏠 Overview":                    "src.page_overview",
    "📈 Inflation Explained":         "src.page_inflation",
    "🏦 Central Bank Tools":          "src.page_cb_tools",
    "📐 Taylor Rule":                 "src.page_taylor",
    "📊 IS-LM Model":                 "src.page_islm",
    "🔄 AD-AS Model":                 "src.page_adas",
    "💸 Quantity Theory of Money":    "src.page_qtm",
    "🔥 Hyperinflation Simulator":    "src.page_hyper",
    "🌍 Historical Inflation":        "src.page_historical",
}

st.sidebar.markdown("## 🏦 Monetary Policy")
st.sidebar.markdown("---")
selection = st.sidebar.radio("Navigate", list(PAGES.keys()))
st.sidebar.markdown("---")
st.sidebar.info(
    "Concepts:\n"
    "Inflation · CPI · Money Supply\n"
    "Taylor Rule · IS-LM · AD-AS\n"
    "QTM · Hyperinflation · Fed Tools"
)

import importlib
importlib.import_module(PAGES[selection]).render()
