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

# Round two (12 Dec, after Rufus's first reaction): what he pointed at, and books that are both manual and vision.
yours = [
 ref([("r2-gw.jpg","Give Wiser home page: a grey engraving of a ruined wall turning into a coloured fresco of worked fields")],
  "Your picture on Give Wiser", "home page", "givewiser.org",
  "Two old pictures joined into one: a grey engraved ruin on the left fades into a coloured landscape of fields on the right, and a tangle of fine roots runs under both.",
  "The soft, misty edges where the picture meets the page.", "full"),
 ref([("r2-ancestors.jpg","A loose circle of small photographs of people and places, with orange leaves scattered among them")],
  "The picture from the old Life Itself site", "ancestors and inspirations", "old.lifeitself.org",
  "Faces, rooms, a beach and a forest, all small and held in a loose circle, with orange leaves drifting through. No lines, no boxes, no ranking.",
  "The faces are too small to recognise, and nothing says who they are.", "mid"),
]
books = [
 ref([("r2-apl-open.jpg","A Pattern Language, pattern 159: title, a photograph of a room, then the problem in bold"),("r2-apl-therefore.jpg","A Pattern Language, pattern 159: the instruction in bold and two hand sketches")],
  "Christopher Alexander and others, A Pattern Language (1977)", "pattern 159, Light on Two Sides of Every Room", "",
  "Every pattern has the same parts in the same order: a number and a name, one photograph, the problem in bold, the argument, the instruction in bold, a hand sketch. A small page with wide margins, and three little marks between the parts.",
  "The small grey type of the argument."),
 ref([("r2-tw-photos.jpg","The Timeless Way of Building: two full-page photographs facing each other"),("r2-tw-text.jpg","The Timeless Way of Building: a text spread with italic lines between the paragraphs")],
  "Christopher Alexander, The Timeless Way of Building (1979)", "a photograph spread and a text spread", "",
  "Photographs fill the whole page, with no caption and no frame. In the text, short lines in italic stand between the paragraphs and state each step of the argument.",
  "The grey of the printing."),
 ref([("r2-noo.jpg","The Nature of Order, book one: a diagram of scattered dots in a ring pattern, facing a full photograph of frost crystals")],
  "Christopher Alexander, The Nature of Order, book one (2002)", "Local Symmetries", "",
  "A diagram of dots and a photograph of frost crystals face each other at the same size. Two columns of text, and a small ornament above the heading.",
  "The letter-spaced capitals in the headings.", "mid2"),
 ref([("r2-wec-cover.jpg","Whole Earth Catalog, Fall 1968: black cover with a photograph of the Earth"),("r2-wec-page.jpg","Whole Earth Catalog, Fall 1968: an inside page reviewing books, with cut-out pictures and drawings")],
  "Whole Earth Catalog (Fall 1968)", "cover and a page inside", "",
  "On the cover, the whole Earth on black, and under it 'access to tools'. Inside, each book is shown as an object, with its own drawings, a price and where to get it.",
  "The crowding and the tiny type.", "wec"),
 ref([("r2-morris.jpg","Frontispiece of News from Nowhere: a woodcut of a stone house and garden path inside a border of leaves, with a block of capital letters below")],
  "William Morris, News from Nowhere (Kelmscott Press, 1892)", "frontispiece", "",
  "One house with a path to its door, inside a border of leaves, and under it a block of capitals saying what the book is. Picture, border and words are cut as one block.",
  "The medieval dress: the leaf border and the heavy letters.", "small"),
]
andnow = [
 ref([("r2-cosmos.jpg","Cosmos Institute home page, scrolled: a text column, a video, and a row of old paintings for the essays")],
  "Cosmos Institute", "the essays list on the home page; made by And—Now", "cosmos-institute.org",
  "An old painting as the picture for each new essay: a row of them makes the list of essays.",
  "The blue wash."),
 ref([("r2-roots.jpg","Roots of Progress Institute home page: a tall painted picture of a rocket and towers beside a short statement")],
  "Roots of Progress Institute", "home page; made by And—Now", "rootsofprogress.org",
  "One tall painted picture of a hoped-for future, beside a short statement in plain type on cream.",
  "The future shown as rockets and towers."),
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
.pics.n1.full{{max-width:none}} .pics.n1.small{{max-width:620px}} .pics.n1.mid{{max-width:760px}} .pics.n1.mid2{{max-width:940px}} .pics.n2.wec{{max-width:1000px}} h1.r1{{margin-top:140px;padding-top:28px;border-top:3px solid var(--ink);font-size:44px}}
.pics img{{display:block;width:100%;min-width:0;border:1px solid var(--rule)}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:20px 40px}} .pair .ref{{margin-top:44px}}
@media(max-width:820px){{.pics.n2,.pics.n3,.pics.n3.before,.pair{{grid-template-columns:1fr}}}}
.cap{{padding-top:14px;max-width:46em}} h3{{font:600 16px/1.3 "Instrument Sans",sans-serif;margin:0 0 6px}} h3 a,h3 span{{font-weight:400;color:var(--muted);text-decoration:none;margin-left:6px}}
.cap p{{margin:0 0 4px;font-size:17.5px;line-height:1.45}} .cap b{{font:600 13px "Instrument Sans",sans-serif;color:var(--red)}}
.credit{{margin-top:88px;padding-top:16px;border-top:1px solid var(--rule);font:13px/1.5 "Instrument Sans",sans-serif;color:var(--muted);max-width:60em}}
</style></head><body><main>
<h1>Whole-site mood board</h1>
<p class="lede">Round two. You said the feel has to come first, and you named what you love: the Nearings, Christopher Alexander, the picture you made for Give Wiser, and the old Life Itself picture of the people who inspire you. So this round is those, and two more books of the same kind. <em>Living the Good Life</em> is missing: I could only find a small picture of its cover.</p>
<p class="note">Pictures only; no directions are named. Round one is kept below. Tell me which pull you and which don't.</p>
<h2>Two pictures of yours</h2>{"".join(yours)}
<h2>Books that are a manual and a vision</h2>{"".join(books)}
<h2>Two sites made by And—Now</h2><div class="pair">{"".join(andnow)}</div>
<h1 class="r1">Round one</h1>
<p class="note">The first six, shown earlier on 12 December. Your reaction: you like how Low-tech Magazine shows things, but not its punk; Pioneer Works is not you; there is an element of Works in Progress; Sengai does not convince.</p>
<h2>Before</h2>{before}
<h2>Three sites, two pages each</h2>{"".join(refs)}
<h2>Three things on paper</h2>{"".join(objs)}
<h2>Not this</h2><div class="pair">{"".join(anti)}</div>
<p class="credit">Screenshots taken 12 December 2026. Book pages are from Rufus's own copies and are shown for reference; the Whole Earth Catalog pages are from the Internet Archive and Wikimedia Commons. The Morris frontispiece, Byrne's Euclid, the Du Bois charts (Library of Congress) and Sengai's painting (Idemitsu Museum of Arts) are in the public domain, via Wikimedia Commons.</p>
</main></body></html>'''
(here/"index.html").write_text(html); print(len(html)//1024, "KB")
