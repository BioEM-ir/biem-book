"""Build the Jupyter Book and apply the BioEM static reading shell."""
import argparse
from csv import DictReader
from functools import partial
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
from urllib.parse import urlsplit, urlunsplit

from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markupsafe import Markup

from published_lesson import ROUTE as IMPORTED_LESSON_ROUTE, install_lesson


ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "_build"
EXPORT = WORK / "html"
PUBLIC = WORK / "academy"
PRIMARY = (
    ("Learn", "#curriculum", "learn"),
    ("Atlas", "atlas/", "atlas"),
    ("Labs", "laboratories/", "laboratories"),
    ("Research", "research/", "research"),
)
RESOURCES = (
    ("Virtual laboratories", "laboratories/", "Browser-based experiments"),
    ("Notebooks", "notebooks/", "Companion computations"),
    ("Assessments", "assessments/", "Practice and feedback"),
    ("Glossary", "glossary/", "Course terminology"),
    ("Research & references", "research/", "Reading lists and sources"),
)
ATLAS = (
    ("Anatomy", "anatomy", "Organ structures", "art-anatomy"),
    ("Histology", "histology", "Tissue micrographs", "art-histology"),
    ("Molecules", "molecules", "Molecular structures", "art-molecules"),
)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def route_for(slug):
    parts = slug.split(".")
    return "".join(f"{part}/" for part in parts if part != "index")


def site_url(base, path):
    return f"{base}/{path}"


def reset_output(path):
    if path.resolve() != path or path.parent.resolve() != WORK or path.name not in {"html", "academy"}:
        raise ValueError(f"Unexpected output path: {path}")
    if path.exists():
        shutil.rmtree(path)


def load_pages(project):
    chapters, pages, lessons = [], [], []
    for row in [{"slug": project["index"], "title": project["title"], "level": 1}, *project["pages"]]:
        route = route_for(row["slug"])
        page = {
            "slug": row["slug"], "route": route, "title": row["title"],
            "description": row.get("description", ""), "breadcrumb": row["title"],
            "kind": "resource", "group": route.rstrip("/"), "status": "",
            "chapter": None, "previous": None, "next": None, "downloads": [],
            "scripts": [], "asset_credit": "",
        }
        if not route:
            page.update(kind="home", group="learn", description=project["description"])
        elif route.startswith("chapters/") and row["level"] == 1:
            number = len(chapters) + 1
            page.update(kind="chapter", group="learn", number=number, chapter=number, lessons=[])
            chapters.append(page)
        elif route.startswith("chapters/"):
            chapter = chapters[-1]
            if not route.startswith(chapter["route"]):
                raise ValueError(f"Lesson {route} is outside chapter {chapter['route']}")
            tags = set(row.get("tags", [])) & {"planned", "published"}
            if len(tags) != 1:
                raise ValueError(f"Specify one curriculum status for {route}")
            lesson_number = f"{chapter['number']}.{len(chapter['lessons']) + 1}"
            page.update(kind="lesson", group="learn", status=tags.pop(), parent=chapter,
                        chapter=chapter["number"], number=lesson_number, lesson_number=lesson_number)
            chapter["lessons"].append(page)
            lessons.append(page)
        elif route == "credits/":
            page.update(kind="credits")
        elif route == "development-demo/":
            page.update(kind="demo", status="demo")
        pages.append(page)

    for chapter in chapters:
        chapter["planned_count"] = sum(lesson["status"] == "planned" for lesson in chapter["lessons"])
        chapter["published_count"] = len(chapter["lessons"]) - chapter["planned_count"]
        chapter["next"] = next(iter(chapter["lessons"]), None)
    for position, lesson in enumerate(lessons):
        lesson["previous"] = lessons[position - 1] if position else lesson["parent"]
        lesson["next"] = next(iter(lessons[position + 1:position + 2]), None)
    return pages, chapters, lessons


def make_environment():
    return Environment(
        loader=FileSystemLoader(ROOT / "theme" / "templates"),
        autoescape=select_autoescape(("html",)),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )


def copy_approved_images(static, url):
    assets = ROOT / "assets"
    images = {}
    with (assets / "image-provenance.csv").open(newline="", encoding="utf-8") as manifest:
        for row in DictReader(manifest):
            if row["status"] not in {"licensed", "original_approved"}:
                continue
            slot = row["slot"]
            path = (ROOT / row["file"]).resolve()
            source = urlsplit(row["original_url"])
            required = ("author", "attribution", "alt_text")
            missing_license = row["status"] == "licensed" and (
                source.scheme != "https" or not source.netloc or not row["license"].strip()
            )
            if (not re.fullmatch(r"[a-z0-9-]+", slot) or slot in images or
                not path.is_relative_to(assets) or path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp", ".avif", ".svg"} or
                missing_license or not all(row[key].strip() for key in required)):
                raise ValueError(f"Incomplete or invalid image rights record for {slot}")
            target = static / "images" / f"{slot}{path.suffix.lower()}"
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(path, target)
            images[slot] = {**row, "src": url(f"_bioem/images/{target.name}")}
    return images


def copy_generated_assets(soup, url, routes, base):
    """Retain local publication assets without shipping the unused React runtime."""
    for tag in soup.select("[href], [src], [poster], [srcset]"):
        for attribute in ("href", "src", "poster", "srcset"):
            value = tag.get(attribute)
            if not value:
                continue
            candidates = [candidate.strip().split(maxsplit=1) for candidate in value.split(",")] if attribute == "srcset" else [[value]]
            for tokens in candidates:
                if not tokens:
                    continue
                parts = urlsplit(tokens[0])
                if parts.scheme or parts.netloc or not parts.path.startswith(f"{base}/"):
                    continue
                relative = parts.path[len(base) + 1:]
                if relative.startswith("build/") and ".." not in PurePosixPath(relative).parts:
                    destination = PUBLIC / relative
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    if not destination.exists():
                        shutil.copyfile(EXPORT / relative, destination)
                elif attribute == "href":
                    route = f"{relative.rstrip('/')}/"
                    if route in routes:
                        tokens[0] = urlunsplit(("", "", url(route), parts.query, parts.fragment))
            tag[attribute] = ", ".join(" ".join(tokens) for tokens in candidates)


def extract_article(page, base, url, route_set, templates):
    rendered = BeautifulSoup((EXPORT / page["route"] / "index.html").read_text(encoding="utf-8"), "html.parser")
    marker = rendered.select_one("article #skip-to-article")
    if marker is None:
        raise ValueError(f"Pinned MyST theme article marker missing for {page['route']}")
    fragment = BeautifulSoup("", "html.parser")
    for item in marker.find_next_siblings():
        if "myst-footer-links" in item.get("class", []):
            break
        fragment.append(item.extract())
    for item in fragment.select(".myst-backmatter-parts:empty, .myst-article-footer:empty"):
        item.decompose()

    if page["kind"] == "demo":
        for anchor, name in (("try-the-model", "wave"), ("check-your-understanding", "assessment")):
            heading = fragment.find(id=anchor)
            if heading is None:
                raise ValueError(f"Demo widget heading missing: {anchor}")
            component = templates.get_template(f"{name}.html").render()
            heading.insert_after(BeautifulSoup(component, "html.parser"))
    for table in fragment.select("table"):
        wrapper = fragment.new_tag("div", attrs={"class": "table-scroll", "tabindex": "0", "role": "region", "aria-label": "Scrollable data table"})
        table.wrap(wrapper)
    for equation in fragment.select(".katex-display"):
        equation["tabindex"] = "0"
        equation["role"] = "group"
        equation["aria-label"] = "Displayed equation"
    for figure in fragment.select("figure img"):
        figure["loading"] = "lazy"
        figure["decoding"] = "async"
    for anchor in fragment.select("a[aria-label='Link to this Section']"):
        anchor["class"] = ["heading-anchor"]
    for anchor in fragment.select("a[aria-label='Link to this figure']"):
        del anchor["aria-label"]
        anchor["class"] = ["figure-number"]
    for anchor in fragment.select("a[aria-label='Link to this Equation']"):
        anchor.parent.parent["class"].append("display-equation")
    for bibliography in fragment.select(".myst-bibliography-header"):
        bibliography.name = "h2"
        bibliography.find("a")["class"] = ["heading-anchor"]
    for aside in fragment.select("aside.myst-admonition"):
        aside["class"].append("admonition")

    if page["status"] == "published":
        metadata = load_json(EXPORT / f"{page['slug']}.json")["frontmatter"]
        labels = {"md": "Download source", "ipynb": "Download notebook", "pdf": "Download PDF"}
        for export in metadata.get("exports", []):
            if export["format"] in labels and export.get("url"):
                anchor = fragment.new_tag("a", href=export["url"])
                fragment.append(anchor)
                copy_generated_assets(anchor.parent, url, route_set, base)
                anchor.extract()
                page["downloads"].append((labels[export["format"]], anchor["href"]))

    copy_generated_assets(fragment, url, route_set, base)
    headings = fragment.select("h2[id], h3[id], .myst-bibliography h2")
    outline = []
    for heading in headings:
        anchor = heading.get("id") or heading.find_parent("section")["id"]
        label = heading.select_one(".heading-text")
        if label:
            title = label.get_text(" ", strip=True)
        else:
            title = " ".join(text for text in heading.stripped_strings if text != "¶")
        outline.append((anchor, title, int(heading.name[1])))
    if page["kind"] == "chapter":
        outline.append(("chapter-lessons", "Lessons", 2))
    styles = [url("_bioem/katex/katex.min.css")] if fragment.select_one(".katex") else []
    if page["kind"] == "demo":
        styles.append(url("_bioem/demo/demo.css"))
    search_text = " ".join(fragment.stripped_strings)
    page.update(html=Markup(fragment.decode()), outline=outline)
    return styles, search_text


def build_shell(base, repository):
    templates = make_environment()
    project, = load_json(EXPORT / "config.json")["projects"]
    pages, chapters, lessons = load_pages(project)
    route_set = {page["route"] for page in pages}
    published = [{"route": lesson["route"], "title": lesson["title"]} for lesson in lessons if lesson["status"] == "published"]
    url = partial(site_url, base)
    reset_output(PUBLIC)
    static = PUBLIC / "_bioem"
    shutil.copytree(ROOT / "theme" / "static", static)
    shutil.copytree(ROOT / "widgets", static / "demo", ignore=shutil.ignore_patterns("*.test.mjs"))
    for name in ("development-demo.md", "references.bib"):
        shutil.copyfile(ROOT / name, static / "demo" / name)
    shutil.copyfile(ROOT / "assets" / "image-provenance.csv", static / "image-provenance.csv")
    images = copy_approved_images(static, url)
    search = []

    for page in pages:
        if page["route"] == IMPORTED_LESSON_ROUTE and page["status"] == "published":
            lesson = install_lesson(ROOT, static, url)
            styles, prose = lesson.pop("styles"), lesson.pop("search")
            page.update(lesson)
        else:
            styles, prose = extract_article(page, base, url, route_set, templates)
        template = templates.get_template("home.html" if page["kind"] == "home" else "page.html")
        content = template.render(
            page=page, chapters=chapters, url=url, styles=styles, repository=repository,
            description=project["description"], primary=PRIMARY, resources=RESOURCES, atlas=ATLAS, images=images,
            planned_count=sum(chapter["planned_count"] for chapter in chapters), published=published,
        )
        destination = PUBLIC / page["route"] / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")
        if page["kind"] != "demo":
            status = f"Lesson {page['number']} · {page['status'].capitalize()}" if page["kind"] == "lesson" else page["description"]
            search.append({"title": page["title"], "route": url(page["route"]),
                           "description": status, "text": prose})
    (static / "search.json").write_text(json.dumps(search, ensure_ascii=False), encoding="utf-8")
    (static / "progress.json").write_text(json.dumps(
        [{"route": row["route"], "url": url(row["route"])} for row in published]
    ), encoding="utf-8")
    (PUBLIC / ".nojekyll").touch()
    print(f"BioEM Academy assembled {len(pages)} pages at {PUBLIC} (base {base or '/'})", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default=os.environ.get("BASE_URL", ""), help="Empty for root, /project for a Pages project")
    args = parser.parse_args()
    base = args.base_url.rstrip("/")
    if base and (not re.fullmatch(r"(?:/[\w.-]+)+", base, re.ASCII) or set(base.split("/")) & {".", ".."}):
        parser.error("--base-url must be a URL path such as /biem-book")
    env = dict(os.environ, BASE_URL=base)
    if os.name == "nt":
        env["PATH"] = os.pathsep.join((str(Path(os.environ["SystemRoot"]) / "System32"), env["PATH"]))
    reset_output(EXPORT)
    subprocess.run([sys.executable, "-m", "jupyter_book", "build", "--html", "--strict"],
                   cwd=ROOT, env=env, check=True)
    github_repo = env.get("GITHUB_REPOSITORY")
    repository = f"https://github.com/{github_repo}" if github_repo else None
    build_shell(base, repository)


if __name__ == "__main__":
    main()
