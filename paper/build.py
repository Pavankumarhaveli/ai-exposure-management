"""Typeset the Markdown paper, draw figures from the replay and render annotated sources."""
import json
import sys
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "case"))
from model import CASE, cases, grid, plan

URL = "https://github.com/Pavankumarhaveli/ai-exposure-management"
FONT = Path("/usr/share/fonts/truetype")
for family, file in [
    ("Body", "Lato-Regular.ttf"), ("Strong", "Lato-Bold.ttf"),
    ("Black", "Lato-Heavy.ttf"), ("Title", "LiberationSerif-Regular.ttf"),
    ("Accent", "LiberationSerif-Italic.ttf"),
]:
    pdfmetrics.registerFont(TTFont(family, str(next(FONT.rglob(file)))))

W, H = A4
M = 48
R = W - M
B = R - M
NAVY, INK, SLATE = "#1C2044", "#272944", "#565A75"
TEAL, MINT, ICE = "#4438AD", "#FFCF52", "#F0EEFD"
COPPER, WARM, FOAM = "#9B421B", "#FFE4B1", "#FBFAF5"
LILAC = "#CBC6FF"
GRAY, LIGHT, RULE = "#F5F5F9", "#DADEFF", "#D5D5E3"
WHITE = "#FFFFFF"
C = canvas.Canvas(str(ROOT / "the-last-change-window.pdf"), pagesize=A4,
                  pageCompression=1, invariant=1, lang="en-GB")
C.setTitle("The last change window | When does AI get a security fix verified sooner?")
C.setAuthor("@Pavankumarhaveli")
C.setSubject("Evaluating AI in vulnerability and exposure management through a banking case")
C.setCreator("Pavankumarhaveli / AI and exposure management")


def width(s, font, size):
    return pdfmetrics.stringWidth(s, font, size)


def rect(x, y, w, h, colour):
    C.setFillColor(HexColor(colour))
    C.rect(x, H - y - h, w, h, fill=1, stroke=0)


def dot(x, y, radius, colour, centre=None):
    C.setFillColor(HexColor(colour))
    C.circle(x, H-y, radius, fill=1, stroke=0)
    if centre:
        dot(x, y, radius * .51, centre)


def line(x, y, x2, y2, colour=RULE, weight=0.7, dashed=False):
    C.setLineWidth(weight)
    C.setStrokeColor(HexColor(colour))
    C.setDash([4, 4] if dashed else [])
    C.line(x, H-y, x2, H-y2)
    C.setDash([])


def label(s, x, y, font="Body", size=11, colour=INK, align="left", link=None):
    w = width(s, font, size)
    start = x - (w if align == "right" else w / 2 if align == "center" else 0)
    assert start >= 0 and start + w <= W and 0 < y < H, (s, x, y)
    C.setFont(font, size)
    C.setFillColor(HexColor(colour))
    C.drawString(start, H - y, s)
    if link:
        C.linkURL(link, (start, H-y-3, start+w, H-y+size), relative=0, thickness=0)


def fit(s, font, size, space, minimum=9.5):
    size = min(size, size * space / width(s, font, size))
    assert size >= minimum, (s, size)
    return size


def wrap(s, font, size, limit):
    lines = []
    for word in s.split():
        if lines and width(lines[-1] + " " + word, font, size) <= limit:
            lines[-1] += " " + word
        else:
            assert width(word, font, size) <= limit, word
            lines.append(word)
    if len(lines) > 1 and len(lines[-1].split()) == 1:
        prev = lines[-2].rsplit(" ", 1)
        if len(prev) == 2 and width(prev[1]+" "+lines[-1], font, size) <= limit:
            lines[-2:] = [prev[0], prev[1] + " " + lines[-1]]
    return lines


def paragraph(s, x, y, limit, font, size, leading, colour, render):
    rows = wrap(s, font, size, limit)
    if render:
        for i, row in enumerate(rows):
            label(row, x, y + size * .82 + i * leading, font, size, colour)
    return len(rows) * leading


def mark(n, title):
    C.bookmarkPage("p" + str(n))
    C.addOutlineEntry(title, "p" + str(n))


def cover():
    mark(1, "The last change window")
    rect(0, 0, W, H, NAVY)
    rect(M,47,22,4,MINT)
    label("EXPOSURE MANAGEMENT     /     BANKING",M+32,52,"Black",9,MINT)
    label("WHITE PAPER",R,52,"Black",9,LIGHT,"right")
    line(M,72,R,72,"#4C5074")
    label("The last",M-2,166,"Title",66,WHITE)
    label("change window",M-2,230,"Title",66,WHITE)
    label("When does AI get a security fix",M,297,"Accent",29,MINT)
    label("verified sooner?",M,331,"Accent",29,MINT)
    # Three services, with the two outside rows trading the Friday slot.
    x1, x2 = M+125, R-125
    label("RULES",M,421,"Black",9,LIGHT)
    label("AI ASSISTED",R,421,"Black",9,LIGHT,"right")
    for i, name in enumerate(["Statements","Account access","Card payments"]):
        j=2-i
        p,q=460+70*i,460+70*j
        col=[LILAC,"#8392C1",MINT][i]
        label(name,M,p+4,"Strong",13,col)
        label(name,R,q+4,"Strong",13,col,"right")
        for colour,weight in [(NAVY,16),(col,7)]:
            C.setStrokeColor(HexColor(colour))
            C.setLineWidth(weight)
            C.bezier(x1,H-p,x1+114,H-p,x2-114,H-q,x2,H-q)
        dot(x1,p,7,col,NAVY)
        dot(x2,q,7,col,NAVY)
    for side,align in [(M,"left"),(R,"right")]:
        for num,day in enumerate(["FRIDAY","FRIDAY","MONDAY"]):
            label(day,side,481+70*num,"Black",8.2,LIGHT,align)
    line(M,686,R,686,"#4C5074")
    label("Three services. Two slots. One weekend.",M,729,"Title",22,WHITE)
    label("A field guide with an interactive decision exercise",M,755,"Body",12,LIGHT)
    label("@Pavankumarhaveli",M,798,"Black",10,MINT,link=URL)
    label("INDEPENDENT RESEARCH",R,798,"Black",8.6,LIGHT,"right")
    C.showPage()


def frame(n, topic, title):
    mark(n, title)
    label("THE LAST CHANGE WINDOW", M, 39, "Black", 9, TEAL)
    label("AI    /    EXPOSURE MANAGEMENT", R, 39, "Strong", 9, SLATE, "right")
    line(M, 53, R, 53)
    rect(M, 74, 15, 5, MINT)
    label(topic.upper(), M+24, 80, "Black", 9, TEAL)
    label(title, M-1, 120, "Title", fit(title, "Title", 30.5, B), NAVY)
    line(M, 789, R, 789)
    name, link = "Research and case files", URL
    if n in (3,4,5,17,18):
        name,link="Evidence review",URL+"/blob/main/RESEARCH.md"
    if n in (6,7,10,12):
        name,link="Reproduce the calculation",URL+"/blob/main/case/README.md"
    if n == 8:
        name,link="Inspect all twelve answers",URL+"/blob/main/reading/README.md"
    if n in (2,9,11,14):
        name,link="Download the interactive exercise",URL+"/raw/refs/heads/main/workshop.zip"
    if n in (13,15,16):
        name,link="Use the pilot worksheet",URL+"/blob/main/pilot.md"
    label("Pavankumarhaveli    /    " + name, M, 810, "Strong", 9, TEAL, link=link)
    label(f"{n:02}    /    18", R, 810, "Black", 9, SLATE, "right")


CROPS = {}
RUNS = list(cases())


def caption(s,y):
    label(s,M,y,"Strong",fit(s,"Strong",9.5,B,8.8),SLATE)


def trade(y):
    base, ai = RUNS[0],RUNS[2]
    w=B/2
    for i,(name,k,colour) in enumerate([("CARD PAYMENTS","A",NAVY),("STATEMENT EXPORT","C",MINT)]):
        x=M+i*w
        delta=base[k]-ai[k]
        rect(x,y,w,116,colour)
        main=WHITE if not i else NAVY
        label(name,x+18,y+24,"Black",9.5,MINT if not i else NAVY)
        label(f"{abs(delta)} hours",x+16,y+69,"Title",36,main)
        label("Earlier verification" if delta>0 else "Later verification",x+18,y+96,"Strong",12,main)
    caption("FIG. 1    /    Assumed results relative to rules. Account access stays on Friday.",y+134)


def funnel(y):
    w=B/4
    for i,(value,name,bg) in enumerate([("9,791","Possible issues",NAVY),("99","Private reports",TEAL),
                                        ("55","Fixes",ICE),("14","In a release",MINT)]):
        x=M+i*w
        colour=WHITE if i<2 else NAVY
        rect(x,y,w+.1,91,bg)
        label(value,x+12,y+45,"Title",31,colour)
        label(name,x+12,y+71,"Strong",11,colour)
    rect(M,y+96,B,31,GRAY)
    label("VERIFIED AT THE BANK",M+13,y+116,"Black",9.5,TEAL)
    label("Outside the pilot’s scope",R-12,y+116,"Strong",11,NAVY,"right")
    caption("FIG. 2    /    GitHub and Microsoft [1]. Six projects. Counts at different stages, 15 November 2026.",y+145)


def stock(y):
    w=(B-10)/2
    for i,(name,value,desc) in enumerate([("RESOLVED REPORTS","135 to 62 days","Average time to resolution"),
                                           ("UNRESOLVED REPORTS","+131%","Growth in open valid reports")]):
        x=M+i*(w+10)
        rect(x,y,w,103,GRAY if not i else WARM)
        label(name,x+14,y+22,"Black",9.5,TEAL if not i else COPPER)
        label(value,x+13,y+61,"Title",29,NAVY)
        label(desc,x+14,y+85,"Strong",11,INK)
    caption("FIG. 3    /    HackerOne platform data [5], 2024–2026. The two measures cover different groups.",y+121)


def time_stamp(t):
    h,m=divmod(780+t,60)
    return f"{h:02}:{m:02}"


def times(y, rows, start, end, top):
    x0=M+144
    tick=lambda t:x0+(B-161)*(t-start)/(end-start)
    cutoff=tick(120)
    bottom=y+33+28*len(rows)
    rect(x0,y+22,cutoff-x0,bottom-y-22,ICE)
    rect(cutoff,y+22,tick(end)-cutoff,bottom-y-22,WARM)
    label(top,M,y+12,"Black",8.8,SLATE)
    label(time_stamp(start),x0,y+12,"Strong",9.5,SLATE)
    label("15:00   CUTOFF",cutoff,y+12,"Black",9.5,NAVY,"center")
    label(time_stamp(end),tick(end),y+12,"Strong",9.5,SLATE,"right")
    for i,(name,t) in enumerate(rows):
        yy=y+41+i*28
        x=tick(t)
        ok=t<=120
        colour=TEAL if ok else COPPER
        label(name,M,yy+4,"Strong",10.7,INK)
        line(x0,yy,x,yy,colour,2.4)
        dot(x,yy,5.3,colour,WHITE)
        label(time_stamp(t),x+9,yy+3.8,"Black",10,colour)
    line(cutoff,y+18,cutoff,bottom,NAVY,1.05,True)


def clock(y):
    times(y,[(r["id"]+"   "+r["service"],r["ready"]) for r in CASE["changes"]],75,145,"RULES BASELINE")
    caption("FIG. 4    /    Friday, UTC. Each dot is a completed submission. The board accepts the cutoff minute.",y+135)


def paths(y):
    rows=[(name,r["ready"]) for name,r in zip(["Rules","AI summary","AI extraction","Extraction + rework","Structured feed"],RUNS)]
    times(y,rows,100,140,"CARD PAYMENTS")
    caption("FIG. 5    /    Submission time by approach, UTC. Only the third and fifth rows make the cutoff.",y+191)


def swap(y):
    base, ai = RUNS[0],RUNS[2]
    for i,(s,a,b) in enumerate([("SERVICE","RULES","AI EXTRACTION"),
                                 ("A   Card payments","Mon   18:00","Fri   18:00"),
                                 ("B   Account access","Fri   18:00","Fri   18:00"),
                                 ("C   Statement export","Fri   18:00","Mon   18:00"),
                                 ("Sum of hours open",str(base["total"]),str(ai["total"]))]):
        yy=y+i*29
        rect(M,yy,B,29,[NAVY,ICE,WHITE,WARM,GRAY][i])
        for j,(x,v) in enumerate([(M+12,s),(M+223,a),(M+366,b)]):
            label(v,x,yy+19,"Black" if i in (0,4) or j==2 else "Strong",9.6 if not i else 11,
                  WHITE if i==0 else NAVY)
    caption("FIG. 6    /    Verification time in UTC. The two routes finish different work on Friday.",y+162)


def grid_chart(y):
    left=M+38
    dx,dy=4.1,4.4
    # Each cell is coloured by the same function that exports sensitivity.csv.
    for cell in grid():
        row=30-cell["extra"]
        rect(left+dx*cell["saved"],y+dy*row,dx+.08,dy+.08,TEAL if "A" in cell["selected"] else WARM)
    for t in [0,10,20,30]:
        label(str(t),left-9,y+(30-t)*dy+5,"Strong",9.5,SLATE,"right")
    for t in range(0,61,10):
        label(str(t),left+t*dx+2,y+151,"Strong",9.5,SLATE,"center")
    for t in (10,20):
        line(left,y+dy*t+2,left+dx*61,y+dy*t+2,WHITE,.45)
    for i,(gross,extra) in enumerate([(18,8),(32,8)]):
        xx,yy=left+gross*dx+2,y+(30-extra)*dy+2
        dot(xx,yy,8,NAVY)
        label(str(i+1),xx,yy+3.2,"Black",8.7,WHITE,"center")
    x=M+314
    label("READ THE GRID",x,y+12,"Black",9,TEAL)
    label("Up   /   Extra review, min",x,y+32,"Strong",10.3,NAVY)
    label("Right   /   Preparation saved, min",x,y+48,"Strong",10.3,NAVY)
    for i,(col,s) in enumerate([(WARM,"1   Summary misses"),(TEAL,"2   Extraction qualifies")]):
        rect(x,y+67+i*21,12,12,col)
        label(s,x+19,y+77+i*21,"Strong",10.5,INK)
    label("Boundary",x,y+129,"Black",9.4,TEAL)
    label("Net saving of 12 minutes",x,y+145,"Strong",10.4,NAVY)
    caption("FIG. 7    /    Purple includes the cutoff. Amber misses it. Each cell represents one timing pair.",y+175)


def check(y):
    label("HOURS UNTIL VERIFICATION, SUMMED ACROSS CHANGES",M,y+12,"Black",9,SLATE)
    for i,(name,k) in enumerate([("Rules",0),("AI extraction",2),("Missing proof",5)]):
        yy=y+26+32*i
        row=RUNS[k]
        length=1.87*row["total"]
        label(name,M,yy+15,"Strong",11,INK)
        rect(M+115,yy,length,21,[SLATE,TEAL,COPPER][i])
        label(str(row["total"])+" h",M+125+length,yy+15,"Black",11,NAVY)
    caption("FIG. 8    /    Inconclusive verification leaves two changes open over the weekend.",y+138)


def reading(y):
    import csv
    with (ROOT / "reading/comparison.csv").open(encoding="utf-8") as file:
        rows = list(csv.reader(file))[1:]
    cells = M+124
    dw = 24.6
    label("CASE", M, y+13, "Black", 9, SLATE)
    label("EXACT", R-5, y+13, "Black", 9, SLATE, "right")
    for j,row in enumerate(rows):
        label(row[0],cells+j*dw+10,y+13,"Strong",9.3,SLATE,"center")
    for i,name in enumerate(["Literal rules","AI   /   forward","AI   /   reverse"]):
        yy = y+21+i*29
        label(name,M,yy+15,"Strong",11,NAVY)
        matches = 0
        for j,row in enumerate(rows):
            ok = row[1] == row[i+2]
            matches += int(ok)
            rect(cells+j*dw,yy,21,21,TEAL if ok else WARM)
            label("=" if ok else "H",cells+j*dw+10.5,yy+14.5,"Black",11,WHITE if ok else COPPER,"center")
        label(str(matches)+" / 12",R-5,yy+15,"Black",11,NAVY,"right")
    caption("READING TEST    /    = matches the reference. H means the rule held a case the key classified.",y+123)


FIGURES={"reading":(reading,127),"trade":(trade,138),"funnel":(funnel,149),"stock":(stock,125),"clock":(clock,139),
         "paths":(paths,195),"swap":(swap,166),"grid":(grid_chart,179),"check":(check,142)}


def table(block, y, f, draw):
    top = y
    col = round(B * .274)
    rows = [[s.strip() for s in row.strip("|").split("|")] for row in block.splitlines()]
    for idx, (key, value) in enumerate(rows):
        if idx == 1:
            continue
        header = idx == 0
        size = f - .55
        lh = size * 1.29
        left = (key, M+10, y+8, col-18, "Strong", size, lh, WHITE if header else NAVY)
        right = (value, M+col+9, y+8, B-col-20, "Strong" if header else "Body", size, lh,
                 WHITE if header else INK)
        h = max(paragraph(*left, False), paragraph(*right, False)) + 14
        if draw:
            rect(M,y,B,h,NAVY if header else GRAY if idx%2 == 0 else WHITE)
            paragraph(*left, True)
            paragraph(*right, True)
            if not header:
                line(M,y+h,R,y+h,RULE,.55)
        y += h
    return y-top


def block_height(s, idx, y, f, draw):
    if s.startswith("!["):
        name = s.split("(preview/")[1].split(".png")[0]
        fn, height = FIGURES[name]
        if draw:
            CROPS[name] = [C.getPageNumber(), M-8, y-4, B+16, height+8]
            fn(y)
        return height
    if s.startswith("### "):
        if draw:
            label(s[4:], M, y+11.5, "Black", 13, TEAL)
        return 15
    if s.startswith("> "):
        p = (s[2:],M+16,y+13,B-30,"Strong",f-.1,f*1.36,NAVY)
        h = paragraph(*p, False)+24
        if draw:
            rect(M,y,B,h,ICE)
            rect(M,y,3,h,TEAL)
            paragraph(*p, True)
        return h
    if s.startswith("|"):
        return table(s, y, f, draw)
    if s.startswith("1. "):
        start = y
        for row in s.splitlines():
            if draw:
                label(row[0],M,y+f*.82,"Black",f,TEAL)
            y += paragraph(row[3:],M+19,y,B-19,"Body",f,f*1.33,INK,draw)+5
        return y-start-5
    if idx == 0:
        return paragraph(s,M,y,B,"Strong",f+1.15,(f+1.15)*1.36,NAVY,draw)
    return paragraph(s,M,y,B,"Body",f,f*1.36,INK,draw)


def section(n, topic, raw):
    title, body = raw.split("\n", 1)
    frame(n, topic, title)
    parts = body.strip().split("\n\n")
    factors = [.48 if p.startswith("### ") else 1 for p in parts[:-1]]
    for tenth in range(120, 100, -1):
        f = tenth/10
        heights = [block_height(p,i,0,f,False) for i,p in enumerate(parts)]
        gap = (618-sum(heights))/sum(factors)
        if gap >= 10.5:
            break
    if gap < 9:
        raise ValueError(f"Too much copy for page {n}: {gap}")
    gap = min(gap,23)
    y = 145
    for i,p in enumerate(parts):
        y += block_height(p,i,y,f,True)
        if i < len(factors):
            y += gap*factors[i]
    print(f"Page {n:02}: type {f:.1f} pt, gap {gap:.1f}, bottom {y:.1f}")
    assert y < 765
    C.showPage()


def references():
    entries = json.loads((ROOT / "paper/sources.json").read_text(encoding="utf-8"))
    assert len(entries) == 20
    for page, start in [(17,0),(18,10)]:
        frame(page, "Annotated references    /    " + ("1 of 2" if page == 17 else "2 of 2"),
              "Sources and further reading")
        label("Select a title to open its source. The research notes explain the selection and limits.",
              M,146,"Body",10.8,INK)
        for i, (org,title,loc,link,note,_) in enumerate(entries[start:start+10]):
            y = 162 + i*60.6
            line(M,y,R,y)
            label(f"{start+i+1:02}",M,y+15,"Black",10,TEAL)
            x, limit = M+30, B-30
            meta = org + "     /     " + loc.replace("  /  ", "  ·  ")
            label(meta,x,y+14,"Strong",fit(meta,"Strong",9.3,limit,8.7),SLATE)
            label(title,x,y+28,"Black",fit(title,"Black",10.35,limit,8.8),TEAL,link=link)
            h = paragraph(note,x,y+33,limit,"Body",9.5,11.4,INK,True)
            assert h <= 23, (title,h)
        label("Review method and source comparison",M,779,"Strong",9.4,TEAL,
              link=URL+"/blob/main/RESEARCH.md")
        C.showPage()


if __name__ == "__main__":
    md = (ROOT / "paper.md").read_text(encoding="utf-8").split("\n---\n")[0]
    sections = md.split("\n## ")[1:]
    topics = ["Executive decision", "What the evidence shows", "Workload and measurement",
              "Human and AI performance", "Banking case", "Inside the evidence review",
              "Recorded AI responses", "The deadline", "Capacity and consequence", "Sensitivity test",
              "Verification", "Cloud posture", "Feasibility check", "Pilot design", "A 90-day plan"]
    assert len(sections) == len(topics)
    cover()
    for num, (topic, raw) in enumerate(zip(topics,sections),2):
        section(num,topic,raw)
    references()
    C.save()
    (ROOT / ".build").mkdir(exist_ok=True)
    (ROOT / ".build/figures.json").write_text(json.dumps(CROPS), encoding="utf-8")
