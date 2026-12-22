"""The single DIA chart style (docs/ux_ui_guidelines.md, section 13). Charts plot percentages, not proportions."""
import plotly.graph_objects as go

from dia.i18n import language, t
from dia.i18n.format import NARROW_SPACE, with_interval
from dia.ui import tokens

FONT = "Inter, 'Noto Sans Arabic', 'Segoe UI', sans-serif"
MARKERS = {"women": "circle", "men": "diamond"}  # colour is never the only difference
NOTHING = "rgba(0,0,0,0)"


def faded(colour, opacity):
    return f"rgba({int(colour[1:3], 16)},{int(colour[3:5], 16)},{int(colour[5:7], 16)},{opacity})"


def figure(mode, height, **margins):
    c, fig = tokens.colours_of(mode), go.Figure()
    fig.update_layout(
        height=height, margin={"l": 8, "r": 8, "t": 12, "b": 38} | margins, paper_bgcolor=NOTHING, plot_bgcolor=NOTHING,
        font={"family": FONT, "color": c["text-secondary"], "size": 14}, showlegend=False, dragmode=False,
        separators=f",{NARROW_SPACE}" if language() == "fr" else ".,",
        hoverlabel={"bgcolor": c["surface"], "bordercolor": c["border"], "font": {"color": c["text"], "size": 14, "family": FONT}},
    )
    fig.update_xaxes(fixedrange=True, zeroline=False, showgrid=False)
    fig.update_yaxes(fixedrange=True, zeroline=False, gridcolor=c["grid"], automargin=True)
    return fig


def percent_suffix():
    return f"{NARROW_SPACE}%" if language() == "fr" else "%"


def value_range(*tables):
    """Axis range that shows every interval in full, with a small space around it, in percent."""
    low, high = min(x["lower"].min() for x in tables) * 100, max(x["upper"].max() for x in tables) * 100
    space = (high - low) * 0.05
    return max(0, low - space), high + space


def tooltip(row, name, estimate_type):
    """Country or sex, year, value with its interval, estimate type."""
    return (f"<b>{name}</b><br>{t(f'common.sex.{row.sex}')} \u00b7 {row.year}<br>"
            f"{with_interval(row.value, row.lower, row.upper)}<br>{t(f'estimate_type.{estimate_type}.name')}")
