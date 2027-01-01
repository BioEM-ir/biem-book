"""Check the Lesson 2.3 reading, media, lab controls and standalone editions."""
import argparse
from pathlib import Path
import sys
from threading import Thread
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
ROUTE = "chapters/biology/mitochondria/"
sys.path.insert(0, str(ROOT / "scripts"))
from serve import create_server


def exercise(page, address, lang, online):
    failures = []
    page.on("pageerror", lambda error: failures.append(str(error)))
    response = page.goto(address, wait_until="domcontentloaded")
    assert response is None or response.ok
    if online:
        document = BeautifulSoup(response.text(), "html.parser")
        assert document.body["data-status"] == "published"
        assert len(document.select(".mitochondria-lesson figure.linked-figure img[src]")) == 95
        assert not document.select("svg.link-icon")
        assert len(document.select(".mitochondria-lesson iframe[src]")) >= 6
        assert len(document.select(".mitochondria-lesson video[src]")) == 2

    reader = page.locator(".mitochondria-lesson")
    expect(reader.locator(".gallery-open")).to_be_visible()
    if not online:
        expect(reader.locator(".mito-video iframe[src]")).to_have_count(0)
        animation = reader.locator(".mito-video").filter(has=page.locator(".mito-load-video")).first
        animation.locator("button").click()
        expect(animation.locator('[role="status"]')).to_be_visible()
    expect(reader.locator(".lab-menu option")).to_have_count(22)
    expect(reader.locator(".katex-display")).to_have_count(26)
    expect(reader.locator(".membrane-guidance")).to_have_count(18)
    expect(reader.locator("[data-mito-homework] input")).to_have_count(12)

    def lab(number):
        return reader.locator(f'[data-mito-lab="{number}"]')

    def result(number, index):
        return lab(number).locator(".membrane-result output").nth(index)

    for number in range(1, 22):
        assert lab(number).locator("input,button,select").count() > 0, (lang, number)
    lab(1).locator("select").select_option("2")
    expect(result(1, 0)).to_have_text("0")
    expect(result(1, 1)).to_have_text("B")
    expect(result(2, 0)).to_have_text("−30")
    expect(result(5, 0)).to_have_text("820")

    for route, expected in [("0", "10"), ("1", "6")]:
        lab(10).locator("select").select_option(route)
        for _ in range(6):
            lab(10).locator("button").last.click()
        expect(result(10, 1)).to_have_text(expected)
    expect(result(11, 1)).to_have_text("186.9")
    expect(result(11, 2)).to_have_text("−18.03")
    lab(11).locator("button").last.click()
    expect(result(11, 2)).to_have_text("0.00")
    lab(12).get_by_role("button", name="120°", exact=True).click()
    expect(lab(12).locator("svg")).to_contain_text("120°")
    expect(result(13, 1)).to_have_text("2.67")
    expect(result(14, 5)).to_have_text("32.0")
    lab(14).locator("select").select_option("1")
    expect(result(14, 5)).to_have_text("30.0")
    expect(result(15, 0)).to_have_text("52%")
    expect(result(19, 5)).to_have_text("76.5%")
    expect(result(20, 0)).to_have_text("274.5×")
    expect(reader.locator('[data-mito-figure="14"] path')).not_to_have_count(0)

    notebook = lab(17).locator("input").first
    notebook.fill("hiPS")
    expect(result(17, 0)).to_have_text("1 / 6")
    lab(18).locator("select").select_option("2")
    lab(18).locator("input").first.fill("Cryo-EM")
    expect(result(18, 0)).to_have_text("1 / 4")
    with page.expect_download() as downloaded:
        lab(18).locator("button").last.click()
    assert "Cryo-EM" in downloaded.value.path().read_text(encoding="utf-8")

    viewer = reader.locator('[data-mito-structure="5XTD"]').first
    viewer.scroll_into_view_if_needed()
    canvas = viewer.locator("canvas")
    expect(canvas).to_be_visible()
    before = canvas.evaluate("node => node.toDataURL()")
    viewer.locator('input[type="range"]').first.press("ArrowRight")
    assert canvas.evaluate("node => node.toDataURL()") != before

    lab("exam").locator('input[type="radio"]').nth(1).check()
    lab("exam").locator("button").nth(22).click()
    expect(lab("exam").locator(".membrane-note").last).to_contain_text("1 / 20")
    expect(lab("progress").locator('input[type="checkbox"]')).to_have_count(46)
    lab("progress").locator('input[type="checkbox"]').first.check()
    expect(result("progress", 0)).to_have_text("1 / 46")

    reader.locator(".gallery-open").click()
    gallery = reader.locator(".molecular-viewer")
    expect(gallery).to_be_visible()
    expect(gallery.locator("select option")).to_have_count(95)
    page.keyboard.press("+")
    expect(gallery.locator(".viewer-stage.magnified")).to_have_count(1)
    page.keyboard.press("Escape")
    page.set_viewport_size({"width": 360, "height": 780})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    reader.locator(".lab-menu").select_option("virtual-lab-7")
    assert page.evaluate("location.hash") == "#virtual-lab-7"

    if online:
        with page.expect_download() as html:
            reader.locator("#download-lesson").click()
        assert html.value.suggested_filename == f"lesson-2-3-{lang}.html"
        page.reload(wait_until="domcontentloaded")
        expect(notebook).to_have_value("hiPS")
        expect(result("progress", 0)).to_have_text("1 / 46")
    assert not failures, failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="/biem-book")
    parser.add_argument("--browser")
    args = parser.parse_args()
    with create_server(args.base_url, quiet=True) as server, sync_playwright() as runtime:
        Thread(target=server.serve_forever, daemon=True).start()
        host = f"127.0.0.1:{server.server_port}"
        browser = runtime.chromium.launch(executable_path=args.browser)
        for lang, prefix in [("en", ""), ("fa", "fa/")]:
            page = browser.new_page(viewport={"width": 1366, "height": 900}, reduced_motion="reduce")
            page.route("https://**/*", lambda route: route.abort())
            page.route("http://**/*", lambda route: route.continue_() if urlsplit(route.request.url).netloc == host else route.abort())
            exercise(page, f"http://{host}{args.base_url}/{prefix}{ROUTE}", lang, True)
            page.close()
            print(f"Lesson 2.3 {lang}: public reader and interactions verified", flush=True)
        for lang in ("en", "fa"):
            page = browser.new_page(viewport={"width": 1366, "height": 900}, offline=True)
            file = ROOT / "_build" / "academy" / "_bioem" / "lesson-2-3" / f"lesson-2-3-{lang}.html"
            exercise(page, file.as_uri(), lang, False)
            page.close()
            print(f"Lesson 2.3 {lang}: standalone reader works offline", flush=True)
        browser.close()
        server.shutdown()


if __name__ == "__main__":
    main()
