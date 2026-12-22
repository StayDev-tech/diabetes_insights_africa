"""Change over time: a line for the estimate and a band for its 95% uncertainty interval."""
from dia.charts import style
from dia.i18n import t
from dia.i18n.format import age_group, percent, with_interval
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


def _years(fig, years, limits, height):
    """Year axis, always from the earliest on the left to the latest on the right, in every language."""
    start, end = min(years), max(years)
    space = max((end - start) * 0.015, 0.05)
    between = [year for year in (1995, 2000, 2005, 2010, 2015, 2020) if start + 3 < year < end - 3 and (end - start < 20 or year % 10 == 0) and year != 2020]
    fig.update_xaxes(tickvals=[start, *between, end], range=[start - space, end + space], tickformat="d", ticklabelstandoff=6)
    fig.update_yaxes(range=limits, ticksuffix=style.percent_suffix(), nticks=6)
    return (limits[1] - limits[0]) * 19 / (height - 50)  # height of one label, in percentage points


def _end_labels(fig, ends, gap, colour, x):
    for name, position in _apart(ends, gap).items():
        fig.add_annotation(x=x, y=position, text=f"<b>{name}</b>", showarrow=False, xanchor="left", xshift=12,
                           font={"color": colour, "size": 14})


def trend(by_sex, estimate_type, mode, limits, year=None, height=380):
    """Women and men of one country. `by_sex` maps each sex to its rows from methods.over_time()."""
    c = tokens.colours_of(mode)
    fig = style.figure(mode, height, r=78)
    last = max(next(iter(by_sex.values()))["year"])
    gap = _years(fig, next(iter(by_sex.values()))["year"], limits, height)
    ends = {}
    for sex, rows in by_sex.items():
        name = t(f"common.sex.{sex}")
        _series(fig, rows, c[sex], 0.16, name, estimate_type)
        shown = rows[rows["year"] == (year or last)]
        fig.add_scatter(x=shown["year"], y=shown["value"] * 100, mode="markers", hoverinfo="skip", cliponaxis=False,
                        marker={"symbol": style.MARKERS[sex], "size": 11, "color": c[sex], "line": {"color": c["surface"], "width": 2}})
        ends[name] = rows["value"].iloc[-1] * 100
    _end_labels(fig, ends, gap, c["text"], last)
    return fig


def trend_overlay(by_country, names, slots, estimate_type, mode, height=420):
    """Up to 5 countries, one sex. `slots` gives each country its fixed colour."""
    c = tokens.colours_of(mode)
    fig = style.figure(mode, height, r=36 + 8 * max(len(names[iso3]) for iso3 in by_country))  # room for the longest name
    years = next(iter(by_country.values()))["year"]
    gap = _years(fig, years, style.value_range(*by_country.values()), height)
    for iso3, rows in by_country.items():
        _series(fig, rows, tokens.COUNTRY_COLOURS[mode][slots[iso3]], 0.09, names[iso3], estimate_type)
    ends = {iso3: rows["value"].iloc[-1] * 100 for iso3, rows in by_country.items()}
    for iso3, position in _apart(ends, gap).items():
        mark = f'<span style="color:{tokens.COUNTRY_COLOURS[mode][slots[iso3]]}">\u25a0</span>'
        fig.add_annotation(x=max(years), y=position, text=f"{mark} {names[iso3]}", showarrow=False, xanchor="left", xshift=12,
                           font={"color": c["text"], "size": 14})
    return fig


def trend_group(rows, medians, names, estimate_type, mode, limits, highlight=None, height=420):
    """One sex: a thin line for every country and a thick one for the median of the country estimates."""
    c, sex = tokens.colours_of(mode), rows["sex"].iloc[0]
    room = [names[highlight]] if highlight in set(rows["iso3"]) else []
    fig = style.figure(mode, height, r=24 + 8 * len(room[0]) if room else 16)
    last = max(rows["year"])
    _years(fig, rows["year"], limits, height)
    for iso3, own in sorted(rows.groupby("iso3"), key=lambda item: item[0] == highlight):  # the chosen country on top
        chosen = iso3 == highlight
        fig.add_scatter(x=own["year"], y=own["value"] * 100, mode="lines", hoverinfo="text", text=[style.tooltip(row, names[iso3], estimate_type) for row in own.itertuples()],
                        line={"color": c[sex] if chosen else style.faded(c["text-secondary"], 0.4), "width": 2.5 if chosen else 1.2})
        if chosen:
            _end_labels(fig, {names[iso3]: own["value"].iloc[-1] * 100}, 0, c["text"], last)
    fig.add_scatter(x=medians.index, y=medians * 100, mode="lines", line={"color": c["text"], "width": 3.5}, hoverinfo="text",
                    text=[f"<b>{t('chart.median')}</b><br>{t(f'common.sex.{sex}')} \u00b7 {year}<br>{percent(value)}" for year, value in medians.items()])
    return fig


def age_profile(by_sex, name, mode, limits, height=430):
    """Women and men of one country by age group, in order from the youngest."""
    c = tokens.colours_of(mode)
    fig = style.figure(mode, height)
    fig.update_yaxes(range=limits, ticksuffix=style.percent_suffix(), nticks=6)
    for sex, rows in by_sex.items():
        x = list(range(len(rows)))
        fig.add_scatter(x=[*x, *x[::-1]], y=[*rows["upper"] * 100, *rows["lower"][::-1] * 100], fill="toself", mode="lines", line_width=0,
                        fillcolor=style.faded(c[sex], 0.16), hoverinfo="skip")
        fig.add_scatter(x=x, y=rows["value"] * 100, mode="lines+markers", line={"color": c[sex], "width": 2}, hoverinfo="text",
                        marker={"symbol": style.MARKERS[sex], "size": 9, "color": c[sex], "line": {"color": c["surface"], "width": 1.5}},
                        text=[f"<b>{name}</b><br>{t(f'common.sex.{sex}')} \u00b7 {row.year}<br>{age_group(row.age_group)}<br>{with_interval(row.value, row.lower, row.upper)}"
                              for row in rows.itertuples()])
    groups = list(next(iter(by_sex.values()))["age_group"])
    fig.update_xaxes(tickvals=list(range(len(groups))), ticktext=[age_group(g) for g in groups], range=[-0.4, len(groups) - 0.6], automargin=True)
    return fig
