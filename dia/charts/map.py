"""Map of Africa: the 54 states in six fixed classes, and Western Sahara in the neutral "no estimate" grey."""
from dia.charts import style
from dia.i18n import t
from dia.methods import map_class
from dia.ui import tokens

# Too small to be seen as an area: a circle at the position of the country (latitude, longitude).
SMALL_ISLANDS = {"CPV": (15.1, -23.6), "COM": (-11.9, 43.9), "MUS": (-20.3, 57.6), "STP": (0.3, 6.7), "SYC": (-4.7, 55.5)}


def africa_map(rows, names, indicator, estimate_type, mode, selected=None, height=520):
    """`rows` comes from methods.by_country(). A click gives the country in `location` or `customdata`."""
    c = tokens.colours_of(mode)
    fig = style.figure(mode, height, l=0, r=0, t=0, b=0)
    rows = rows.assign(level=[map_class(v, indicator) for v in rows["value"]],
                       tip=[style.tooltip(row, names[row.iso3], estimate_type) for row in rows.itertuples()]).set_index("iso3")
    steps = [[(i + end) / 6, colour] for i, colour in enumerate(tokens.RAMP[mode]) for end in (0, 1)]
    colours = {"colorscale": steps, "showscale": False}

    def areas(countries, line_colour, line_width):
        chosen = rows.loc[countries]
        fig.add_choropleth(locations=countries, z=chosen["level"], zmin=-0.5, zmax=5.5, text=chosen["tip"], hoverinfo="text",
                           marker_line={"color": line_colour, "width": line_width}, unselected_marker_opacity=1, **colours)

    fig.add_choropleth(locations=["ESH"], z=[0], colorscale=[[0, c["no-data"]], [1, c["no-data"]]], showscale=False, hoverinfo="text",
                       text=[t("map.no_estimate.tooltip")], marker_line={"color": c["surface"], "width": 1}, unselected_marker_opacity=1)
    areas(list(rows.index), c["surface"], 1)
    if selected and selected not in SMALL_ISLANDS:
        areas([selected], c["highlight"], 3)
    islands = list(SMALL_ISLANDS)
    fig.add_scattergeo(
        lat=[SMALL_ISLANDS[i][0] for i in islands], lon=[SMALL_ISLANDS[i][1] for i in islands], customdata=islands,
        text=rows.loc[islands, "tip"], hoverinfo="text", mode="markers", unselected_marker_opacity=1,
        marker={"size": 13, "color": rows.loc[islands, "level"], "cmin": -0.5, "cmax": 5.5, **colours,
                "line": {"color": [c["highlight"] if i == selected else c["text-secondary"] for i in islands], "width": [3 if i == selected else 1 for i in islands]}})
    fig.update_geos(scope="africa", resolution=50, fitbounds=False, lataxis_range=[-36, 38], lonaxis_range=[-27, 61], landcolor=c["land"],
                    bgcolor=style.NOTHING, showframe=False, showcountries=False, showcoastlines=False, showlakes=False)
    return fig
