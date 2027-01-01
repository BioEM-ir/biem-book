"""Check the real export in a browser at desktop, tablet and phone sizes."""
import argparse
import base64
from hashlib import sha512
import io
import os
from pathlib import Path
import sys
import tarfile
from threading import Thread
from urllib.request import urlopen

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from serve import create_server


AXE_VERSION = "4.14.1"
AXE_SHA512 = "FHfa+lmNjQZfJz1q8wKqIDwC6DExcHt/pkjNQb09a3NPjCKg2rhu5qb2S4r76ASyFNNtuFooJpZe37OgudVGtQ=="
CHAPTER = "chapters/electromagnetics/"
LESSON = "chapters/bioelectromagnetics/fields-and-living-systems/"
DEMO = "development-demo/"


def axe_script():
    path = ROOT / "_build" / f"axe-{AXE_VERSION}.js"
    if not path.exists():
        with urlopen(f"https://registry.npmjs.org/axe-core/-/axe-core-{AXE_VERSION}.tgz", timeout=40) as response:
            archive = response.read()
        if sha512(archive).digest() != base64.b64decode(AXE_SHA512):
            raise ValueError("Unexpected axe-core archive checksum")
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as package:
            path.write_bytes(package.extractfile("package/axe.min.js").read())
    return path


def audit(page, label, axe):
    page.add_script_tag(path=axe)
    violations = page.evaluate("""async () => {
        const {violations} = await axe.run({runOnly: {
            type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']
        }});
        return violations.map(item => [item.id, item.nodes.map(node => node.target)]);
    }""")
    assert not violations, f"{label}: {violations}"


def no_overflow(page):
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), page.url


def ready(page):
    expect(page.locator("html")).to_have_attribute("data-enhanced", "")
    page.evaluate("document.fonts.ready")
    no_overflow(page)


def goto(page, location):
    response = page.goto(location)
    assert response and response.ok, location
    ready(page)


def capture(page, args, name, full=False):
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=args.screenshots / f"{name}.png", full_page=full)


def desktop(browser, origin, args, axe):
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, color_scheme="light")
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    page.on("response", lambda response: errors.append(f"{response.status}: {response.url}") if response.status >= 400 else None)
    goto(page, f"{origin}en/")
    expect(page.get_by_role("heading", level=1)).to_have_text("Understand life through physics.")
    expect(page.locator(".chapter-card")).to_have_count(4)
    banner = page.get_by_role("img", name="Illustrative cutaway", exact=False)
    expect(banner).to_be_visible()
    assert banner.evaluate("image => image.decode().then(() => image.naturalWidth >= 1200)")
    expect(page.locator(".hero-slot .slot-caption")).to_contain_text("Illustrative cell cutaway")
    field = page.locator("#hero-external-field")
    toggle = page.get_by_role("button", name="External electric field")
    expect(field).to_be_hidden()
    banner.hover()
    page.mouse.wheel(0, 60)
    expect(field).to_be_visible()
    expect(toggle).to_have_attribute("aria-pressed", "true")
    toggle.click()
    expect(field).to_be_hidden()
    page.reload()
    ready(page)
    assert page.evaluate("""() => ['Inter Variable', 'BioEM Roman'].every(
        family => [...document.fonts].some(face => face.family.replaceAll('"', '') === family && face.status === 'loaded')
    )""")
    audit(page, "homepage light", axe)
    capture(page, args, "home-desktop", full=True)
    page.keyboard.press("Tab")
    expect(page.get_by_role("link", name="Skip to content")).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("main")).to_be_focused()

    page.keyboard.press("/")
    expect(page.get_by_role("dialog")).to_be_visible()
    query = page.get_by_role("searchbox")
    expect(query).to_be_focused()
    query.fill("connecting fields and living systems")
    match = page.get_by_role("link", name="Connecting fields and living systems Lesson 3.1 · Planned", exact=True)
    expect(match).to_be_visible()
    audit(page, "search dialog", axe)
    page.keyboard.press("ArrowDown")
    expect(match).to_be_focused()
    page.keyboard.press("Enter")
    expect(page).to_have_url(f"{origin}{LESSON}")
    expect(page.get_by_role("heading", level=1)).to_have_text("Connecting fields and living systems")
    expect(page.locator("article")).to_contain_text("awaiting approved content")
    expect(page.locator("[data-mark-read]")).to_have_count(0)
    page.reload()
    ready(page)
    expect(page.locator(".pagination a")).to_have_count(2)
    goto(page, f"{origin}{CHAPTER}")
    expect(page.locator(".lesson-list li")).to_have_count(9)
    capture(page, args, "chapter-overview", full=True)

    goto(page, f"{origin}{DEMO}")
    course = page.get_by_role("button", name="Course", exact=True)
    outline = page.get_by_role("button", name="On this page", exact=True)
    selector = page.get_by_label("Reading mode")
    article = page.locator("main")
    expect(course).to_have_attribute("aria-expanded", "true")
    expect(outline).to_have_attribute("aria-expanded", "true")
    full_width = article.bounding_box()["width"]
    course.click()
    expect(course).to_have_attribute("aria-expanded", "false")
    expect(outline).to_have_attribute("aria-expanded", "true")
    assert article.bounding_box()["width"] > full_width
    page.reload()
    ready(page)
    expect(course).to_have_attribute("aria-expanded", "false")
    outline.click()
    expect(course).to_have_attribute("aria-expanded", "false")
    expect(outline).to_have_attribute("aria-expanded", "false")
    course.click()
    expect(course).to_have_attribute("aria-expanded", "true")
    expect(outline).to_have_attribute("aria-expanded", "false")
    outline.click()
    for mode in ("focus", "lab", "lecture", "standard"):
        selector.select_option(mode)
        expect(page.locator("html")).to_have_attribute("data-mode", mode)
        expect(course).to_have_attribute("aria-expanded", "true" if mode == "standard" else "false")
        expect(outline).to_have_attribute("aria-expanded", "true" if mode in ("standard", "lecture") else "false")
        expect(page.get_by_role("heading", name="Check your understanding")).to_be_visible()
        no_overflow(page)
    assert page.evaluate("!!document.querySelector('.katex math') && getComputedStyle(document.querySelector('.katex')).fontFamily.includes('KaTeX')")
    expect(page.get_by_text("Original schematic of one spatial cycle", exact=False)).to_be_visible()
    expect(page.get_by_role("link", name="Download source")).to_be_visible()
    expect(page.get_by_role("link", name="Download BibTeX")).to_be_visible()
    expect(page.get_by_role("button", name="Print / save PDF")).to_be_visible()
    audit(page, "development demo light", axe)
    capture(page, args, "lesson-demo-desktop", full=True)

    page.get_by_role("navigation", name="Page outline").get_by_role("link", name="Check your understanding").click()
    expect(page).to_have_url(f"{origin}{DEMO}#check-your-understanding")
    expect(page.get_by_role("heading", name="Check your understanding")).to_be_focused()
    expect(page.locator(".outline-panel a[aria-current]")).to_have_attribute("href", "#check-your-understanding")
    selector.select_option("lab")
    frequency = page.locator("#wave-frequency")
    frequency.focus()
    frequency.press("ArrowRight")
    expect(page.locator("[data-metric=wavelength]")).to_have_text("0.909 m")
    expect(page.locator("[data-metric=angularFrequency]")).to_have_text("6.912 rad/s")
    page.get_by_role("button", name="Reset model").click()
    expect(page.locator("[data-metric=wavelength]")).to_have_text("1.000 m")
    page.get_by_role("radio", name="It doubles.").check()
    page.get_by_role("button", name="Check answer").click()
    expect(page.locator("[data-feedback]")).to_contain_text("Try again")
    page.get_by_role("radio", name="It halves.").check()
    page.get_by_role("button", name="Check answer").click()
    expect(page.locator("[data-feedback]")).to_contain_text("Correct")
    page.get_by_text("Show hint", exact=True).click()
    expect(page.get_by_text("Use wavelength", exact=False)).to_be_visible()
    assert page.evaluate("!localStorage.getItem('bioem.reading.v1')")

    page.get_by_role("button", name="Dark theme").click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    page.reload()
    ready(page)
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(selector).to_have_value("lab")
    audit(page, "development demo dark", axe)
    page.get_by_role("heading", name="Try the model").scroll_into_view_if_needed()
    capture(page, args, "lab-demo-dark")
    goto(page, f"{origin}en/")
    audit(page, "homepage dark", axe)
    capture(page, args, "home-dark")
    assert not errors, errors
    page.close()


def compact(browser, origin, args, axe, width, height, label):
    page = browser.new_page(viewport={"width": width, "height": height}, color_scheme="light")
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    goto(page, f"{origin}en/")
    capture(page, args, f"home-{label}", full=label == "phone")
    page.get_by_role("link", name="Histology", exact=False).first.click()
    expect(page).to_have_url(f"{origin}atlas/#histology")
    ready(page)
    capture(page, args, f"atlas-{label}")
    goto(page, f"{origin}{DEMO}")
    course = page.get_by_role("button", name="Course", exact=True)
    outline = page.get_by_role("button", name="On this page", exact=True)
    expect(course).to_have_attribute("aria-expanded", "false")
    course.click()
    drawer = page.get_by_role("dialog", name="Course sidebar")
    expect(drawer).to_be_visible()
    close = drawer.get_by_role("button", name="Close course navigation")
    expect(close).to_be_focused()
    page.keyboard.press("Shift+Tab")
    expect(drawer.get_by_text("Interactions between waves and living systems", exact=False)).to_be_focused()
    page.keyboard.press("Escape")
    expect(course).to_be_focused()
    outline.click()
    page.get_by_role("dialog", name="Page outline sidebar").get_by_role("link", name="Try the model").click()
    expect(page).to_have_url(f"{origin}{DEMO}#try-the-model")
    expect(page.get_by_role("heading", name="Try the model")).to_be_focused()
    expect(outline).to_have_attribute("aria-expanded", "false")
    page.get_by_label("Reading mode").select_option("lab")
    no_overflow(page)
    if label == "phone":
        audit(page, "phone demo", axe)
        capture(page, args, "lesson-demo-phone", full=True)
    assert not errors, errors
    page.close()


def main(args):
    with create_server(args.base_url.rstrip("/"), quiet=True) as server:
        background = Thread(target=server.serve_forever, daemon=True)
        background.start()
        origin = f"http://127.0.0.1:{server.server_port}{args.base_url.rstrip('/')}/"
        axe = axe_script()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=args.browser or os.environ.get("BIOEM_BROWSER"))
                desktop(browser, origin, args, axe)
                compact(browser, origin, args, axe, 768, 1024, "tablet")
                compact(browser, origin, args, axe, 390, 844, "phone")
                compact(browser, origin, args, axe, 320, 740, "small-phone")
                browser.close()
        finally:
            server.shutdown()
    print("Browser smoke passed at 1440, 768, 390 and 320 px, including axe WCAG AA checks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="")
    parser.add_argument("--browser", help="Path to installed Chromium or Edge")
    parser.add_argument("--screenshots", type=Path)
    main(parser.parse_args())
