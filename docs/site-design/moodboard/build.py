#!/usr/bin/env python3
"""Build the home page mood board (index.html) from img/. Run: python3 build.py"""
import base64, pathlib
here = pathlib.Path(__file__).parent
def img(n): return "data:image/jpeg;base64," + base64.b64encode((here/"img"/n).read_bytes()).decode()
def card(n, title, url, take, leave, cls=""):
    return f'''<figure class="{cls}"><img src="{img(n)}" alt="{title}"><figcaption><h3>{title} <a href="https://{url}">{url}</a></h3><p><b>Take →</b> {take}</p><p><b>Leave →</b> {leave}</p></figcaption></figure>'''
refs = [
 card("sloan-0.jpg","Robin Sloan","robinsloan.com","The name joined to an epithet he chose himself, \"a creative industrialist\", set huge in one strong colour; then straight into what he has made, as a plain list. \"Pragmatic utopian\" can do this job.","The blackletter face and the orange frame: his character, not Rufus's."),
 card("appleton-0.jpg","Maggie Appleton","maggieappleton.com","One sentence that says who she is and what she makes, big enough to be the whole hero. Then \"The Garden\" as a named place with its kinds of thing (essays, notes, patterns, library).","The card grid further down; the cream ground."),
 card("gwern-0.jpg","Gwern","gwern.net","The scholar's front page: an ornate initial as the only ornament, one dense paragraph of who and what, then two columns, Newest and Popular. Rigour shown by density and care, not by decoration.","The meta-navigation paragraph; this much density above the fold."),
 card("worrydream-0.jpg","Bret Victor","worrydream.com","A life's work as one list with years in the margin, and one old engraving (Don Quixote and the windmill) that says what kind of person this is without a word. The single best idea on the board for \"distinctiveness\": one picture with meaning.","The dark ground and small sans type."),
 card("craigmod-1800.jpg","Craig Mod","craigmod.com","A round portrait beside a first-person bio that sounds like a person: warm, plain, a little self-mocking. The tone Rufus described: friendly and clear, yet with authority.","The blue buttons and shop furniture above it."),
 card("matuschak-0.jpg","Andy Matuschak","andymatuschak.org","The whole site on one screen in columns: who I am, projects, letters. No scrolling needed to see the range.","The purple; columns this tight read as an index more than a welcome."),
]
obj = card("doves-full.jpg","The Doves Press Bible, 1903","commons.wikimedia.org/wiki/File:Doves_Press_Bible.jpg","Black type, white paper, and one long red initial running down the margin. The site's own palette (ink, white, red #c8281e) used with total confidence: the red does one thing, once, and the page is unforgettable.","All capitals for running text.", "obj")
anti = [
 card("brunosimon-0.jpg","Anti-reference: Bruno Simon","bruno-simon.com","Nothing. A 3D game you must play to find out who he is.","Motion as the content: spectacle before reading.", "anti"),
 card("rauno-0.jpg","Anti-reference: Rauno Freiberg","rauno.me","The confidence of the single sentence.","The page scrolls sideways and takes over the wheel: craft on show for other designers.", "anti"),
]
before = card("current-0.jpg","Before: rufuspollock.com today","rufuspollock.com","The type, and the words \"pragmatic utopian\".","The empty first screen; the bio at the very bottom.", "anti")
wide = [
 card("jencks-img.jpg","Charles Jencks, Evolutionary Tree to the Year 2000 (1971)","jencksfoundation.org","A genealogy of ideas: six streams running left to right through the decades, swelling, merging and splitting, with names set inside them. This is \"how my interests have evolved\" as one picture: open knowledge, data tools, economics, zen and Life Itself as streams that join.","The density; black ground. Ours would be ink and one red on white, with a dozen names, not three hundred."),
 card("priestley-bio.jpg","Joseph Priestley, A Chart of Biography (1765)","commons.wikimedia.org/wiki/File:PriestleyChart.gif","Each life a thin line over a ruled scale of years, names in script above the lines. The first timeline, and still the calmest: projects as lines with a start and an end, overlaps visible at a glance.","The copperplate script."),
 card("priestley-history.jpg","Joseph Priestley, A New Chart of History (1769)","commons.wikimedia.org/wiki/File:A_New_Chart_of_History_color.jpg","Bands of soft colour for each strand, widening and narrowing over time. Shows how four themes could be tinted without shouting.","The pastel range; one red and greys would do."),
]
own = [
 card("own-openrev.jpg","Open Revolution","openrevolution.net","A field of yellow, six words (\"We dream of an open world\"), one ink dandelion. Almost no text on the first screen, and you remember it.","Yellow belongs to the book."),
 card("own-devspaces.jpg","Developmental Spaces","developmentalspaces.org","A watercolour road made by a person's hand, beside five words. The handmade picture is the character.","Needs an illustrator; cannot be faked."),
 card("own-seeds.jpg","Seeds of Renaissance","seedsofrenaissance.org","Torn paper, an old photograph, a field of rapeseed through the tear. Collage: cheap to make, unmistakably human.","The all-capitals display face."),
 card("own-seeds-top.jpg","Seeds of Renaissance, first screen","seedsofrenaissance.org","One sentence, set huge, with two words in red. Nothing else on the screen.","Capitals; the signup form."),
]
motion = [
 card("critchlow2-450.jpg","A living strip","tomcritchlow.com","\"Career and projects\" as a line with dots and years, cards hanging off it: a timeline you can scan in a second. This is the kind of living element that suits a portal and garden.","The green."),
 card("ciechanowski-900.jpg","Motion that explains","ciechanow.ski","When something moves, it is because the reader moved it, and it teaches. The standard for any motion on the site.","Belongs in essays, not on a home page."),
]
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>rufuspollock.com home page: mood board</title>
<meta name="claude:search" content="A small mood board for the home page of a personal website and digital garden. Large screenshots of six personal sites and one printed page, each with a line on what to take and what to leave, two anti-references, the current page as before, and a short view on animation.">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Instrument+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400..650;1,6..72,400..650&display=swap" rel="stylesheet">
<style>
:root{{--ink:#141414;--muted:#6a645e;--rule:#e8e3dd;--red:#c8281e}}
*{{box-sizing:border-box}} body{{margin:0;background:#fff;color:var(--ink);font:18px/1.55 Newsreader,Georgia,serif}}
main{{max-width:1180px;margin:0 auto;padding:56px 24px 96px}}
h1{{font:600 clamp(40px,6vw,68px)/.98 "Cormorant Garamond",serif;letter-spacing:-.015em;margin:0 0 12px;text-wrap:balance}}
h2{{font:600 34px/1.05 "Cormorant Garamond",serif;margin:72px 0 8px;padding-top:20px;border-top:1px solid var(--rule)}}
.lede{{max-width:38em;color:#333;margin:0 0 8px}} .note{{max-width:38em;color:var(--muted);font-size:16px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:40px 32px;margin-top:28px}} @media(max-width:800px){{.grid{{grid-template-columns:1fr}}}}
figure{{margin:0;min-width:0}} figure img{{display:block;width:100%;border:1px solid var(--rule)}}
figure.obj{{display:grid;grid-template-columns:minmax(0,420px) 1fr;gap:32px;align-items:end;margin-top:28px}} @media(max-width:800px){{figure.obj{{grid-template-columns:1fr}}}}
figcaption{{padding-top:12px}} h3{{font:600 15px/1.3 "Instrument Sans",sans-serif;margin:0 0 6px}} h3 a{{font-weight:400;color:var(--muted);text-decoration:none;margin-left:6px}}
figcaption p{{margin:0 0 4px;font-size:16.5px;line-height:1.45}} figcaption b{{font:600 13px "Instrument Sans",sans-serif;color:var(--red)}}
.anti img{{filter:saturate(.75)}} .view{{max-width:38em}} .view li{{margin-bottom:6px}}
.credit{{margin-top:72px;font:13px "Instrument Sans",sans-serif;color:var(--muted)}}
</style></head><body><main>
<h1>Home page mood board</h1>
<p class="lede">Seven things to look at before any layout is drawn: six personal sites and one printed page. The feel they are judged against: <em>clear mind, open heart</em>; rigour and inner life together; reading first.</p>
<p class="note">Small on purpose. Tell me which pull you and which don't, and I widen from there. No directions are named yet.</p>
<h2>References</h2><div class="grid">{"".join(refs)}</div>
<h2>A real object</h2>{obj}
<h2>Widened, after the first reaction: time and lineage</h2>
<p class="note">Rufus, 11 December: "None of the sites really grab me… If I had one, it would be Andy Matuschak… maybe the layout of the 3 columns is kind of interesting." And on motion: "you might have a timeline on this page showing what I've been up to… a masonry view of my different projects and the covers of them over time, or like almost a genealogy view of my interests, of how they've evolved." So: not more websites. Three charts that draw a life's work in time.</p>
<div class="grid">{"".join(wide)}</div>
<h2>Round 3: your own sites, which have character</h2>
<p class="note">Rufus, 11 December, on the built page: "a lot of text on one page… I'm not sure I think the multiple column model works so well… you might want more imagery… lacks a bit of character. It's a little bit dull, a little bit kind of AI-esque… I like the visualization. That's the most grabbing thing… Open Revolution has this yellow, Developmental Spaces has this kind of handcrafted image quality… the Seeds of Renaissance feeling, but they all have some character… And I have quite a lot of character as a person." What the three share: a first screen with very few words, one handmade picture, and one colour used boldly.</p>
<div class="grid">{"".join(own)}</div>
<h2>Not this</h2><div class="grid">{"".join(anti)}{before}</div>
<h2>Motion: is any worth it?</h2>
<div class="view"><p>My view: <b>one living element, everything else still.</b> A home page for reading gains nothing from text that fades in or pages that slide. It can gain from one thing that shows the garden is alive.</p>
<ul><li><b>Yes:</b> a quiet strip or small graph of recent notes and projects, drawn in ink and red, that responds when you point at it.</li><li><b>Yes, tiny:</b> hover states that feel like paper (an underline that draws, a card that lifts a hair).</li><li><b>Maybe, once:</b> the red initial or rule drawing itself in as the page opens, under a second, never again on scroll.</li><li><b>No:</b> parallax, scroll-jacking, entrance animations on text, 3D. All motion off for readers who ask for reduced motion.</li></ul></div>
<div class="grid">{"".join(motion)}</div>
<p class="credit">Screenshots captured 11 December 2026. Doves Press Bible page and Priestley charts: public domain, via Wikimedia Commons. Jencks diagram: © Charles Jencks, shown small for reference, from the Jencks Foundation. Full candidate list: docs/site-design/moodboard/candidates.md.</p>
</main></body></html>'''
(here/"index.html").write_text(html); print(len(html)//1024, "KB")
