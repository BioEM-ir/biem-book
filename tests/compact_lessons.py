"""Verify the bilingual interactive exports and their shared equation anchors."""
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
from published_lesson import WAVE_ROUTES
from serve import PUBLIC, create_server

LESSONS = {
    3: (122, 42, 8, 197, (1, 1, 1, 1, 0, 1, 0, 0, 2, 1, 1, 1)),
    4: (86, 39, 6, 239, (1, 0, 0, 2, 0, 0, 1, 1, 1, 0, 0, 1)),
    5: (89, 31, 7, 278, (0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1)),
    6: (89, 50, 8, 309, (0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1)),
}
LABS = ".lab:has(input[type=range])"


def check_article(page, url, lang, number):
    response = page.goto(url)
    assert response is None or response.ok
    root = page.locator(".compact-lesson")
    expect(root).to_have_attribute("data-math-ready", "true")
    expect(page.locator("html")).to_have_attribute("dir", "rtl" if lang == "fa" else "ltr")
    tex, displays, labs, first, _ = LESSONS[number]
    expect(root.locator(".katex")).to_have_count(tex)
    expect(root.locator(".wave-equation")).to_have_count(displays)
    expect(root.locator(LABS)).to_have_count(labs)
    expect(root.locator("details.solution")).to_have_count(5)
    expect(root.locator(".equation-number").first).to_have_text(f"(1.{first})")
    expect(root.locator(".equation-number").last).to_have_text(f"(1.{first + displays - 1})")
    assert root.locator(".equation-number").first.evaluate(
        "node => getComputedStyle(node.closest('.wave-equation')).direction === 'ltr'"
    )
    expect(root.locator("figure img")).to_have_count({3: 1, 4: 3, 5: 1, 6: 2}[number])
    for image in root.locator("figure img").all():
        image.scroll_into_view_if_needed()
        expect(image).to_have_js_property("complete", True)
        assert image.evaluate("node => node.naturalWidth > 0")
    return root


def exercise_labs(root, lang):
    for lab in root.locator(LABS).all():
        chart = lab.get_by_role("img").first
        slider = lab.get_by_role("slider").first
        expect(chart).to_have_attribute("aria-label", re.compile(r".+"))
        step = slider.input_value()
        values = lab.locator(":scope > .values, :scope > .readout")
        before = (chart.inner_html(), values.inner_text())
        slider.press("ArrowRight")
        assert slider.input_value() != step
        after = (chart.inner_html(), values.inner_text())
        assert after != before, lab.get_attribute("id")
        if lang == "fa":
            assert re.search(r"[\u0600-\u06ff]", slider.aria_snapshot())
        reset = lab.get_by_role("button", name=re.compile("^(Reset|بازنشانی)"))
        if reset.count():
            reset.click()
            expect(slider).to_have_value(step)
        select = lab.get_by_role("combobox").first
        if select.count():
            initial = select.input_value()
            select.select_option(index=1)
            assert select.input_value() != initial
            assert (chart.inner_html(), values.inner_text()) != before
            reset.click()
            expect(select).to_have_value(initial)


def exercise_assessment(root, lang, answers):
    quiz = root.locator('#quiz, [data-lab="quiz"]')
    for question, answer in zip(quiz.locator("fieldset").all(), answers, strict=True):
        question.locator(f'input[value="{answer}"]').check()
    submit = quiz.get_by_role("button", name=re.compile("^(Submit examination|ارسال پاسخ‌ها)$"))
    submit.click()
    expect(quiz.locator(".correct")).to_have_count(12)
    result = quiz.get_by_role("heading").filter(has_text="12/12")
    expect(result).to_be_visible()
    if lang == "fa":
        expect(result).to_contain_text("نتیجهٔ شما")
    quiz.get_by_role("button", name=re.compile("^(Retake examination|تکرار ارزشیابی)$")).click()
    expect(submit).to_be_disabled()
    checklist = root.locator('#checklist input, [data-lab="checklist"] input')
    checklist.first.check()
    root.page.reload()
    expect(checklist.first).to_be_checked()


def verify(browser, origin, base, numbers):
    for route, number in WAVE_ROUTES.items():
        if number not in numbers:
            continue
        page = browser.new_page(viewport={"width": 1440, "height": 900}, color_scheme="dark")
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.route("http*/**", lambda request: request.continue_() if request.request.url.startswith(origin)
                   else request.abort())
        for lang, prefix in (("en", ""), ("fa", "fa/")):
            root = check_article(page, f"{origin}{base}/{prefix}{route}", lang, number)
            expect(page.locator("html")).to_have_attribute("data-theme", "light")
            exercise_labs(root, lang)
            exercise_assessment(root, lang, LESSONS[number][-1])
            with page.expect_download() as downloaded:
                root.locator("#download-lesson").click()
            assert downloaded.value.suggested_filename == f"lesson-1-{number}-{lang}.html"
        page.set_viewport_size({"width": 320, "height": 740})
        for mode in ("focus", "lab", "lecture", "standard"):
            page.locator("[data-mode-select]").select_option(mode)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), mode
        root.locator(".equation-index summary").click()
        root.locator(".equation-index a").first.click()
        page.locator(".language-switch").click()
        expect(page).to_have_url(f"{origin}{base}/{route}#eq-1-{number}-1")
        assert not errors, errors
        page.close()


def source_parity(source_directory, numbers):
    for number in numbers:
        revision = "_Revised" if number == 6 else ""
        original = BeautifulSoup((source_directory / f"Bioelectromagnetics_Lesson_1.{number}{revision}.html")
                                 .read_text(encoding="utf-8-sig"), "html.parser")
        edition = ROOT / "imports" / f"lesson-1-{number}"
        en = BeautifulSoup((edition / "article.html").read_text(encoding="utf-8"), "html.parser")
        fa = BeautifulSoup((edition / "article-fa.html").read_text(encoding="utf-8"), "html.parser")

        def tex(root):
            return [node["data-tex"] for node in root.select("[data-tex]")]

        assert tex(original.main) == tex(en)
        assert Counter(tex(original.main)) == Counter(tex(fa))
        original_links = Counter(node["href"] for node in original.main.select("a[href]"))
        for article in (en, fa):
            links = Counter(node["href"] for node in article.select("a[href]"))
            assert set(original_links) <= set(links)
            assert original.main.select_one("pre code").get_text() == article.select_one("pre code").get_text()
        assert (edition / "experiment.py").read_text(encoding="utf-8") == original.main.select_one("pre code").text


def main(args):
    if args.source_directory:
        source_parity(args.source_directory, args.lessons)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.browser or os.environ.get("BIOEM_BROWSER"))
        if args.origin:
            verify(browser, args.origin, args.base_url, args.lessons)
        else:
            with create_server(args.base_url, quiet=True) as server:
                Thread(target=server.serve_forever, daemon=True).start()
                try:
                    verify(browser, f"http://127.0.0.1:{server.server_port}", args.base_url, args.lessons)
                finally:
                    server.shutdown()
            page = browser.new_page()
            page.route("http*/**", lambda request: request.abort())
            for number in args.lessons:
                path = PUBLIC / f"_bioem/lesson-1-{number}/lesson-1-{number}-fa.html"
                root = check_article(page, path.as_uri(), "fa", number)
                exercise_labs(root, "fa")
            page.close()
        browser.close()
    numbers = ", ".join(f"1.{number}" for number in args.lessons)
    print(f"Lessons {numbers} passed for both languages, mobile modes, original interactions and offline HTML.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--browser")
    parser.add_argument("--origin")
    parser.add_argument("--source-directory", type=Path)
    parser.add_argument("--lessons", type=int, nargs="+", choices=LESSONS, default=list(LESSONS))
    main(parser.parse_args())
