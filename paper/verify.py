"""Check the published PDF and make small, readable four-page contact sheets."""
import csv
import json
import subprocess
from pathlib import Path

from PIL import Image
from pypdf import PdfReader

paper = Path("the-last-change-window.pdf")
reader = PdfReader(paper)
assert len(reader.pages) == len(reader.outline) == 18
sources = json.loads(Path("paper/sources.json").read_text(encoding="utf-8"))
notes = Path("RESEARCH.md").read_text(encoding="utf-8")
links = set()
for i, page in enumerate(reader.pages, 1):
    text = page.extract_text()
    assert len(text) > (200 if i == 1 else 760), (i, len(text))
    assert 595 < page.mediabox.width < 596 and 841 < page.mediabox.height < 842
    for item in page.get("/Annots", []):
        obj = item.get_object()
        if obj.get("/A", {}).get("/URI"):
            links.add(obj["/A"]["/URI"])
    clean = " ".join(text.split())
    if i == 2:
        assert "72 hours" in clean and "Earlier verification" in clean
    if i == 3:
        assert "9,791" in clean and "In a release" in clean
    if i == 8:
        assert "8 / 12" in clean and clean.count("12 / 12") == 2
    if i == 14:
        assert "14:01" in clean and "168" in clean
    if i == 11:
        assert "1,054" in clean and "1,891" in clean
    if i == 12:
        assert "159" in clean
for org, title, locator, url, note, application in sources:
    assert url in links and url in notes and note in notes and application in notes, title
print(f"Verified {len(reader.pages)} pages, 18 bookmarks and {len(sources)} source links.")

build = Path(".build")
build.mkdir(exist_ok=True)
previews = Path("preview")
previews.mkdir(exist_ok=True)
subprocess.run(["pdftoppm", "-scale-to", "1280", "-png", str(paper), str(build/"page")], check=True)
files = sorted(build.glob("page-*.png"))
assert len(files) == 18
w, h, gutter = 646, 914, 14
for first in range(0,18,4):
    sheet = Image.new("RGB",(2*w + 3*gutter,(h + 2*gutter if first==16 else 2*h + 3*gutter)),"#DFE7EA")
    for i, file in enumerate(files[first:first+4]):
        with Image.open(file) as page:
            assert page.getextrema()[0][1] - page.getextrema()[0][0] > 150
            page = page.convert("RGB").resize((w,h),Image.Resampling.LANCZOS)
            sheet.paste(page,(gutter + i%2*(w+gutter),gutter + i//2*(h+gutter)))
            if first == 0 and i == 0:
                page.save(previews/"cover.png", optimize=True)
    sheet.save(previews/f"pages-{first+1:02}-{min(first+4,len(files)):02}.jpg",quality=88,optimize=True)
print("Rendered all pages. PDF size",paper.stat().st_size)

# The text edition and repository use the very same figures as the PDF.
figures = json.loads((build/"figures.json").read_text(encoding="utf-8"))
assert set(figures) == {"reading", "trade", "funnel", "stock", "clock", "paths", "swap", "grid", "check"}
for name,(page,x,y,w,h) in figures.items():
    subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-singlefile",
                    "-r","216", "-x",str(round(3*x)), "-y",str(round(3*y)),
                    "-W",str(round(3*w)), "-H",str(round(3*h)),
                    "-png",str(paper), str(previews/name)],check=True)
    assert (previews/f"{name}.png").stat().st_size > 5000

with Path("case/results.csv").open(encoding="utf-8",newline="") as stream:
    results = list(csv.DictReader(stream))
assert [r["total"] for r in results] == ["87","87","87","87","87","159"]
with Path("case/sensitivity.csv").open(encoding="utf-8",newline="") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 1891 and sum("A" in r["selected"] for r in rows)==1054
print("Verified all six scenarios and 1,891 timing pairs.")
