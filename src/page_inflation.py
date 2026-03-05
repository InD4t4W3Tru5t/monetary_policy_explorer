"""Inflation explained — CPI, types, causes, purchasing power erosion."""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from src.utils import DARK, RED, BLUE, ORANGE, YELLOW, GREEN, TEAL, fig_base


def render():
    st.markdown("""<div class="hero">
        <h1>📈 Inflation Explained</h1>
        <p>What it is, how it's measured, what causes it, and what it costs you.</p>
    </div>""", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "📖 What is Inflation?",
        "🧺 CPI Basket",
        "⚙️ Types & Causes",
        "💰 Purchasing Power Erosion",
    ])

    with tab1:
        col_l, col_r = st.columns([1, 1], gap="large")
        with col_l:
            st.subheader("Definition")
            st.markdown("""
**Inflation** is the rate at which the general price level of goods and services
rises over time, eroding purchasing power.

| Term | Definition |
|------|-----------|
| **CPI** | Consumer Price Index — basket of goods & services |
| **Core CPI** | CPI excluding food & energy (volatile items) |
| **PCE** | Personal Consumption Expenditures — Fed preferred measure |
| **PPI** | Producer Price Index — upstream price pressures |
| **Deflation** | Negative inflation — prices falling |
| **Stagflation** | High inflation + high unemployment simultaneously |
| **Disinflation** | Slowing inflation rate (still positive) |
            """)
            st.info("🎯 **Target:** Most central banks (Fed, ECB, Bank of Canada) target **2% annual inflation** as the sweet spot.")
        with col_r:
            # Show CPI trend simulation
            years = np.arange(2000, 2026)
            cpi = [100]
            rates = [2.5,2.8,1.5,2.3,2.7,3.4,3.2,2.8,3.8,neg:=-0.4,1.6,3.2,2.1,1.5,1.6,0.1,1.3,2.1,2.4,1.8,1.2,4.7,8.0,4.1,3.2,2.7]
            rates = [2.5,2.8,1.5,2.3,2.7,3.4,3.2,2.8,3.8,-0.4,1.6,3.2,2.1,1.5,1.6,0.1,1.3,2.1,2.4,1.8,1.2,4.7,8.0,4.1,3.2,2.7]
            for r in rates:
                cpi.append(cpi[-1] * (1 + r/100))
            fig = fig_base("Simulated CPI Index (Base=100 in 2000)", height=340)
            fig.add_trace(go.Scatter(x=list(years)+[2025], y=cpi, mode="lines",
                                     line=dict(color=RED, width=3),
                                     fill="tozeroy", fillcolor="rgba(230,57,70,0.1)"))
            fig.update_xaxes(title_text="Year")
            fig.update_yaxes(title_text="CPI Index")
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("🧺 CPI Basket Weights (Canada approximate)")
        categories = ["Shelter", "Food", "Transport", "Recreation", "Health", "Clothing", "Education", "Other"]
        weights    = [28.0, 16.4, 14.9, 10.5, 5.4, 4.2, 2.6, 18.0]
        colors     = [RED, ORANGE, BLUE, TEAL, GREEN, YELLOW, PURPLE:="#9b59b6", "#95a5a6"]
        colors     = [RED, ORANGE, BLUE, TEAL, GREEN, YELLOW, "#9b59b6", "#95a5a6"]
        fig = go.Figure(go.Pie(
            labels=categories, values=weights,
            hole=0.5,
            marker_colors=colors,
            textinfo="label+percent",
            textfont_size=13,
        ))
        fig.update_layout(
            title="CPI Basket Composition — Canada",
            height=400, **DARK,
            legend=dict(orientation="h", y=-0.1, x=0.5, xanchor="center"),
        )
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Shelter is the single largest component. Changes in rent/mortgage rates have outsized CPI impact.")

    with tab3:
        col_a, col_b = st.columns(2, gap="large")
        with col_a:
            st.subheader("Types of Inflation")
            types = {
                "💰 Demand-Pull":    "Too much money chasing too few goods. AD > AS. Example: post-COVID stimulus boom.",
                "🏭 Cost-Push":      "Rising input costs push up prices. Example: 1970s oil shock, 2022 energy crisis.",
                "🖨️ Built-in":       "Wage-price spiral. Workers demand higher wages → firms raise prices → repeat.",
                "🔢 Monetary":       "Excessive money supply growth (MV=PQ). Milton Friedman: 'Inflation is always a monetary phenomenon.'",
                "🌍 Imported":       "Rising import prices pass through to domestic prices. Weak currency worsens this.",
            }
            for t, d in types.items():
                with st.expander(t):
                    st.write(d)
        with col_b:
            st.subheader("Effects of Inflation")
            effects = {
                "👎 Losers":  ["Savers (real value eroded)", "Fixed-income earners", "Creditors (loans repaid in cheaper money)", "Long-term bondholders"],
                "👍 Winners": ["Debtors (pay back less in real terms)", "Asset owners (stocks, real estate)", "Commodity producers", "Governments with debt"],
            }
            for group, items in effects.items():
                st.markdown(f"**{group}**")
                for item in items:
                    st.markdown(f"- {item}")

    with tab4:
        st.subheader("💰 Purchasing Power Erosion Calculator")
        col_x, col_y = st.columns(2, gap="large")
        with col_x:
            amount   = st.number_input("Initial amount ($)", 100.0, 1_000_000.0, 10_000.0, 100.0)
            inf_rate = st.slider("Annual inflation rate (%)", 0.1, 20.0, 2.0, 0.1)
            years_n  = st.slider("Years", 1, 50, 20)

        t_range = np.arange(0, years_n + 1)
        pp      = amount / (1 + inf_rate / 100) ** t_range
        lost    = amount - pp[-1]

        with col_y:
            st.metric("Value after erosion",    f"${pp[-1]:,.2f}")
            st.metric("Purchasing power lost",  f"${lost:,.2f}", delta=f"-{lost/amount*100:.1f}%")
            st.metric("Real loss per year",     f"${lost/years_n:,.2f}")

        fig2 = fig_base(f"Purchasing Power of ${amount:,.0f} at {inf_rate}% Inflation", height=340)
        fig2.add_trace(go.Scatter(x=t_range, y=pp, mode="lines",
                                  line=dict(color=RED, width=3),
                                  fill="tozeroy", fillcolor="rgba(230,57,70,0.12)",
                                  name="Real Value"))
        fig2.add_hline(y=amount, line_dash="dash", line_color="#ffffff44",
                       annotation_text="Original value")
        fig2.update_xaxes(title_text="Years"); fig2.update_yaxes(title_text="Real Value ($)")
        st.plotly_chart(fig2, use_container_width=True)
