"""Quantity Theory of Money — MV = PQ interactive explorer."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, RED, BLUE, ORANGE, YELLOW, GREEN


def render():
    st.markdown("""<div class="hero">
        <h1>💸 Quantity Theory of Money</h1>
        <p>MV = PQ — the long-run engine of inflation.</p>
    </div>""", unsafe_allow_html=True)

    st.latex(r"M \cdot V = P \cdot Q")
    st.markdown("""
| Variable | Meaning | Controlled by |
|----------|---------|--------------|
| **M** | Money supply | Central Bank |
| **V** | Velocity of money (avg. transactions per dollar/year) | Market behaviour |
| **P** | Price level (inflation target) | Result |
| **Q** | Real output (GDP) | Economy / productivity |
    """)

    col_ctrl, col_chart = st.columns([1, 1.5], gap="large")
    with col_ctrl:
        st.subheader("🎚️ Parameters")
        M = st.slider("Money Supply M ($T)", 1.0, 50.0, 20.0, 0.5)
        V = st.slider("Velocity of Money V", 0.5, 10.0, 4.0, 0.1)
        Q = st.slider("Real Output Q (GDP $T)", 1.0, 40.0, 25.0, 0.5)

        P = (M * V) / Q
        st.markdown("---")
        st.metric("Price Level P = MV/Q", f"{P:.3f}")
        st.metric("Nominal GDP (M×V = P×Q)", f"${M*V:.1f}T")

        st.subheader("📈 Growth Rate Version")
        st.latex(r"\%\Delta M + \%\Delta V = \pi + \%\Delta Q")
        st.markdown("If V is stable and Q grows at its natural rate, then: **π ≈ %ΔM − %ΔQ**")

        g_M = st.slider("Money growth %ΔM (%)", 0.0, 30.0, 5.0, 0.5)
        g_V = st.slider("Velocity change %ΔV (%)", -5.0, 5.0, 0.0, 0.5)
        g_Q = st.slider("Real GDP growth %ΔQ (%)", 0.0, 10.0, 2.5, 0.1)
        pi_implied = g_M + g_V - g_Q
        st.metric("Implied Inflation π", f"{pi_implied:.1f}%",
                  delta="🔴 Above 2% target" if pi_implied > 2 else "🟢 On target")

    with col_chart:
        # Show how inflation responds to money growth, holding V and Q constant
        gM_range = np.linspace(0, 30, 200)
        pi_range = gM_range + g_V - g_Q

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=gM_range, y=pi_range, mode="lines",
                                 line=dict(color=RED, width=3),
                                 fill="tozeroy", fillcolor="rgba(230,57,70,0.1)",
                                 name="Implied Inflation"))
        fig.add_hline(y=2, line_dash="dash", line_color=BLUE,
                      annotation_text="2% target")
        fig.add_vline(x=g_M, line_dash="dot", line_color=YELLOW,
                      annotation_text=f"Current ΔM={g_M}%")
        fig.update_xaxes(title_text="Money Growth %ΔM (%)")
        fig.update_yaxes(title_text="Implied Inflation π (%)")
        fig.update_layout(title="QTM: Money Growth → Inflation",
                          height=360, **DARK)
        st.plotly_chart(fig, use_container_width=True)

        # Cross-country scatter (simulated): money growth vs inflation
        st.subheader("🌍 Money Growth vs Inflation (Cross-Country)")
        countries = ["🇺🇸 USA","🇨🇦 CAN","🇩🇪 GER","🇯🇵 JPN","🇧🇷 BRA","🇦🇷 ARG","🇹🇷 TUR","🇿🇦 ZAF","🇲🇽 MEX","🇬🇧 GBR"]
        m_growth  = [6, 5, 4, 3, 15, 55, 40, 10, 12, 7]
        inflation = [4.5, 3.8, 3.2, 1.2, 10, 50, 36, 7.5, 9, 5.5]
        fig2 = go.Figure(go.Scatter(
            x=m_growth, y=inflation, mode="markers+text",
            text=countries, textposition="top center",
            marker=dict(size=12, color=RED, opacity=0.8),
        ))
        # Trend line
        z = np.polyfit(m_growth, inflation, 1)
        xfit = np.linspace(min(m_growth), max(m_growth), 100)
        fig2.add_trace(go.Scatter(x=xfit, y=np.polyval(z, xfit),
                                  mode="lines", line=dict(color=YELLOW, dash="dash"),
                                  name="Trend"))
        fig2.update_xaxes(title_text="Money Supply Growth (%)")
        fig2.update_yaxes(title_text="Inflation Rate (%)")
        fig2.update_layout(title="QTM: More Money Growth → More Inflation",
                           height=380, **DARK)
        st.plotly_chart(fig2, use_container_width=True)
