"""Overview — concept map, transmission mechanism, key formulas."""
import streamlit as st

CONCEPTS = [
    ("📈 Inflation",           "Rise in the general price level. Erodes purchasing power of money."),
    ("🏦 Central Bank Tools",  "Interest rates, reserve requirements, open market operations, QE."),
    ("📐 Taylor Rule",         "Formula guiding optimal short-term interest rate for central banks."),
    ("📊 IS-LM Model",         "Goods market (IS) + money market (LM) = overall macroeconomic equilibrium."),
    ("🔄 AD-AS Model",         "Aggregate demand & supply: how output and price level are determined."),
    ("💸 Quantity Theory",     "MV = PQ — money supply growth drives inflation in the long run."),
    ("🔥 Hyperinflation",      "Uncontrolled inflation >50%/month. Historical cases: Weimar, Zimbabwe."),
    ("🌍 Historical Data",     "G7 inflation trends, central bank rate comparisons across decades."),
]

def render():
    st.markdown("""
    <div class="hero">
        <h1>🏦 Monetary Policy & Inflation Explorer</h1>
        <p>From CPI basics to IS-LM equilibrium — master central banking concepts interactively.</p>
    </div>""", unsafe_allow_html=True)

    st.subheader("🗺️ Concept Map")
    cols = st.columns(2)
    for i, (title, desc) in enumerate(CONCEPTS):
        cols[i % 2].markdown(
            f'<div class="concept-card"><b>{title}</b><br><span style="color:#ffb3bc;font-size:.9rem">{desc}</span></div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.subheader("🔗 Monetary Policy Transmission Mechanism")
    st.markdown("""
    ```
    Central Bank raises interest rate (i ↑)
           ↓
    Borrowing costs rise → Credit ↓
           ↓
    Investment ↓  |  Consumer spending ↓  |  Exchange rate ↑ (currency appreciates)
           ↓                                        ↓
    Aggregate Demand ↓                     Exports ↓ / Imports ↑
           ↓
    Output (GDP) ↓  →  Unemployment ↑
           ↓
    Inflation ↓  ✅
    ```
    """)

    st.markdown("---")
    st.subheader("📐 Key Formulas")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Quantity Theory of Money**")
        st.latex(r"M \cdot V = P \cdot Q")
        st.markdown("**Inflation Rate**")
        st.latex(r"\pi = rac{CPI_t - CPI_{t-1}}{CPI_{t-1}} 	imes 100")
    with col2:
        st.markdown("**Taylor Rule**")
        st.latex(r"i = r^* + \pi + 0.5(\pi - \pi^*) + 0.5(y - y^*)")
        st.markdown("**Real Interest Rate**")
        st.latex(r"r pprox i - \pi \quad 	ext{(Fisher equation)}")
    with col3:
        st.markdown("**Money Multiplier**")
        st.latex(r"m = rac{1}{RR}")
        st.markdown("**Purchasing Power**")
        st.latex(r"PP_t = rac{PP_0}{(1+\pi)^t}")
