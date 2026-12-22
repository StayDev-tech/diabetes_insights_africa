"""Generated sentences. They describe the published intervals and never draw a statistical conclusion
(docs/methodology.md, section 7.5)."""
from dia.i18n.format import change, percent, with_interval
from dia.i18n.lookup import t
from dia.methods import overlap


def _intervals(first, second):
    return t("intervals.overlap") if overlap(first, second) else t("intervals.apart")


def change_sentence(sex, start_year, start, end_year, end):
    """Two years of one country and one sex."""
    direction = "higher" if end.value > start.value else "lower" if end.value < start.value else "same"
    return " ".join((
        t(f"change.{direction}", sex=t(f"common.sex.{sex}"), start_year=start_year, end_year=end_year,
          start=with_interval(*start), end=with_interval(*end), change=change(start.value, end.value)),
        _intervals(start, end)))


def highest_and_lowest(sex, year, estimates, names):
    """Highest and lowest of the compared countries. `estimates` maps ISO3 codes to estimates."""
    ordered = sorted(estimates, key=lambda iso3: estimates[iso3].value)
    low, high = ordered[0], ordered[-1]
    values = {"sex": t(f"common.sex.{sex}"), "year": year, "high": names[high], "low": names[low]}
    if percent(estimates[high].value) == percent(estimates[low].value):
        return t("compare.same", value=percent(estimates[high].value), **values)
    return " ".join((t("compare.higher", high_value=percent(estimates[high].value), low_value=percent(estimates[low].value), **values),
                     _intervals(estimates[high], estimates[low])))
