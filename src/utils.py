"""Shared colours, layout helpers, and common chart config."""
import plotly.graph_objects as go
import numpy as np

RED    = "#e63946"
BLUE   = "#457b9d"
TEAL   = "#00c9a7"
ORANGE = "#f4a261"
YELLOW = "#e9c46a"
GREEN  = "#2a9d8f"
PURPLE = "#9b59b6"
WHITE  = "#e0e0e0"

DARK = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15,22,30,0.7)",
    font=dict(color="#e0e0e0"),
)

def fig_base(title="", height=420):
    fig = go.Figure()
    fig.update_layout(
        title=title, height=height, **DARK,
        margin=dict(l=20, r=20, t=55, b=45),
    )
    return fig
