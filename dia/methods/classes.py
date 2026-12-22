"""Colour classes of the map, chosen with the procedure of docs/ux_ui_guidelines.md, 14.2.

Over all years, both sexes and both estimate types, the 54 countries range from 2.4 to 29.6% for
prevalence and from 4.3 to 58.3% for treatment. These are the smallest round steps that cover them.

Six classes of equal width, the same for every year, both sexes and both estimate types, so that two
maps of one indicator can always be compared. Each class includes its lower bound, not its upper bound.
"""
N_CLASSES = 6
CLASS_STEP = {"prevalence": 5, "treated": 10}  # percentage points: 0 to 30%, and 0 to 60%


def map_class(value, indicator):
    """Class of a proportion, from 0 (lowest) to 5 (highest)."""
    position = int(value * 100 // CLASS_STEP[indicator])
    if not 0 <= position < N_CLASSES:
        raise ValueError(f"{value} is outside the map classes of {indicator}")
    return position
