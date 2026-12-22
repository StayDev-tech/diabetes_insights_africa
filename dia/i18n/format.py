"""Turn stored values into displayed text (docs/i18n_guidelines.md, section 9).

Stored values are proportions from 0 to 1. They become percentages here and nowhere else.
"""
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from dia.i18n.lookup import language, t

NARROW_SPACE = "\u202f"  # narrow non-breaking space
MINUS = "\u2212"  # true minus sign
EN_DASH = "\u2013"


def _points(value, lang):
    """Proportion to percentage with 1 decimal, halves rounded away from zero.

    Decimal(repr(value)) is the decimal number as written in the file. Python's own round() works on
    the binary number and rounds halves to the even digit, which would sometimes change the last digit.
    """
    rounded = (Decimal(repr(float(value))) * 100).quantize(Decimal("0.1"), ROUND_HALF_UP)
    text = str(abs(rounded))
    return rounded, text.replace(".", ",") if lang == "fr" else text


def percent(value, lang=None):
    """0.124 -> '12.4%' in English, '12,4 %' in French."""
    lang = lang or language()
    text = _points(value, lang)[1]
    return f"{text}{NARROW_SPACE}%" if lang == "fr" else f"{text}%"


def with_interval(value, lower, upper, lang=None):
    """'12.4% (9.1-16.2)' with an en dash."""
    lang = lang or language()
    return f"{percent(value, lang)} ({_points(lower, lang)[1]}{EN_DASH}{_points(upper, lang)[1]})"


def change(start, end, lang=None):
    """Difference in percentage points, computed from the unrounded values."""
    lang = lang or language()
    difference = Decimal(repr(float(end))) - Decimal(repr(float(start)))
    rounded, text = _points(difference, lang)
    sign = "+" if rounded > 0 else MINUS if rounded < 0 else ""
    return t("format.pp_change", lang, value=f"{sign}{text}")


def period(start, end):
    """Years are never grouped: '1990-2022' with an en dash."""
    return f"{int(start)}{EN_DASH}{int(end)}"


def count(number, lang=None):
    """7128 -> '7,128' in English, '7 128' in French. Never use it for a year."""
    return f"{int(number):,}".replace(",", NARROW_SPACE if (lang or language()) == "fr" else ",")


def full_date(iso_date, lang=None):
    """'2026-12-18' -> '18 December 2026'."""
    day = date.fromisoformat(iso_date)
    return f"{day.day} {t(f'format.month.{day.month}', lang)} {day.year}"
