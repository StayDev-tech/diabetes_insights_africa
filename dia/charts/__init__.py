"""One function per kind of chart. Each returns a Plotly figure in the colours of the active theme."""
from dia.charts.lines import trend, trend_overlay
from dia.charts.map import africa_map
from dia.charts.points import country_dots, subregion_strip

__all__ = ["africa_map", "country_dots", "subregion_strip", "trend", "trend_overlay"]
