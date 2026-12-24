"""Chart images (docs/ux_ui_guidelines.md, 13.5): the chart on white, with its title, context, legend and source inside the image."""
import io
import threading
import warnings

import kaleido
import streamlit as st
from choreographer.browsers.chromium import Chromium
from PIL import Image, ImageDraw, ImageFont

from dia import settings
from dia.i18n import t
from dia.i18n.lookup import using
from dia.ui import tokens

WIDTH, MARGIN, SCALE = 1200, 40, 2  # points; the image has twice as many pixels
FONT_FILE = settings.ROOT / "static" / "fonts" / "Inter-Variable.ttf"
_one_at_a_time = threading.Lock()
warnings.filterwarnings("ignore", message="The kopts argument is ignored")  # sent by Plotly at every image, without consequence


@st.cache_resource(show_spinner=False)
def images_available():
    """Images are drawn by Chrome. Without it the image buttons are not shown."""
    return Chromium.find_browser(skip_local=False) is not None


def draw_figure(figure, width, scale=SCALE):
    """A Plotly figure as an image, `width` points wide."""
    with _one_at_a_time:  # Chrome starts at the first image and stays open for the next ones
        kaleido.start_sync_server(silence_warnings=True)
        data = figure.to_image(format="png", width=width, height=figure.layout.height, scale=scale)
    return Image.open(io.BytesIO(data)).convert("RGB")


def _font(size, weight=400):
    font = ImageFont.truetype(FONT_FILE, size * SCALE)
    font.set_variation_by_axes([min(32, max(14, size)), weight])
    return font


def _lines(text, font, width):
    """Cut a text into lines that fit. Non-breaking spaces are kept."""
    lines = [""]
    for word in text.split(" "):
        longer = f"{lines[-1]} {word}".strip()
        if font.getlength(longer) <= width or not lines[-1]:
            lines[-1] = longer
        else:
            lines.append(word)
    return lines


def _legend_mark(draw, shape, colour, x, y):
    """`y` is the middle of the line. Returns the width used."""
    r = 6 * SCALE
    if shape == "circle":
        draw.ellipse((x, y - r, x + 2 * r, y + r), fill=colour)
    elif shape == "diamond":
        draw.polygon(((x + r, y - r - 2), (x + 2 * r + 2, y), (x + r, y + r + 2), (x - 2, y)), fill=colour)
    elif shape == "line":
        draw.line((x, y, x + 4 * r, y), fill=colour, width=3 * SCALE)
        return 4 * r
    else:
        draw.rounded_rectangle((x, y - r, x + 4 * r, y + r), 3 * SCALE, fill=colour)
        return 4 * r
    return 2 * r


def chart_png(draw_chart, lang, title, context, legend=(), notes=(), height=None):
    """`draw_chart(mode=...)` returns the figure. `legend` holds (shape, colour, text)."""
    colours = tokens.colours_of("light")
    with using(lang):
        figure = draw_chart(mode="light")
        figure.update_layout(paper_bgcolor=colours["surface"], plot_bgcolor=colours["surface"], height=height or figure.layout.height)
        source = [*notes, t("chart.source_line"), f"{settings.NCD_RISC_ATTRIBUTION} {t('about.terms')}"]
    chart = draw_figure(figure, WIDTH - 2 * MARGIN)
    width = (WIDTH - 2 * MARGIN) * SCALE
    texts = [(line, font, colour, gap) for text, font, colour, gap in
             ((title, _font(26, 650), colours["text"], 36), (context, _font(16), colours["text-secondary"], 26)) for line in _lines(text, font, width)]
    small = _font(13)
    footer = [line for text in source for line in _lines(text, small, width)]
    top = MARGIN + sum(gap for *_, gap in texts) + (34 if legend else 0) + 14
    image = Image.new("RGB", (WIDTH * SCALE, (top + 20 * len(footer) + 14 + MARGIN) * SCALE + chart.height), colours["surface"])
    draw, x, y = ImageDraw.Draw(image), MARGIN * SCALE, MARGIN * SCALE
    for line, font, colour, gap in texts:
        draw.text((x, y), line, font=font, fill=colour)
        y += gap * SCALE
    if legend:
        font, y = _font(15), y + 16 * SCALE
        for shape, colour, text in legend:
            x += _legend_mark(draw, shape, colour, x, y) + 8 * SCALE
            draw.text((x, y), text, font=font, fill=colours["text"], anchor="lm")
            x += font.getlength(text) + 22 * SCALE
    image.paste(chart, (MARGIN * SCALE, top * SCALE))
    y = top * SCALE + chart.height + 14 * SCALE
    for line in footer:
        draw.text((MARGIN * SCALE, y), line, font=small, fill=colours["text-secondary"])
        y += 20 * SCALE
    file = io.BytesIO()
    image.save(file, "PNG", dpi=(72 * SCALE, 72 * SCALE), optimize=True)
    return file.getvalue()
