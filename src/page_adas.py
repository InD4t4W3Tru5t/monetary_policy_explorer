"""AD-AS Model — aggregate demand and supply with price level."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, RED, BLUE, ORANGE, YELLOW, GREEN, TEAL


def render():
    st.markdown("""<div class="hero">
        <h1>🔄 AD-AS Model</h1>
        <p>How output and price level are determined — and how shocks propagate.</p>
    </div>""", unsafe_allow_html=True)

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")

    with col_ctrl:
        st.subheader("⚙️ AD Curve  (P = A − c·Y)")
        AD_intercept = st.slider("AD level (fiscal/monetary policy)", 150, 400, 280,
                                 help="Higher = expansionary policy")
        c_slope      = st.slider("AD slope sensitivity", 1, 10, 4)

        st.subheader("⚙️ SRAS Curve  (P = d + e·Y)")
        SRAS_intercept = st.slider("SRAS intercept (cost pressures)", 20, 120, 60,
                                   help="Higher = cost-push inflation")
        e_slope        = st.slider("SRAS slope (price stickiness)", 1, 10, 3)

        st.subheader("📏 LRAS (Potential Output)")
        Y_potential = st.slider("Potential Output Y*", 10, 80, 40,
                                help="Long-run vertical supply curve")

        # Equilibrium: AD_intercept - c*Y = d + e*Y
        Y_eq = (AD_intercept - SRAS_intercept) / (c_slope + e_slope)
        P_eq = SRAS_intercept + e_slope * Y_eq
        gap  = Y_eq - Y_potential

        st.markdown("---")
        st.metric("Equilibrium Output Y*",    f"{Y_eq:.2f}")
        st.metric("Equilibrium Price Level P*",f"{P_eq:.2f}")
        gap_label = f"{'Inflationary' if gap > 0 else 'Recessionary'} gap: {abs(gap):.2f}"
        (st.warning if abs(gap) > 2 else st.success)(gap_label)

    with col_chart:
        Y = np.linspace(1, 80, 400)
        P_AD   = AD_intercept - c_slope * Y
        P_SRAS = SRAS_intercept + e_slope * Y

        fig = go.Figure()
        mask = (P_AD > 0) & (P_AD < 300)
        fig.add_trace(go.Scatter(x=Y[mask], y=P_AD[mask], name="AD",
                                 line=dict(color=BLUE, width=3)))
        fig.add_trace(go.Scatter(x=Y, y=P_SRAS, name="SRAS",
                                 line=dict(color=ORANGE, width=3)))
        # LRAS — vertical line
        fig.add_vline(x=Y_potential, line_color=GREEN, line_width=2.5,
                      annotation_text=f"LRAS Y*={Y_potential}")
        # Equilibrium
        if 0 < Y_eq < 80 and 0 < P_eq < 300:
            fig.add_trace(go.Scatter(x=[Y_eq], y=[P_eq], mode="markers",
                                     marker=dict(size=16, color=YELLOW, symbol="star"),
                                     name=f"E(Y={Y_eq:.1f}, P={P_eq:.1f})"))
            fig.add_shape(type="line", x0=Y_eq, y0=0, x1=Y_eq, y1=P_eq,
                          line=dict(dash="dot", color="#ffffff33"))
            fig.add_shape(type="line", x0=0, y0=P_eq, x1=Y_eq, y1=P_eq,
                          line=dict(dash="dot", color="#ffffff33"))

        fig.update_xaxes(title_text="Real Output (Y)", range=[0, 80])
        fig.update_yaxes(title_text="Price Level (P)", range=[0, AD_intercept*1.1])
        fig.update_layout(title="AD-AS-LRAS Model",
                          legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                          height=480, **DARK)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("🔄 Shock Scenarios")
        tabs = st.tabs(["📈 Demand Shock", "🏭 Supply Shock", "🔧 Policy Response"])
        with tabs[0]:
            st.markdown("""
**Positive AD shock** (stimulus, ↑G or ↓i):
- AD shifts **right** → Y ↑, P ↑ (short run)
- Above potential → inflationary gap
- Long run: SRAS shifts up, back to Y* at higher P

**Negative AD shock** (recession):
- AD shifts **left** → Y ↓, P ↓
- Recessionary gap → unemployment rises
            """)
        with tabs[1]:
            st.markdown("""
**Negative supply shock** (oil price spike, pandemic):
- SRAS shifts **up/left** → Y ↓, P ↑ = **Stagflation**
- Difficult for policy: fixing inflation worsens output, and vice versa

**Positive supply shock** (technology, ↓input costs):
- SRAS shifts **down/right** → Y ↑, P ↓ = ideal outcome
            """)
        with tabs[2]:
            st.markdown("""
**Fighting inflation:** Central bank ↑i → AD shifts left → P falls, but Y falls too.
**Fighting recession:** Central bank ↓i or govt ↑G → AD shifts right → Y rises, P rises slightly.
**Trade-off:** You can't simultaneously maximise output AND minimise inflation in the short run.
            """)
