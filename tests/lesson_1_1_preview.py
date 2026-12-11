"""Check the unpublished lesson against its original HTML export."""
from argparse import ArgumentParser
import os
from pathlib import Path
import sys
from threading import Thread

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from preview_lesson import OUTPUT, ROUTE
from serve import PUBLIC
from serve import create_server


def lesson_content(page):
    return page.locator("#lesson").evaluate("""root => {
        const copy = root.cloneNode(true);
        const images = [...copy.querySelectorAll('img:not([data-supplement]), a[data-original-image]')]
            .map(item => item.getAttribute('src') || item.getAttribute('href'));
        for (const file of copy.querySelectorAll('a[data-original-image]')) {
            if (file.previousSibling?.nodeType === Node.TEXT_NODE) {
                file.previousSibling.textContent = file.previousSibling.textContent.replace(/ · $/, '');
            }
            file.remove();
        }
        for (const extra of copy.querySelectorAll('.pilot-visual-credit, img[data-supplement], .lesson-equation-number, .lecture-callout-label')) extra.remove();
        for (const math of copy.querySelectorAll('.tex')) math.textContent = math.dataset.tex;
        const clean = text => text.replace(/\\s+/g, ' ').trim();
        return {
            visibleText: [...copy.children].map(element => clean(element.textContent)),
            equations: [...copy.querySelectorAll('.tex')].map(math => math.dataset.tex),
            links: [...copy.querySelectorAll('a[href]')].map(link => link.getAttribute('href')),
            concepts: [...copy.querySelectorAll('figure.visual')].map(figure => figure.title),
            images,
            controls: [...copy.querySelectorAll('button, input, select')].map(control =>
                [control.tagName, control.getAttribute('type'), clean(control.textContent)]),
        };
    }""")


def screenshot(page, folder, name):
    if folder:
        folder.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=folder / f"{name}.png", animations="disabled")


def exercise_labs(page, folder):
    vector = page.locator("#lesson > section.part").nth(27)
    selector = vector.get_by_role("combobox")
    defaults = vector.inner_text()
    selector.select_option("rotation")
    assert vector.inner_text() != defaults
    strength = vector.get_by_role("slider").first
    strength.focus()
    strength.press("ArrowRight")
    assert strength.input_value() != "1"
    assert vector.locator("svg").count() > 0
    vector.get_by_role("button", name="Reset laboratory").click()
    expect(selector).to_have_value("source")
    expect(strength).to_have_value("1")
    page.get_by_label("Reading mode").select_option("lab")
    vector.locator(".ui-title").first.scroll_into_view_if_needed()
    screenshot(page, folder, "lesson-1-1-vector-lab")

    charge = page.locator("#lesson > section.part").nth(43)
    charge.get_by_role("combobox").first.select_option("positive")
    charge.get_by_role("button", name="Potential", exact=True).click()
    expect(charge.get_by_role("button", name="Potential", exact=True)).to_have_attribute("aria-pressed", "true")
    charge.get_by_role("button", name="Reset experiment").click()
    expect(charge.get_by_role("combobox").first).to_have_value("dipole")
    expect(charge.get_by_role("button", name="Combined", exact=True)).to_have_attribute("aria-pressed", "true")

    membrane = page.locator("#lesson > section.part").nth(55)
    voltage = membrane.get_by_role("slider").first
    before = membrane.inner_text()
    voltage.focus()
    voltage.press("ArrowRight")
    expect(voltage).not_to_have_value("-70")
    assert membrane.inner_text() != before
    membrane.get_by_role("button", name="Reset experiment").click()
    expect(voltage).to_have_value("-70")


def exercise_course_elements(page):
    roadmap = page.locator("#lesson > section.part").nth(1)
    expect(roadmap.get_by_role("button")).to_have_count(9)
    roadmap.get_by_role("button", name="Introduction to biology", exact=False).click()
    expect(roadmap.get_by_text("Mitochondria and cellular energy", exact=False)).to_be_visible()
    roadmap.get_by_role("button", name="Provisional grouping", exact=False).last.click()
    expect(roadmap.get_by_text("Agricultural applications", exact=False)).to_be_visible()

    quiz = page.locator("#lesson > section.part").nth(65)
    groups = quiz.locator(".radio-group")
    expect(groups).to_have_count(8)
    for group, answer in zip(groups.all(), [1, 2, 2, 3, 2, 1, 1, 2]):
        group.get_by_role("radio").nth(answer).check()
    quiz.get_by_role("button", name="Submit answers").click()
    expect(quiz.get_by_text("Electric potential assigns a scalar value", exact=False)).to_be_visible()
    expect(quiz.get_by_text("8/8", exact=True)).to_be_visible()

    checklist = page.locator("#lesson > section.part").nth(69)
    entry = checklist.get_by_role("checkbox").first
    entry.check()
    expect(entry).to_be_checked()
    page.get_by_role("button", name="Start Lesson 1.2").click()
    dialog = page.get_by_role("dialog")
    expect(dialog).to_be_visible()
    expect(dialog.locator("textarea")).to_have_value(
        "Start Lesson 1.2 — What is a wave? Teach it in depth using our established academic, visual and interactive methodology."
    )
    dialog.get_by_role("button", name="Close", exact=True).click()
    expect(dialog).to_be_hidden()


def bridge_media(page, folder):
    photo = page.locator('img[data-supplement][alt^="Photograph of iron filings"]').first
    photo.scroll_into_view_if_needed()
    assert photo.evaluate("image => image.decode().then(() => image.naturalWidth >= 1200)")
    expect(page.get_by_text("Maciej J. Mrowinski", exact=False).first).to_be_visible()
    screenshot(page, folder, "lesson-1-1-scientific-figure")
    supplemental = page.locator("img[data-supplement]")
    assert supplemental.count() >= 13
    for image in supplemental.all():
        image.evaluate("el => { el.loading = 'eager'; }")
        assert image.evaluate("el => el.decode().then(() => el.naturalWidth > 100)")
    legacy = page.locator("figure.visual").first
    legacy.scroll_into_view_if_needed()
    expect(legacy.locator(".visual-fallback")).to_be_visible()


def check_equations(page, folder):
    links = page.locator("#lesson a.lesson-equation-number")
    expect(links).to_have_count(54)
    expect(links.first).to_have_text("(1.1)")
    page.get_by_text("Equation references", exact=True).click()
    page.locator(".equation-index a[href='#eq-1-1-1']").click()
    assert page.url.endswith("#eq-1-1-1")
    first = page.locator("#eq-1-1-1")
    first.scroll_into_view_if_needed()
    result = first.evaluate("""async row => {
        await document.fonts.ready;
        const spans = [...row.querySelectorAll('.katex-html .base')].map(span => span.getBoundingClientRect());
        const visualCenter = (Math.min(...spans.map(span => span.left)) + Math.max(...spans.map(span => span.right))) / 2;
        const containing = row.getBoundingClientRect();
        const hidden = row.querySelector('.katex-mathml').getBoundingClientRect();
        return {
            centered: Math.abs(visualCenter - containing.x - containing.width / 2) < 3,
            hidden: hidden.width <= 1 && hidden.height <= 1,
            font: getComputedStyle(row.querySelector('.katex')).fontFamily,
            size: parseFloat(getComputedStyle(row.querySelector('.katex')).fontSize),
        };
    }""")
    assert result["centered"] and result["hidden"], result
    assert "KaTeX_Main" in result["font"] and abs(result["size"] - 19.36) < .02, result
    screenshot(page, folder, "lesson-1-1-equations")


def check_lecture_colors(page):
    results = []
    for kind in ("example", "caution", "equation"):
        callout = page.locator(f".lecture-callout.lecture-{kind}").first
        expect(callout.locator(".lecture-callout-label")).to_be_visible()
        colors = callout.evaluate("""callout => {
            const box = getComputedStyle(callout);
            const label = getComputedStyle(callout.firstElementChild);
            return [box.backgroundColor, box.borderInlineStartColor, label.backgroundColor];
        }""")
        assert colors[0] != colors[1] and colors[1] == colors[2], (kind, colors)
        results.append(colors[0])
    assert len(set(results)) == 3, results
    return results


def check_persian_lesson(browser, origin, base_url, screenshots):
    page = browser.new_page(viewport={"width": 390, "height": 844}, color_scheme="dark")
    page.route("http*/**", lambda route: route.continue_() if route.request.url.startswith(origin) else route.abort())
    base = f"{origin}{base_url}"
    page.goto(f"{base}/")
    expect(page.locator("html")).to_have_attribute("lang", "fa")
    expect(page.locator("html")).to_have_attribute("dir", "rtl")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator(".chapter-card")).to_have_count(4)
    page.get_by_role("button", name="جست‌وجو", exact=True).click()
    page.get_by_role("searchbox").fill("ميدان چیست")
    page.locator("[data-search-results] a").filter(has_text="میدان چیست؟").first.click()
    expect(page).to_have_url(f"{base}/fa/{ROUTE}")
    expect(page.locator("h1")).to_have_text("میدان چیست؟")
    expect(page.locator("#lesson > .part")).to_have_count(75)
    expect(page.locator("#lesson .katex")).to_have_count(89)
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    screenshot(page, screenshots, "lesson-1-1-persian-mobile")
    page.get_by_text("ارجاع به معادلات", exact=True).click()
    page.locator(".equation-index a[href='#eq-1-1-1']").click()
    equation = page.locator("#eq-1-1-1")
    assert equation.evaluate("node => getComputedStyle(node).direction") == "ltr"
    expect(equation.locator(".lesson-equation-number")).to_have_text("(1.1)")
    page.locator(".language-switch").click()
    expect(page).to_have_url(f"{base}/{ROUTE}#eq-1-1-1")
    expect(page.locator("html")).to_have_attribute("dir", "ltr")
    page.locator(".language-switch").click()
    expect(page).to_have_url(f"{base}/fa/{ROUTE}#eq-1-1-1")
    page.get_by_role("button", name="در این صفحه", exact=True).click()
    page.get_by_role("dialog", name="نوار کناری فهرست صفحه").get_by_role("link", name="نقشهٔ راه کتاب").click()
    expect(page.get_by_role("heading", name="نقشهٔ راه کتاب")).to_be_focused()
    roadmap = page.locator("#lesson > .part").nth(1)
    roadmap.get_by_role("button", name="مقدمه‌ای بر زیست‌شناسی", exact=False).click()
    expect(roadmap.get_by_text("۲٫۳ — میتوکندری و انرژی سلولی")).to_be_visible()
    vector = page.locator("#lesson > .part").nth(27)
    vector.get_by_role("combobox").select_option("rotation")
    expect(vector.get_by_role("button", name="بازنشانی آزمایشگاه")).to_be_visible()
    quiz = page.locator("#lesson > .part").nth(65)
    answers = [0, 2, 2, 3, 2, 1, 1, 2]
    for group, answer in zip(quiz.locator(".radio-group").all(), answers, strict=True):
        group.get_by_role("radio").nth(answer).check()
    quiz.get_by_role("button", name="ثبت پاسخ‌ها").click()
    expect(quiz.get_by_text("پاسخ درست: اسکالر", exact=True)).to_be_visible()
    expect(quiz.get_by_text("7/8", exact=True)).to_be_visible()
    check_lecture_colors(page)
    page.close()


def run(args):
    directory = PUBLIC if args.published else OUTPUT
    with create_server(args.base_url, public=directory, quiet=True) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        origin = f"http://127.0.0.1:{server.server_port}"
        location = f"{origin}{args.base_url}/{ROUTE}"
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=args.browser)
                expected = None
                if args.source:
                    original = browser.new_page()
                    original.route("http*/**", lambda route: route.abort())
                    original.set_content(args.source.read_text(encoding="utf-8"), wait_until="domcontentloaded")
                    original.locator("#lesson .part").first.wait_for()
                    expected = lesson_content(original)
                    original.close()

                page = browser.new_page(viewport={"width": 1440, "height": 1000}, color_scheme="light")
                page.route("http*/**", lambda route: route.continue_() if route.request.url.startswith(origin) else route.abort())
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                response = page.goto(location)
                assert response and response.ok
                expect(page.locator("main > .document-header h1")).to_have_text("What is a field?")
                expect(page.locator("#lesson > .part")).to_have_count(75)
                expect(page.locator("#lesson .katex")).to_have_count(89)
                if expected:
                    assert lesson_content(page) == expected
                check_equations(page, args.screenshots)
                light_colors = check_lecture_colors(page)
                page.evaluate("scrollTo(0,0)")
                page.evaluate("document.fonts.ready")
                screenshot(page, args.screenshots, "lesson-1-1-desktop")
                right = page.get_by_role("navigation", name="Page outline")
                anchor = right.get_by_role("link", name="Course roadmap", exact=True)
                anchor.click()
                expect(page.get_by_role("heading", name="Course roadmap")).to_be_focused()
                exercise_labs(page, args.screenshots)
                exercise_course_elements(page)
                bridge_media(page, args.screenshots)
                page.get_by_role("button", name="Dark theme").click()
                expect(page.locator("html")).to_have_attribute("data-theme", "dark")
                assert check_lecture_colors(page) != light_colors
                if args.published:
                    expect(page.locator("figure.visual img[src^='http']")).to_have_count(0)
                    read = page.get_by_role("button", name="Mark as read")
                    read.click()
                    expect(read).to_have_attribute("aria-pressed", "true")
                    page.reload()
                    expect(read).to_have_attribute("aria-pressed", "true")
                assert not errors, errors
                page.close()

                phone = browser.new_page(viewport={"width": 390, "height": 844}, color_scheme="light")
                phone.route("http*/**", lambda route: route.continue_() if route.request.url.startswith(origin) else route.abort())
                phone.goto(location)
                expect(phone.locator("#lesson > .part")).to_have_count(75)
                check_lecture_colors(phone)
                assert phone.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
                phone.evaluate("document.fonts.ready")
                screenshot(phone, args.screenshots, "lesson-1-1-mobile")
                phone.get_by_role("button", name="On this page", exact=True).click()
                panel = phone.get_by_role("dialog", name="Page outline sidebar")
                expect(panel).to_be_visible()
                panel.get_by_role("link", name="Course roadmap").click()
                expect(phone.get_by_role("heading", name="Course roadmap")).to_be_focused()
                if args.published:
                    check_persian_lesson(browser, origin, args.base_url, args.screenshots)
                browser.close()
        finally:
            server.shutdown()
    print("Source parity, original controls, reading layout, local images, and desktop/mobile previews verified.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?")
    parser.add_argument("--published", action="store_true", help="Test the main book output")
    parser.add_argument("--browser", default=os.environ.get("BIOEM_BROWSER"))
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--screenshots", type=Path)
    run(parser.parse_args())
