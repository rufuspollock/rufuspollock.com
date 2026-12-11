#!/usr/bin/env python3
"""Regenerate the streams chart on the home page.

Rewrites the part of index.md between <!-- streams:start --> and <!-- streams:end --> from the
catalog's data file (projects/initiatives.json; until that is merged, read from the catalog branch).
Run from the repo root after the data changes:  python3 docs/site-design/home/build-home.py

The chart: one stream per area of work, 2004 to now; each project named where it began; thin lines
show what grew from what. Tier 1 and 2 entries only. No years are printed per entry, because many
are still marked check:true (unconfirmed) in the data.
"""
import json, pathlib, subprocess, html, re

root = pathlib.Path(__file__).resolve().parents[3]
NOW, Y0, W = 2027.0, 2003, 1240
E = html.escape

def load():
    p = root / "projects" / "initiatives.json"
    raw = p.read_text() if p.exists() else subprocess.check_output(
        ["git", "show", "origin/claude/projects-catalog-80aecd:projects/initiatives.json"], cwd=root, text=True)
    d = json.loads(raw)
    return d if isinstance(d, list) else d["initiatives"]

DATA = [e for e in load() if e["tier"] in (1, 2)]
BY = {e["slug"]: e for e in DATA}
THEMES = [("policy", "Information Policy & Knowledge Societies"), ("sensemaking", "Tools & Infrastructure for Sensemaking"),
          ("renaissance", "Paradigmatic Change & a Second Renaissance"), ("design", "Systemic Design & Social Innovation")]

def href(e):
    if e.get("page"):
        return "/" + e["page"].lstrip("/").replace(" ", "+")
    return e.get("url") or "/projects"

def kin(slug):
    out, s = {slug}, slug
    while BY[s].get("from") in BY:
        s = BY[s]["from"]; out.add(s)
    d, grew = {slug}, True
    while grew:
        grew = False
        for e in DATA:
            if e.get("from") in d and e["slug"] not in d:
                d.add(e["slug"]); grew = True
    return sorted(out | d)

def tw(e):
    return len(e["title"]) * (9.6 if e["tier"] == 1 else 6.7) + 16

def pack(items, span):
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

def X(y):
    return (y - Y0) / (NOW - Y0) * (W - 6)

def chart():
    RH, top, pos, bands, names = 27, 34, {}, [], []
    for key, label in THEMES:
        items = [e for e in DATA if e["theme"] == key]
        def span(e):
            x, w = X(e["start"]), tw(e)
            return (x - w, x + 4) if x + w > W - 4 else (x - 6, x + w)
        rowof, R = pack(items, span)
        slot = sorted(range(R), key=lambda s: (abs(s - (R - 1) / 2), s))   # first-packed (tier 1) rows sit on the midline
        H = R * RH + 22
        mid = top + H / 2
        first = min(e["start"] for e in items)
        xs = [i * 8 for i in range(int(W / 8) + 1)]
        up, dn = [], []
        for x in xs:
            if x < X(first) - 26:
                up.append(0); dn.append(0); continue
            u = d = 9
            for e in items:
                a, b = span(e)
                if a - 30 <= x <= b + 30:
                    off = (slot[rowof[e["slug"]]] - (R - 1) / 2) * RH
                    u = max(u, -off + 17); d = max(d, off + 15)
            up.append(u); dn.append(d)
        up, dn = smooth(up), smooth(dn)
        pts = [f"{x},{mid - u:.1f}" for x, u in zip(xs, up)] + [f"{x},{mid + d:.1f}" for x, d in reversed(list(zip(xs, dn)))]
        bands.append(f'<polygon class="hs-band hs-{key}" points="{" ".join(pts)}"/><text class="hs-area" x="0" y="{top - 6:.0f}">{E(label)}</text>')
        for e in items:
            x = X(e["start"]); y = mid + (slot[rowof[e["slug"]]] - (R - 1) / 2) * RH
            a, _ = span(e); end = a < x - 10
            pos[e["slug"]] = (x, y)
            t1 = e["tier"] == 1
            anchor = ' text-anchor="end"' if end else ""
            names.append(f'<a href="{E(href(e))}"><g class="hs-e{" hs-t1" if t1 else ""}" tabindex="0" data-id="{e["slug"]}" data-kin="{" ".join(kin(e["slug"]))}"><title>{E(e["line"])}</title>'
                         f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4 if t1 else 3}"/><text x="{x - 9 if end else x + 9:.0f}" y="{y + (6 if t1 else 4):.0f}"{anchor}>{E(e["title"])}</text></g></a>')
        top += H + 30
    lines = []
    for e in DATA:
        p = e.get("from")
        if p in pos:
            (x1, y1), (x2, y2) = pos[p], pos[e["slug"]]
            mx = (x1 + x2) / 2
            lines.append(f'<path class="hs-lin" data-a="{p}" data-b="{e["slug"]}" d="M{x1:.0f},{y1:.0f} C{mx:.0f},{y1:.0f} {mx:.0f},{y2:.0f} {x2:.0f},{y2:.0f}"/>')
    grid = "".join(f'<line class="hs-rule" x1="{X(y):.0f}" x2="{X(y):.0f}" y1="14" y2="{top - 8}"/><text class="hs-yr" x="{X(y) + 5:.0f}" y="12">{y}</text>' for y in range(2005, 2027, 5))
    svg = (f'<svg class="home-streams-svg" viewBox="0 0 {W} {top}" role="img" aria-label="Areas of work as four streams from 2004 to today, with the projects in each and the lines of descent between them">'
           f'{"".join(bands)}{grid}{"".join(lines)}{"".join(names)}</svg>')
    # the same content as plain lists, shown on phones in place of the chart
    cols = []
    for key, label in THEMES:
        items = sorted([e for e in DATA if e["theme"] == key], key=lambda e: (e["start"], e["tier"]))
        lis = "".join(f'<li><a class="{"t1" if e["tier"] == 1 else "t2"}" href="{E(href(e))}">{E(e["title"])}</a></li>' for e in items)
        cols.append(f'<div><h3>{E(label)}</h3><ul>{lis}</ul></div>')
    return f'<div class="home-streams">{svg}</div>\n<div class="home-streams-list">{"".join(cols)}</div>'

idx = root / "index.md"
s = idx.read_text()
new = re.sub(r"(<!-- streams:start -->\n).*?(<!-- streams:end -->)", lambda m: m.group(1) + chart() + "\n" + m.group(2), s, flags=re.S)
assert new != s or "home-streams" in s, "markers not found in index.md"
idx.write_text(new)
print("index.md: streams chart rebuilt,", len(DATA), "entries")
