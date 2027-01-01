"""Validate generated routes, references, downloads, images and stylesheet assets."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import unquote, urljoin, urlsplit

from bs4 import BeautifulSoup


PUBLIC = Path(__file__).resolve().parents[1] / "_build" / "academy"
PERSIAN_BIOLOGY = {
    "mitochondria": ("زندگی به‌عنوان فرایندی وابسته به انرژی", 21, 95),
    "membranes-pumps-channels": ("معماری مولکولی غشاهای زیستی", 19, 64),
    "magnetic-field-effects": ("منشأ زیستی خواص مغناطیسی", 18, 55),
}


def main(base):
    def path_for(path):
        assert path.startswith(f"{base}/"), f"URL outside {base or '/'}: {path}"
        target = PUBLIC / unquote(path[len(base) + 1:])
        assert target.resolve().is_relative_to(PUBLIC), f"URL escapes publication: {path}"
        return target / "index.html" if target.is_dir() else target

    files = sorted(PUBLIC.rglob("index.html"))
    assert files and (PUBLIC / ".nojekyll").is_file()
    pages = {file: BeautifulSoup(file.read_text(encoding="utf-8"), "html.parser") for file in files}
    counts = Counter()
    checks = 0

    def check_link(origin, value):
        url = urlsplit(urljoin(origin, value))
        if url.scheme or url.netloc:
            return 0
        target = path_for(url.path)
        assert target.is_file(), f"{origin}: missing {value}"
        if url.fragment and target in pages:
            assert pages[target].find(id=unquote(url.fragment)), f"{origin}: missing anchor {value}"
        return 1

    for file, page in pages.items():
        relative = file.parent.relative_to(PUBLIC).as_posix()
        origin = f"{base}/" if relative == "." else f"{base}/{relative}/"
        kind, state = page.body["data-kind"], page.body["data-status"]
        lang = page.html["lang"]
        assert page.html["dir"] == ("rtl" if lang == "fa" else "ltr")
        if relative == ".":
            assert lang == "fa" and page.html["data-theme"] == "light"
        counts[kind] += 1
        assert len(page.select("h1")) == 1, file
        ids = [tag["id"] for tag in page.select("[id]")]
        assert len(ids) == len(set(ids)), f"{file}: duplicate ids"
        for tag in page.select("[href], [src], [poster], [data-index]"):
            for name in ("href", "src", "poster", "data-index"):
                if tag.get(name):
                    checks += check_link(origin, tag[name])
        for image in page.select("img"):
            assert image.has_attr("alt") and image.get("src"), file
        if relative.startswith("fa/chapters/biology/") and file.parent.name in PERSIAN_BIOLOGY:
            heading, labs, images = PERSIAN_BIOLOGY[file.parent.name]
            translated = page.select_one('.membrane-lesson article[lang="fa"][dir="rtl"]')
            assert translated and heading in translated.get_text(" ", strip=True), file
            assert len(page.select('.membrane-lesson [id^="virtual-lab-"]')) == labs, file
            assert len(page.select(".membrane-lesson .linked-figure img[src]")) == images, file
            assert not page.select(".membrane-lesson svg.link-icon"), file
            for paragraph in translated.select("p"):
                if not paragraph.find_parent(["figure", "details"]):
                    prose = paragraph.get_text(" ", strip=True)
                    english_words = re.findall(r"\b[A-Za-z]{2,}\b", prose)
                    assert re.search(r"[\u0621-\u06d3]", prose) or len(english_words) < 8, (file, prose)
        if kind == "lesson" and state == "planned":
            counts["planned"] += 1
            pending = "محتوای آن در انتظار تأیید است" if lang == "fa" else "awaiting approved content"
            assert pending in page.select_one("article").get_text(" ", strip=True)
            assert not page.select_one("[data-mark-read]")
        if kind != "demo":
            assert not any("development-demo" in a.get("href", "") for a in page.select("a[href]")), file
        if kind == "demo":
            assert page.select_one("meta[name=robots]")["content"].startswith("noindex")
            assert page.select_one(".katex math") and page.select_one("figcaption")
            assert page.select_one(".myst-bibliography") and page.select_one("table")
            assert page.select_one("[data-wave]") and page.select_one("[data-assessment]")

    for file in PUBLIC.rglob("*.css"):
        origin = f"{base}/{file.relative_to(PUBLIC).as_posix()}"
        css = file.read_text(encoding="utf-8")
        for value in re.findall(r"url\(\s*['\"]?([^)'\"]+)", css):
            checks += check_link(origin, value.strip())

    for lang, suffix in (("en", ""), ("fa", "-fa")):
        index = json.loads((PUBLIC / "_bioem" / f"search{suffix}.json").read_text(encoding="utf-8"))
        language_pages = [page for page in pages.values() if page.html["lang"] == lang and page.body["data-kind"] != "demo"]
        assert len(index) == len(language_pages)
        for row in index:
            assert "development-demo" not in row["route"]
            checks += check_link(f"{base}/", row["route"])
    link_count = sum(len(page.select(".lesson-list li")) for page in pages.values())
    assert link_count == counts["lesson"]
    print(f"{len(pages)} routes, {counts['chapter']} chapters, {counts['planned']} planned lessons, {checks} local links/assets checked.")
    if counts["planned"] == counts["lesson"]:
        assert (counts["chapter"], counts["lesson"], counts["demo"]) == (8, 54, 2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="")
    main(parser.parse_args().base_url.rstrip("/"))
