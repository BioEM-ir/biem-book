"""Verify the long-form Chapter 1 lessons through the book reader."""
from argparse import ArgumentParser
from collections import Counter
import os
from pathlib import Path
import re
import sys
from threading import Thread

from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from import_extended_lessons import SOURCES
from published_lesson import WAVE_ROUTES
from serve import PUBLIC, create_server

LESSONS = {
    7: (29, 11, 23, "#region-11", "#region-12",
        (1, 2, 1, 0, 1, 2, 1, 1, 2, 0, 2, 2, 0, 1, 1, 1, 1, 2, 0, 0)),
    8: (34, 11, 28, "#quiz", "#checklist",
        (1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 0, 2, 0, 1, 2, 0, 0, 1, 0, 1)),
    9: (41, 14, 40, '[data-wave-part="145"]', '[data-wave-part="189"]',
        (1, 0, 2, 1, 2, 0, 0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 0, 2)),
}
LAB = '[data-authored-widget]:has(input[type=range])'
PERSIAN = re.compile(r"[\u0600-\u06ff]")
RESET = re.compile(r"^(Reset (laboratory|experiment)|بازنشانی (آزمایشگاه|آزمایش))$")
SUBMIT = re.compile(r"^(Submit examination|ارسال پاسخ‌ها)$")
RETAKE = re.compile(r"^(Retake examination|تکرار ارزشیابی)$")


def check_structure(page, target, lesson, lang):
    response = page.goto(target, wait_until="domcontentloaded")
    assert response is None or response.ok
    root = page.locator(".extended-lesson")
    expect(root).to_have_attribute("data-math-ready", "true", timeout=15000)
    expect(page.locator("html")).to_have_attribute("dir", "rtl" if lang == "fa" else "ltr")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    _, _, previous, expressions, displays = SOURCES[lesson]
    sections, labs, *_ = LESSONS[lesson]
    expect(root.locator(".katex")).to_have_count(expressions)
    expect(root.locator("h2[data-section]")).to_have_count(sections)
    expect(root.locator(LAB)).to_have_count(labs)
    expect(root.locator("details.solution")).to_have_count(10 if lesson == 9 else 8)
    expect(root.locator(".equation-number")).to_have_count(displays)
    expect(root.locator(".equation-number").first).to_have_text(f"(1.{previous + 1})")
    expect(root.locator(".equation-number").last).to_have_text(f"(1.{previous + displays})")
    expect(root.locator(".codewrap a[download]")).to_have_count(3)
    assert root.locator(".equation-number").first.evaluate(
        "node => getComputedStyle(node.closest('.wave-equation')).direction === 'ltr'"
    )
    if lang == "fa":
        texts = root.locator("h2[data-section]").all_text_contents()
        assert all(PERSIAN.search(text) for text in texts), lesson
    return root


def exercise_lab(lab, lang):
    slider = lab.get_by_role("slider").first
    initial = float(slider.input_value())
    limit = float(slider.get_attribute("max"))
    arrow = "ArrowLeft" if initial >= limit else "ArrowRight"
    before = lab.inner_text()
    chart = lab.locator("svg").first
    chart_before = chart.inner_html() if chart.count() else ""
    if lang == "fa":
        assert PERSIAN.search(slider.aria_snapshot()), slider.aria_snapshot()
    slider.press(arrow)
    assert float(slider.input_value()) != initial, slider.aria_snapshot()
    assert lab.inner_text() != before or (chart.count() and chart.inner_html() != chart_before), slider.aria_snapshot()
    reset = lab.get_by_role("button", name=RESET).first
    if reset.count():
        reset.click()
        assert float(slider.input_value()) == initial, slider.aria_snapshot()


def quiz_and_checklist(root, lang, lesson):
    _, _, tasks, quiz_selector, checklist_selector, answers = LESSONS[lesson]
    quiz = root.locator(quiz_selector)
    groups = quiz.locator("fieldset.question" if lesson == 8 else ".radio-group")
    expect(groups).to_have_count(len(answers))
    for group, answer in zip(groups.all(), answers, strict=True):
        group.get_by_role("radio").nth(answer).check()
    quiz.get_by_role("button", name=SUBMIT).click()
    expect(quiz).to_contain_text(re.compile(fr"{len(answers)}/{len(answers)}\s*(?:—|\()\s*100%"))
    quiz.get_by_role("button", name=RETAKE).click()
    expect(quiz.get_by_role("button", name=SUBMIT)).to_be_disabled()
    checks = root.locator(checklist_selector).get_by_role("checkbox")
    expect(checks).to_have_count(tasks)
    checks.first.check()
    root.page.reload(wait_until="domcontentloaded")
    expect(checks.first).to_be_checked()
    checks.first.uncheck()


def verify_image(image):
    image.locator("xpath=ancestor::figure[1]").scroll_into_view_if_needed()
    source = image.get_attribute("src")
    message = f"Image did not load at {image.page.url}: {source[:160]}"
    expect(image, message).not_to_have_js_property("naturalWidth", 0, timeout=15000)
    image.evaluate("node => node.decode()")


def verify_figures(root, lesson):
    originals = root.locator("figure.extended-figure img")
    assert originals.count() >= {7: 9, 8: 5, 9: 7}[lesson]
    plain = root.locator("figure.extended-figure img:not(details img)").all()
    for image in plain[:3]:
        verify_image(image)
    animations = root.locator(".animated-reference")
    if lesson == 7:
        assert animations.count() >= 4
        details = animations.first
        details.locator("summary").click()
        verify_image(details.locator("img"))
        details.locator("summary").click()
    assert root.locator("figure.extended-reference").count() > 0


def verify_live(browser, origin, base, numbers):
    for route, lesson in WAVE_ROUTES.items():
        if lesson not in numbers:
            continue
        page = browser.new_page(viewport={"width": 1440, "height": 900}, color_scheme="dark")
        page.set_default_timeout(12000)
        failures = []
        page.on("pageerror", lambda error: failures.append(str(error)))
        page.route("http*/**", lambda request: request.continue_() if request.request.url.startswith(origin)
                   else request.abort())
        for lang, prefix in (("en", ""), ("fa", "fa/")):
            try:
                root = check_structure(page, f"{origin}{base}/{prefix}{route}", lesson, lang)
            except AssertionError as error:
                error.add_note(f"Lesson 1.{lesson} ({lang}) had browser errors: {failures}")
                raise
            verify_figures(root, lesson)
            for lab in root.locator(LAB).all():
                exercise_lab(lab, lang)
            quiz_and_checklist(root, lang, lesson)
            with page.expect_download() as downloaded:
                root.locator("#download-lesson").click()
            assert downloaded.value.suggested_filename == f"lesson-1-{lesson}-{lang}.html"
        page.set_viewport_size({"width": 320, "height": 740})
        for mode in ("focus", "lab", "lecture", "standard"):
            page.locator("[data-mode-select]").select_option(mode)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (lesson, mode)
        root.locator(".equation-index summary").click()
        root.locator(".equation-index a").first.click()
        page.locator(".language-switch").click()
        expect(page).to_have_url(f"{origin}{base}/{route}#eq-1-{lesson}-1")
        assert not failures, failures
        print(f"Lesson 1.{lesson}: live interactions, equations, figures and mobile navigation verified.", flush=True)
        page.close()


def source_parity(snapshots, numbers):
    def tex(root):
        return [node["data-tex"] for node in root.select("[data-tex]")]

    for number in numbers:
        original = BeautifulSoup((snapshots / f"rendered-{number}.html").read_text(encoding="utf-8"), "html.parser")
        edition = ROOT / "imports" / f"lesson-1-{number}"
        en = BeautifulSoup((edition / "article.html").read_text(encoding="utf-8"), "html.parser")
        fa = BeautifulSoup((edition / "article-fa.html").read_text(encoding="utf-8"), "html.parser")
        assert tex(original) == tex(en), number
        assert Counter(tex(original)) == Counter(tex(fa)), number
        programs = [e.get_text() for e in original.select(".codewrap pre code")]
        for article in en, fa:
            assert programs == [e.get_text() for e in article.select(".codewrap pre code")], number
        for index, program in enumerate(programs, 1):
            assert program == (edition / f"experiment-{index}.py").read_text(encoding="utf-8")
    if 9 in numbers and (snapshots / "rendered-90.html").is_file():
        source = BeautifulSoup((snapshots / "rendered-90.html").read_text(encoding="utf-8"), "html.parser")
        alternate = BeautifulSoup((snapshots / "rendered-9.html").read_text(encoding="utf-8"), "html.parser")
        assert tex(source) == tex(alternate)
        assert [h.get_text(" ", strip=True) for h in source.select("h1,h2,h3")] == [
            h.get_text(" ", strip=True) for h in alternate.select("h1,h2,h3")
        ]


def main(args):
    if args.snapshots:
        source_parity(args.snapshots, args.lessons)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser or os.environ.get("BIOEM_BROWSER"))
        if args.origin:
            verify_live(browser, args.origin, args.base_url, args.lessons)
        else:
            with create_server(args.base_url, quiet=True) as server:
                thread = Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    verify_live(browser, f"http://127.0.0.1:{server.server_port}", args.base_url, args.lessons)
                finally:
                    server.shutdown()
            page = browser.new_page(viewport={"width": 320, "height": 740})
            page.route("http*/**", lambda request: request.abort())
            for lesson in args.lessons:
                path = PUBLIC / f"_bioem/lesson-1-{lesson}/lesson-1-{lesson}-fa.html"
                root = check_structure(page, path.as_uri(), lesson, "fa")
                verify_figures(root, lesson)
                exercise_lab(root.locator(LAB).first, "fa")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), lesson
            page.close()
        browser.close()
    print("Expanded Chapter 1 lessons passed in both languages.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--browser")
    parser.add_argument("--origin")
    parser.add_argument("--snapshots", type=Path)
    parser.add_argument("--lessons", type=int, nargs="+", choices=LESSONS, default=list(LESSONS))
    main(parser.parse_args())
