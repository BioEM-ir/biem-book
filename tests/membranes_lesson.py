"""Browser verification for the English and Persian Lesson 2.4 readers."""
import argparse
from pathlib import Path
import sys
from threading import Thread
from urllib.parse import urlsplit
from urllib.request import url2pathname

from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from serve import create_server


def exercise(page, address, lang, online):
    failures = []
    page.on("pageerror", lambda error: failures.append(str(error)))
    response = page.goto(address, wait_until="domcontentloaded")
    assert response is None or response.ok
    html = response.text() if online else Path(url2pathname(urlsplit(address).path)).read_text(encoding="utf-8")
    document = BeautifulSoup(html, "html.parser")
    assert len(document.select(".membrane-lesson figure.linked-figure img[src]")) == 64
    assert not document.select(".membrane-lesson svg.link-icon")
    root = page.locator(".membrane-lesson")
    expect(root.locator(".membrane-activity")).to_have_count(22)
    expect(root.locator("[data-image-line]")).to_have_count(64)
    expect(root.locator(".katex-display")).to_have_count(43)
    expect(root.locator(".lab-menu option")).to_have_count(20)
    expect(root.locator("[id^='membrane-s']")).to_have_count(15)
    expect(root.locator("[data-homework] input")).to_have_count(10)
    expect(root.locator(".membrane-guidance")).to_have_count(16)
    expect(root.locator('[data-membrane-structure]')).to_have_count(5)
    expect(root.locator('[data-membrane-simulation] iframe')).to_have_count(2)
    neuron = root.locator('[data-membrane-simulation="neuron"] iframe')
    expect(neuron).to_have_attribute("src", f"https://phet.colorado.edu/sims/html/neuron/latest/neuron_{lang}.html")

    model = root.locator('[data-membrane-structure="1BL8"]')
    model.scroll_into_view_if_needed()
    segment = model.locator(".backbone").first
    expect(segment).to_be_attached()
    start = segment.get_attribute("x1")
    model.locator('input[type="range"]').first.press("ArrowRight")
    assert segment.get_attribute("x1") != start

    # Check that every lab mounted actual controls or a plotted response.
    for i in range(1, 20):
        target = root.locator(f'[data-membrane-lab="{i}"]')
        assert target.locator("input,button,select,svg").count() > 0, (lang, i)
    nernst = root.locator('[data-membrane-lab="7"]')
    expect(nernst.locator(".membrane-result output").first).to_have_text("−89.02 mV")
    nernst.locator("select").select_option("2")
    expect(nernst.locator(".membrane-result output").first).to_have_text("−64.06 mV")
    transport = root.locator('[data-membrane-lab="2"]')
    old = transport.locator(".membrane-result output").nth(2).text_content()
    transport.locator('input[type="checkbox"]').uncheck()
    expect(transport.locator(".membrane-result output").nth(2)).to_have_text(old)
    expect(transport.locator(".membrane-result output").nth(3)).to_have_text("Channel closed" if lang == "en" else "کانال بسته است")

    pump = root.locator('[data-membrane-lab="4"]')
    for _ in range(5):
        pump.locator("button").first.click()
    expect(pump.locator(".membrane-result output").last).to_have_text("1 e" if lang == "en" else "۱ e")

    calculation = root.locator('[data-membrane-lab="17"]')
    calculation.locator("input").first.fill("20")
    calculation.locator("input").last.fill("-80")
    calculation.locator("button").click()
    expect(calculation.locator(".membrane-result output")).to_contain_text("Correct" if lang == "en" else "درست")

    structures = root.locator('[data-membrane-lab="19"]')
    expect(structures.locator("select option")).to_have_count(5)
    structures.locator("select").select_option("3")
    traces = structures.locator("svg .backbone")
    assert traces.count() > 3000
    before_rotation = traces.first.get_attribute("x1")
    structures.locator('input[type="range"]').first.press("ArrowRight")
    assert traces.first.get_attribute("x1") != before_rotation
    structures.locator("textarea").fill("Three curved arms")
    expect(structures.locator(".membrane-result output")).to_contain_text("/ 5")
    if online:
        with page.expect_download() as downloaded:
            root.locator("#download-lesson").click()
        assert downloaded.value.suggested_filename == f"lesson-2-4-{lang}.html"

    gallery = root.locator(".molecular-viewer")
    root.locator(".gallery-open").click()
    expect(gallery).to_be_visible()
    expect(gallery.locator("select option")).to_have_count(64)
    page.keyboard.press("+")
    expect(gallery.locator(".viewer-stage.magnified")).to_have_count(1)
    page.keyboard.press("0")
    expect(gallery.locator(".viewer-stage.magnified")).to_have_count(0)
    page.set_viewport_size({"width": 320, "height": 720})
    assert gallery.evaluate("dialog => dialog.scrollWidth <= dialog.clientWidth + 1")
    page.keyboard.press("Escape")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    root.locator(".lab-menu").select_option("virtual-lab-7")
    assert page.evaluate("location.hash") == "#virtual-lab-7"
    page.reload(wait_until="domcontentloaded")
    structures.locator("select").select_option("3")
    expect(structures.locator("textarea")).to_have_value("Three curved arms")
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
            exercise(page, f"http://{host}{args.base_url}/{prefix}chapters/biology/membranes-pumps-channels/", lang, True)
            page.close()
            print(f"Lesson 2.4 {lang}: public reader and interactions verified", flush=True)
        for lang in ("en", "fa"):
            page = browser.new_page(viewport={"width": 1366, "height": 900}, offline=True)
            file = ROOT / "_build" / "academy" / "_bioem" / "lesson-2-4" / f"lesson-2-4-{lang}.html"
            exercise(page, file.as_uri(), lang, False)
            page.close()
            print(f"Lesson 2.4 {lang}: standalone reader works offline", flush=True)
        browser.close()
        server.shutdown()


if __name__ == "__main__":
    main()
