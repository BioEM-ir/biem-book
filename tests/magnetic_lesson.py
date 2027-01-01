"""Check Lesson 2.6's media, controls and downloadable reader in both languages."""
import argparse
from pathlib import Path
import sys
from threading import Thread
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
ROUTE = "chapters/biology/magnetic-field-effects/"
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
        assert len(document.select(".magnetic-lesson figure.linked-figure img[src]")) == 55
        assert not document.select("svg.link-icon")
        assert document.select(".magnetic-video video[src]")

    reader = page.locator(".magnetic-lesson")
    expect(reader.locator(".gallery-open")).to_be_visible()
    expect(reader.locator(".lab-menu option")).to_have_count(19)
    expect(reader.locator(".katex-display")).to_have_count(36)
    expect(reader.locator(".membrane-guidance")).to_have_count(16)
    expect(reader.locator("[data-mag-homework] input")).to_have_count(10)
    models = reader.locator("[data-mag-structure]").evaluate_all("nodes => nodes.map(n=>n.dataset.magStructure)")
    assert {"1HHO", "2HHB", "6PU0", "9BPJ", "2FFX"} == set(models)

    def lab(number):
        return reader.locator(f'[data-magnetic-lab="{number}"]')

    def result(number, index):
        return lab(number).locator(".membrane-result output").nth(index)

    for number in range(1, 19):
        assert lab(number).locator("input,button,select").count() > 0, (lang, number)
    expect(result(1, 1)).to_have_text("−21.61 A/m")
    lab(1).locator("select").select_option("2")
    expect(result(1, 0)).to_have_text("4.00 ppm")
    expect(result(2, 0)).to_have_text("9.89 ppm")
    lab(2).get_by_role("button", name="7 T", exact=True).click()
    expect(result(2, 0)).to_have_text("23.07 ppm")
    expect(result(3, 0)).to_have_text("4 / 4")
    expect(result(4, 1)).to_have_text("0.459 ppm")
    expect(result(5, 1)).to_have_text("4.580e-16 A·m²")
    expect(result(6, 0)).to_have_text("1.732e-20 N·m")
    lab(6).locator("button").click()
    expect(result(6, 0)).to_have_text("0.000e+0 N·m")
    expect(result(8, 0)).to_have_text("0.707")
    lab(8).locator('input[type="checkbox"]').check()
    expect(result(8, 0)).to_have_text("−0.707")
    expect(result(8, 1)).to_have_text("0.500")
    expect(result(10, 0)).to_have_text("69.4%")
    expect(result(11, 0)).to_have_text("30.00 mV")
    expect(result(13, 0)).to_have_text("0.0079 V/m")
    lab(13).locator("button").click()
    expect(result(13, 0)).to_have_text("0.0000 V/m")
    expect(result(17, 0)).to_have_text("0.794")
    expect(result(18, 0)).to_have_text("0.510 ppm")
    expect(result(18, 1)).to_have_text("62.5%")

    worksheet = lab(15)
    for field in worksheet.locator('input,textarea').all():
        field.fill("Observed")
    expect(result(15, 0)).to_have_text("1 / 4")
    with page.expect_download() as downloaded:
        worksheet.locator("button").click()
    assert "Observed" in downloaded.value.path().read_text(encoding="utf-8")

    viewer = reader.locator('[data-mag-structure="1HHO"]').first
    viewer.scroll_into_view_if_needed()
    canvas = viewer.locator("canvas")
    expect(canvas).to_be_visible()
    before = canvas.evaluate("node => node.toDataURL()")
    viewer.locator('input[type="range"]').first.press("ArrowRight")
    assert canvas.evaluate("node => node.toDataURL()") != before
    assert viewer.locator('input[type="checkbox"]').count() >= 3

    lab("exam").locator('input[type="radio"]').nth(1).check()
    lab("exam").locator("[data-submit-exam]").click()
    expect(lab("exam").locator("[role=status]").last).to_contain_text("1 / 20")
    expect(lab("progress").locator('input[type="checkbox"]')).to_have_count(45)
    lab("progress").locator('input[type="checkbox"]').first.check()
    expect(result("progress", 0)).to_have_text("1 / 45")

    reader.locator(".gallery-open").click()
    gallery = reader.locator(".molecular-viewer")
    expect(gallery).to_be_visible()
    expect(gallery.locator("select option")).to_have_count(55)
    page.keyboard.press("+")
    expect(gallery.locator(".viewer-stage.magnified")).to_have_count(1)
    page.keyboard.press("Escape")
    page.set_viewport_size({"width": 360, "height": 780})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    reader.locator(".lab-menu").select_option("virtual-lab-17")
    assert page.evaluate("location.hash") == "#virtual-lab-17"
    if online:
        with page.expect_download() as html:
            reader.locator("#download-lesson").click()
        assert html.value.suggested_filename == f"lesson-2-6-{lang}.html"
        page.reload(wait_until="domcontentloaded")
        expect(result("progress", 0)).to_have_text("1 / 45")
        expect(worksheet.locator("textarea").first).to_have_value("Observed")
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
            print(f"Lesson 2.6 {lang}: public reader and interactions verified", flush=True)
        for lang in ("en", "fa"):
            page = browser.new_page(viewport={"width": 1366, "height": 900}, offline=True)
            file = ROOT / "_build" / "academy" / "_bioem" / "lesson-2-6" / f"lesson-2-6-{lang}.html"
            exercise(page, file.as_uri(), lang, False)
            page.close()
            print(f"Lesson 2.6 {lang}: standalone reader works offline", flush=True)
        browser.close()
        server.shutdown()


if __name__ == "__main__":
    main()
