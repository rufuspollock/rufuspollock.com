#!/usr/bin/env python3
"""Hero sketches for the home page, round 2 (character): writes heroes.html next to this file.
Reuses the streams chart already generated into index.md. Run: python3 docs/site-design/mockups/home/heroes.py"""
import pathlib, re
here = pathlib.Path(__file__).parent
root = here.parents[3]
svg = re.search(r'<svg class="home-streams-svg".*?</svg>', (root / "index.md").read_text(), re.S).group(0)
FONTS = '@import url("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Instrument+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400..650;1,6..72,400..650&display=swap");'
CSS = FONTS + '''
:root{--ink:#141414;--ink2:#333;--muted:#6a645e;--rule:#e8e3dd;--red:#c8281e;--paper:#fbf8f3;--text:"Newsreader",Georgia,serif;--display:"Cormorant Garamond",Garamond,serif;--ui:"Instrument Sans",system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--ink);font:18px/1.58 var(--text);-webkit-font-smoothing:antialiased}
.tagbar{font:600 13px var(--ui);padding:14px 48px;background:#141414;color:#fff;display:flex;gap:18px;align-items:baseline}.tagbar span{font-weight:400;opacity:.75}
nav{display:flex;align-items:center;gap:22px;padding:14px 48px;font:500 14px var(--ui)}nav b{font:600 24px var(--display);margin-right:10px}
.btns{display:flex;gap:22px;align-items:center;margin-top:34px;font:500 15px var(--ui)}.btn{display:inline-block;padding:12px 20px;background:var(--ink);color:#fff;text-decoration:none}.btns a.q{color:inherit;text-underline-offset:.2em}
.below{max-width:36em;margin:0 auto;padding:64px 24px;font-size:19px}.below p{margin:0 0 1em}.below .lab{font:600 12.5px var(--ui);color:var(--muted);margin-bottom:14px}
svg text{font-family:var(--ui);font-size:12.5px}svg .hs-t1 text{font-family:var(--display);font-weight:600;font-size:20px}svg a{text-decoration:none}

/* 1. Colour field */
.h1{background:var(--red);color:#fff}.h1 nav a,.h1 nav b{color:#fff}.h1 .in{display:grid;grid-template-columns:1fr 1.05fr;gap:40px;align-items:center;max-width:1300px;margin:0 auto;padding:56px 48px 84px}
.h1 h1{font:500 clamp(54px,6.6vw,100px)/.96 var(--display);letter-spacing:-.015em;margin:0}.h1 .who{font:italic 500 30px var(--display);margin:0 0 18px;opacity:.95}
.h1 .btn{background:#fff;color:var(--red)}.h1 svg{width:100%;height:auto;overflow:visible}
.h1 .hs-band{fill:rgba(255,255,255,.13);stroke:#fff;stroke-width:2.2;stroke-linejoin:round;filter:url(#wob)}.h1 svg .hs-t1 text{font-size:23px}.h1 .hs-rule,.h1 .hs-yr,.h1 .hs-area,.h1 .hs-lin{display:none}.h1 text{fill:#fff}.h1 circle{fill:#fff}.h1 svg .hs-e:not(.hs-t1){display:none}
/* 2. Collage */
.h2{background:var(--paper)}.h2 .in{display:grid;grid-template-columns:1.05fr .95fr;gap:24px;align-items:center;max-width:1300px;margin:0 auto;padding:36px 48px 72px}
.h2 h1{font:600 clamp(60px,7.6vw,118px)/.9 var(--display);letter-spacing:-.02em;margin:0}.h2 h1 em{color:var(--red);font-weight:500}.h2 .sub{font:italic 24px/1.35 var(--text);color:var(--ink2);margin:22px 0 0;max-width:20em}
.h2 .col{position:relative;height:560px}.h2 .tear{position:absolute}.h2 .col{filter:drop-shadow(0 10px 16px rgba(20,20,20,.16))}.h2 .t-red{filter:url(#torn)}
.h2 .t-red{left:4%;top:9%;width:62%;height:74%;background:var(--red);clip-path:polygon(3% 6%,22% 2%,48% 5%,71% 1%,97% 7%,94% 31%,99% 58%,95% 96%,70% 99%,41% 95%,18% 99%,2% 93%,6% 62%,1% 34%);transform:rotate(-5deg)}
.h2 .t-photo{right:2%;top:2%;width:66%;height:90%;clip-path:polygon(3% 4%,11% 2%,19% 5%,31% 3%,40% 6%,52% 2%,63% 4%,74% 1%,86% 4%,97% 2%,95% 13%,98% 24%,96% 37%,99% 51%,96% 63%,98% 76%,95% 88%,97% 97%,85% 95%,73% 98%,60% 95%,48% 99%,35% 96%,22% 98%,10% 95%,2% 97%,5% 84%,2% 71%,6% 58%,1% 44%,4% 31%,2% 17%);transform:rotate(3deg)}
.h2 .t-photo img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.08)}
.h2 .t-strip{left:0;bottom:6%;width:58%;padding:18px 26px;background:#fff;font:italic 500 27px/1.15 var(--display);clip-path:polygon(1% 12%,30% 4%,62% 10%,99% 3%,97% 88%,66% 96%,33% 90%,2% 97%);transform:rotate(-2deg)}
/* 3. The life as the picture */
.h3{background:#141414;color:#fff}.h3 nav a,.h3 nav b{color:#fff}.h3 .top{max-width:1300px;margin:0 auto;padding:34px 48px 8px;display:flex;justify-content:space-between;align-items:end;gap:40px}
.h3 h1{font:600 clamp(54px,6.4vw,96px)/.92 var(--display);letter-spacing:-.02em;margin:0}.h3 h1 em{display:block;color:#ff6b5e;font-weight:500;font-size:.5em;line-height:1.2;letter-spacing:0}
.h3 .sub{font:italic 21px/1.4 var(--text);max-width:20em;margin:0 0 8px;opacity:.9}
.h3 .pic{max-width:1400px;margin:0 auto;padding:18px 48px 56px}.h3 svg{width:100%;height:auto;overflow:visible}
.h3 .hs-band{fill:#fbf8f3}.h3 .hs-band.hs-renaissance{fill:#c8281e}.h3 text{fill:#141414}.h3 .hs-renaissance~* {} .h3 .hs-area{fill:#fff;opacity:.7;font-weight:600;font-size:12px}.h3 .hs-yr{fill:#fff;opacity:.7;font-family:var(--text);font-size:13px}.h3 .hs-rule{stroke:#fff;stroke-width:.6;opacity:.35}
.h3 .hs-lin{fill:none;stroke:#141414;stroke-width:.7;opacity:.35}.h3 circle{fill:#141414}.h3 .hs-t1 circle{fill:#c8281e}
.h3 [data-id="life-itself"] text,.h3 [data-id="second-renaissance"] text,.h3 [data-id="metacrisis-info"] text,.h3 [data-id="collective-action"] text,.h3 [data-id="over-the-mountains"] text,.h3 [data-id="sutras"] text{fill:#fff}
.h3 [data-id="life-itself"] circle,.h3 [data-id="second-renaissance"] circle,.h3 [data-id="metacrisis-info"] circle,.h3 [data-id="collective-action"] circle,.h3 [data-id="over-the-mountains"] circle,.h3 [data-id="sutras"] circle{fill:#fff}
@media(max-width:820px){.h1 .in,.h2 .in{grid-template-columns:1fr;padding:28px 20px 48px}.h3 .top{display:block;padding:24px 20px}.h3 .pic{padding:12px 20px 40px;overflow-x:auto}.h3 svg{min-width:900px}nav,.tagbar{padding-inline:20px}nav a{display:none}.h2 .col{height:420px}}
'''
NAV = '<nav><b>Rufus Pollock</b><a>About</a><a>Writings</a><a>Projects</a><a>Book</a><a>Newsletter</a><a>Contact</a></nav>'
BELOW = '<div class="below"><div class="lab">Then, in one column, as now</div><p>Rufus Pollock is a researcher, writer and entrepreneur exploring the intersection of <b>culture, consciousness, and systems change</b>.</p><p>Formerly the <b>Founder of the Open Knowledge Foundation</b> and an <b>Open Data pioneer</b>, his current work with Life Itself and the Seeds of Renaissance focuses on inner-led social change to renew our civilisation’s foundations.</p></div>'
DEFS = '''<svg width="0" height="0" style="position:absolute"><defs>
<filter id="wob"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="9"/></filter>
<filter id="torn" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="3"/><feDisplacementMap in="SourceGraphic" scale="14"/></filter>
</defs></svg>'''
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>rufuspollock.com home page: hero directions</title>
<meta name="claude:search" content="Three sketches for the top of a personal website home page, stacked one under another: a red colour field with a short statement and a line drawing, a torn-paper collage with a black and white portrait, and a dark page where a chart of twenty years of projects is the picture. Serif type, one red accent.">
<style>{CSS}</style></head><body>{DEFS}
<div class="tagbar">1. Colour field <span>Open Revolution's move: one colour, one short statement, one drawing. The drawing is your streams, as lines.</span></div>
<section class="h1">{NAV}<div class="in"><div><p class="who">Rufus Pollock, pragmatic utopian</p><h1>Inquiry and action for a radically wiser world</h1><div class="btns"><a class="btn" href="#">What I have made</a><a class="q" href="#">Read my writing</a></div></div><div>{svg}</div></div></section>
{BELOW}
<div class="tagbar">2. Collage <span>Seeds of Renaissance's move: torn paper, a photograph, red. The person is the picture.</span></div>
<section class="h2">{NAV}<div class="in"><div><h1>Rufus Pollock, <em>pragmatic utopian</em></h1><p class="sub">Inquiry and action for a radically wiser world</p><div class="btns"><a class="btn" href="#">What I have made</a><a class="q" href="#">Read my writing</a></div></div>
<div class="col"><div class="tear t-red"></div><div class="tear t-photo"><img src="img/portrait-lg.jpg" alt="Rufus Pollock"></div><div class="tear t-strip">economist, founder, zen student</div></div></div></section>
{BELOW}
<div class="tagbar">3. The life as the picture <span>The chart you liked becomes the image: Jencks's black and white, your red for the turn to Life Itself.</span></div>
<section class="h3">{NAV}<div class="top"><h1>Rufus Pollock<em>pragmatic utopian</em></h1><p class="sub">Inquiry and action for a radically wiser world. Twenty years of it, below.</p></div><div class="pic">{svg}</div></section>
{BELOW}
</body></html>'''
(here / "heroes.html").write_text(html); print("heroes.html", len(html)//1024, "KB")
