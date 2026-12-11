#!/usr/bin/env python3
"""Home page layout mockups: writes a.html, b.html, c.html and index.html (overview) next to this file.

Run from the repo: python3 docs/site-design/mockups/home/build.py
Project data is read from the catalog session's file (projects/initiatives.json on branch
claude/projects-catalog-80aecd, or the working tree once it is merged). Entries marked check:true
have years not yet confirmed by Rufus: they are placed on the charts but their years are never printed.
"""
import json, pathlib, subprocess, html, math

here = pathlib.Path(__file__).parent
root = here.parents[3]
NOW = 2027.0  # right edge of the charts (end of 2026)

def load():
    p = root / "projects" / "initiatives.json"
    raw = p.read_text() if p.exists() else subprocess.check_output(
        ["git", "show", "origin/claude/projects-catalog-80aecd:projects/initiatives.json"], cwd=root, text=True)
    d = json.loads(raw)
    return d if isinstance(d, list) else d["initiatives"]

DATA = load()
BY = {e["slug"]: e for e in DATA}
E = html.escape

THEMES = [  # Rufus's own area titles from the current home page
    ("policy", "Information Policy & Knowledge Societies"),
    ("sensemaking", "Tools & Infrastructure for Sensemaking"),
    ("renaissance", "Paradigmatic Change & a Second Renaissance"),
    ("design", "Systemic Design & Social Innovation"),
]
TINT = {"policy": "#efeae4", "sensemaking": "#e6e2dc", "renaissance": "#f6dfdb", "design": "#f1ece6"}
COVER = {"okf": "okf", "ckan": "ckan", "open-revolution": "open-revolution", "datahub": "datahub", "datopian": "datopian",
         "flowershow": "flowershow", "life-itself": "life-itself", "second-renaissance": "second-renaissance",
         "metacrisis-info": "metacrisis", "collective-action": "collective-action", "over-the-mountains": "over-the-mountains",
         "sutras": "sutras", "reports-that-matter": "reports-that-matter", "way-into-ai": "wayintoai", "ic-wiki": "intentional-community"}

def link(e):
    return e.get("page") and "/" + e["page"].lstrip("/") or e.get("url") or "#"

# ---------------------------------------------------------------- shared text (Rufus's words)
BIO = [
    'Rufus Pollock is a researcher, writer and entrepreneur exploring the intersection of <b>culture, consciousness, and systems change</b>.',
    'Formerly the <b>Founder of the Open Knowledge Foundation</b> and an <b>Open Data pioneer</b>, his current work with <a href="https://lifeitself.org/">Life Itself</a> and the <a href="https://seedsofrenaissance.org/">Seeds of Renaissance</a> focuses on inner-led social change to renew our civilisation’s foundations.',
    'He studied mathematics then economics at the <b>University of Cambridge</b>, obtaining a PhD and then a research fellowship. Following that he founded an international NGO and advised governments and international organisations on information policy and digital infrastructure. His present focus is cultivating wisdom practices and frameworks for systemic renewal.',
]
THREAD = 'My work has spanned multiple fields from research and policy-making to tech startups and social innovation. There <em>is</em> a common thread to this diversity: a commitment to a rigorous inquiry into how the world works at its foundations combined with translating that understanding into pragmatic, systemic action.'
WHY = [
    'Our civilisation stands at a threshold. We have created technologies and systems of unprecedented power and complexity. But we lack the wisdom and tools to wield them. Growing ecological, social and spiritual crises threaten the very existence of life on earth.',
    'And beneath them lies a deeper fracture: a crisis in how we see ourselves and the world: a crisis of <em>sensemaking</em>, in how we perceive, value, and make meaning together. This is a moment that calls for a radical renewal, a <a href="https://secondrenaissance.net">civilizational renaissance</a>.',
    'My efforts focus on how we can integrate <b>inner and outer transformation</b>. I want to support shifts in consciousness, culture and systems that can profoundly evolve our societies.',
]
RECENT = [("16 Nov 2026", "The French Wars of Religion in ten minutes"), ("16 Nov 2026", "The Democrats won. The culture war isn't over."),
          ("14 Nov 2026", "What the French Wars of Religion tell us about today's culture war"), ("12 Nov 2026", "The Mug, the Doughnut and the DAO"),
          ("4 Aug 2026", "Designing Beautiful Websites with AI")]
SELECTED = [("Essay", "Open-mindedness and Non-attachment to Views"), ("Essay", "Truth is a mountain with no top"),
            ("Book notes", "How Much is Enough"), ("Paper", "Why Open Source Software Matters for Government"),
            ("Essay", "Everything is so difficult: Fellini's La Dolce Vita"), ("Book", "The Open Revolution")]

def writing(cols=False):
    r = "".join(f'<li><a href="#">{E(t)}</a><span>{d}</span></li>' for d, t in RECENT)
    s = "".join(f'<li><a href="#">{E(t)}</a><span>{k}</span></li>' for k, t in SELECTED)
    return f'''<div class="writing{' two' if cols else ''}"><div><h3 class="lab">Recent</h3><ul class="wl">{r}</ul></div>
<div><h3 class="lab">Selected</h3><ul class="wl">{s}</ul></div></div>
<p class="more"><a href="/garden">The garden</a> · <a href="/writings">All writings</a> · <a href="/logs">Logs</a> · <a href="/newsletter">Newsletter</a></p>'''

def why(short=False):
    ps = "".join(f"<p>{p}</p>" for p in (WHY[:1] if short else WHY))
    return f'<section class="why"><h2>Grappling with Complexity</h2>{ps}<p class="more"><a href="#">{"Read on" if short else "Wisdom and transformation"} →</a></p></section>'

CSS = '''
@import url("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Instrument+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400..650;1,6..72,400..650&display=swap");
:root{--ink:#141414;--ink2:#333;--muted:#6a645e;--rule:#e8e3dd;--red:#c8281e;--text:"Newsreader",Georgia,serif;--display:"Cormorant Garamond",Garamond,serif;--ui:"Instrument Sans",system-ui,sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}body{margin:0;background:#fff;color:var(--ink);font:18px/1.58 var(--text);-webkit-font-smoothing:antialiased;font-variant-numeric:oldstyle-nums}
a{color:inherit;text-decoration-color:color-mix(in srgb,var(--red) 55%,transparent);text-underline-offset:.16em;text-decoration-thickness:1px}a:hover{color:var(--red)}
nav.site{display:flex;align-items:center;gap:22px;padding:14px 48px;border-bottom:1px solid var(--rule);font:500 14px var(--ui)}nav.site b{font:600 24px var(--display);margin-right:10px}nav.site a{text-decoration:none;color:var(--ink2)}
.wrap{max-width:1240px;margin:0 auto;padding:0 48px}
h1{font:600 clamp(48px,6.4vw,92px)/.92 var(--display);letter-spacing:-.02em;margin:0}
.epithet{font:italic 500 clamp(26px,3vw,40px)/1.05 var(--display);color:var(--red);margin:.15em 0 0}
.tag{font:italic 400 21px/1.35 var(--text);color:var(--ink2);margin:14px 0 0}
h2{font:600 38px/1.02 var(--display);letter-spacing:-.01em;margin:0 0 14px}
.lab{font:600 12.5px/1.2 var(--ui);color:var(--muted);margin:0 0 10px;letter-spacing:.02em}
.bio p{margin:0 0 .8em}.bio{font-size:17px;line-height:1.55;color:var(--ink2)}.bio b{font-weight:600;color:var(--ink)}
.more{font:500 14px var(--ui);color:var(--muted);margin:14px 0 0}.more a{color:var(--ink2)}
.wl{list-style:none;margin:0;padding:0}.wl li{display:flex;justify-content:space-between;gap:16px;align-items:baseline;padding:7px 0;border-top:1px solid var(--rule)}.wl a{text-decoration:none;font-size:17.5px;line-height:1.3}.wl span{font:13px var(--ui);color:var(--muted);white-space:nowrap}
.writing.two{display:grid;grid-template-columns:1fr 1fr;gap:48px}.writing>div+div{margin-top:26px}.writing.two>div+div{margin-top:0}
.why{max-width:34em;margin:0 auto;font-size:19.5px;line-height:1.62}.why p{margin:0 0 1em}.why p:first-of-type::first-letter{font:600 4.1em/.8 var(--display);float:left;color:var(--red);padding:.06em .08em 0 0}
section{padding:64px 0}section.rule{border-top:1px solid var(--rule)}
.portrait{display:block;width:100%;filter:grayscale(1)}
footer{border-top:1px solid var(--rule);padding:28px 48px;font:14px var(--ui);color:var(--muted)}
.chart{overflow-x:auto}.chart svg{display:block;min-width:980px;width:100%;height:auto}
.chart text{font-family:var(--ui)}.chart .yr{font:13px var(--text);fill:var(--muted)}.chart .n{font-size:12.5px;fill:var(--ink)}.chart .n1{font:600 20px var(--display);fill:var(--ink)}
.chart .band{font:600 12px var(--ui);fill:var(--muted)}.chart a{text-decoration:none}.chart g.e{cursor:pointer}.chart g.e:hover text{fill:var(--red)}.chart .lin{fill:none;stroke:var(--muted);stroke-width:.7;opacity:.3}
.chart.hot g.e{opacity:.28}.chart.hot g.e.on{opacity:1}.chart.hot g.e.on text{fill:var(--red)}.chart.hot .lin{opacity:.08}.chart.hot .lin.on{stroke:var(--red);opacity:1;stroke-width:1.3}
.chart g.e,.chart .lin{transition:opacity .18s}
.note{font:13px var(--ui);color:var(--muted);margin:10px 0 0}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
@media (max-width:820px){nav.site{padding:12px 20px;gap:14px;overflow:hidden}nav.site a:nth-child(n+5){display:none}.wrap{padding:0 20px}section{padding:44px 0}.writing.two{grid-template-columns:1fr;gap:26px}body{font-size:17px}}
'''
NAV = '<nav class="site"><b>Rufus Pollock</b><a>About</a><a>Now</a><a>Writings</a><a>Projects</a><a>Book</a><a>Blog</a><a>Newsletter</a><a>Contact</a></nav>'
FOOT = '<footer>For collaboration, speaking, or questions: hello [at] rufuspollock [dot] com. I do my best to answer every email.</footer>'
JS = '''<script>
document.querySelectorAll('.chart').forEach(function(c){
  c.querySelectorAll('g.e').forEach(function(g){
    function set(on){c.classList.toggle('hot',on);var ids=(g.dataset.kin||'').split(' ');
      c.querySelectorAll('g.e').forEach(function(o){o.classList.toggle('on',on&&ids.indexOf(o.dataset.id)>-1)});
      c.querySelectorAll('.lin').forEach(function(l){l.classList.toggle('on',on&&ids.indexOf(l.dataset.a)>-1&&ids.indexOf(l.dataset.b)>-1)});}
    g.addEventListener('mouseenter',function(){set(true)});g.addEventListener('mouseleave',function(){set(false)});
    g.addEventListener('focusin',function(){set(true)});g.addEventListener('focusout',function(){set(false)});
  });});
</script>'''

def page(title, body, extra=""):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}{extra}</style></head><body>{NAV}{body}{FOOT}{JS}</body></html>'

# ---------------------------------------------------------------- chart helpers
def kin(slug):
    """A project's line of descent: itself, its ancestors and all its descendants."""
    out, s = {slug}, slug
    while BY[s].get("from"):
        s = BY[s]["from"]; out.add(s)
    grew = True
    while grew:
        grew = False
        for e in DATA:
            if e.get("from") in out and e["slug"] not in out and (e["from"] == slug or e["from"] in desc(slug)):
                out.add(e["slug"]); grew = True
    return out
def desc(slug):
    d, grew = set(), True
    while grew:
        grew = False
        for e in DATA:
            if e.get("from") in d | {slug} and e["slug"] not in d:
                d.add(e["slug"]); grew = True
    return d

def tw(e):  # estimated label width
    return len(e["title"]) * (9.6 if e["tier"] == 1 else 6.7) + 16

def pack(items, span):
    """Greedy interval packing: returns {slug: row}, rows."""
    rows, out = [], {}
    for e in sorted(items, key=lambda e: (e["tier"], e["start"])):
        a, b = span(e)
        for i, r in enumerate(rows):
            if all(b + 10 < x0 or a - 10 > x1 for x0, x1 in r):
                r.append((a, b)); out[e["slug"]] = i; break
        else:
            rows.append([(a, b)]); out[e["slug"]] = len(rows) - 1
    return out, len(rows)

def smooth(v, k=6, n=3):
    for _ in range(n):
        v = [sum(v[max(0, i - k):i + k + 1]) / len(v[max(0, i - k):i + k + 1]) for i in range(len(v))]
    return v

def streams(tiers=(1, 2), W=1240, left=0, y0=2003):
    """The genealogy chart: one stream per area of work, names where each thing began, lines of descent between them."""
    X = lambda y: left + (y - y0) / (NOW - y0) * (W - left - 6)
    RH, top, parts, pos = 27, 34, [], {}
    ys = list(range(2005, 2027, 5))
    body = []
    for key, label in THEMES:
        items = [e for e in DATA if e["theme"] == key and e["tier"] in tiers]
        def span(e):
            x, w = X(e["start"]), tw(e)
            return (x - w, x + 4) if x + w > W - 4 else (x - 6, x + w)
        rowof, R = pack(items, span)
        order = sorted(range(R), key=lambda r: (abs(r - (R - 1) / 2), r))   # centre rows first: tier 1 names sit on the midline
        slot = {r: order.index(r) for r in range(R)}
        slot = {r: sorted(range(R), key=lambda s: (abs(s - (R - 1) / 2), s))[r] for r in range(R)}
        H = R * RH + 22
        mid = top + H / 2
        first = min(e["start"] for e in items)
        xs = [left + i * 8 for i in range(int((W - left) / 8) + 1)]
        up, dn = [], []
        for x in xs:
            if x < X(first) - 26: up.append(0); dn.append(0); continue
            u = d = 9
            for e in items:
                a, b = span(e)
                if a - 30 <= x <= b + 30:
                    off = (slot[rowof[e["slug"]]] - (R - 1) / 2) * RH
                    u = max(u, -off + 17); d = max(d, off + 15)
            up.append(u); dn.append(d)
        up, dn = smooth(up), smooth(dn)
        pts = [f"{x:.0f},{mid - u:.1f}" for x, u in zip(xs, up)] + [f"{x:.0f},{mid + d:.1f}" for x, d in reversed(list(zip(xs, dn)))]
        body.append(f'<polygon points="{" ".join(pts)}" fill="{TINT[key]}"/>')
        body.append(f'<text class="band" x="{left}" y="{top - 6:.0f}">{E(label)}</text>')
        for e in items:
            x = X(e["start"]); y = mid + (slot[rowof[e["slug"]]] - (R - 1) / 2) * RH
            a, b = span(e); end = a < x - 10
            pos[e["slug"]] = (x, y)
            cls = "n1" if e["tier"] == 1 else "n"
            tx = x - 9 if end else x + 9
            anchor = ' text-anchor="end"' if end else ""
            parts.append(f'<a href="{E(link(e))}"><g class="e" tabindex="0" data-id="{e["slug"]}" data-kin="{" ".join(sorted(kin(e["slug"])))}"><title>{E(e["line"])}</title>'
                         f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4 if e["tier"] == 1 else 3}" fill="{"#c8281e" if e["tier"] == 1 else "#141414"}"/>'
                         f'<text class="{cls}" x="{tx:.0f}" y="{y + (6 if e["tier"] == 1 else 4):.0f}"{anchor}>{E(e["title"])}</text></g></a>')
        top += H + 30
    lines = []
    for e in DATA:
        p = e.get("from")
        if p in pos and e["slug"] in pos:
            (x1, y1), (x2, y2) = pos[p], pos[e["slug"]]
            mx = (x1 + x2) / 2
            lines.append(f'<path class="lin" data-a="{p}" data-b="{e["slug"]}" d="M{x1:.0f},{y1:.0f} C{mx:.0f},{y1:.0f} {mx:.0f},{y2:.0f} {x2:.0f},{y2:.0f}"/>')
    Hh = top
    grid = "".join(f'<line x1="{X(y):.0f}" x2="{X(y):.0f}" y1="14" y2="{Hh - 8}" stroke="#141414" stroke-width=".6" opacity=".35"/><text class="yr" x="{X(y) + 5:.0f}" y="12">{y}</text>' for y in ys)
    return f'<div class="chart"><svg viewBox="0 0 {W} {Hh}" role="img" aria-label="Areas of work as four streams from 2004 to today, with the projects in each and the lines of descent between them">{"".join(body)}{grid}{"".join(lines)}{"".join(parts)}</svg></div>'

def lines_chart(tiers=(1, 2), W=1240, y0=2003):
    """Priestley's chart of biography: each project a thin line over a ruled scale of years."""
    X = lambda y: (y - y0) / (NOW - y0) * (W - 6)
    top, out = 30, []
    for key, label in THEMES:
        items = [e for e in DATA if e["theme"] == key and e["tier"] in tiers]
        def span(e):
            x, x2 = X(e["start"]), X(e.get("end") or NOW)
            w = tw(e) * (.82 if e["tier"] == 1 else 1)
            return (min(x, W - w), max(x2, x + w))
        rowof, R = pack(items, span)
        out.append(f'<text class="band" x="0" y="{top + 2}">{E(label)}</text>')
        for e in items:
            x, x2 = X(e["start"]), X(e.get("end") or NOW)
            a, _ = span(e); y = top + 30 + rowof[e["slug"]] * 30
            out.append(f'<a href="{E(link(e))}"><g class="e" tabindex="0" data-id="{e["slug"]}" data-kin="{" ".join(sorted(kin(e["slug"])))}"><title>{E(e["line"])}</title>'
                       f'<text class="{"n1" if e["tier"] == 1 else "n"}" style="font-size:{17 if e["tier"] == 1 else 12.5}px" x="{a:.0f}" y="{y - 5}">{E(e["title"])}</text>'
                       f'<line x1="{x:.0f}" x2="{x2:.0f}" y1="{y}" y2="{y}" stroke="{"#c8281e" if e["tier"] == 1 else "#141414"}" stroke-width="{2 if e["tier"] == 1 else 1.2}"/>'
                       f'<circle cx="{x:.0f}" cy="{y}" r="2.6" fill="{"#c8281e" if e["tier"] == 1 else "#141414"}"/></g></a>')
        top += 30 + R * 30 + 18
        out.append(f'<line x1="0" x2="{W}" y1="{top - 14}" y2="{top - 14}" stroke="#e8e3dd"/>')
    grid = "".join(f'<line x1="{X(y):.0f}" x2="{X(y):.0f}" y1="14" y2="{top - 14}" stroke="#141414" stroke-width=".5" opacity=".3"/><text class="yr" x="{X(y) + 5:.0f}" y="12">{y}</text>' for y in range(2005, 2027, 5))
    return f'<div class="chart"><svg viewBox="0 0 {W} {top}" role="img" aria-label="Projects as lines over the years 2004 to today, grouped by area of work">{grid}{"".join(out)}</svg></div>'

# ---------------------------------------------------------------- A. Three columns
def made_list():
    out = []
    for key, label in THEMES:
        items = [e for e in DATA if e["theme"] == key and e["tier"] == 1][:4]
        lis = "".join(f'<li><a href="{E(link(e))}">{E(e["title"])}</a> <span>{E(e["line"])}</span></li>' for e in items)
        out.append(f'<h3 class="lab">{E(label)}</h3><ul class="made">{lis}</ul>')
    return "".join(out)

A = page("A. Three columns", f'''
<div class="wrap"><section class="cols">
 <div class="c who"><img class="portrait" src="img/portrait.jpg" alt="Rufus Pollock"><h1>Rufus Pollock</h1><p class="epithet">pragmatic utopian</p><p class="tag">Inquiry and action for a radically wiser world</p>
  <div class="bio">{"".join(f"<p>{p}</p>" for p in BIO)}</div><p class="more"><a href="/about">About</a> · <a href="/contact">Contact</a> · <a href="/newsletter">Newsletter</a></p></div>
 <div class="c"><h2>Things I have helped create</h2>{made_list()}<p class="more"><a href="/projects">All projects →</a></p></div>
 <div class="c"><h2>Writing</h2>{writing()}</div>
</section>
<section class="rule"><h2>Twenty years, in lines</h2><p class="lede">{THREAD}</p>{lines_chart()}<p class="note">Point at a name to see what it grew from and what grew from it. <a href="/timeline">The full timeline →</a></p></section>
<section class="rule">{why()}</section></div>''', '''
.cols{display:grid;grid-template-columns:1.08fr 1fr 1fr;gap:0;padding-top:44px}.cols .c{padding:0 34px;border-left:1px solid var(--rule)}.cols .c:first-child{padding-left:0;border:0}.cols .c:last-child{padding-right:0}
.who .portrait{width:132px;height:132px;object-fit:cover;border-radius:50%;margin-bottom:22px}.who h1{font-size:clamp(46px,4.6vw,66px)}.who .epithet{font-size:30px}.who .tag{font-size:18.5px;margin-bottom:22px}.who .bio{font-size:16.5px}
.cols h2{font-size:30px;margin-bottom:22px}.made{list-style:none;margin:0 0 22px;padding:0}.made li{padding:6px 0;border-top:1px solid var(--rule);font-size:15.5px;line-height:1.35;color:var(--muted)}.made a{font:600 21px/1.1 var(--display);color:var(--ink);text-decoration:none;display:block}
.lede{max-width:40em;color:var(--ink2);margin:0 0 26px}
@media (max-width:980px){.cols{grid-template-columns:1fr}.cols .c{padding:0 0 36px;border:0}}''')

# ---------------------------------------------------------------- B. Streams
FEAT = [e for e in DATA if e.get("featured")]
B = page("B. Streams", f'''
<div class="wrap"><section class="hero">
 <div><h1>Rufus Pollock</h1><p class="epithet">pragmatic utopian</p><p class="tag">Inquiry and action for a radically wiser world</p></div>
 <div class="bio"><img class="portrait" src="img/portrait.jpg" alt="Rufus Pollock">{"".join(f"<p>{p}</p>" for p in BIO[:2])}<p class="more"><a href="/about">More about me</a> · <a href="/contact">Contact</a></p></div>
</section>
<section class="st"><p class="lede">{THREAD}</p>{streams()}<p class="note">Four streams, twenty years. Point at a name to trace its line of descent. <a href="/projects">All projects</a> · <a href="/timeline">The timeline</a></p></section>
<section class="rule two"><div><h2>Writing</h2>{writing()}</div><div>{why(short=True)}</div></section></div>''', '''
.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:64px;align-items:end;padding:56px 0 40px}.hero .portrait{float:right;width:118px;height:118px;object-fit:cover;border-radius:50%;margin:0 0 12px 22px;shape-outside:circle()}
.hero h1{font-size:clamp(60px,8.2vw,124px)}.hero .epithet{font-size:clamp(30px,3.8vw,54px)}
.st{padding-top:8px}.lede{max-width:44em;font-size:19px;color:var(--ink2);margin:0 0 30px;padding-top:26px;border-top:1px solid var(--rule)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:72px}.two .why{margin:0;font-size:18.5px}
@media (max-width:820px){.hero,.two{grid-template-columns:1fr;gap:28px}.hero{padding-top:32px}}''')

# ---------------------------------------------------------------- C. Spine with covers
def spine():
    eras = [(2023, "Building with AI"), (2016, "Life Itself"), (2010, "Open data goes global"), (2004, "Economist and Open Knowledge founder")]
    items = sorted([e for e in DATA if e["slug"] in COVER], key=lambda e: -e["start"])
    out, side, ei = [], 0, 0
    for e in items:
        while ei < len(eras) and e["start"] < eras[ei][0] + (0 if ei else 0) and (ei + 1 < len(eras)) and e["start"] < eras[ei][0]:
            ei += 1
        lab = ""
        if not out or out[-1][0] != ei:
            lab = f'<div class="era"><span>{eras[ei][0]}–</span> {eras[ei][1]}</div>'
        yr = "" if e.get("check") else f'<span class="y">{e["start"]}</span>'
        card = f'<a class="card {"l" if side % 2 == 0 else "r"} t{e["tier"]}" href="{E(link(e))}"><img src="img/{COVER[e["slug"]]}.jpg" alt=""><h3>{E(e["title"])} {yr}</h3><p>{E(e["line"])}</p></a>'
        out.append((ei, lab + card)); side += 1
    return '<div class="spine">' + "".join(c for _, c in out) + "</div>"

C = page("C. Spine with covers", f'''
<div class="wrap"><section class="hero">
 <img class="portrait" src="img/portrait.jpg" alt="Rufus Pollock">
 <div><h1>Rufus Pollock</h1><p class="epithet">pragmatic utopian</p><p class="tag">Inquiry and action for a radically wiser world</p><div class="bio">{"".join(f"<p>{p}</p>" for p in BIO)}</div><p class="more"><a href="/about">About</a> · <a href="/contact">Contact</a> · <a href="/newsletter">Newsletter</a></p></div>
</section>
<section class="rule"><h2 class="ctr">What I have been up to</h2><p class="lede ctr">{THREAD}</p>{spine()}<p class="more ctr"><a href="/projects">All projects →</a> · <a href="/timeline">The full timeline →</a></p></section>
<section class="rule"><h2>Writing</h2>{writing(cols=True)}</section>
<section class="rule">{why()}</section></div>''', '''
.hero{display:grid;grid-template-columns:340px 1fr;gap:56px;align-items:start;padding:52px 0}.hero h1{font-size:clamp(52px,6vw,84px)}.hero .bio{max-width:36em;margin-top:22px}
.ctr{text-align:center;margin-inline:auto}.lede{max-width:40em;color:var(--ink2);margin-bottom:44px}
.spine{position:relative;display:grid;grid-template-columns:1fr 1fr;column-gap:96px;max-width:1040px;margin:0 auto}.spine:before{content:"";position:absolute;left:50%;top:0;bottom:0;width:1px;background:var(--ink)}
.era{grid-column:1/-1;justify-self:center;background:#fff;position:relative;z-index:1;padding:8px 14px;margin:26px 0 8px;font:italic 500 26px var(--display)}.era span{font:13px var(--ui);color:var(--red);font-style:normal;margin-right:6px}
.card{display:block;text-decoration:none;position:relative;margin-bottom:34px}.card.r{margin-top:70px}.card.t2 img,.card.t3 img{width:74%}.card.l.t2 img{margin-left:auto}.card.l{text-align:right}
.card img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top left;border:1px solid var(--rule);transition:transform .25s,box-shadow .25s}.card:hover img{transform:translateY(-3px);box-shadow:0 10px 26px rgba(20,20,20,.1)}
.card h3{font:600 27px/1.05 var(--display);margin:12px 0 4px}.card .y{font:13px var(--ui);color:var(--red);margin-left:6px}.card p{margin:0;font-size:16px;line-height:1.4;color:var(--muted)}
.card:after{content:"";position:absolute;top:22px;width:48px;height:1px;background:var(--ink)}.card.l:after{right:-48px}.card.r:after{left:-48px}
@media (max-width:820px){.hero{grid-template-columns:1fr;gap:22px}.hero .portrait{width:120px;border-radius:50%}.spine{grid-template-columns:1fr;padding-left:22px}.spine:before{left:0}.card.r{margin-top:0}.card.l{text-align:left}.card:after{display:none}.card.t2 img{width:100%}.era{justify-self:start}}''')

for n, p in (("a", A), ("b", B), ("c", C)):
    (here / f"{n}.html").write_text(p)

INDEX = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>rufuspollock.com home page: three layouts</title>
<meta name="claude:search" content="Three layout options for the home page of a personal website, shown side by side as small previews and one at a time at full size. Each uses the real text, a portrait, a list of writing and a chart or timeline of projects over twenty years. Serif type, white ground, one red accent.">
<style>{CSS}
main{{max-width:1360px;margin:0 auto;padding:40px 24px 80px}}main h1{{font-size:54px}}.intro{{max-width:42em;color:var(--ink2)}}
.three{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin:30px 0 14px}}.opt h2{{font-size:28px;margin:0 0 4px}}.opt p{{font-size:15.5px;line-height:1.4;margin:0 0 6px;color:var(--ink2)}}.opt b{{font:600 12.5px var(--ui);color:var(--red)}}
.mini{{position:relative;height:560px;overflow:hidden;border:1px solid var(--rule);margin-bottom:12px;cursor:pointer}}.mini iframe{{width:1440px;height:1870px;border:0;transform-origin:0 0;pointer-events:none}}
.tabs{{display:flex;gap:8px;margin:44px 0 12px;flex-wrap:wrap}}.tabs button{{font:500 14px var(--ui);padding:8px 14px;border:1px solid var(--ink);background:#fff;cursor:pointer;color:var(--ink)}}.tabs button[aria-pressed=true]{{background:var(--ink);color:#fff}}
#full{{width:100%;height:2500px;border:1px solid var(--rule)}}#full.phone{{width:390px;display:block;margin:0 auto}}
.rec{{border-left:2px solid var(--red);padding:2px 0 2px 16px;max-width:42em;margin:22px 0}}
@media(max-width:900px){{.three{{grid-template-columns:1fr}}}}</style></head><body><main>
<h1>Home page: three layouts</h1>
<p class="intro">The same content in each: your name and "pragmatic utopian", the bio you wrote, the things you have helped create, writing, and the why. The difference is how the twenty years are drawn, which is where you pointed: a timeline, covers over time, or a genealogy of interests. All in the live site style. Charts use the catalog's draft data; years you have not confirmed are not printed.</p>
<div class="three">
 <div class="opt"><div class="mini" data-p="a"><iframe src="a.html" loading="lazy" title="Layout A"></iframe></div><h2>A. Three columns</h2><p>Who, what, writing on one screen, as on Andy Matuschak's page. Below, projects as thin lines over the years (Priestley).</p><p><b>Says →</b> everything at a glance; an index. <b>Risk →</b> the first screen is dense, and the chart is a second thought.</p></div>
 <div class="opt"><div class="mini" data-p="b"><iframe src="b.html" loading="lazy" title="Layout B"></iframe></div><h2>B. Streams</h2><p>Name and epithet large, bio beside. Then the signature: your four areas as streams from 2004 to now, names where each thing began, lines of descent on hover (Jencks).</p><p><b>Says →</b> one person, one thread, many branches. <b>Risk →</b> needs care on a phone (there it becomes four short lists).</p></div>
 <div class="opt"><div class="mini" data-p="c"><iframe src="c.html" loading="lazy" title="Layout C"></iframe></div><h2>C. Spine with covers</h2><p>Portrait and bio, then a spine of years, newest first, with the cover of each project hung either side.</p><p><b>Says →</b> a maker; look at the things. <b>Risk →</b> long, and screenshots of other sites bring their colours onto the page.</p></div>
</div>
<div class="rec"><b style="font:600 12.5px var(--ui);color:var(--red)">Recommendation →</b> B, with A's writing column pulled up beside the bio if you want the three-column feel on the first screen. The streams chart is the one thing here no other personal site has, and it is your "genealogy of interests" made literal.</div>
<div class="tabs"><button data-p="a">A at full size</button><button data-p="b" aria-pressed="true">B at full size</button><button data-p="c">C at full size</button><button data-w="phone">Phone width</button></div>
<iframe id="full" src="b.html" title="Layout at full size"></iframe>
</main><script>
function fit(){{document.querySelectorAll('.mini').forEach(function(m){{var s=m.clientWidth/1440;m.firstElementChild.style.transform='scale('+s+')';m.style.height=(1870*s)+'px'}})}}
fit();addEventListener('resize',fit);
var full=document.getElementById('full');
function show(p){{full.src=p+'.html';document.querySelectorAll('.tabs button[data-p]').forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.p===p)}})}}
document.querySelectorAll('[data-p]').forEach(function(el){{el.addEventListener('click',function(){{show(el.dataset.p);if(el.classList.contains('mini'))full.scrollIntoView({{behavior:'smooth'}})}})}});
document.querySelector('[data-w]').addEventListener('click',function(e){{var on=full.classList.toggle('phone');e.target.setAttribute('aria-pressed',on)}});
</script></body></html>'''
(here / "index.html").write_text(INDEX)
print("built", [f"{n}.html" for n in "abc"], "index.html")
