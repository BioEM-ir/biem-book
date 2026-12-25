"""Exercise the published molecular foundations lesson in both languages."""
from argparse import ArgumentParser
import base64
from collections import Counter
import csv
from hashlib import sha256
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
from published_lesson import MOLECULAR_ROUTE
from serve import PUBLIC, create_server

PERSIAN = re.compile(r"[\u0600-\u06ff]")
QUIZ_ANSWERS = (1, 2, 0, 1, 2, 0, 1, 3, 0, 1, 0, 2, 0, 2, 1, 3, 0, 2, 0, 0)


def verify_lesson(page, address, lang):
    response = page.goto(address, wait_until="domcontentloaded")
    assert response is None or response.ok
    root = page.locator(".molecular-lesson")
    expect(root).to_have_attribute("data-math-ready", "true", timeout=25000)
    expect(page.locator("html")).to_have_attribute("lang", lang)
    expect(page.locator("html")).to_have_attribute("dir", "rtl" if lang == "fa" else "ltr")
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    expect(page.locator("h1")).to_have_count(1)
    sections = root.locator("h2[id^='2-2-']")
    expect(sections).to_have_count(16)
    if lang == "fa":
        assert all(PERSIAN.search(name) for name in sections.all_text_contents())
    expect(root.locator(".katex")).to_have_count(19)
    expect(root.locator(".equation-number")).to_have_count(6)
    expect(root.locator("#eq-2-2-1 .equation-number")).to_have_text("(2.90)")
    expect(root.locator("#eq-2-2-6 .equation-number")).to_have_text("(2.95)")
    expect(root.locator(".lab-content")).to_have_count(19)
    expect(root.locator("[data-milestone]")).to_have_count(37)
    expect(root.locator("[data-homework]")).to_have_count(10)
    expect(root.locator("figure.extended-figure img")).to_have_count(34)
    expect(root.locator("figure.extended-figure video")).to_have_count(1)
    return root


def verify_media(root):
    verify_image(root.locator("figure.extended-figure img").first)
    micrograph = root.locator('figure:has(a[href="https://doi.org/10.1038/s41598-025-03947-z"]) img')
    verify_image(micrograph)
    video = root.locator("video")
    duration = video.evaluate("""node => new Promise((resolve, reject) => {
        if (node.readyState >= 1) return resolve(node.duration);
        node.addEventListener("loadedmetadata", () => resolve(node.duration), {once:true});
        node.addEventListener("error", () => reject(new Error(node.error?.message)), {once:true});
        node.preload = "metadata";
        node.load();
        setTimeout(() => reject(new Error("Water simulation video did not load")), 15000);
    })""")
    assert 38 <= duration <= 42, duration


def exercise_gallery(root, lang):
    page = root.page
    expect(root.locator("[data-image-line]")).to_have_count(151)
    expect(root.locator(".linked-figure")).to_have_count(109)
    expect(root.locator(".lab-menu option")).to_have_count(12)
    dialog = root.locator(".molecular-viewer")
    root.locator(".gallery-open").click()
    expect(dialog.locator("option")).to_have_count(151)
    picture = dialog.locator(".viewer-stage img")
    expect(picture).to_be_visible()
    page.keyboard.press("+")
    expect(dialog.locator(".viewer-stage")).to_have_class(re.compile("magnified"))
    page.keyboard.press("0")
    expect(dialog.locator(".viewer-stage")).not_to_have_class(re.compile("magnified"))
    # External traffic is blocked in this suite. Network failures must leave navigation usable.
    page.keyboard.press("ArrowRight" if lang == "en" else "ArrowLeft")
    expect(dialog.locator(".viewer-status button")).to_be_visible()
    dialog.locator("select").select_option(index=0)
    expect(picture).to_be_visible()
    page.keyboard.press("Escape")
    expect(dialog).not_to_be_visible()
    root.locator(".lab-menu").select_option("virtual-lab-3")
    expect(page).to_have_url(re.compile("#virtual-lab-3$"))


def exercise_labs(root, lang):
    page = root.page
    ph = root.locator("#lab-ph-pH")
    expect(root.locator("#lab-ph [data-metric=activity]")).to_have_text("6.31e-8")
    ph.press("ArrowRight")
    expect(ph).to_have_value("7.3")
    expect(root.locator("#lab-ph [data-metric=activity]")).to_have_text("5.01e-8")

    lab = root.locator("#lab-abundance")
    expect(lab.locator("[data-metric=particles]")).to_have_text("6.022e+10")
    slider = lab.locator("#lab-abundance-volume")
    if lang == "fa":
        assert PERSIAN.search(slider.aria_snapshot()), slider.aria_snapshot()
    slider.press("ArrowRight")
    expect(slider).to_have_value("1.1")
    with page.expect_download() as downloaded:
        lab.get_by_role("button", name=re.compile("Export CSV|دریافت CSV|خروجی CSV")).click()
    with downloaded.value.path().open(encoding="utf-8", newline="") as file:
        data = list(csv.DictReader(file))
    assert len(data) == 1
    assert abs(float(data[0]["expected_particles"]) - 6.6242e10) < 10

    dna = root.locator("#lab-dna")
    dna.get_by_role("textbox").fill("ACGTA")
    expect(dna.locator("[data-metric=complement]")).to_have_text("TGCAT")
    expect(dna.locator("[data-metric=gc]")).to_have_text("40.0%")

    atlas = root.locator("#lab-atlas")
    canvas = atlas.locator("canvas")
    before = canvas.evaluate("node => node.toDataURL()")
    atlas.locator("select").first.select_option("1BNA")
    expect(atlas.locator("a[href$='/structure/1BNA']")).to_be_visible()
    page.wait_for_function("before => document.querySelector('#lab-atlas canvas').toDataURL() !== before", arg=before)
    atlas.get_by_role("button", name="Expand view" if lang == "en" else "بزرگ‌نمایی", exact=True).click()
    expect(root.locator("#expanded #lab-atlas")).to_be_visible()
    page.keyboard.press("Escape")
    expect(root.locator("#expanded")).not_to_be_visible()
    expect(atlas).to_be_visible()

    notebook = root.locator("#lab-notebook")
    notebook.locator("textarea").nth(0).fill("X-ray diffraction")
    notebook.locator("textarea").nth(1).fill("Compact protein model")
    expect(notebook.locator("[data-metric=done]")).to_have_text("1 / 5")


def exercise_study(root, lang):
    page = root.page
    quiz = root.locator("#lab-exam")
    next_name = "Next" if lang == "en" else "بعدی"
    for index, choice in enumerate(QUIZ_ANSWERS):
        quiz.get_by_role("radio").nth(choice).check()
        if index + 1 < len(QUIZ_ANSWERS):
            quiz.get_by_role("button", name=next_name, exact=True).click()
    quiz.get_by_role("button", name="Submit examination" if lang == "en"
                     else "ارسال پاسخ‌ها", exact=True).click()
    expect(quiz).to_contain_text("Score 20/20" if lang == "en" else "نمره 20/20")
    expect(quiz.locator(".feedback a")).to_have_attribute("href", re.compile("^#2-2-"))
    milestone = root.locator("[data-milestone]").first
    homework = root.locator("[data-homework]").first
    milestone.check()
    homework.check()
    page.reload(wait_until="domcontentloaded")
    expect(milestone).to_be_checked()
    expect(homework).to_be_checked()
    expect(root.locator("#lab-notebook textarea").nth(1)).to_have_value("Compact protein model")
    with page.expect_download() as record:
        root.locator("#export-progress").click()
    progress = json.loads(record.value.path().read_text(encoding="utf-8"))
    assert progress["quiz"]["score"] == 20 and progress["milestones"][0]["complete"]


def verify_online(browser, origin, base):
    for lang, prefix in (("en", ""), ("fa", "fa/")):
        page = browser.new_page(viewport={"width": 1366, "height": 900}, color_scheme="dark")
        page.set_default_timeout(12000)
        failures = []
        page.on("pageerror", lambda error: failures.append(str(error)))
        page.route("http*/**", lambda route: route.continue_() if route.request.url.startswith(origin)
                   else route.abort())
        address = f"{origin}{base}/{prefix}{MOLECULAR_ROUTE}"
        try:
            root = verify_lesson(page, address, lang)
            verify_media(root)
            exercise_gallery(root, lang)
            exercise_labs(root, lang)
            exercise_study(root, lang)
            with page.expect_download() as offline:
                root.locator("#download-lesson").click()
            assert offline.value.suggested_filename == f"lesson-2-2-{lang}.html"
            page.set_viewport_size({"width": 320, "height": 740})
            root.locator(".gallery-open").click()
            viewer = root.locator(".molecular-viewer")
            expect(viewer.locator("img")).to_be_visible()
            assert viewer.evaluate("element => element.scrollWidth <= element.clientWidth + 1"), lang
            viewer.locator(".viewer-head button").click()
            for mode in ("focus", "lab", "lecture", "standard"):
                page.locator("[data-mode-select]").select_option(mode)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (lang, mode)
            root.locator(".equation-index summary").click()
            root.locator(".equation-index a").first.click()
            page.locator(".language-switch").click()
            counterpart = "fa/" if lang == "en" else ""
            expect(page).to_have_url(f"{origin}{base}/{counterpart}{MOLECULAR_ROUTE}#eq-2-2-1")
            assert not failures, failures
        except Exception as error:
            error.add_note(f"Lesson 2.2 {lang} browser errors: {failures}")
            raise
        finally:
            page.close()
        print(f"Lesson 2.2 {lang}: video, figures, molecular atlas, measurements, quiz and saved work verified.", flush=True)


def verify_source(original_path):
    original = BeautifulSoup(original_path.read_bytes(), "html.parser")
    expected = Counter(node.get_text() for node in original.main.select("math annotation"))
    imports = ROOT / "imports" / "lesson-2-2"
    for filename in ("article.html", "article-fa.html"):
        article = BeautifulSoup((imports / filename).read_text(encoding="utf-8"), "html.parser")
        assert Counter(node.get("data-source-tex", node["data-tex"]) for node in article.select("[data-tex]")) == expected
    manifest = json.loads((imports / "media-sources.json").read_text(encoding="utf-8"))
    for node in original.select("main figure img, main figure video"):
        digest = sha256(base64.b64decode(node["src"].split(",", 1)[1])).hexdigest()
        asset = ROOT / "preview/lesson-2-2/media" / manifest[digest]["file"]
        assert sha256(asset.read_bytes()).hexdigest() == digest, asset
    script = (imports / "lesson.mjs").read_text(encoding="utf-8")
    for marker, key in (("molecularModels", "models"), ("molecularQuestions", "practice-bank")):
        encoded = script.split(f"const {marker} = ", 1)[1]
        assert json.JSONDecoder().raw_decode(encoded)[0] == json.loads(original.find(id=key).string)
    print("All 19 source formulas, original media, practice questions and deposited coordinates matched.")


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
                offline = PUBLIC / "_bioem" / "lesson-2-2" / f"lesson-2-2-{lang}.html"
                root = verify_lesson(page, offline.as_uri(), lang)
                verify_media(root)
                expect(root.locator("#lab-atlas canvas")).to_be_visible()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), lang
            page.close()
        browser.close()
    print("Bilingual Lesson 2.2 passed.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--browser")
    parser.add_argument("--origin")
    parser.add_argument("--source", type=Path)
    main(parser.parse_args())
