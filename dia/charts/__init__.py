"""One function per kind of chart. Each returns a Plotly figure in the colours of the active theme."""
from dia.charts.lines import age_profile, trend, trend_group, trend_overlay
from dia.charts.map import africa_map
from dia.charts.points import country_dots, subregion_strip, women_and_men

__all__ = ["africa_map", "age_profile", "country_dots", "subregion_strip", "trend", "trend_group", "trend_overlay", "women_and_men"]
