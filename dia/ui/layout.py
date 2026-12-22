"""What every page shares: styles, logo, language and theme buttons, footer."""
import base64
import functools
import html
import io
import json
from pathlib import Path

import streamlit as st
from PIL import Image

from dia import __version__, settings
from dia.i18n import direction, language, t
from dia.i18n.format import full_date
from dia.ui import tokens

LANGUAGE_NAMES = {"en": "English", "fr": "Fran\u00e7ais", "ar": "\u0627\u0644\u0639\u0631\u0628\u064a\u0629"}  # each in its own language


@functools.cache
def logo(width):
    """The owner's logo, only scaled down in memory so that pages stay light. The file is never changed."""
    image = Image.open(settings.LOGO_FILE)
    return image.resize((width, round(width * image.height / image.width)), Image.LANCZOS)


@functools.cache
def logo_data_uri(width):
    buffer = io.BytesIO()
    logo(width).save(buffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def theme_mode():
    return "dark" if st.context.theme.type == "dark" else "light"


def on_phone():
    """What the browser says about itself. Used only to choose a more compact first display."""
    return "Mobi" in (st.context.headers.get("User-Agent") or "")


def styles():
    css = Path(__file__).with_name("style.css").read_text(encoding="utf-8")
    st.html(f"<style>{tokens.css_variables(theme_mode())}{css}</style>")
    # Screen readers need the language of the page; Streamlit has no setting for it.
    attributes = json.dumps({"lang": language()})
    st.html(f"<script>Object.assign(document.documentElement, {attributes});</script>", unsafe_allow_javascript=True)


def top_controls(paths):
    """Language selector and light/dark button, visible on every page."""
    mode = theme_mode()
    with st.container(horizontal=True, horizontal_alignment="right", vertical_alignment="center", key="top_controls"):
        st.segmented_control(t("common.language"), settings.RELEASED_LANGUAGES, format_func=LANGUAGE_NAMES.get,
                             required=True, key="lang", label_visibility="collapsed")
        other = "light" if mode == "dark" else "dark"
        clicked = st.button(t(f"common.theme.{other}"), icon=f":material/{other}_mode:", key="theme_button")
    if clicked:
        switch_theme(other, paths)


def switch_theme(mode, paths):
    """Streamlit has no Python call for this: store the choice where its own menu does, then reload.

    The key is internal to Streamlit: re-check it at every upgrade (docs/technical_architecture.md, 12.1).
    """
    addresses = json.dumps(["/", *(f"/{path}" for path in paths)])
    st.html(f"""<script>
        for (const path of {addresses})
            localStorage.setItem("stActiveTheme-" + path + "-v2", JSON.stringify("{mode.capitalize()}"));
        location.reload();
    </script>""", unsafe_allow_javascript=True)


def block(css_class, *paragraphs):
    """A DIA text block. Every text is escaped, so no value can inject HTML."""
    body = "".join(f"<p>{html.escape(p)}</p>" for p in paragraphs)
    st.html(f'<div class="{css_class}" lang="{language()}" dir="{direction()}">{body}</div>')


def note(*paragraphs):
    block("dia-note", *paragraphs)


def attribution():
    """The statement required by NCD-RisC, word for word and in English, with its limit of use."""
    block("dia-note", settings.NCD_RISC_ATTRIBUTION, t("about.terms"))


def context_bar(reference, both_sexes=False, country=True, indicator=True, when=None, estimate=None):
    """One line that always says what the figures below refer to. `when` and `estimate` replace the year and the estimate type."""
    state = st.session_state
    parts = [t("common.sex.each") if both_sexes else t(f"common.sex.{state.sex}"), when or str(state.year),
             estimate or t(f"estimate_type.{state.estimate_type}.name")]
    if indicator:
        parts.append(t(f"indicator.{state.indicator}.short"))
    if state.country and country:
        parts.insert(0, reference.set_index("iso3").at[state.country, f"name_short_{language()}"])
    block("dia-context", " \u00b7 ".join(parts))


def footer(manifest):
    release = [t("common.footer.version", version=__version__)]
    if manifest:
        release.append(t("common.footer.download_date", date=full_date(manifest["raw_files"][0]["download_date"])))
    block("dia-foot", t("common.disclaimer"), t("chart.source_line"),
          f"{settings.NCD_RISC_ATTRIBUTION} {t('about.terms')}", " \u00b7 ".join(release))
    with st.container(horizontal=True, key="footer_links"):
        st.page_link("app_pages/about_data.py", label=t("nav.about"))
        st.page_link("app_pages/download_center.py", label=t("nav.downloads"))
        st.page_link(settings.GITHUB_URL, label=t("common.footer.github"))
