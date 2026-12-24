"""The pieces shared by the pages: filters, country selector, figure cards, chart panels, tables."""
import html
from functools import partial

import pandas as pd
import streamlit as st

from dia import exports, schema, settings
from dia.data.loader import load_information
from dia.i18n import t
from dia.i18n.countries import alphabetical
from dia.i18n.format import EN_DASH, percent, signed_points, with_interval
from dia.i18n.lookup import direction, language
from dia.ui import layout, state, tokens

MARKS = {"women": "\u25cf", "men": "\u25c6"}  # the same shapes as in the charts
CHART_CONFIG = {"displayModeBar": False}
FILTER_WIDTHS = {"indicator": 1.3, "estimate_type": 1.25, "sex": 0.95, "year": 1.1, "period": 1.1}


def filters(*names):
    """Always in the same order. The values are the shared selections, kept from page to page."""
    with st.container(key=f"filters_{names[0]}"):
        for column, name in zip(st.columns([FILTER_WIDTHS[n] for n in names], gap="medium"), names, strict=True):
            with column:
                if name in ("year", "period"):  # the stored value is one year, or a pair of years
                    st.slider(t(f"filter.{name}"), schema.YEARS[0], schema.YEARS[-1], key=name, persist_state="session")
                else:
                    options, text = {"indicator": (state.INDICATORS, "indicator.{}.filter"),
                                     "estimate_type": (schema.ESTIMATE_TYPES, "estimate_type.{}.name"),
                                     "sex": (schema.SEXES, "common.sex.{}")}[name]
                    st.segmented_control(t(f"filter.{name}"), options, format_func=lambda code, text=text: t(text.format(code)), required=True,
                                         key=name, persist_state="session", help=t("estimate_type.help") if name == "estimate_type" else None)
        if any(st.session_state[name] != state.DEFAULTS[name] for name in names):
            st.button(t("filter.reset"), key=f"reset_{names[0]}", type="tertiary", icon=":material/restart_alt:", on_click=state.reset, args=(names,))


def country_options(names):
    """Codes in alphabetical order, and labels with the ISO3 code so that both can be searched."""
    return {"options": sorted(names, key=lambda code: alphabetical(names[code])), "format_func": lambda code: f"{names[code]} ({code})"}


def country_search(names, name, label="filter.country"):
    """Choosing a country opens it in every section. `name` tells the search boxes apart."""
    key = f"country_{name}_{language()}"  # one per language: labels are part of the widget
    st.session_state[key] = None if name == "map" else st.session_state.country

    def chosen():
        if st.session_state[key]:
            state.open_country(st.session_state[key])

    st.selectbox(t(label), **country_options(names), key=key, placeholder=t("filter.country.placeholder"), on_change=chosen)


def profile_link():
    """From the trends or the age groups of a country to its profile."""
    if st.button(t("trends.profile"), key="open_profile", icon=":material/public:"):
        st.session_state.view = "profile"
        st.switch_page("app_pages/explore_africa.py")


def cards(*items):
    """Figure cards. Each item: label, precision, value, detail, and the sex when there is one. A phone shows two, then the others on request."""
    if layout.on_phone() and len(items) > 2:
        cards(*items[:2])
        with st.expander(t("card.more")):
            for start in range(2, len(items), 2):
                cards(*items[start:start + 2])
        return
    body = ""
    for label, precision, value, detail, sex in items:
        mark = f'<span class="dia-{sex}" aria-hidden="true">{MARKS[sex]}</span> ' if sex else ""
        body += (f'<div class="dia-card"><p class="dia-card-label">{mark}{html.escape(label)}</p><p>{html.escape(precision)}</p>'
                 f'<p class="dia-card-value">{html.escape(value)}</p><p>{html.escape(detail)}</p></div>')
    st.html(f'<div class="dia-cards" lang="{language()}" dir="{direction()}">{body}</div>')


def heading(title, subtitle):
    st.html(f'<div class="dia-heading" lang="{language()}" dir="{direction()}"><h3>{html.escape(title)}</h3><p>{html.escape(subtitle)}</p></div>')


def subtitle(sex=None, year=None, indicator=None):
    """The full context of a chart: sex, year or period, estimate type, age range."""
    chosen = st.session_state
    return " \u00b7 ".join((t(f"common.sex.{sex}") if sex else t("common.sex.each"), str(year or chosen.year),
                            t(f"estimate_type.{chosen.estimate_type}.name"), t(f"indicator.{indicator or chosen.indicator}.ages")))


def chart_title():
    return t(f"indicator.{st.session_state.indicator}.title")


def chart(draw, key, title, context, guide=None, summary=None, table=None, on_select="ignore", legend=None, csv=None, image_height=None, screen=None):
    """A chart with its title, one-sentence summary, legend, source, reading guide, data table and downloads.

    `draw` and `csv` are functools.partial objects: everything they need is fixed now, because the files are built
    after a click, when the visitor's choices cannot be read. `draw` still needs the mode, light or dark.
    `legend` is "sexes" or "median". `screen` holds options for the screen only, not for the image.
    """
    figure = draw(mode=layout.theme_mode(), **(screen or {}))
    with st.container(key=f"panel_{key}"):
        heading(title, context)
        if summary:
            layout.block("dia-summary", summary)
        if legend:
            _legend(legend)
        st.plotly_chart(figure, theme=None, key=key, config=CHART_CONFIG, alt=summary or f"{title}. {context}", on_select=on_select, selection_mode="points")
        layout.block("dia-source", t("chart.source_short"))
        explanations(guide, table)
        downloads(key, title, context, csv, draw, _legend_marks(legend), image_height=image_height)


def _legend_marks(kind):
    """The same legend, for the image: shape, colour, text. Images are always light."""
    colours = tokens.colours_of("light")
    if kind == "median":
        return (("line", colours["text"], t("chart.median")),)
    return tuple((shape, colours[sex], t(f"common.sex.{sex}")) for sex, shape in (("women", "circle"), ("men", "diamond"))) if kind == "sexes" else ()


def official_names():
    reference, _ = load_information()
    return dict(zip(reference["iso3"], reference[f"name_{language()}"], strict=True))


def file_name(name, ending):
    """English and ASCII, with the date of the NCD-RisC data: dia_trend_CMR_prevalence_2026-12-18.png"""
    return f"dia_{name}_{load_information()[1]['raw_files'][0]['download_date']}{ending}"


def downloads(name, title, context, csv=None, draw=None, marks=(), notes=(), image_height=None):
    """The data (table and explanations in one ZIP file) and the image of what is shown above."""
    name = f"{name}_{st.session_state.indicator}"
    with st.container(horizontal=True, key=f"downloads_{name}"):
        if csv and settings.CSV_DOWNLOADS_ENABLED:
            data_button(csv, name, f"{title}. {context}", t("download.csv"))
        if draw and exports.images_available():
            st.download_button(t("download.png"), partial(exports.chart_png, draw, language(), title, context, marks, notes, image_height), file_name(name, ".png"),
                               "image/png", key=f"png_{name}", icon=":material/image:", on_click="ignore")


def data_button(csv, name, contents, label):
    build = partial(exports.zip_file, csv, file_name(name, ""), contents, load_information()[1], language())
    st.download_button(label, build, file_name(name, ".zip"), "application/zip", key=f"csv_{name}", icon=":material/download:", on_click="ignore", help=t("download.csv.help"))


def pdf_button(data, iso3, year, estimate_type):
    """The country profile to read or print. It holds charts, so it also needs Chrome."""
    if exports.images_available():
        st.download_button(t("pdf.button"), partial(exports.country_pdf, data, iso3, year, estimate_type, language()), file_name(f"profile_{iso3}_{year}_{estimate_type}", ".pdf"),
                           "application/pdf", key=f"pdf_{iso3}", icon=":material/picture_as_pdf:", on_click="ignore", help=t("pdf.help"))


def explanations(guide=None, table=None):
    if guide:
        with st.expander(t("chart.guide")):
            st.write(t(guide))
    if table is not None:
        with st.expander(t("chart.table")):
            estimates_table(table)


def sex_names(rows):
    return rows["sex"].map(lambda sex: t(f"common.sex.{sex}"))


def clicked_country(key, countries):
    """Callback of a chart: open the profile of the clicked country."""
    points = st.session_state[key].selection.points
    if points:
        code = points[0].get("location") or points[0].get("customdata")
        code = code[0] if isinstance(code, list) and code else code
        if code in countries:
            state.open_country(code)


def estimates_table(rows, key=None, on_select="ignore", height="auto", last=None):
    """`rows`: text columns with translated names, and value, lower, upper. Sorting uses the exact values."""
    shown = rows.drop(columns=["value", "lower", "upper"])
    shown[t("table.estimate")] = rows["value"]
    shown[t("table.interval")] = [_interval_only(*bounds) for bounds in zip(rows["value"], rows["lower"], rows["upper"], strict=True)]
    if last:  # a less important column goes to the end
        shown[last] = shown.pop(last)
    st.dataframe(shown.style.format({t("table.estimate"): percent}), hide_index=True, key=key, on_select=on_select, selection_mode="single-row", height=height,
                 column_config={t("table.country"): st.column_config.Column(width=148), t("table.estimate"): st.column_config.Column(width=80),
                                t("table.interval"): st.column_config.Column(width=92)})


def comparison_table(pairs, leading, first, second, difference):
    """`pairs` comes from methods.pair(). `leading` maps column titles to texts; the other names are column titles."""
    shown = pd.DataFrame(leading)
    shown[difference] = pairs["difference"]
    for title, side in ((first, "a"), (second, "b")):
        shown[title] = pairs[f"value_{side}"]
        shown[t("table.interval_of", what=title)] = [_interval_only(*bounds) for bounds in
                                                     zip(pairs[f"value_{side}"], pairs[f"lower_{side}"], pairs[f"upper_{side}"], strict=True)]
    shown[t("table.intervals")] = [t("table.overlap") if overlap else t("table.apart") for overlap in pairs["overlap"]]
    st.dataframe(shown.style.format({difference: signed_points, first: percent, second: percent}), hide_index=True,
                 height="content" if len(shown) <= 10 else 400, column_config={t("table.country"): st.column_config.Column(width=170), difference: st.column_config.Column(width=115)})


def crude_note():
    """Crude values are never compared between countries without this reminder (docs/methodology.md, 12.2)."""
    if st.session_state.estimate_type == "crude":
        layout.note(t("method.crude"))


def _interval_only(value, lower, upper):
    return with_interval(value, lower, upper).split("(")[1][:-1]


def _legend(kind):
    if kind == "median":
        body = f'<span><i class="dia-median"></i>{html.escape(t("chart.median"))}</span>'
    else:
        body = "".join(f'<span><span class="dia-{sex}" aria-hidden="true">{MARKS[sex]}</span> {html.escape(t(f"common.sex.{sex}"))}</span>'
                       for sex in schema.SEXES)
    st.html(f'<div class="dia-legend" lang="{language()}" dir="{direction()}">{body}</div>')


def classes(colours, step, no_data):
    """The six classes with their bounds, then the neutral grey: (colour, text)."""
    unit = percent(0)[len(percent(0).rstrip("%\u202f")):]
    return [(colour, f"{i * step}{EN_DASH}{(i + 1) * step}{unit}") for i, colour in enumerate(colours)] + [(no_data, t("map.no_estimate"))]


def class_legend(indicator, colours, step, no_data):
    body = "".join(f'<span><i style="background:{colour}"></i>{html.escape(text)}</span>' for colour, text in classes(colours, step, no_data))
    st.html(f'<div class="dia-legend" lang="{language()}" dir="{direction()}"><b>{html.escape(t(f"indicator.{indicator}.unit"))}</b>{body}</div>')
