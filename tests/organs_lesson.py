"""Check the Lesson 2.5 book routes and the standalone course download."""
import argparse
from pathlib import Path
import sys
from threading import Thread

from playwright.sync_api import sync_playwright, expect

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from serve import PUBLIC, create_server


def check(page, address, lang):
    response = page.goto(address, wait_until="domcontentloaded", timeout=90000)
    if response:
        assert response.ok, response.status
    root = page.locator(".organs-lesson")
    expect(root).to_have_attribute("lang", lang)
    expect(root).to_have_attribute("dir", "rtl" if lang == "fa" else "ltr")
    expect(root.locator("[data-lab]")).to_have_count(20)
    previews = root.locator("figure.organs-preview img[src^='https://images.openai.com/']")
    expect(previews).to_have_count(65)
    expect(previews.first).to_have_attribute("alt", "برش تاجی مغز" if lang == "fa" else "Coronal section of the brain")
    assert root.locator("a > svg").evaluate_all(
        "icons => icons.every(icon => icon.getBoundingClientRect().width <= 24)"
    ), "An external-link icon is wider than its text"
    expect(root.locator(".katex math")).to_have_count(43)
    expect(root.locator(".milestone")).to_have_count(41)
    expect(root.locator("#activity20")).to_contain_text("4.002 µV", timeout=30000)
    root.locator("#activity20 [data-choice='1']").click()
    expect(root.locator("#activity20")).to_contain_text("0.000 µV")
    expect(root.locator("#activity8")).to_contain_text("-50.09 mV")
    if lang == "fa":
        expect(root.locator("#s1")).to_contain_text("از سلول‌های منفرد تا بافت‌های زیستی")
        expect(root.locator("#activity20 [data-choice='1']")).to_have_text("با جهت مخالف")
        expect(root.locator("#stem")).to_contain_text("بافت")
    root.locator("#quiz input").nth(1).check()
    root.locator("#nextq").click()
    expect(root.locator("#quiz")).to_contain_text(
        "سؤال ۲ از ۲۰" if lang == "fa" else "Question 2 of 20", ignore_case=True
    )
    root.locator(".milestone").first.check()
    expect(root.locator("#milestones")).to_contain_text("۱ از ۴۱" if lang == "fa" else "1 of 41")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


def main(args):
    with sync_playwright() as pw, create_server(args.base_url, quiet=True) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=args.browser)
        origin = args.origin or f"http://127.0.0.1:{server.server_port}"
        try:
            for lang, prefix, width in [("en", "", 1366), ("fa", "fa/", 375)]:
                page = browser.new_page(viewport={"width": width, "height": 850})
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                check(page, f"{origin}{args.base_url}/{prefix}chapters/biology/cells-to-organs/", lang)
                expect(page.locator("[data-mark-read]")).to_have_count(1)
                expect(page.locator("#outline-panel a[href='#s1']")).to_have_count(1)
                page.close()
                if not args.origin:
                    local = browser.new_page(offline=True)
                    local.on("pageerror", lambda e: errors.append(str(e)))
                    check(local, (PUBLIC / f"_bioem/lesson-2-5/lesson-2-5-{lang}.html").as_uri(), lang)
                    local.close()
                assert not errors, errors
                print(f"Lesson 2.5 passed in the {lang} reader.", flush=True)
        finally:
            browser.close()
            server.shutdown()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--browser")
    parser.add_argument("--base-url", default="")
    parser.add_argument("--origin")
    main(parser.parse_args())
