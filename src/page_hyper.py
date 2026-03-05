"""Hyperinflation simulator — value destruction over time."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, RED, ORANGE, YELLOW, GREEN, BLUE


HISTORICAL = {
    "🇩🇪 Weimar Germany (1923)":       {"monthly": 29500, "context": "WWI reparations, money printing to pay debts."},
    "🇭🇺 Hungary (1946)":              {"monthly": 41_900_000_000_000_000, "context": "Worst hyperinflation ever recorded. Prices doubled every 15 hours."},
    "🇿🇼 Zimbabwe (2008)":             {"monthly": 7.96e10, "context": "Land reform, political instability, money printing."},
    "🇾🇺 Yugoslavia (1994)":           {"monthly": 313_000_000, "context": "Wars, sanctions, and uncontrolled money printing."},
    "🇦🇷 Argentina (2023)":            {"monthly": 25, "context": "Chronic fiscal deficits, debt crises, peso devaluation."},
    "🇹🇷 Turkey (2022)":               {"monthly": 8, "context": "Unconventional rate cuts despite high inflation."},
    "Custom Scenario":                  {"monthly": None, "context": "Set your own monthly inflation rate."},
}


def render():
    st.markdown("""<div class="hero">
        <h1>🔥 Hyperinflation Simulator</h1>
        <p>Watch purchasing power collapse in historical and custom scenarios.</p>
    </div>""", unsafe_allow_html=True)

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")

    with col_ctrl:
        st.subheader("⚙️ Scenario")
        scenario = st.selectbox("Historical case", list(HISTORICAL.keys()))
        info = HISTORICAL[scenario]

        if info["monthly"] is None:
            monthly_rate = st.slider("Custom monthly inflation (%)", 1.0, 1000.0, 50.0, 1.0)
        else:
            monthly_rate = min(info["monthly"], 1e15)  # cap for display
            st.info(f"**Monthly rate:** {info['monthly']:,.0f}%")
            st.warning(info["context"])

        months = st.slider("Months to simulate", 1, 36, 12)
        init_value = st.number_input("Initial savings ($)", 100.0, 1_000_000.0, 10_000.0, 100.0)

        # Compute value path
        t = np.arange(0, months + 1)
        values = init_value / (1 + monthly_rate/100) ** t
        final  = values[-1]
        lost_pct = (1 - final / init_value) * 100

        st.markdown("---")
        st.metric("Value after simulation", f"${final:,.4f}")
        st.metric("Purchasing power lost",  f"{lost_pct:.4f}%")
        st.metric("Equivalent annual rate", f"{((1 + monthly_rate/100)**12 - 1)*100:,.1f}%")

        # Bread loaf equivalent (1 bread = $3)
        breads_start = init_value / 3
        breads_end   = final / 3
        st.markdown(f"🍞 You could buy **{breads_start:,.0f} loaves** at start, "
                    f"**{breads_end:,.4f}** at end.")

    with col_chart:
        fig = go.Figure()

        # If values collapse to near-zero, use log scale
        use_log = monthly_rate > 100
        display_values = np.maximum(values, 1e-10)

        fig.add_trace(go.Scatter(
            x=t, y=display_values,
            mode="lines", name="Real Value",
            line=dict(color=RED, width=3),
            fill="tozeroy", fillcolor="rgba(230,57,70,0.15)",
        ))
        fig.add_hline(y=init_value, line_dash="dash", line_color="#ffffff44",
                      annotation_text="Starting value")

        if use_log:
            fig.update_yaxes(type="log", title_text="Real Value ($) — log scale")
        else:
            fig.update_yaxes(title_text="Real Value ($)")

        fig.update_xaxes(title_text="Month")
        fig.update_layout(
            title=f"{scenario} — Value Erosion at {monthly_rate:,.1f}%/month",
            height=400, **DARK,
        )
        st.plotly_chart(fig, use_container_width=True)

        # Monthly comparison bar
        st.subheader("📊 Scenario Comparison — Monthly Rate")
        comp_names  = ["🇩🇪 Weimar", "🇭🇺 Hungary", "🇿🇼 Zimbabwe", "🇦🇷 Argentina", "🇹🇷 Turkey", "2% Target"]
        comp_rates  = [29500, 1e9, 7.96e7, 25, 8, 0.167]  # log display
        comp_annual = [(1+r/100)**12 - 1)*100 for r in comp_rates]
        comp_log    = [np.log10(max(r, 0.01)) for r in comp_rates]
        colors_comp = [RED if r > 100 else ORANGE if r > 10 else GREEN for r in comp_rates]

        fig2 = go.Figure(go.Bar(
            x=comp_names, y=comp_log,
            marker_color=colors_comp,
            text=[f"{r:.2g}%/mo" for r in comp_rates],
            textposition="outside",
        ))
        fig2.update_layout(title="Monthly Inflation Rate Comparison (log₁₀ scale)",
                           yaxis_title="log₁₀(Monthly Rate %)",
                           height=320, **DARK)
        st.plotly_chart(fig2, use_container_width=True)
        st.caption("Log scale used because Hungary's rate (41 quadrillion %/month) dwarfs all others.")
