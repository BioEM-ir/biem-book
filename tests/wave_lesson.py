"""Verify the shipped bilingual wave lesson and self-contained HTML downloads."""
from argparse import ArgumentParser
from pathlib import Path
import re
import sys
from threading import Thread

from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from published_lesson import WAVE_ROUTE
from serve import PUBLIC, create_server


def check_page(page, url, lang):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    response = page.goto(url)
    if response:
        assert response.ok
    root = page.locator(".wave-lesson")
    expect(root).to_have_attribute("data-math-ready", "true")
    expect(page.locator("html")).to_have_attribute("dir", "rtl" if lang == "fa" else "ltr")
    expect(root.locator(".katex")).to_have_count(250)
    expect(root.locator(".wave-equation")).to_have_count(142)
    expect(root.locator("figure")).to_have_count(50)
    expect(root.locator(".wave-equation a").first).to_have_text("(1.55)")
    expect(root.locator(".wave-equation a").last).to_have_text("(1.196)")
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    box = root.locator("#eq-1-2-1")
    assert box.evaluate("node => getComputedStyle(node).direction") == "ltr"
    assert box.locator(".katex-mathml").evaluate("node => node.getBoundingClientRect().width <= 1")
    assert box.evaluate("""row => {
        const parts = [...row.querySelectorAll('.katex-html .base')].map(e => e.getBoundingClientRect());
        const center = (Math.min(...parts.map(p => p.left)) + Math.max(...parts.map(p => p.right))) / 2;
        const layout = row.getBoundingClientRect();
        return Math.abs(center - layout.x - layout.width/2) < 3;
    }""")
    prose = root.get_by_text(
        "In Lesson 1.1, we studied fields" if lang == "en" else "در درس ۱٫۱، میدان‌ها", exact=False
    )
    assert prose.evaluate("node => getComputedStyle(node).textAlign") == "justify"
    assert prose.evaluate("node => getComputedStyle(node).fontFamily").startswith(
        '"BioEM Roman"' if lang == "en" else '"Vazirmatn Variable"'
    )
    page.locator(".equation-index summary").click()
    root.locator(".equation-index a").first.click()
    assert page.url.endswith("#eq-1-2-1")
    return root, errors


def exercise_labs(root):
    labs = root.locator(".lab")
    expect(labs).to_have_count(9)
    for lab in labs.all():
        control = lab.get_by_role("slider").first
        canvas = lab.locator("canvas").first
        metrics = lab.locator(".metrics")
        initial = control.input_value()

        def display():
            return (canvas.evaluate("node => node.toDataURL()") if canvas.count() else "",
                    metrics.inner_text() if metrics.count() else "")

        before = display()
        control.focus()
        control.press("ArrowRight")
        assert control.input_value() != initial
        assert display() != before, lab.get_attribute("data-lab")
        lab.get_by_role("button", name=re.compile("^(Reset|بازنشانی)")).click()
        expect(control).to_have_value(initial)
        assert display()[1] == before[1], lab.get_attribute("data-lab")


def check_quiz(page, root, lang):
    questions = root.locator(".question")
    for question, answer in zip(questions.all(), (2,1,3,1,1,0,2,3,1,1,1,2), strict=True):
        question.locator(f'input[value="{answer}"]').check()
    root.locator("#exam-form button[type=submit]").click()
    expect(root.locator(".exam-score")).to_contain_text("12/12")
    expect(root.locator(".feedback.correct")).to_have_count(12)
    if lang == "fa":
        expect(root.locator(".feedback.correct").first).to_contain_text("درست")
    root.locator("#lesson-progress input").first.check()
    page.reload()
    expect(root.locator("#lesson-progress input").first).to_be_checked()
    root.locator("#next-lesson").click()
    expect(root.locator("#next-prompt")).to_have_value(re.compile("Lesson 1.3|درس ۱٫۳"))


def verify(browser, origin, base):
    for lang in ("en", "fa"):
        page = browser.new_page(viewport={"width": 1440, "height": 900}, color_scheme="dark")
        page.route("http*/**", lambda route: route.continue_() if route.request.url.startswith(origin) else route.abort())
        route = WAVE_ROUTE if lang == "en" else "fa/" + WAVE_ROUTE
        root, errors = check_page(page, f"{origin}{base}/{route}", lang)
        expect(page.locator("html")).to_have_attribute("data-theme", "light")
        exercise_labs(root)
        check_quiz(page, root, lang)
        with page.expect_download() as downloaded:
            root.locator("#download-lesson").click()
        assert downloaded.value.suggested_filename == f"lesson-1-2-{lang}.html"
        assert not errors, errors
        page.close()

    phone = browser.new_page(viewport={"width": 320, "height": 844})
    root, errors = check_page(phone, f"{origin}{base}/fa/{WAVE_ROUTE}", "fa")
    for mode in ("focus", "lab", "lecture", "standard"):
        phone.locator("[data-mode-select]").select_option(mode)
        assert phone.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), mode
    phone.locator(".language-switch").click()
    expect(phone).to_have_url(f"{origin}{base}/{WAVE_ROUTE}#eq-1-2-1")
    assert not errors, errors
    phone.close()


def main(args):
    if args.source:
        original = BeautifulSoup(args.source.read_bytes(), "html.parser")
        adapted = BeautifulSoup((PUBLIC / WAVE_ROUTE / "index.html").read_bytes(), "html.parser")
        tex = lambda soup: [re.sub(r"\r+\n", "\n", node["data-tex"]) for node in soup.select("[data-tex]")]
        assert tex(original) == tex(adapted)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.browser)
        if args.origin:
            verify(browser, args.origin, args.base_url)
        else:
            with create_server(args.base_url, quiet=True) as server:
                Thread(target=server.serve_forever, daemon=True).start()
                try:
                    verify(browser, f"http://127.0.0.1:{server.server_port}", args.base_url)
                finally:
                    server.shutdown()
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.route("http*/**", lambda route: route.abort())
            offline = PUBLIC / "_bioem/lesson-1-2/lesson-1-2-fa.html"
            root, errors = check_page(page, offline.as_uri(), "fa")
            expect(root.locator(".lab canvas")).to_have_count(11)
            assert not errors, errors
        browser.close()
    print("Wave lesson verified in both languages, including nine labs, quiz, math, and offline HTML.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--source", type=Path)
    parser.add_argument("--browser")
    parser.add_argument("--origin")
    main(parser.parse_args())
