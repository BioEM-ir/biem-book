"""Apply a Persian translation catalog to an assembled lesson without changing its markup."""
import json

from wave_translation import catalog_keys, original_text, translate_lesson


def load_persian_catalog(source):
    return json.loads((source / "reading-fa.json").read_text(encoding="utf-8"))


def translated(value, catalog):
    return catalog.get(original_text(value), value)


def translated_data(value, catalog):
    """Match display strings while preserving the original data structure."""
    if isinstance(value, str):
        if value.startswith("#### **") and value.endswith("**"):
            return f"#### **{translated(value[7:-2], catalog)}**"
        return translated(value, catalog)
    if isinstance(value, list):
        return [translated_data(item, catalog) for item in value]
    if isinstance(value, dict):
        return {key: translated_data(item, catalog) for key, item in value.items()}
    return value


def protected(reader):
    # Keep TeX accessibility markup, deposited-data credits, and source snapshots intact.
    return reader.select(".katex, svg, .source-reference strong, pre, code, .heading-anchor")


def reading_keys(reader):
    protected_nodes = protected(reader)
    for node in protected_nodes:
        node["data-translation-skip"] = ""
    try:
        return catalog_keys(reader)
    finally:
        for node in protected_nodes:
            del node["data-translation-skip"]


def localize_reader(soup, reader, page, catalog):
    protected_nodes = protected(reader)
    for node in protected_nodes:
        node["data-translation-skip"] = ""
    translate_lesson(reader, catalog, soup)
    for node in reader.select("[data-translation-skip]"):
        del node["data-translation-skip"]
    for node in reader.select('article[lang="en"], p[lang="en"]:not(.source-reference p), .membrane-simulation[lang="en"]'):
        node["lang"] = "fa"
        node["dir"] = "rtl"

    def heading_title(anchor, original):
        heading = reader.find(id=anchor)
        if heading:
            label = heading.select_one(".heading-text")
            if label:
                return label.get_text(" ", strip=True)
            return " ".join(text for text in heading.stripped_strings if text != "¶")
        return translated(original, catalog)

    page["outline"] = [(anchor, heading_title(anchor, label), level)
                       for anchor, label, level in page["outline"]]
