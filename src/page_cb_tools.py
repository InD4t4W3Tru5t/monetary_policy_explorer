"""Central Bank tools — interest rates, reserve req., OMO, QE."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, RED, BLUE, ORANGE, YELLOW, GREEN, TEAL


def render():
    st.markdown("""<div class="hero">
        <h1>🏦 Central Bank Tools</h1>
        <p>How central banks control money supply and influence inflation.</p>
    </div>""", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📊 Interest Rate Effect", "🏛️ Reserve Requirements", "🖨️ QE & Money Multiplier"])

    with tab1:
        st.subheader("Policy Rate → Economy Transmission")
        col_ctrl, col_viz = st.columns([1, 1.5], gap="large")
        with col_ctrl:
            policy_rate = st.slider("Central Bank Policy Rate (%)", 0.0, 15.0, 5.0, 0.25)
            spread      = st.slider("Bank lending spread (%)", 0.5, 5.0, 2.0, 0.25)
            lending_rate = policy_rate + spread

            # Investment function: I = I_max - a*i
            I_max, a_sens = 500, 25
            I_now = max(0, I_max - a_sens * lending_rate)

            # Consumption affected by borrowing cost
            C_base, c_sens = 800, 15
            C_now = max(0, C_base - c_sens * lending_rate)

            st.markdown("---")
            st.metric("Lending Rate", f"{lending_rate:.2f}%")
            st.metric("Investment (I)", f"${I_now:.0f}B", delta=f"{I_now - (I_max - a_sens*(policy_rate+spread)):+.0f}B")
            st.metric("Consumption (C)", f"${C_now:.0f}B")
            rate_class = "🔴 Restrictive" if policy_rate > 4 else ("🟢 Accommodative" if policy_rate < 2 else "🟡 Neutral")
            st.info(f"**Stance:** {rate_class}")

        with col_viz:
            rates_range = np.linspace(0, 15, 200)
            I_curve = np.maximum(0, I_max - a_sens * (rates_range + spread))
            C_curve = np.maximum(0, C_base - c_sens * (rates_range + spread))

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=rates_range, y=I_curve, name="Investment (I)",
                                     line=dict(color=BLUE, width=3)))
            fig.add_trace(go.Scatter(x=rates_range, y=C_curve, name="Consumption (C)",
                                     line=dict(color=ORANGE, width=3)))
            fig.add_vline(x=policy_rate, line_dash="dash", line_color=RED,
                          annotation_text=f"Policy rate {policy_rate}%")
            fig.update_xaxes(title_text="Policy Rate (%)")
            fig.update_yaxes(title_text="Level ($B)")
            fig.update_layout(title="Investment & Consumption vs Policy Rate",
                              legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                              height=380, **DARK)
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("Reserve Requirements & Money Multiplier")
        col_a, col_b = st.columns([1, 1.5], gap="large")
        with col_a:
            rr   = st.slider("Reserve Requirement (%)", 1.0, 30.0, 10.0, 0.5) / 100
            mb   = st.number_input("Monetary Base ($B)", 100.0, 5000.0, 500.0, 50.0)
            mult = 1 / rr
            m_supply = mb * mult

            st.metric("Money Multiplier (m = 1/RR)", f"{mult:.1f}x")
            st.metric("Money Supply (M = m × MB)",   f"${m_supply:,.0f}B")
            st.metric("Bank-created money",          f"${m_supply - mb:,.0f}B")
            st.markdown("""
**How it works:**
1. Central bank injects $100B (monetary base)
2. Banks keep 10% as reserves, lend 90%
3. Borrowers deposit → banks lend 90% again
4. Process repeats → total money = $1,000B
            """)
        with col_b:
            rr_range = np.linspace(1, 30, 200) / 100
            mult_range = 1 / rr_range
            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=rr_range*100, y=mult_range,
                                      line=dict(color=TEAL, width=3),
                                      fill="tozeroy", fillcolor="rgba(0,201,167,0.1)",
                                      name="Money Multiplier"))
            fig2.add_vline(x=rr*100, line_dash="dash", line_color=RED,
                           annotation_text=f"RR={rr*100:.1f}% → m={mult:.1f}x")
            fig2.update_xaxes(title_text="Reserve Requirement (%)")
            fig2.update_yaxes(title_text="Money Multiplier")
            fig2.update_layout(title="Reserve Rate vs Money Multiplier",
                               height=380, **DARK)
            st.plotly_chart(fig2, use_container_width=True)

    with tab3:
        st.subheader("Quantitative Easing (QE) — Balance Sheet Expansion")
        qe_amount = st.slider("QE Asset Purchases ($B)", 0, 5000, 1000, 100)
        base_bs   = 1000
        new_bs    = base_bs + qe_amount

        categories = ["Pre-QE Balance Sheet", "Post-QE Balance Sheet"]
        assets     = [base_bs, new_bs]
        colors_bs  = [BLUE, RED]

        fig3 = go.Figure(go.Bar(x=categories, y=assets, marker_color=colors_bs,
                                text=[f"${v:,}B" for v in assets], textposition="outside"))
        fig3.update_layout(title=f"Central Bank Balance Sheet — QE of ${qe_amount}B",
                           yaxis_title="Assets ($B)", height=360, **DARK)
        st.plotly_chart(fig3, use_container_width=True)
        st.markdown(f"""
**QE Mechanism:**
- Central bank buys **${qe_amount}B** in government bonds / MBS from banks
- Banks receive reserves → encouraged to lend
- Long-term yields fall → borrowing cheaper
- Asset prices rise → wealth effect → spending ↑
- **Risk:** If QE is too large/long → inflation & asset bubbles
        """)
