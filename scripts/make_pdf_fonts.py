"""Make the two small font files used in the PDF country profile, from the variable font of the application.

Run once, and again only if Inter-Variable.ttf changes: python scripts/make_pdf_fonts.py
A PDF needs one file per weight. Making them for each PDF would take about 20 seconds.
"""
from pathlib import Path

from fontTools import subset, ttLib
from fontTools.varLib import instancer

FONTS = Path(__file__).resolve().parent.parent / "static" / "fonts"
LETTERS = [*range(0x20, 0x250), *range(0x2010, 0x2070), 0x20AC, 0x2212]  # English, French, punctuation, minus sign
WEIGHTS = {"Regular": 400, "SemiBold": 650}


def main():
    for name, weight in WEIGHTS.items():
        font = ttLib.TTFont(FONTS / "Inter-Variable.ttf")
        for table in ("GSUB", "GPOS", "GDEF"):  # optional refinements that the PDF does not use
            if table in font:
                del font[table]
        font = instancer.instantiateVariableFont(font, {"wght": weight, "opsz": 14})
        options = subset.Options()
        options.name_IDs = ["*"]  # keep the copyright and the licence
        subsetter = subset.Subsetter(options)
        subsetter.populate(unicodes=LETTERS)
        subsetter.subset(font)
        font.save(FONTS / f"Inter-{name}-pdf.ttf")
        print(name, (FONTS / f"Inter-{name}-pdf.ttf").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
