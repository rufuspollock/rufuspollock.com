#!/usr/bin/env python3
"""Build the whole-site mood board (index.html) from img/. Run: python3 build.py
Stage 1a of the designing-look-and-feel skill: pictures only, no directions named.
Raw captures are in raw/ (capture.mjs, capture-moments.mjs); the full candidate list is candidates.md."""
import base64, pathlib
here = pathlib.Path(__file__).parent
def src(n): return "data:image/jpeg;base64," + base64.b64encode((here/"img"/n).read_bytes()).decode()
def pics(names, cls=""):
    return f'<div class="pics n{len(names)} {cls}">' + "".join(f'<img src="{src(n)}" alt="{alt}" loading="lazy">' for n, alt in names) + '</div>'
def ref(names, title, where, url, take, leave, cls=""):
    link = f'<a href="https://{url}">{where}</a>' if url else f'<span>{where}</span>'
    return f'''<section class="ref {cls}">{pics(names, cls)}<div class="cap"><h3>{title} {link}</h3><p><b>Take →</b> {take}</p><p><b>Leave →</b> {leave}</p></div></section>'''

before = ref([("current-home-0.jpg","rufuspollock.com home page, top"),("cur-essay-0.jpg","An essay page on rufuspollock.com"),("current-home-1900.jpg","rufuspollock.com home page, halfway down")],
 "Before: rufuspollock.com today", "home, an essay, and the home page halfway down", "rufuspollock.com",
 "The reading type, the red, the drop cap and the margin notes on the essay. The yellow panel borrowed from Open Revolution.",
 "The top of each page: white, small black type, a little red. Colour only starts halfway down the home page, and it belongs to another project.", "before")

refs = [
 ref([("lowtech-home-700.jpg","Low-tech Magazine front page"),("lowtech-article2-2400.jpg","A Low-tech Magazine article")],
  "Low-tech Magazine", "front page and an article", "solar.lowtechmagazine.com",
  "One treatment for every picture: each photograph is reduced to dots in a single colour (blue, green or red) on a cream ground. Ordinary photographs become a set, and the look is the same on the front page and inside an article.",
  "The small type and the tight columns."),
 ref([("pioneer-0.jpg","Pioneer Works Broadcast front page"),("pioneer-article-0.jpg","A Pioneer Works Broadcast article")],
  "Pioneer Works, Broadcast", "front page and an article", "pioneerworks.org/broadcast",
  "The whole page is one field of colour, and everything on it is black: a huge masthead, heavy headlines, black-and-white photographs. On a coloured ground a black-and-white photograph looks chosen. The ground changes from page to page.",
  "The masthead letters, which are hard to read; the arts-magazine swagger."),
 ref([("wip-home3-2620.jpg","Works in Progress front page, scrolled"),("wip-art3-tall-190.jpg","A Works in Progress essay")],
  "Works in Progress", "front page, scrolled, and an essay", "worksinprogress.co",
  "One big drawn picture per essay, and a flat colour that changes with each piece (blue, red, orange), inside a frame of thin rules and a pale ground that stays the same.",
  "Needs an illustrator for every essay."),
]
objs = [
 ref([("byrne-pyth.jpg","Byrne's Euclid, the Pythagoras proof")],
  "Oliver Byrne, The Elements of Euclid (1847)", "the proof of Pythagoras", "",
  "Red, yellow and blue do the work that letters do in other geometry books: the proof is read through the shapes. Three colours and black on white.",
  "The long s and the ornate initial.", "full"),
 ref([("dubois-2014645354.jpg","Du Bois chart: children enrolled in public schools"),("dubois-2014645363.jpg","Du Bois chart: Negro business men in the United States")],
  "W. E. B. Du Bois and his students, charts for the Paris Exposition (1900)", "two of about sixty plates", "",
  "Data drawn and coloured by hand: flat crimson, black, gold, green and blue, a little uneven at the edges. Charts with this much character are pictures in their own right.",
  "The browned paper."),
 ref([("sengai.jpg","Sengai, Circle, Triangle, Square")],
  "Sengai Gibon, Circle, Triangle, Square (early 19th century)", "ink on paper", "",
  "Three shapes, one brush, overlapping, the ink thinning where the brush runs dry. Geometry made by a hand. The only colour is a small red seal.",
  "Japanese calligraphy as borrowed ornament.", "full"),
]
anti = [
 ref([("anti-undraw-0.jpg","unDraw stock illustrations")], "Anti-reference: stock illustration", "unDraw", "undraw.co",
  "Nothing.", "Pictures with no hand in them: the same figures appear on a thousand sites. Adding imagery of this kind makes a site more anonymous, not less.", "anti"),
 ref([("marginalian2-0.jpg","The Marginalian front page")], "Anti-reference: character by piling up", "The Marginalian", "themarginalian.org",
  "The nerve of the yellow.", "Yellow bars, a black donation box, a side column and a dotted ground, all competing with the first paragraph.", "anti"),
]

html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>rufuspollock.com: whole-site mood board</title>
<meta name="claude:search" content="A small mood board for the look of a whole personal website: home, essays, projects and lists. Large screenshots of three editorial sites, each shown as two pages, and three things made on paper in the nineteenth century, each with a line on what to take and what to leave. The current site comes first as before, and two anti-references come last.">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Instrument+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400..650;1,6..72,400..650&display=swap" rel="stylesheet">
<style>
:root{{--ink:#141414;--muted:#6a645e;--rule:#e8e3dd;--red:#c8281e}}
*{{box-sizing:border-box}} body{{margin:0;background:#fff;color:var(--ink);font:18px/1.55 Newsreader,Georgia,serif}}
main{{max-width:1360px;margin:0 auto;padding:56px 28px 96px}}
h1{{font:600 clamp(40px,6vw,68px)/.98 "Cormorant Garamond",serif;letter-spacing:-.015em;margin:0 0 14px;text-wrap:balance}}
h2{{font:600 34px/1.05 "Cormorant Garamond",serif;margin:88px 0 0;padding-top:20px;border-top:1px solid var(--rule)}}
.lede{{max-width:40em;color:#333;margin:0 0 8px}} .note{{max-width:40em;color:var(--muted);font-size:16.5px;margin:8px 0 0}}
.ref{{margin-top:44px}} .ref+.ref{{margin-top:76px}}
.pics{{display:grid;gap:20px;align-items:start}} .pics.n2{{grid-template-columns:1fr 1fr}} .pics.n3{{grid-template-columns:1fr 1fr 1fr}}
.pics.n3.before{{grid-template-columns:1fr 1fr}}
.pics.n1.full{{max-width:1180px}}
.pics img{{display:block;width:100%;min-width:0;border:1px solid var(--rule)}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:20px 40px}} .pair .ref{{margin-top:44px}}
@media(max-width:820px){{.pics.n2,.pics.n3,.pics.n3.before,.pair{{grid-template-columns:1fr}}}}
.cap{{padding-top:14px;max-width:46em}} h3{{font:600 16px/1.3 "Instrument Sans",sans-serif;margin:0 0 6px}} h3 a,h3 span{{font-weight:400;color:var(--muted);text-decoration:none;margin-left:6px}}
.cap p{{margin:0 0 4px;font-size:17.5px;line-height:1.45}} .cap b{{font:600 13px "Instrument Sans",sans-serif;color:var(--red)}}
.credit{{margin-top:88px;padding-top:16px;border-top:1px solid var(--rule);font:13px/1.5 "Instrument Sans",sans-serif;color:var(--muted);max-width:60em}}
</style></head><body><main>
<h1>Whole-site mood board</h1>
<p class="lede">Six things to look at for the look of the whole site, not only the home page: three sites, each shown as two of its pages, and three things made on paper. The feel they are judged against: <em>clear mind, open heart</em>.</p>
<p class="note">Small on purpose, and no directions are named. The earlier board was writers' and technologists' own sites; none grabbed you. These are places where a hand and a point of view carry across every page. Tell me which pull you, which don't, and where to look further.</p>
<h2>Before</h2>{before}
<h2>Three sites, two pages each</h2>{"".join(refs)}
<h2>Three things on paper</h2>{"".join(objs)}
<h2>Not this</h2><div class="pair">{"".join(anti)}</div>
<p class="credit">Screenshots taken 12 December 2026. Byrne's Euclid, the Du Bois charts (Library of Congress) and Sengai's painting (Idemitsu Museum of Arts) are in the public domain, via Wikimedia Commons.</p>
</main></body></html>'''
(here/"index.html").write_text(html); print(len(html)//1024, "KB")
