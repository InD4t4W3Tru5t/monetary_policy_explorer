"""IS-LM Model — goods market and money market joint equilibrium."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, RED, BLUE, ORANGE, YELLOW, GREEN


def render():
    st.markdown("""<div class="hero">
        <h1>📊 IS-LM Model</h1>
        <p>Where the goods market meets the money market — macroeconomic equilibrium.</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("""
| Curve | Market | Equation | Slope |
|-------|--------|----------|-------|
| **IS** | Goods (Investment = Savings) | Y = C + I(r) + G | Downward: higher r → lower I → lower Y |
| **LM** | Money (Liquidity = Money supply) | M/P = L(Y,r) | Upward: higher Y → more money demand → higher r |
    """)

    col_ctrl, col_chart = st.columns([1, 1.6], gap="large")

    with col_ctrl:
        st.subheader("🎚️ IS Curve Parameters")
        C0        = st.slider("Autonomous consumption (C₀)", 50, 300, 150)
        b_tax     = st.slider("MPC (marginal propensity to consume)", 0.3, 0.95, 0.7, 0.05)
        I0        = st.slider("Autonomous investment (I₀)", 50, 400, 200)
        b_inv     = st.slider("Investment sensitivity to r (b)", 10, 100, 50)
        G         = st.slider("Government spending (G)", 0, 400, 200)

        st.subheader("🎚️ LM Curve Parameters")
        M_P       = st.slider("Real money supply (M/P)", 100, 1000, 500)
        L0        = st.slider("Autonomous money demand (L₀)", 50, 500, 200)
        L_Y       = st.slider("Income sensitivity of money demand (kY)", 0.1, 1.0, 0.5, 0.05)
        L_r       = st.slider("Interest sensitivity of money demand (h)", 10, 200, 100)

        # IS: Y = [C0 + I0 + G - b_inv*r] / (1 - b_tax)
        # LM: r = (L_Y*Y - (M_P - L0)) / L_r
        # Solve: substitute LM into IS
        # Y*(1-b_tax) = C0+I0+G - b_inv*(L_Y*Y - M_P + L0)/L_r
        # Y*(1-b_tax) + b_inv*L_Y/L_r * Y = C0+I0+G + b_inv*(M_P-L0)/L_r
        A  = C0 + I0 + G + b_inv*(M_P - L0)/L_r
        denom = (1 - b_tax) + b_inv*L_Y/L_r
        Y_eq  = A / denom
        r_eq  = (L_Y*Y_eq - (M_P - L0)) / L_r

        st.markdown("---")
        st.metric("Equilibrium Output Y*",         f"{Y_eq:.1f}")
        st.metric("Equilibrium Interest Rate r*",  f"{r_eq:.2f}%")

    with col_chart:
        Y_range = np.linspace(100, 1500, 400)
        # IS: r = (C0+I0+G - Y*(1-b_tax)) / b_inv
        r_IS = (C0 + I0 + G - Y_range*(1 - b_tax)) / b_inv
        # LM: r = (L_Y*Y - (M_P - L0)) / L_r
        r_LM = (L_Y*Y_range - (M_P - L0)) / L_r

        fig = go.Figure()
        mask_IS = (r_IS > -2) & (r_IS < 30)
        mask_LM = (r_LM > -2) & (r_LM < 30)
        fig.add_trace(go.Scatter(x=Y_range[mask_IS], y=r_IS[mask_IS],
                                 name="IS Curve (Goods Market)",
                                 line=dict(color=BLUE, width=3)))
        fig.add_trace(go.Scatter(x=Y_range[mask_LM], y=r_LM[mask_LM],
                                 name="LM Curve (Money Market)",
                                 line=dict(color=RED, width=3)))
        if -2 < r_eq < 30 and 100 < Y_eq < 1500:
            fig.add_trace(go.Scatter(x=[Y_eq], y=[r_eq], mode="markers+text",
                                     marker=dict(size=16, color=YELLOW, symbol="star"),
                                     text=[f" E(Y={Y_eq:.0f}, r={r_eq:.1f}%)"],
                                     textposition="top right", name="Equilibrium"))
            fig.add_shape(type="line", x0=Y_eq, y0=0, x1=Y_eq, y1=r_eq,
                          line=dict(dash="dot", color="#ffffff33"))
            fig.add_shape(type="line", x0=100, y0=r_eq, x1=Y_eq, y1=r_eq,
                          line=dict(dash="dot", color="#ffffff33"))

        fig.update_xaxes(title_text="Output / Income (Y)")
        fig.update_yaxes(title_text="Interest Rate r (%)", range=[-2, 25])
        fig.update_layout(title="IS-LM Equilibrium",
                          legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                          height=480, **DARK)
        st.plotly_chart(fig, use_container_width=True)

        # Policy analysis tabs
        st.subheader("🔄 Policy Shock Analysis")
        tabs = st.tabs(["💸 Fiscal Stimulus (↑G)", "🏦 Monetary Easing (↑M/P)", "📚 Theory"])
        with tabs[0]:
            st.markdown("""
**Fiscal stimulus (G ↑) shifts IS rightward:**
- Higher Y* (output increases) ✅
- Higher r* (crowding out effect — govt borrowing pushes rates up) ⚠️
- **Crowding out:** Higher rates reduce private investment, partially offsetting the stimulus
            """)
        with tabs[1]:
            st.markdown("""
**Monetary easing (M/P ↑) shifts LM rightward:**
- Lower r* (interest rates fall) ✅
- Higher Y* (cheaper credit boosts investment & consumption) ✅
- **Liquidity trap:** If r is near zero, LM becomes flat — monetary policy loses effectiveness
            """)
        with tabs[2]:
            st.markdown("""
**IS-LM is a short-run model** (prices fixed).  
In the long run, prices adjust and the economy returns to potential output Y*.  
The model extends to the open economy as **Mundell-Fleming (IS-LM-BP)**.
            """)
