"""Exercise the published bilingual Lesson 2.1 and its offline editions."""
from argparse import ArgumentParser
from collections import Counter
import json
from pathlib import Path
import re
import sys
from threading import Thread

from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright

from extended_lessons import verify_image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from published_lesson import CELL_ROUTE
from serve import PUBLIC, create_server

PERSIAN = re.compile(r"[\u0600-\u06ff]")
QUIZ_ANSWERS = (2, 1, 0, 2, 3, 1, 1, 0, 1, 2, 1, 0)


def verify_lesson(page, address, lang):
    response = page.goto(address, wait_until="domcontentloaded")
    assert response is None or response.ok
    root = page.locator(".cell-lesson")
    expect(root).to_have_attribute("data-math-ready", "true", timeout=25000)
    expect(page.locator("html")).to_have_attribute("lang", lang)
    expect(page.locator("html")).to_have_attribute("dir", "rtl" if lang == "fa" else "ltr")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    sections = root.locator("h2[id^=section-2-1-]")
    expect(sections).to_have_count(13)
    if lang == "fa":
        assert all(PERSIAN.search(name) for name in sections.all_text_contents())
    expect(root.locator(".equation-number")).to_have_count(89)
    expect(root.locator("#eq-2-1-1 .equation-number")).to_have_text("(2.1)")
    expect(root.locator("#eq-2-1-89 .equation-number")).to_have_text("(2.89)")
    assert root.locator(".katex").count() == root.locator("[data-tex]").count()
    expect(root.locator(".katex-error")).to_have_count(0)
    expect(root.locator("div.lab[id^=lab-]")).to_have_count(15)
    expect(root.locator("#milestones [data-milestone]")).to_have_count(27)
    expect(root.locator(".codewrap a[download]")).to_have_count(2)
    return root


def exercise_widgets(root, lang):
    sliders = root.locator("div.lab[id^=lab-]:has(input[type=range]) input[type=range]").all()
    assert len(sliders) >= 20
    for lab in root.locator("div.lab[id^=lab-]:has(input[type=range])").all():
        slider = lab.get_by_role("slider").first
        value = float(slider.input_value())
        direction = "ArrowLeft" if value >= float(slider.get_attribute("max")) else "ArrowRight"
        if lang == "fa":
            assert PERSIAN.search(slider.aria_snapshot()), slider.aria_snapshot()
        slider.press(direction)
        assert float(slider.input_value()) != value, slider.aria_snapshot()
    page = root.page
    assert page.evaluate("Math.abs(window.lessonCalculations.sphere(10).ratio - 0.3) < 1e-10")
    atlas = root.locator("#lab-atlas")
    canvas = atlas.locator("canvas")
    before = canvas.evaluate("node => node.toDataURL()")
    atlas.get_by_role("button", name="Mitochondria" if lang == "en" else "میتوکندری‌ها", exact=True).click()
    assert canvas.evaluate("node => node.toDataURL()") != before
    atlas.get_by_role("button", name="Expand view" if lang == "en" else "بزرگ‌نمایی", exact=True).click()
    expect(root.locator("#expanded #lab-atlas")).to_be_visible()
    page.keyboard.press("Escape")
    expect(root.locator("#expanded")).not_to_be_visible()
    expect(atlas).to_be_visible()

    row = root.locator("#lab-worksheet tbody tr").first
    row.locator("input").nth(0).fill("360")
    row.locator("input").nth(1).fill("90")
    expect(row.locator("output")).to_have_js_property("value", "0.2500")
    row.locator("input").nth(1).fill("400")
    expect(row.locator("input").nth(1)).to_have_attribute("aria-invalid", "true")
    row.locator("input").nth(1).fill("90")

    quiz = root.locator("#lab-quiz")
    next_name = "Next question" if lang == "en" else "پرسش بعد"
    for index, choice in enumerate(QUIZ_ANSWERS):
        quiz.get_by_role("radio").nth(choice).check()
        if index + 1 < len(QUIZ_ANSWERS):
            quiz.get_by_role("button", name=next_name, exact=True).click()
    quiz.get_by_role("button", name="Submit and grade" if lang == "en"
                     else "ارسال پاسخ‌ها و نمره‌دهی", exact=True).click()
    assert page.evaluate("window.lessonScore()") == 12
    expect(quiz).to_contain_text("Score 12 / 12" if lang == "en" else "نمره 12 از 12")

    first = root.locator("#milestones [data-milestone]").first
    first.check()
    page.reload(wait_until="domcontentloaded")
    expect(first).to_be_checked()
    expect(row.locator("input").nth(1)).to_have_value("90")
    assert page.evaluate("window.lessonScore()") == 12
    with page.expect_download() as downloaded:
        root.get_by_role("button", name="Export progress" if lang == "en" else "دریافت گزارش پیشرفت").click()
    record = json.loads(downloaded.value.path().read_text(encoding="utf-8"))
    assert record["quizScore"] == 12 and record["milestones"][0]["complete"]
    first.uncheck()


def verify_online(browser, origin, base):
    for lang, prefix in (("en", ""), ("fa", "fa/")):
        page = browser.new_page(viewport={"width": 1366, "height": 900}, color_scheme="dark")
        page.set_default_timeout(12000)
        failures = []
        page.on("pageerror", lambda error: failures.append(str(error)))
        page.route("http*/**", lambda route: route.continue_() if route.request.url.startswith(origin)
                   else route.abort())
        address = f"{origin}{base}/{prefix}{CELL_ROUTE}"
        try:
            root = verify_lesson(page, address, lang)
            photos = root.locator("figure.extended-figure img")
            expect(photos).to_have_count(20)
            verify_image(photos.first)
            verify_image(root.locator("img[src$='dielectrophoresis-field.png']"))
            photos.first.locator("xpath=ancestor::button").click()
            expect(root.locator("#expanded img")).to_be_visible()
            page.keyboard.press("Escape")
            exercise_widgets(root, lang)
            with page.expect_download() as downloaded:
                root.locator("#download-lesson").click()
            assert downloaded.value.suggested_filename == f"lesson-2-1-{lang}.html"

            page.set_viewport_size({"width": 320, "height": 740})
            for mode in ("focus", "lab", "lecture", "standard"):
                page.locator("[data-mode-select]").select_option(mode)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (lang, mode)
            root.locator(".equation-index summary").click()
            root.locator(".equation-index a").first.click()
            page.locator(".language-switch").click()
            counterpart = "fa/" if lang == "en" else ""
            expect(page).to_have_url(f"{origin}{base}/{counterpart}{CELL_ROUTE}#eq-2-1-1")
            assert not failures, failures
        except Exception as error:
            error.add_note(f"Lesson 2.1 {lang} browser errors: {failures}")
            raise
        finally:
            page.close()
        print(f"Lesson 2.1 {lang}: figures, atlas, simulations, worksheet, quiz, progress and reader tested.", flush=True)


def verify_source(original_path):
    original = BeautifulSoup(original_path.read_bytes(), "html.parser").main
    expected = Counter(node["data-tex"] for node in original.select("[data-tex]"))
    expected.update(node.get_text() for node in original.select(
        "math:not([data-tex] math) annotation[encoding='application/x-tex']"
    ))
    for article in ("article.html", "article-fa.html"):
        source = ROOT / "imports" / "lesson-2-1"
        imported = BeautifulSoup((source / article).read_text(encoding="utf-8"), "html.parser")
        assert Counter(node["data-tex"] for node in imported.select("[data-tex]")) == expected
        for program in original.select("details.code[data-file]"):
            authored = program.select_one(".copy-source").get_text().rstrip("\n") + "\n"
            assert (source / program["data-file"]).read_text(encoding="utf-8") == authored
    print(f"All {sum(expected.values())} source TeX sequences and both Python programs match.")


def main(args):
    if args.source:
        verify_source(args.source)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser)
        if args.origin:
            verify_online(browser, args.origin, args.base_url)
        else:
            with create_server(args.base_url, quiet=True) as server:
                thread = Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    verify_online(browser, f"http://127.0.0.1:{server.server_port}", args.base_url)
                finally:
                    server.shutdown()
            page = browser.new_page(viewport={"width": 320, "height": 740})
            page.route("http*/**", lambda route: route.abort())
            for lang in ("en", "fa"):
                offline = PUBLIC / "_bioem" / "lesson-2-1" / f"lesson-2-1-{lang}.html"
                root = verify_lesson(page, offline.as_uri(), lang)
                verify_image(root.locator("figure.extended-figure img").first)
                expect(root.locator("#lab-atlas canvas")).to_be_visible()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), lang
            page.close()
        browser.close()
    print("Bilingual Lesson 2.1 passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--browser")
    parser.add_argument("--origin")
    parser.add_argument("--source", type=Path)
    main(parser.parse_args())
