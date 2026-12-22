"""Change over time: a line for the estimate and a band for its 95% uncertainty interval."""
from dia.charts import style
from dia.i18n import t
from dia.ui import tokens


def _series(fig, rows, colour, band_opacity, name, estimate_type):
    fig.add_scatter(x=[*rows["year"], *rows["year"][::-1]], y=[*rows["upper"] * 100, *rows["lower"][::-1] * 100],
                    fill="toself", fillcolor=style.faded(colour, band_opacity), line_width=0, mode="lines", hoverinfo="skip")
    fig.add_scatter(x=rows["year"], y=rows["value"] * 100, mode="lines", line={"color": colour, "width": 2.5},
                    text=[style.tooltip(row, name, estimate_type) for row in rows.itertuples()], hoverinfo="text")


def _apart(ends, gap):
    """Move the labels of the line ends just enough to keep them readable. Returns {name: shifted position}."""
    placed, last = {}, None
    for name, position in sorted(ends.items(), key=lambda item: item[1]):
        last = position if last is None else max(position, last + gap)
        placed[name] = last
    excess = sum(placed[name] - ends[name] for name in ends) / len(ends)  # keep the group centred on its lines
    return {name: position - excess for name, position in placed.items()}


def _axes(fig, limits, height):
    fig.update_xaxes(tickvals=[1990, 2000, 2010, 2022], range=[1989.5, 2022.5], tickformat="d", ticklabelstandoff=6)
    fig.update_yaxes(range=limits, ticksuffix=style.percent_suffix(), nticks=6)
    return (limits[1] - limits[0]) * 19 / (height - 50)  # height of one label, in percentage points


def _end_labels(fig, ends, gap, colour):
    for name, position in _apart(ends, gap).items():
        fig.add_annotation(x=2022.5, y=position, text=f"<b>{name}</b>", showarrow=False, xanchor="left", xshift=6,
                           font={"color": colour, "size": 14})


def trend(by_sex, estimate_type, mode, limits, year=None, height=380):
    """Women and men of one country. `by_sex` maps each sex to its rows from methods.over_time()."""
    c = tokens.colours_of(mode)
    fig = style.figure(mode, height, r=78)
    gap = _axes(fig, limits, height)
    ends = {}
    for sex, rows in by_sex.items():
        name = t(f"common.sex.{sex}")
        _series(fig, rows, c[sex], 0.16, name, estimate_type)
        shown = rows[rows["year"] == (year or 2022)]
        fig.add_scatter(x=shown["year"], y=shown["value"] * 100, mode="markers", hoverinfo="skip", cliponaxis=False,
                        marker={"symbol": style.MARKERS[sex], "size": 11, "color": c[sex], "line": {"color": c["surface"], "width": 2}})
        ends[name] = rows["value"].iloc[-1] * 100
    _end_labels(fig, ends, gap, c["text"])
    return fig


def trend_overlay(by_country, names, slots, estimate_type, mode, height=420):
    """Up to 5 countries, one sex. `slots` gives each country its fixed colour."""
    c = tokens.colours_of(mode)
    fig = style.figure(mode, height, r=36 + 8 * max(len(names[iso3]) for iso3 in by_country))  # room for the longest name
    gap = _axes(fig, style.value_range(*by_country.values()), height)
    for iso3, rows in by_country.items():
        _series(fig, rows, tokens.COUNTRY_COLOURS[mode][slots[iso3]], 0.09, names[iso3], estimate_type)
    ends = {iso3: rows["value"].iloc[-1] * 100 for iso3, rows in by_country.items()}
    for iso3, position in _apart(ends, gap).items():
        mark = f'<span style="color:{tokens.COUNTRY_COLOURS[mode][slots[iso3]]}">\u25a0</span>'
        fig.add_annotation(x=2022.5, y=position, text=f"{mark} {names[iso3]}", showarrow=False, xanchor="left", xshift=6,
                           font={"color": c["text"], "size": 14})
    return fig
