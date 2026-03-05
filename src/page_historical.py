"""Historical inflation dashboard — G7 + central bank rates."""
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from src.utils import DARK, RED, BLUE, ORANGE, YELLOW, GREEN, TEAL, PURPLE


# Approximate annual CPI inflation data (%) — G7 countries
INFLATION_DATA = {
    "Year":    list(range(2000, 2026)),
    "🇺🇸 USA":  [3.4,2.8,1.6,2.3,2.7,3.4,3.2,2.9,3.8,-0.4,1.6,3.2,2.1,1.5,1.6,0.1,1.3,2.1,2.4,1.8,1.2,4.7,8.0,4.1,3.2,2.9],
    "🇨🇦 CAN":  [2.7,2.5,2.2,2.8,1.9,2.2,2.0,2.2,2.4,0.3,1.8,2.9,1.5,0.9,1.9,1.1,1.4,1.6,2.3,1.9,0.7,3.4,6.8,3.9,2.7,2.3],
    "🇩🇪 GER":  [1.9,2.0,1.4,1.1,1.6,1.9,1.6,2.3,2.8,0.2,1.1,2.5,2.1,1.6,0.8,0.1,0.5,1.8,1.8,1.4,-0.2,3.1,8.7,5.9,2.5,2.2],
    "🇬🇧 GBR":  [3.0,1.8,1.3,1.4,1.3,2.1,2.3,2.3,3.6,2.2,3.3,4.5,2.8,2.6,1.5,0.0,0.7,2.7,2.5,1.8,0.9,2.6,9.1,6.7,2.5,2.5],
    "🇫🇷 FRA":  [1.7,1.6,1.9,2.2,2.3,1.9,1.9,1.6,3.2,0.1,1.7,2.3,2.2,0.9,0.5,0.0,0.3,1.2,2.1,1.3,0.5,2.1,5.9,4.9,2.3,1.7],
    "🇯🇵 JPN":  [-0.7,-0.7,-0.9,-0.3,0.0,-0.3,0.3,0.1,1.4,-1.3,-0.7,-0.3,0.0,0.4,2.7,0.8,-0.1,0.5,1.0,0.6,0.0,-0.2,2.5,3.3,2.7,2.5],
    "🇮🇹 ITA":  [2.6,2.3,2.6,2.8,2.3,2.2,2.2,2.0,3.5,0.8,1.6,2.9,3.3,1.2,0.2,0.0,-0.1,1.3,1.2,0.6,-0.1,1.9,8.7,5.9,1.0,1.1],
}
df_inf = pd.DataFrame(INFLATION_DATA).set_index("Year")

CB_RATES = {
    "Year":    list(range(2000, 2026)),
    "🇺🇸 Fed":  [6.5,3.5,1.25,1.0,2.25,4.25,5.25,5.25,0.25,0.25,0.25,0.25,0.25,0.25,0.25,0.25,0.75,1.5,2.5,2.5,0.25,0.25,4.5,5.25,5.25,4.5],
    "🇨🇦 BoC":  [5.75,2.0,2.75,2.5,2.5,3.25,4.25,4.5,1.5,0.25,1.0,1.0,1.0,1.0,1.0,0.5,0.5,1.25,1.75,1.75,0.25,0.25,4.25,5.0,5.0,3.0],
    "🇪🇺 ECB":  [4.75,3.25,2.75,2.0,2.25,2.75,3.5,4.0,1.5,1.0,1.0,1.25,0.75,0.25,0.15,0.05,0.0,0.0,0.0,0.0,0.0,0.0,2.0,4.5,4.5,2.5],
}
df_cb = pd.DataFrame(CB_RATES).set_index("Year")


def render():
    st.markdown("""<div class="hero">
        <h1>🌍 Historical Inflation Dashboard</h1>
        <p>G7 inflation trends and central bank rate history across 25 years.</p>
    </div>""", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📈 Inflation Trends", "🏦 Central Bank Rates", "📊 Heatmap"])

    colors_map = {
        "🇺🇸 USA": RED, "🇨🇦 CAN": RED, "🇩🇪 GER": ORANGE,
        "🇬🇧 GBR": BLUE, "🇫🇷 FRA": BLUE, "🇯🇵 JPN": YELLOW, "🇮🇹 ITA": GREEN,
    }

    with tab1:
        selected = st.multiselect("Select countries", df_inf.columns.tolist(),
                                   default=["🇺🇸 USA", "🇨🇦 CAN", "🇩🇪 GER"])
        fig = go.Figure()
        for country in selected:
            fig.add_trace(go.Scatter(
                x=df_inf.index, y=df_inf[country], mode="lines",
                name=country, line=dict(color=colors_map.get(country, TEAL), width=2.5),
            ))
        fig.add_hline(y=2, line_dash="dash", line_color="#ffffff55",
                      annotation_text="2% target")
        fig.add_hrect(y0=0, y1=2, fillcolor="rgba(0,201,167,0.05)", line_width=0)
        fig.update_xaxes(title_text="Year")
        fig.update_yaxes(title_text="Annual Inflation (%)")
        fig.update_layout(title="G7 Annual CPI Inflation (2000–2025)",
                          legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                          height=460, **DARK)
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        fig2 = go.Figure()
        cb_colors = {"🇺🇸 Fed": RED, "🇨🇦 BoC": ORANGE, "🇪🇺 ECB": BLUE}
        for cb in df_cb.columns:
            fig2.add_trace(go.Scatter(
                x=df_cb.index, y=df_cb[cb], mode="lines",
                name=cb, line=dict(color=cb_colors.get(cb, TEAL), width=2.5),
            ))
        fig2.update_xaxes(title_text="Year")
        fig2.update_yaxes(title_text="Policy Rate (%)")
        fig2.update_layout(title="Central Bank Policy Rates (2000–2025)",
                           legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
                           height=420, **DARK)
        st.plotly_chart(fig2, use_container_width=True)
        st.caption("Near-zero rates post-2008 (ZLB) and again post-COVID — then aggressive hiking in 2022–2023 to fight inflation.")

    with tab3:
        st.subheader("🗺️ Inflation Heatmap — Year × Country")
        z    = df_inf.values.T.tolist()
        fig3 = go.Figure(data=go.Heatmap(
            z=z,
            x=df_inf.index.tolist(),
            y=df_inf.columns.tolist(),
            colorscale=[[0, BLUE], [0.25, GREEN], [0.5, YELLOW], [0.75, ORANGE], [1.0, RED]],
            text=[[f"{v:.1f}%" for v in row] for row in z],
            texttemplate="%{text}",
            textfont=dict(size=9),
            colorbar=dict(title="Inflation %", tickfont=dict(color="#e0e0e0")),
            xgap=2, ygap=2,
        ))
        fig3.update_layout(
            title="Annual Inflation Heatmap — G7 (2000–2025)",
            xaxis_title="Year", yaxis_title="Country",
            height=400, **DARK,
            margin=dict(l=80, r=40, t=55, b=45),
        )
        st.plotly_chart(fig3, use_container_width=True)
        st.caption("Dark red = high inflation. Blue = deflation/low inflation. 2022 crisis clearly visible across all G7 nations.")
