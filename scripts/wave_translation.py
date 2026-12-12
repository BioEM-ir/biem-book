"""Translate the reviewed wave export while preserving inline markup and TeX."""
import re

from bs4 import BeautifulSoup, Comment, NavigableString, Tag


FRAGMENT = re.compile(r"\{(/?\d+)\}")
CONTAINERS = {
    "article", "aside", "button", "details", "div", "fieldset", "figcaption", "figure",
    "form", "h1", "h2", "h3", "h4", "header", "label", "legend", "li", "main", "ol", "p",
    "section", "summary", "table", "tbody", "td", "th", "tr", "ul",
}
OPAQUE = {"br", "code", "img", "input", "pre", "progress", "wbr"}
ATTRIBUTES = ("alt", "aria-label", "title", "placeholder")


def original_text(value):
    return re.sub(r"\s+", " ", str(value)).strip()


def opaque(element):
    return (element.name in OPAQUE or element.has_attr("data-translation-skip")
            or element.has_attr("data-display") and element.has_attr("data-tex")
            or element.get("lang") == "fa")


def preserve_only(element):
    return opaque(element) or element.name in {"script", "style", "output"}


def units(root):
    """Yield short text runs bounded by block tags and preserve markup between words."""
    for element in [root, *root.find_all(CONTAINERS)]:
        if any(preserve_only(tag) for tag in [element, *element.parents] if isinstance(tag, Tag)):
            continue
        run = []
        for node in element.contents:
            if isinstance(node, Tag) and (node.name in CONTAINERS or node.find(CONTAINERS)):
                if run:
                    yield element, run
                    run = []
            elif not isinstance(node, Comment):
                run.append(node)
        if run:
            yield element, run


def tokenize(nodes):
    elements = []

    def encode(children):
        pieces = []
        for child in children:
            if isinstance(child, NavigableString):
                pieces.append(str(child))
            elif isinstance(child, Tag):
                elements.append((child, preserve_only(child)))
                number = len(elements)
                pieces.append(f"{{{number}}}")
                if not elements[-1][1]:
                    pieces.append(encode(child.contents))
                    pieces.append(f"{{/{number}}}")
        return "".join(pieces)

    return original_text(encode(nodes)), elements


def catalog_keys(root):
    keys = {}
    for _, nodes in units(root):
        key, _ = tokenize(nodes)
        if re.search(r"[A-Za-z]{2}", key):
            keys.setdefault(key, None)
    for element in root.find_all(True):
        for attr in ATTRIBUTES:
            key = original_text(element.get(attr, ""))
            if re.search(r"[A-Za-z]{2}", key):
                keys.setdefault(key, None)
    return list(keys)


def translated_nodes(translated, elements, soup):
    root = soup.new_tag("span")
    parents = [(0, root)]
    used = set()
    position = 0
    for match in FRAGMENT.finditer(translated):
        parents[-1][1].append(NavigableString(translated[position:match.start()]))
        closing = match[1].startswith("/")
        number = int(match[1].lstrip("/"))
        if not 1 <= number <= len(elements):
            raise ValueError(f"Unknown inline element {number} in {translated!r}")
        element, unchanged = elements[number - 1]
        if closing:
            if parents[-1][0] != number:
                raise ValueError(f"Mismatched inline element {number} in {translated!r}")
            parents.pop()
        else:
            if number in used:
                raise ValueError(f"Repeated inline element {number} in {translated!r}")
            used.add(number)
            if unchanged:
                clone = BeautifulSoup(str(element), "html.parser").find()
            else:
                clone = soup.new_tag(element.name, attrs=element.attrs.copy())
            parents[-1][1].append(clone)
            if not unchanged:
                parents.append((number, clone))
        position = match.end()
    parents[-1][1].append(NavigableString(translated[position:]))
    if len(parents) != 1 or len(used) != len(elements):
        raise ValueError(f"Missing inline elements in {translated!r}")
    return list(root.contents)


def translate_lesson(root, translations, soup):
    for _, source in list(units(root)):
        text, elements = tokenize(source)
        if text not in translations:
            continue
        replacement = translated_nodes(translations[text], elements, soup)
        for item in replacement:
            source[0].insert_before(item)
        for item in source:
            item.extract()
    for element in root.find_all(True):
        for attr in ATTRIBUTES:
            key = original_text(element.get(attr, ""))
            if key in translations:
                element[attr] = translations[key]
