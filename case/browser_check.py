"""Check the standalone workshop in a browser against the independent Python replay."""
from pathlib import Path
from shutil import which
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from playwright.sync_api import sync_playwright
from model import plan

html = Path("workshop.html")
scenarios = {"Extraction": {}, "Summary": dict(saved=18),
             "Late correction": dict(rework=13), "Extra slot": dict(slots=3),
             "Missing proof": dict(passes=False), "Monday slips": dict(monday_delay=1),
             "Rules catch up": dict(cutoff=132)}


def compare(page, **settings):
    common = {k:v for k,v in settings.items() if k in ("slots","cutoff","passes","monday_delay")}
    for i, result in enumerate([plan(0,0,**common),plan(**settings),plan(24,0,**common)]):
        row = page.locator("#compare tr").nth(i).locator("td").all_text_contents()
        hour, minute = divmod(result["ready"] + 780, 60)
        expected = [f"{hour}:{minute:02}",result["selected"],result["verified"] or "None",
                    f"{result['on_time']}/3",str(result["total"])]
        assert row[1:] == expected, (row,expected)


Path("preview").mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=which("google-chrome") or which("chromium"))
    page = browser.new_page(viewport={"width":1220,"height":820}, offline=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(html.resolve().as_uri())
    compare(page)
    page.screenshot(path="preview/workshop.png",full_page=True)
    for label, settings in scenarios.items():
        page.get_by_role("button", name=label, exact=True).click()
        compare(page,**settings)
    page.get_by_role("button", name="Extraction", exact=True).click()
    page.locator("#rework").press("Home")
    for delta in range(1,14):
        page.locator("#rework").press("ArrowRight")
        compare(page,rework=delta)
    page.locator("#capacity").select_option("1")
    page.locator("#failure").check()
    compare(page,slots=1,passes=False,rework=13)
    page.set_viewport_size({"width":375,"height":812})
    page.get_by_role("button", name="Monday slips",exact=True).click()
    compare(page,monday_delay=1)
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    assert not errors, errors
    browser.close()
with ZipFile("workshop.zip","w") as archive:
    archive.writestr(ZipInfo("workshop.html"),html.read_bytes(),compress_type=ZIP_DEFLATED)
print("Workshop passed seven presets, 13 rework settings, capacity and mobile checks.")
