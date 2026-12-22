"""Country names in the active language, and their alphabetical order without surprises from accents."""
import unicodedata

from dia.i18n.lookup import language


def country_names(reference):
    return dict(zip(reference["iso3"], reference[f"name_short_{language()}"], strict=True))


def alphabetical(name):
    """Sorting key: Egypte with its accent stays under E."""
    return "".join(c for c in unicodedata.normalize("NFKD", name) if not unicodedata.combining(c)).casefold()
