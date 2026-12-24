"""Check the translation files. Run from the repository root:  python scripts/check_translations.py

For each released language: same keys as English, same placeholders, no empty text, no HTML, no
forbidden scientific wording, and every key used in the code exists.
"""
import json
import re
import string
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from dia import settings  # noqa: E402  (needs the line above when run as a script)

# docs/i18n_guidelines.md, section 6.4, and docs/methodology.md, 7.5: wording that DIA must never use.
FORBIDDEN = {
    "en": r"\bsignifican\w*|\bstatistically\b|\bclearly\b|\bproven\b|risk of an individual|african prevalence|\bcurrent(ly)?\b|\btoday\b",
    "fr": r"\bsignificati\w*|\bstatistiquement\b|\bclairement\b|\bprouvé\w*|risque individuel|prévalence africaine|\bactuel\w*|aujourd'hui",
    "ar": r"دال إحصائي|خطر فردي|معدل الانتشار في أفريقيا",
}


def placeholders(text):
    return sorted(name for _, name, _, _ in string.Formatter().parse(text) if name is not None)


def problems_in(lang, texts, source):
    found = [f"{lang}: missing key {key}" for key in source.keys() - texts.keys()]
    found += [f"{lang}: extra key {key}" for key in texts.keys() - source.keys()]
    for key, text in texts.items():
        if not text.strip():
            found.append(f"{lang}: empty text {key}")
        if key in source and placeholders(text) != placeholders(source[key]):
            found.append(f"{lang}: different placeholders in {key}")
        if re.search(r"<[a-zA-Z/]", text):
            found.append(f"{lang}: HTML in {key}")
        if match := re.search(FORBIDDEN[lang], text, re.IGNORECASE):
            found.append(f"{lang}: forbidden wording '{match[0]}' in {key}")
    return found


def unknown_keys(source):
    """Keys written in full in the code but absent from en.json."""
    files = [ROOT / "streamlit_app.py", *(ROOT / "app_pages").glob("*.py"), *(ROOT / "dia").rglob("*.py")]
    used = {key for file in files for key in re.findall(r'\bt\("([a-z_.0-9]+)"', file.read_text(encoding="utf-8"))}
    return [f"code: unknown key {key}" for key in used - source.keys()]


def check():
    texts = {lang: json.loads((settings.TRANSLATIONS_DIR / f"{lang}.json").read_text(encoding="utf-8"))
             for lang in settings.RELEASED_LANGUAGES}
    found = unknown_keys(texts["en"])
    for lang in texts:
        found += problems_in(lang, texts[lang], texts["en"])
        for file in [*(settings.TRANSLATIONS_DIR / "content" / lang).glob("*.md"), *([ROOT / "README.md"] if lang == "en" else [])]:
            if match := re.search(FORBIDDEN[lang], file.read_text(encoding="utf-8"), re.IGNORECASE):
                found.append(f"{lang}: forbidden wording '{match[0]}' in {file.name}")
    return sorted(found)


if __name__ == "__main__":
    problems = check()
    print("\n".join(problems) or "Translations: no problem found.")
    sys.exit(bool(problems))
