"""The rules of docs/methodology.md that produce a number or a comparison."""
from dia.methods.classes import CLASS_STEP, map_class
from dia.methods.estimates import MethodError, all_over_time, by_age, by_country, one, overlap, over_time
from dia.methods.pairs import difference, pair
from dia.methods.summaries import Summary, higher, median_by_year, summarise

__all__ = ["CLASS_STEP", "MethodError", "Summary", "all_over_time", "by_age", "by_country", "difference", "higher", "map_class",
           "median_by_year", "one", "over_time", "overlap", "pair", "summarise"]
