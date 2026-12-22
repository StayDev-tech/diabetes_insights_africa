"""Compare countries in one year: a point for the estimate and a line for its 95% uncertainty interval."""
from dia import schema
from dia.charts import style
from dia.i18n import t
from dia.i18n.format import change, with_interval
from dia.ui import tokens


def country_dots(by_sex, names, estimate_type, mode, limits, highlight=None, median=None):
    """One row per country, in the order of the first table. With `highlight`, the other countries turn grey."""
    c = tokens.colours_of(mode)
    order = list(next(iter(by_sex.values()))["iso3"])
    step = 46 if len(by_sex) == 2 else 26
    fig = style.figure(mode, 62 + step * len(order))
    shift = {"women": -0.16, "men": 0.16} if len(by_sex) == 2 else dict.fromkeys(schema.SEXES, 0)
    for sex, rows in by_sex.items():
        colours = [c[sex] if highlight in (None, iso3) else style.faded(c["text-secondary"], 0.55) for iso3 in rows["iso3"]]
        y = [order.index(iso3) + shift[sex] for iso3 in rows["iso3"]]
        for row, position, colour in zip(rows.itertuples(), y, colours, strict=True):
            fig.add_scatter(x=[row.lower * 100, row.upper * 100], y=[position] * 2, mode="lines", line={"color": colour, "width": 1.5}, hoverinfo="skip")
        fig.add_scatter(x=rows["value"] * 100, y=y, mode="markers", hoverinfo="text", customdata=rows["iso3"],
                        text=[style.tooltip(row, names[row.iso3], estimate_type) for row in rows.itertuples()],
                        marker={"symbol": style.MARKERS[sex], "size": 11, "color": colours, "opacity": 1, "line": {"color": c["surface"], "width": 1.5}})
    if median is not None:
        fig.add_vline(x=median * 100, line={"color": c["text"], "width": 2}, layer="below")
    labels = [f"<b>{names[i]}</b>" if i == highlight else names[i] for i in order]
    fig.update_xaxes(range=limits, ticksuffix=style.percent_suffix(), showgrid=True, gridcolor=c["grid"], nticks=6 if len(by_sex) == 2 else 3, tickangle=0,
                     minor={"dtick": 10, "showgrid": True, "gridcolor": c["grid"]})
    fig.update_yaxes(tickvals=list(range(len(order))), ticktext=labels, range=[len(order) - 0.5, -0.5], showgrid=False, tickfont={"color": c["text"]}, ticklabelstandoff=6)
    return fig


def subregion_strip(rows, medians, names, estimate_type, mode, limits, highlight=None, height=430):
    """One sex: every country as a point, grouped by sub-region, with the median as a short line."""
    c, sex = tokens.colours_of(mode), rows["sex"].iloc[0]
    fig = style.figure(mode, height, b=48)
    keys = [key for key, _ in schema.SUBREGIONS.values()]
    for position, key in enumerate(keys):
        group = rows[rows["m49_subregion_key"] == key].iloc[::-1]  # lowest to highest, from left to right
        width = 0.76
        x = [position - width / 2 + width * (i + 0.5) / len(group) for i in range(len(group))]
        colour = c[sex] if highlight in (None, key) else style.faded(c["text-secondary"], 0.45)
        gaps_x = [v for place in x for v in (place, place, None)]
        gaps_y = [v for row in group.itertuples() for v in (row.lower * 100, row.upper * 100, None)]
        fig.add_scatter(x=gaps_x, y=gaps_y, mode="lines", line={"color": colour, "width": 1.5}, opacity=0.45, hoverinfo="skip")
        fig.add_scatter(x=x, y=group["value"] * 100, mode="markers", hoverinfo="text", customdata=group["iso3"], unselected_marker_opacity=1,
                        text=[style.tooltip(row, names[row.iso3], estimate_type) for row in group.itertuples()],
                        marker={"symbol": style.MARKERS[sex], "size": 9, "color": colour, "line": {"color": c["surface"], "width": 1}})
        fig.add_scatter(x=[position - 0.44, position + 0.44], y=[medians[key] * 100] * 2, mode="lines", line={"color": c["text"], "width": 2.5}, hoverinfo="skip")
    fig.update_xaxes(tickvals=list(range(len(keys))), ticktext=[t(f"subregion.{key}").replace(" ", "<br>", 1) for key in keys],
                     range=[-0.5, len(keys) - 0.5], tickfont={"color": c["text"], "size": 13}, automargin=True)
    fig.update_yaxes(range=limits, ticksuffix=style.percent_suffix(), nticks=6)
    return fig


def women_and_men(pairs, names, year, estimate_type, mode, compact=False):
    """One row per country: women and men joined by a line, with their intervals behind. `pairs` has women in _a and men in _b.

    `compact`, for a phone: the names are written above the rows, so that the points use the whole width.
    """
    c, n = tokens.colours_of(mode), len(pairs)
    fig = style.figure(mode, 62 + (48 if compact else 30) * n, t=36 if n > 20 else 12)
    for sex, side, shift in (("women", "a", -0.17), ("men", "b", 0.17)):
        y = [row + shift for row in range(n)]
        fig.add_scatter(x=[v * 100 if v is not None else None for low, high in zip(pairs[f"lower_{side}"], pairs[f"upper_{side}"], strict=True) for v in (low, high, None)],
                        y=[v for place in y for v in (place, place, None)], mode="lines", line={"color": c[sex], "width": 1.5}, opacity=0.4, hoverinfo="skip")
    fig.add_scatter(x=[v * 100 if v is not None else None for a, b in zip(pairs["value_a"], pairs["value_b"], strict=True) for v in (a, b, None)],
                    y=[v for row in range(n) for v in (row - 0.17, row + 0.17, None)], mode="lines", line={"color": c["text"], "width": 1.5}, hoverinfo="skip")
    for sex, side, shift in (("women", "a", -0.17), ("men", "b", 0.17)):
        tips = [f"<b>{names[row.iso3]}</b><br>{t(f'common.sex.{sex}')} \u00b7 {year}<br>"
                f"{with_interval(getattr(row, f'value_{side}'), getattr(row, f'lower_{side}'), getattr(row, f'upper_{side}'))}<br>"
                f"{t(f'estimate_type.{estimate_type}.name')}<br>{t('sexes.gap', change=change(row.value_b, row.value_a))}" for row in pairs.itertuples()]
        fig.add_scatter(x=pairs[f"value_{side}"] * 100, y=[row + shift for row in range(n)], mode="markers", hoverinfo="text", text=tips,
                        marker={"symbol": style.MARKERS[sex], "size": 10, "color": c[sex], "line": {"color": c["surface"], "width": 1.5}})
    low, high = min(pairs["lower_a"].min(), pairs["lower_b"].min()) * 100, max(pairs["upper_a"].max(), pairs["upper_b"].max()) * 100
    fig.update_xaxes(range=[max(0, low - 1), high + 1], ticksuffix=style.percent_suffix(), showgrid=True, gridcolor=c["grid"], nticks=4 if compact else 6, tickangle=0,
                     side="top" if n > 20 else "bottom")
    fig.update_yaxes(tickvals=list(range(n)), ticktext=[names[i] for i in pairs["iso3"]], range=[n - 0.5, -0.75 if compact else -0.5], showgrid=False, showticklabels=not compact,
                     tickfont={"color": c["text"]}, ticklabelstandoff=6)
    if compact:
        for row, iso3 in enumerate(pairs["iso3"]):
            fig.add_annotation(x=0, xref="paper", y=row - 0.42, text=names[iso3], showarrow=False, xanchor="left", yanchor="middle",
                               font={"color": c["text"], "size": 14})
    return fig
