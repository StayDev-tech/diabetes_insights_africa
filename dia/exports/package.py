"""A download is one ZIP file: the table (CSV) and a text file that explains it, so that they stay together."""
import io
import zipfile

from dia import __version__, settings
from dia.i18n import t
from dia.i18n.format import full_date
from dia.i18n.lookup import using

EXPLAINED = ("iso3", "country", "m49_subregion", "sex", "year", "estimate_type", "age_group", "countries", "difference_points", "intervals_overlap", "lowest_iso3",
             "highest_iso3", "source", "m49_subregion_code", "m49_subregion_key", "name_source")


def zip_file(build, name, contents, manifest, lang):
    """`build` returns the table. `contents` says in words what the table holds."""
    table = build()
    day = tuple(int(part) for part in manifest["raw_files"][0]["download_date"].split("-"))
    file = io.BytesIO()
    with zipfile.ZipFile(file, "w", zipfile.ZIP_DEFLATED) as archive:
        for title, content in ((f"{name}.csv", table.to_csv(index=False, lineterminator="\r\n").encode("utf-8-sig")),  # the mark lets Excel read accents
                               (f"{name}_metadata.txt", documentation(manifest, lang, contents, table.columns).encode("utf-8-sig"))):
            info = zipfile.ZipInfo(title, (*day, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, content)
    return file.getvalue()


def documentation(manifest, lang, contents=None, columns=None):
    """Everything needed to understand and cite the data (docs/page_specifications.md, 8.3), as plain text."""
    with using(lang):
        parts = [("meta.contents", [contents])] if contents else []
        parts += [
            ("meta.source", [settings.NCD_RISC_CITATION, settings.NCD_RISC_ATTRIBUTION, f"{settings.NCD_RISC_TERMS} {t('meta.terms')}"]),
            ("meta.nature", [t("overview.meaning.text")]),
            ("meta.definitions", [t("meta.prevalence"), t("meta.treated"), t("estimate_type.help"), t("meta.interval")]),
            ("meta.columns", [f"{c}: {t(f'meta.column.{c}')}" for c in EXPLAINED if columns is None or c in columns]
             + [f"{pattern}: {t(key)}" for pattern, start, end, key in (("name_*", "name_", "", "meta.column.names"), ("*_pct", "", "_pct", "meta.column.pct"))
                if columns is None or any(c.startswith(start) and c.endswith(end) for c in columns)]),
            ("meta.conventions", [t("sexes.apart"), t("meta.missing"), t("meta.excel")]),
            ("meta.limits", [t("meta.limits.text"), t("common.disclaimer"), t("profile.south_sudan")]),
            ("meta.version", [t("common.footer.version", version=__version__),
                              t("meta.period"), *(f"{f['name']} ({full_date(f['download_date'])}), SHA-256: {f['sha256']}" for f in manifest["raw_files"]),
                              settings.NCD_RISC_DOWNLOAD_URL, settings.GITHUB_URL]),
        ]
        body = "\r\n\r\n".join("\r\n".join([t(title).upper(), *lines]) for title, lines in parts)
        return f"DIABETES INSIGHTS AFRICA (DIA)\r\n\r\n{body}\r\n"
