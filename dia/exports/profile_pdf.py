"""The country profile as a PDF file of three A4 pages (docs/page_specifications.md, 6.3), in the active language.

The numbers come from dia.methods and the charts from dia.charts, exactly as on the screen.
"""
import functools
from functools import partial

from fpdf import FPDF, FontFace
from fpdf.enums import TableBordersLayout
from PIL import Image

from dia import __version__, charts, methods, schema, settings
from dia.charts import style
from dia.exports.images import draw_figure
from dia.i18n import t
from dia.i18n.format import EN_DASH, full_date, percent, period, with_interval
from dia.i18n.lookup import using
from dia.i18n.sentences import change_sentence
from dia.ui import tokens

MARGIN, WIDTH, GAP = 16, 178, 4  # millimetres; A4 is 210 wide
POINTS_PER_MM = 4  # size at which charts are drawn: their text of 14 points becomes about 10 on paper
INDICATORS = ("prevalence", "treated")
PAGES = 3
FONTS = {"": "Inter-Regular-pdf.ttf", "B": "Inter-SemiBold-pdf.ttf"}  # made by scripts/make_pdf_fonts.py
FIRST, LAST = schema.YEARS[0], schema.YEARS[-1]
C = tokens.colours_of("light")


class _Page(FPDF):
    """A4 pages with the source and the terms of use at the bottom of each one."""

    def __init__(self, lang, title):
        super().__init__(format="A4")
        for weight, file in FONTS.items():
            self.add_font("Inter", weight, settings.ROOT / "static" / "fonts" / file)
        self.set_lang(lang)
        self.set_title(title)
        self.set_author("Diabetes Insights Africa (DIA)")
        self.set_margins(MARGIN, 14, MARGIN)
        self.set_auto_page_break(True, 28)
        self.c_margin = 0  # texts start exactly at the margin

    def footer(self):
        self.set_y(-24)
        self.set_draw_color(C["border"])
        self.line(MARGIN, self.get_y() - 1.5, MARGIN + WIDTH, self.get_y() - 1.5)
        self.write_text(f"{settings.NCD_RISC_ATTRIBUTION} {t('about.terms')}", 7, "text-secondary")
        self.write_text(t("chart.source_line"), 7, "text-secondary", width=WIDTH - 15)
        self.set_xy(MARGIN + WIDTH - 15, self.get_y() - 3.4)
        self.cell(15, 3.4, f"{self.page_no()}/{PAGES}", align="R")

    def write_text(self, text, size=9.5, colour="text", bold=False, width=0, x=None, after=0.0):
        if x is not None:
            self.set_x(x)
        self.set_font("Inter", "B" if bold else "", size)
        self.set_text_color(C[colour])
        self.multi_cell(width, size * 0.49, text, align="L", new_x="LEFT", new_y="NEXT")
        self.ln(after)

    def heading(self, text, context=None):
        self.write_text(text, 13, bold=True, after=0.5)
        if context:
            self.write_text(context, 9, "text-secondary", after=1.5)

    def mark(self, sex, x, y, size=2.4):
        """The same shapes as in the charts: a circle for women, a diamond for men."""
        self.set_fill_color(C[sex])
        half = size / 2
        if sex == "women":
            self.circle(x + half, y + half, half, style="F")
        else:
            self.polygon([(x + half, y - 0.2), (x + size + 0.2, y + half), (x + half, y + size + 0.2), (x - 0.2, y + half)], style="F")

    def legend(self):
        for sex in schema.SEXES:
            self.mark(sex, self.get_x(), self.get_y() + 0.9)
            self.set_x(self.get_x() + 4)
            self.set_font("Inter", "", 9)
            self.set_text_color(C["text"])
            text = t(f"common.sex.{sex}")
            self.cell(self.get_string_width(text) + 6, 4.4, text)
        self.ln(5)

    def chart(self, draw, description, width=WIDTH, x=MARGIN, height=None):
        """Returns the height used."""
        figure = draw(mode="light")
        figure.update_layout(paper_bgcolor=C["surface"], plot_bgcolor=C["surface"], height=height or figure.layout.height)
        image = draw_figure(figure, width * POINTS_PER_MM, 3)
        self.image(image, x=x, w=width, alt_text=description)
        return width * image.height / image.width


def country_pdf(data, iso3, year, estimate_type, lang):
    """`data`: the tables of dia.data.loader. Returns the content of the file."""
    with using(lang):
        country = data.reference.set_index("iso3").loc[iso3]
        name, kind = country[f"name_{lang}"], t(f"estimate_type.{estimate_type}.name")
        short_names = dict(zip(data.reference["iso3"], data.reference[f"name_short_{lang}"], strict=True))
        date = full_date(data.manifest["raw_files"][0]["download_date"])
        pdf = _Page(lang, f"{name} \u00b7 {t('explore.view.profile')} \u00b7 DIA")
        pdf.add_page()
        _title(pdf, iso3, name, country["m49_subregion_key"])
        _cards(pdf, data.country, iso3, year, estimate_type)
        _trend(pdf, data.country, iso3, name, year, estimate_type, "prevalence", kind)
        pdf.add_page()
        _trend(pdf, data.country, iso3, name, year, estimate_type, "treated", kind)
        _crude_and_standardised(pdf, data.country, iso3, year)
        pdf.add_page()
        _neighbours(pdf, data.country, iso3, year, estimate_type, kind, country["m49_subregion_key"], short_names)
        _explanations(pdf, date)
        return bytes(pdf.output())


@functools.cache
def _logo():
    """A smaller copy, kept in memory: the original file is never changed."""
    with Image.open(settings.LOGO_FILE) as logo:
        return logo.resize((logo.width // 2, logo.height // 2), Image.Resampling.LANCZOS)


def _title(pdf, iso3, name, region):
    pdf.image(_logo(), x=MARGIN + WIDTH - 33, y=10, w=33, alt_text="Diabetes Insights Africa")
    pdf.set_y(14)
    pdf.write_text(t("explore.view.profile"), 10, "accent", bold=True, width=WIDTH - 40, after=0.5)
    pdf.write_text(name, 21, bold=True, width=WIDTH - 40, after=0.5)
    pdf.write_text(f"{t(f'subregion.{region}')} \u00b7 {iso3}", 10, "text-secondary", width=WIDTH - 40)
    pdf.set_y(max(pdf.get_y(), 33) + 3)
    _note(pdf, t("common.disclaimer"), *([t("profile.south_sudan")] if iso3 == "SSD" else []))


def _note(pdf, *texts):
    pdf.set_font("Inter", "", 9)
    height = 5 + sum(pdf.multi_cell(WIDTH - 9, 4.41, text, dry_run=True, output="HEIGHT") for text in texts)
    x, y = MARGIN, pdf.get_y()
    pdf.set_fill_color(C["note"])
    pdf.rect(x, y, WIDTH, height, style="F")
    pdf.set_fill_color(C["amber"])
    pdf.rect(x, y, 1, height, style="F")
    pdf.set_y(y + 2.5)
    for text in texts:
        pdf.write_text(text, 9, x=x + 5, width=WIDTH - 9)
    pdf.set_y(y + height + 5)


def _cards(pdf, table, iso3, year, estimate_type):
    width, top, bottom = (WIDTH - 3 * GAP) / 4, pdf.get_y(), 0
    cards = [(indicator, sex) for indicator in INDICATORS for sex in schema.SEXES]
    for i, (indicator, sex) in enumerate(cards):
        x = MARGIN + i * (width + GAP) + 3
        value, lower, upper = methods.one(table, indicator, sex, year, estimate_type, iso3)
        pdf.mark(sex, x, top + 3.7)
        pdf.set_y(top + 3)
        pdf.write_text(t(f"indicator.{indicator}.card"), 8.5, bold=True, x=x + 4, width=width - 7)
        pdf.write_text(f"{t(f'common.sex.{sex}')} \u00b7 {year}", 8.5, bold=True, x=x, width=width - 6, after=0.5)
        pdf.write_text(f"{t(f'estimate_type.{estimate_type}.name')}, {t(f'indicator.{indicator}.ages')}", 7.5, "text-secondary", x=x, width=width - 6)
        pdf.set_y(top + 23)
        pdf.write_text(percent(value), 18, bold=True, x=x, width=width - 6, after=0.5)
        pdf.write_text(t("card.interval", interval=f"{percent(lower)}\u00a0{EN_DASH}\u00a0{percent(upper)}"), 7.5, "text-secondary", x=x, width=width - 6)
        bottom = max(bottom, pdf.get_y())
    pdf.set_draw_color(C["border"])
    for i in range(4):
        pdf.rect(MARGIN + i * (width + GAP), top, width, bottom + 2.5 - top, round_corners=True, corner_radius=2)
    pdf.set_xy(MARGIN, bottom + 9)


def _trend(pdf, table, iso3, name, year, estimate_type, indicator, kind):
    by_sex = {sex: methods.over_time(table, indicator, sex, estimate_type, iso3) for sex in schema.SEXES}
    ends = {sex: [methods.one(table, indicator, sex, when, estimate_type, iso3) for when in (FIRST, LAST)] for sex in schema.SEXES}
    title = t(f"indicator.{indicator}.title")
    context = " \u00b7 ".join((t("common.sex.each"), period(FIRST, LAST), kind, t(f"indicator.{indicator}.ages")))
    pdf.heading(title, context)
    pdf.legend()
    pdf.chart(partial(charts.trend, by_sex, estimate_type, limits=style.value_range(*by_sex.values()), year=year, height=370), f"{name}. {title}. {context}")
    pdf.ln(2)
    for sex, (start, end) in ends.items():
        pdf.write_text(change_sentence(sex, FIRST, start, LAST, end), 9, after=1.2)
    if indicator == "prevalence":
        pdf.write_text(t("trends.change.note"), 8, "text-secondary")
    pdf.ln(5)


def _crude_and_standardised(pdf, table, iso3, year):
    """Prevalence only, as on the page."""
    pdf.heading(t("profile.types.title", year=year), t("indicator.prevalence.short"))
    rows, sentences = [(t("table.sex"), t("estimate_type.crude.name"), t("estimate_type.age_standardised.name"))], []
    for sex in schema.SEXES:
        crude, standardised = (methods.one(table, "prevalence", sex, year, estimate_type, iso3) for estimate_type in ("crude", "age_standardised"))
        rows.append((t(f"common.sex.{sex}"), with_interval(*crude), with_interval(*standardised)))
        side = "younger" if crude.value < standardised.value else "older"
        sentences.append(t(f"profile.types.{side}", sex=t(f"common.sex.{sex}"), crude=percent(crude.value), standardised=percent(standardised.value)))
    pdf.set_font("Inter", "", 9)
    pdf.set_text_color(C["text"])
    pdf.set_draw_color(C["border"])
    pdf.set_fill_color(C["surface"])
    with pdf.table(rows, col_widths=(1, 2, 2), line_height=5, padding=1.2, align="L", text_align="LEFT", borders_layout=TableBordersLayout.HORIZONTAL_LINES,
                   headings_style=FontFace(emphasis="BOLD", color=C["text"])):
        pass
    pdf.ln(3)
    for sentence in (*sentences, t("estimate_type.help")):
        pdf.write_text(sentence, 9, after=1.2)


def _neighbours(pdf, table, iso3, year, estimate_type, kind, region, names):
    """Prevalence of the countries of the same sub-region: women on the left, men on the right."""
    pdf.heading(t("profile.context", subregion=t(f"subregion.{region}")), " \u00b7 ".join((t("indicator.prevalence.title"), str(year), kind, t("indicator.prevalence.ages"))))
    groups = {}
    for sex in schema.SEXES:
        rows = methods.by_country(table, "prevalence", sex, year, estimate_type)
        groups[sex] = rows[rows["m49_subregion_key"] == region].reset_index(drop=True)
    limits, width, top, bottom = (0, style.value_range(*groups.values())[1]), (WIDTH - 2 * GAP) / 2, pdf.get_y(), 0
    for x, (sex, rows) in zip((MARGIN, MARGIN + width + 2 * GAP), groups.items(), strict=True):
        median, own = methods.summarise(rows).median, rows.set_index("iso3").loc[iso3]
        summary = t("profile.context.summary", country=names[iso3], value=with_interval(own["value"], own["lower"], own["upper"]), median=percent(median), n=len(rows))
        pdf.set_y(top)
        pdf.mark(sex, x, top + 1)
        pdf.write_text(t(f"common.sex.{sex}"), 10, bold=True, x=x + 4, width=width - 4, after=0.5)
        pdf.write_text(summary, 8.5, x=x, width=width, after=1)
        pdf.set_y(max(pdf.get_y(), top + 14))
        height = pdf.chart(partial(charts.country_dots, {sex: rows}, names, estimate_type, limits=limits, highlight=iso3, median=median), summary, width, x,
                           height=62 + (26 if len(rows) < 12 else 21) * len(rows))
        bottom = max(bottom, pdf.get_y(), top + 14 + height)
    pdf.set_xy(MARGIN, bottom + 1)
    pdf.set_draw_color(C["text"])
    pdf.set_line_width(0.6)
    pdf.line(MARGIN, bottom + 3, MARGIN + 6, bottom + 3)
    pdf.set_line_width(0.2)
    pdf.write_text(t("chart.median"), 8.5, x=MARGIN + 8, width=WIDTH - 8, after=1)
    notes = [t("method.equal_weight"), t("method.no_interval")] + ([t("method.crude")] if estimate_type == "crude" else [])
    pdf.set_x(MARGIN)
    pdf.write_text(" ".join(notes), 8, "text-secondary", after=4)


def _explanations(pdf, date):
    pdf.heading(t("overview.meaning.title"))
    for key in ("overview.meaning.text", "meta.prevalence", "meta.treated", "meta.limits.text"):
        pdf.write_text(t(key), 8, after=1)
    pdf.write_text(settings.NCD_RISC_CITATION, 8, "text-secondary", after=0.5)
    pdf.write_text(f"{t('common.footer.version', version=__version__)}. {t('common.footer.download_date', date=date)}. {settings.GITHUB_URL}", 8, "text-secondary")
