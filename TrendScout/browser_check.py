from pathlib import Path
from playwright.sync_api import sync_playwright
import os, sys

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    for url in [Path("TrendScout.html").resolve().as_uri(), *sys.argv[1:]]:
        page = b.new_page(viewport={"width": 1360, "height": 920})
        page.set_default_timeout(4000)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url)
        page.wait_for_selector("article")
        assert page.locator("article").count() == 112
        page.screenshot(path="ts.png") if os.getenv("CAPTURE") else None
        ref = page.locator("article .photo").first.screenshot()
        page.set_input_files("#upload", {"name":"test.png","mimeType":"image/png","buffer":ref})
        page.wait_for_selector("#preview")
        assert page.locator(".name").first.inner_text() == "Field Jacket"
        page.click("#discard")
        page.click("#quiz")
        page.select_option("#pdepartment","Men")
        page.select_option("#pstyle","Festive")
        page.select_option("#pmax","2500")
        page.click("#apply")
        assert page.get_attribute("#you","aria-pressed")=="true" and page.locator("article").count()
        page.click("#quiz")
        page.click("#forget")
        page.click(".heart")
        page.click("#you")
        assert page.locator(".name").first.inner_text() == "Denim Jacket"
        page.click("#saved")
        page.click("article .photo")
        assert "2,290" in page.inner_text(".pick")
        page.click(".mini button")
        assert page.inner_text("#item") == "Denim Jacket"
        page.click("dialog[open] .close")
        page.reload()
        page.click("#saved")
        assert page.locator("article").count() == 1
        page.click("#all")
        page.fill("#search", "denim")
        assert page.locator("article").count() >= 3
        page.select_option("#color", "Indigo")
        assert page.locator("article").count() == 1
        page.select_option("#budget", "1500")
        assert page.locator("article").count() == 0
        page.click("#reset")
        page.select_option("#sort", "1")
        assert "790" in page.locator(".cost").first.inner_text()
        page.set_viewport_size({"width": 375, "height": 800})
        page.select_option("#category", "Dresses")
        assert page.locator("article").count() == 19
        page.click(".photo")
        assert page.evaluate(
            'document.documentElement.scrollWidth<=innerWidth && document.querySelector("dialog[open]").scrollWidth<=document.querySelector("dialog[open]").clientWidth'
        )
        assert not errors, errors
        print("Passed", url)
        page.close()
    b.close()
