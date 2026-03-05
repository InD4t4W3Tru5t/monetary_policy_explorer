"""Taylor Rule — optimal interest rate calculator."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, RED, BLUE, ORANGE, YELLOW, GREEN


def render():
    st.markdown("""<div class="hero">
        <h1>📐 Taylor Rule</h1>
        <p>The formula that guides central bank interest rate decisions.</p>
    </div>""", unsafe_allow_html=True)

    st.latex(r"i = r^* + \pi + lpha(\pi - \pi^*) + eta(y - y^*)")
    st.markdown("""
| Symbol | Meaning | Typical Value |
|--------|---------|--------------|
| **i** | Nominal policy rate (target) | — |
| **r*** | Neutral real interest rate | ~0.5–1% |
| **π** | Current inflation | observed |
| **π*** | Inflation target | 2% |
| **y − y*** | Output gap (% deviation from potential) | observed |
| **α** | Weight on inflation gap | 0.5 (Taylor) |
| **β** | Weight on output gap | 0.5 (Taylor) |
    """)

    col_ctrl, col_viz = st.columns([1, 1.5], gap="large")

    with col_ctrl:
        st.subheader("🎚️ Current Economic Conditions")
        r_star      = st.slider("Neutral real rate r* (%)", 0.0, 3.0, 0.5, 0.1)
        pi_current  = st.slider("Current inflation π (%)", 0.0, 12.0, 3.5, 0.1)
        pi_target   = st.slider("Inflation target π* (%)", 1.0, 4.0, 2.0, 0.1)
        output_gap  = st.slider("Output gap y−y* (%)", -6.0, 6.0, 0.5, 0.1)
        alpha       = st.slider("Inflation weight α", 0.0, 1.5, 0.5, 0.05)
        beta        = st.slider("Output gap weight β", 0.0, 1.5, 0.5, 0.05)

        taylor_rate = r_star + pi_current + alpha*(pi_current - pi_target) + beta*output_gap
        st.markdown("---")
        st.metric("📐 Taylor Rule Rate", f"{taylor_rate:.2f}%")

        # Compare to historical central bank rates
        st.markdown("**Real-world benchmark:**")
        benchmarks = {"🇺🇸 Fed Funds Rate": 5.25, "🇨🇦 Bank of Canada": 5.00, "🇪🇺 ECB Rate": 4.50}
        for name, rate in benchmarks.items():
            diff = taylor_rate - rate
            st.metric(name, f"{rate}%", delta=f"Taylor gap: {diff:+.2f}%")

    with col_viz:
        # Taylor rule surface: rate as function of inflation and output gap
        pi_range = np.linspace(0, 10, 60)
        yg_range = np.linspace(-5, 5, 60)
        PI, YG   = np.meshgrid(pi_range, yg_range)
        I_surface = r_star + PI + alpha*(PI - pi_target) + beta*YG

        fig = go.Figure(data=go.Contour(
            z=I_surface, x=pi_range, y=yg_range,
            colorscale=[[0, BLUE], [0.5, YELLOW], [1.0, RED]],
            contours=dict(showlabels=True, labelfont=dict(size=11, color="white")),
            colorbar=dict(title="Rate (%)", tickfont=dict(color="#e0e0e0")),
        ))
        fig.add_trace(go.Scatter(
            x=[pi_current], y=[output_gap], mode="markers",
            marker=dict(size=14, color="white", symbol="star"),
            name=f"Now → i={taylor_rate:.1f}%",
        ))
        fig.update_xaxes(title_text="Inflation (%)")
        fig.update_yaxes(title_text="Output Gap (%)")
        fig.update_layout(
            title="Taylor Rule Rate — Contour Map",
            legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
            height=440, **DARK,
        )
        st.plotly_chart(fig, use_container_width=True)

        # Historical simulation
        st.subheader("📈 Taylor Rate vs Time (Simulation)")
        t = np.arange(0, 40)
        pi_sim  = 2 + 3*np.sin(t/6) + np.random.RandomState(42).normal(0, 0.3, 40)
        yg_sim  = 1.5*np.sin(t/5 + 1) + np.random.RandomState(7).normal(0, 0.2, 40)
        tr_sim  = r_star + pi_sim + alpha*(pi_sim - pi_target) + beta*yg_sim
        actual  = tr_sim + np.random.RandomState(13).normal(0, 0.4, 40)

        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=t, y=tr_sim, name="Taylor Rule Prescription",
                                  line=dict(color=RED, width=3)))
        fig2.add_trace(go.Scatter(x=t, y=actual, name="Actual Rate (CB discretion)",
                                  line=dict(color=BLUE, width=2, dash="dash")))
        fig2.update_xaxes(title_text="Period")
        fig2.update_yaxes(title_text="Interest Rate (%)")
        fig2.update_layout(title="Taylor Rule vs Actual Rate Over Time",
                           legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                           height=320, **DARK)
        st.plotly_chart(fig2, use_container_width=True)
