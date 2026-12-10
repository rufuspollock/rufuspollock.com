import fs from 'node:fs';
const [,, dataPath, imgDir, outPath] = process.argv;
const d = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const I = d.initiatives, T = d.themes;
const by = Object.fromEntries(I.map(i => [i.slug, i]));
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const img = n => { try { return 'data:image/jpeg;base64,' + fs.readFileSync(`${imgDir}/${n}.jpg`).toString('base64'); } catch { return null; } };
const NOW = 2026, Y0 = 2004;
const years = i => i.end ? (i.end === i.start ? `${i.start}` : `${i.start}–${String(i.end).slice(2)}`) : (i.status === 'complete' ? `${i.start}` : `${i.start}–`);
const statusWord = { active: 'Active', independent: 'Now independent', complete: 'Complete', archived: 'Archived' };
const href = i => i.url || '#';
const sorted = t => I.filter(i => i.theme === t).sort((a, b) => a.tier - b.tier || a.start - b.start);

// ---------- A. Themed index
function band() {
  const F = I.filter(i => i.featured).sort((a, b) => a.start - b.start);
  return `<div class="a-band">${F.map(i => `<article><p class="meta">${years(i)}</p><h5><a href="${href(i)}">${esc(i.title)}</a></h5><p>${esc(i.line)}</p><p class="meta">${esc(i.role)}</p></article>`).join('')}</div>`;
}
function strip() {
  const n = NOW - Y0 + 1, F = I.filter(i => i.featured).sort((a, b) => a.start - b.start);
  return `<div class="s-strip">${F.map(i => `<div><span>${esc(i.title)}</span><b style="margin-left:${(i.start - Y0) / n * 100}%"></b></div>`).join('')}<p><i>2004</i><i>2015</i><i>2026</i></p></div>`;
}
function optA() {
  return band() + strip() + T.map(t => {
    const L = sorted(t.id).filter(i => !i.featured), t1 = L.filter(i => i.tier === 1), t2 = L.filter(i => i.tier === 2), t3 = L.filter(i => i.tier === 3);
    return `<section class="a-theme"><header><h4>${esc(t.title)}</h4><p>${esc(t.line)}</p></header>
<div class="a-major">${t1.map(i => { const s = null; return `<article>${s ? `<img src="${s}" alt="">` : ''}<h5><a href="${href(i)}">${esc(i.title)}</a></h5><p class="meta">${esc(i.role)} · ${years(i)}${i.status === 'independent' ? ' · now independent' : ''}</p><p>${esc(i.line)}</p></article>`; }).join('')}</div>
<ul class="a-list">${t2.map(i => `<li><span class="y">${years(i)}</span><span><a href="${href(i)}">${esc(i.title)}</a> <em>${esc(i.role)}</em><br>${esc(i.line)}${i.from ? ` <em>From ${esc(by[i.from].title)}.</em>` : ''}</span></li>`).join('')}</ul>
${t3.length ? `<p class="a-also"><b>Also</b> ${t3.map(i => `<a href="${href(i)}">${esc(i.title)}</a> <span>${years(i)}</span>`).join(' · ')}</p>` : ''}</section>`;
  }).join('');
}

// ---------- B. Timeline
function optB() {
  const n = NOW - Y0 + 1;
  const ticks = [2004, 2008, 2012, 2016, 2020, 2024];
  const head = `<div class="b-row b-head"><span></span><div class="b-track">${ticks.map(y => `<i style="left:${(y - Y0) / n * 100}%">${y}</i>`).join('')}</div></div>`;
  return `<div class="b-wrap"><div class="b-inner">${head}` + T.map(t => `<div class="b-group">${esc(t.title)}</div>` + I.filter(i => i.theme === t.id).sort((a, b) => a.start - b.start || a.tier - b.tier).map(i => {
    const e = i.end || (i.status === 'complete' ? i.start : NOW);
    const l = (i.start - Y0) / n * 100, w = Math.max((e - i.start + 1) / n * 100, 1.2);
    const cls = i.end || i.status === 'complete' ? 'done' : i.status === 'independent' ? 'indep' : 'live';
    return `<div class="b-row t${i.tier}"><span>${esc(i.title)}</span><div class="b-track"><b class="${cls}" style="left:${l}%;width:${w}%"></b></div></div>`;
  }).join('')).join('') + `</div></div><p class="key"><b class="live"></b> active, with Rufus <b class="indep"></b> carries on independently <b class="done"></b> finished</p>`;
}

// ---------- C. Theme map
function optC() {
  return `<div class="c-map">${T.map(t => `<section><h4>${esc(t.title)}</h4><p>${sorted(t.id).map(i => `<a class="t${i.tier}" href="${href(i)}">${esc(i.title)}</a>`).join(' ')}</p></section>`).join('')}</div>`;
}

// ---------- D. Lineage
function optD() {
  const kids = s => I.filter(i => i.from === s).sort((a, b) => a.start - b.start);
  const node = i => `<li><span class="n t${i.tier}"><a href="${href(i)}">${esc(i.title)}</a> <small>${i.start}</small></span>${kids(i.slug).length ? `<ul>${kids(i.slug).map(node).join('')}</ul>` : ''}</li>`;
  const roots = I.filter(i => !i.from).sort((a, b) => a.start - b.start);
  const big = roots.filter(r => kids(r.slug).length), solo = roots.filter(r => !kids(r.slug).length);
  return `<div class="d-trees">${big.map(r => `<ul class="d-tree">${node(r)}</ul>`).join('')}</div><p class="a-also"><b>Stand-alone</b> ${solo.map(i => `${esc(i.title)} <span>${i.start}</span>`).join(' · ')}</p>`;
}

const css = `
:root{--bg:#fff;--ink:#141414;--ink2:#333;--muted:#6a645e;--rule:#e8e3dd;--accent:#c8281e;--tint:#fdf3f2;
--text:"Newsreader",Georgia,serif;--display:"Cormorant Garamond",Garamond,Georgia,serif;--ui:"Instrument Sans",system-ui,sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--text);font-size:18.5px;line-height:1.55;-webkit-font-smoothing:antialiased}
main{max-width:1120px;margin:0 auto;padding:48px 24px 96px}
.prose{max-width:36em}
h1{font-family:var(--display);font-weight:600;font-size:clamp(38px,6vw,60px);line-height:.98;letter-spacing:-.015em;margin:0 0 12px;text-wrap:balance}
.dek{font-style:italic;font-size:1.15em;color:var(--ink2);margin:0 0 32px;max-width:32em}
h2{font-family:var(--display);font-weight:600;font-size:34px;line-height:1.05;margin:72px 0 8px;padding-top:20px;border-top:2px solid var(--ink)}
h3{font-family:var(--display);font-weight:600;font-size:27px;line-height:1.1;margin:56px 0 4px}
h3 span{font-family:var(--ui);font-size:12px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin-right:10px;vertical-align:middle}
h3 mark{font-family:var(--ui);font-size:11.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;background:var(--accent);color:#fff;padding:3px 8px;margin-left:10px;vertical-align:middle}
h4{font-family:var(--ui);font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0 0 4px}
a{color:inherit;text-decoration-color:var(--accent);text-underline-offset:.16em;text-decoration-thickness:1px}
p{margin:0 0 14px}
.note{font-family:var(--ui);font-size:14px;color:var(--muted);line-height:1.5;max-width:60em}
.note b{color:var(--ink)}
.frame{border:1px solid var(--rule);padding:28px;margin:16px 0 12px;overflow:hidden}
table{font-family:var(--ui);font-size:14.5px;line-height:1.45;border-collapse:collapse;width:100%;margin:16px 0}
th{text-align:left;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:600;border-bottom:1px solid var(--ink);padding:6px 12px 6px 0}
td{border-bottom:1px solid var(--rule);padding:8px 12px 8px 0;vertical-align:top}
td:first-child{font-weight:600;white-space:nowrap}
.tw{overflow-x:auto}
ol.dec{padding-left:1.2em;max-width:38em}ol.dec li{margin-bottom:14px}ol.dec b{font-weight:600}
.rec{background:var(--tint);border-left:3px solid var(--accent);padding:16px 20px;max-width:40em;margin:20px 0}

/* A */
.a-theme{margin-bottom:40px}.a-theme:last-child{margin-bottom:0}
.a-theme>header{border-top:2px solid var(--ink);padding-top:10px;margin-bottom:18px}
.a-theme>header p{font-style:italic;color:var(--ink2);margin:0}
.a-major{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:28px 32px;margin-bottom:20px}
.a-major img{width:100%;aspect-ratio:16/9;object-fit:cover;object-position:top;border:1px solid var(--rule);margin-bottom:10px;display:block}
.a-major h5{font-family:var(--display);font-weight:600;font-size:28px;line-height:1.05;margin:0 0 4px}
.a-major h5 a{text-decoration:none}
.meta,.from{font-family:var(--ui);font-size:13px;color:var(--muted);margin:0 0 6px}
.a-major p{font-size:17px;line-height:1.45;margin:0 0 4px}
.a-list{list-style:none;margin:0;padding:0;columns:2;column-gap:40px}
.a-list li{display:grid;grid-template-columns:4.6em 1fr;gap:8px;break-inside:avoid;padding:9px 0;border-top:1px solid var(--rule);font-size:16.5px;line-height:1.4}
.a-list .y{font-family:var(--ui);font-size:13px;color:var(--muted);padding-top:3px;font-variant-numeric:tabular-nums}
.a-list a{font-weight:600}.a-list em{font-family:var(--ui);font-style:normal;font-size:13px;color:var(--muted);margin-left:4px}
.a-also{font-family:var(--ui);font-size:14px;line-height:1.7;color:var(--ink2);margin:14px 0 0;padding-top:10px;border-top:1px solid var(--rule)}
.a-also b{font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-right:8px}
.a-also span{color:var(--muted);font-size:12.5px}
/* band + strip */
.a-band{display:grid;grid-template-columns:repeat(3,1fr);gap:0 32px;margin-bottom:28px}
.a-band article{border-top:2px solid var(--ink);padding:10px 0 22px}
.a-band h5{font-family:var(--display);font-weight:600;font-size:32px;line-height:1.02;margin:0 0 6px}.a-band h5 a{text-decoration:none}
.a-band p{font-size:17px;line-height:1.42;margin:0 0 4px}
.s-strip{margin:0 0 48px;font-family:var(--ui);font-size:12.5px}
.s-strip div{display:grid;grid-template-columns:190px 1fr;align-items:center;height:20px}
.s-strip span{color:var(--ink2);white-space:nowrap}
.s-strip b{display:block;height:6px;background:var(--accent)}
.s-strip p{display:flex;justify-content:space-between;margin:4px 0 0 190px;color:var(--muted);font-size:11.5px}.s-strip i{font-style:normal}
@media(max-width:700px){.a-band{grid-template-columns:1fr}.a-band h5{font-size:28px}.s-strip div{grid-template-columns:172px 1fr}.s-strip p{margin-left:172px}}
/* B */
.b-wrap{overflow-x:auto}.b-inner{min-width:760px}
.b-row{display:grid;grid-template-columns:250px 1fr;align-items:center;height:22px;font-family:var(--ui);font-size:13px}
.b-row span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-right:12px;color:var(--ink2)}
.b-row.t1 span{font-weight:600;color:var(--ink)}.b-row.t3 span{color:var(--muted)}
.b-track{position:relative;height:100%;background:repeating-linear-gradient(to right,var(--rule) 0 1px,transparent 1px calc(100%/23*4))}
.b-track b{position:absolute;top:6px;height:10px}
.b-row.t1 .b-track b{top:4px;height:14px}
.live{background:var(--accent)}.indep{background:repeating-linear-gradient(135deg,var(--accent) 0 3px,#f0b5b0 3px 6px)}.done{background:#b9b2aa}
.b-head{height:26px}.b-head i{position:absolute;top:0;font-style:normal;font-size:11.5px;color:var(--muted);padding-left:4px}
.b-group{font-family:var(--ui);font-size:11.5px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin:16px 0 4px}
.key{font-family:var(--ui);font-size:12.5px;color:var(--muted);margin:16px 0 0}.key b{display:inline-block;width:22px;height:9px;margin:0 6px 0 14px}.key b:first-child{margin-left:0}
/* C */
.c-map{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--ink)}
.c-map section{background:var(--bg);padding:24px}
.c-map p{margin:10px 0 0;line-height:1.5}
.c-map a{text-decoration:none;margin-right:12px;white-space:nowrap;display:inline-block}
.c-map .t1{font-family:var(--display);font-weight:600;font-size:34px;line-height:1.15;display:block;white-space:normal}
.c-map .t2{font-size:18px}.c-map .t3{font-family:var(--ui);font-size:13px;color:var(--muted)}
/* D */
.d-trees{display:grid;grid-template-columns:1.5fr 1fr;gap:32px}
.d-tree,.d-tree ul{list-style:none;margin:0;padding:0}
.d-tree ul{margin-left:10px;padding-left:20px;border-left:1px solid var(--ink)}
.d-tree li{position:relative;padding:3px 0}
.d-tree ul>li::before{content:"";position:absolute;left:-20px;top:17px;width:14px;border-top:1px solid var(--ink)}
.d-tree ul>li:last-child{background:linear-gradient(var(--bg),var(--bg)) no-repeat -21px 18px/2px 100%}
.n a{text-decoration:none}.n small{font-family:var(--ui);font-size:12px;color:var(--muted);margin-left:4px}
.n.t1{font-family:var(--display);font-weight:600;font-size:26px;line-height:1.2}
.n.t2{font-size:17px}.n.t3{font-family:var(--ui);font-size:13.5px;color:var(--ink2)}
.d-tree>li>.n{font-size:32px}
@media(max-width:700px){body{font-size:17px}main{padding:28px 16px 64px}.frame{padding:16px}.a-list{columns:1}.c-map,.d-trees{grid-template-columns:1fr}.c-map .t1{font-size:28px}h2{font-size:29px}}
`;

const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Projects catalog: brief and four ways to present it</title>
<meta name="claude:search" content="A design options page for a personal website's catalog of projects and initiatives. It summarises the brief, then shows four layouts built with the same real data: a themed index, a timeline of bars by year, a typographic map by theme and a lineage tree. It ends with a tools comparison, a recommendation and a short list of decisions. Serif editorial style in black, white and red.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Instrument+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400..650;1,6..72,400..650&display=swap" rel="stylesheet">
<style>${css}</style></head><body><main>
<h1>A catalog of initiatives</h1>
<p class="dek">The brief in short, four ways to present it, each built from the same draft data, and what I need you to decide.</p>

<div class="prose">
<p>Today <a href="https://rufuspollock.com/projects">/projects</a> is a bare list of ten links, plus a separate gallery of 18 screenshots that stops at recent products. Nothing shows the 22 years since 2004: Open Knowledge Foundation, CKAN, Frictionless Data, Datopian, Life Itself, Second Renaissance.</p>
<div class="rec"><b>Recommendation.</b> Build option A as the page: six featured initiatives first, a six-line timeline strip under them (B, cut down), then everything by theme, with D's lineage as a quiet “from…” note on an entry. A below shows exactly that. Plain HTML and CSS written from one data file by a small script; no chart library.</div>
</div>

<h2>The brief in short</h2>
<div class="tw"><table>
<tr><th>Question</th><th>Proposed answer</th></tr>
<tr><td>Who reads it</td><td>1. Someone looking you up (funder, collaborator, host, journalist): wants the big picture in one screen. 2. Someone who knows one project: wants to find it, then see what else you made. 3. A fact-checker: wants dates, role and a link. 4. You and your agents: one file to edit.</td></tr>
<tr><td>Each entry</td><td>Name, one plain line, role, years, status (active · now independent · complete · archived), link. Also theme, what it grew out of, and a tier (major, notable, small) that sets its size. No pictures by default (decision 4).</td></tr>
<tr><td>Grouping</td><td>The four areas already on your home page.</td></tr>
<tr><td>Scope</td><td>2004 to now. Draft: ${I.length} initiatives (6 featured; ${I.filter(i => i.tier === 1).length} major, ${I.filter(i => i.tier === 2).length} notable, ${I.filter(i => i.tier === 3).length} small or archival). Public work only; nothing private from the planning repo.</td></tr>
<tr><td>Data</td><td>One file in the site repo, <code>projects/initiatives.json</code>, used by this page and the home page. The planning repo's 18-item file is retired with a pointer.</td></tr>
</table></div>
<p class="note">Full brief: <code>docs/site-design/catalog.md</code> on branch <code>claude/projects-catalog-80aecd</code>. <b>Caution on the data below:</b> ${I.filter(i => i.check).length} of the ${I.length} entries carry my estimate of a start year or role, and tiers are my guess. Treat names and dates here as a draft to correct, not as fact.</p>

<h2>Four ways to present it</h2>
<p class="note">Same data in each. Shown at page width; narrow the window to see the phone layout.</p>

<h3><span>A</span>Themed index<mark>Recommended</mark></h3>
<p class="note"><b>Good for:</b> the visitor looking you up (six main things in the first screen) and the fact-checker (role, years, link on every entry). Works on a phone and without JavaScript. <b>Weak for:</b> time and connection, so it borrows a small strip from B and a “from” note from D. Size does the ranking: featured first, other major items large, notable ones as a dated list, small ones as a run-in line.</p>
<div class="frame">${optA()}</div>

<h3><span>B</span>Timeline</h3>
<p class="note"><b>Good for:</b> the span since 2004 at a glance, and what is still running. <b>Weak for:</b> saying what anything is; on a phone ${I.length} rows need sideways scrolling; as the top of the page it would push the main things off the first screen. Overlaps with the timeline page your other session is building: this one shows spans of initiatives, not events.</p>
<div class="frame">${optB()}</div>

<h3><span>C</span>Map by theme</h3>
<p class="note"><b>Good for:</b> the whole range on one screen, as a poster; could be the slice the home page shows. <b>Weak for:</b> facts (no role, year or line), so it cannot be the catalog itself.</p>
<div class="frame">${optC()}</div>

<h3><span>D</span>Lineage: what grew out of what</h3>
<p class="note"><b>Good for:</b> the story a journalist or collaborator finds most interesting: two roots, Open Knowledge Foundation and Life Itself, and what each seeded. <b>Weak for:</b> a third of the entries have no parent, and the links are my reading (is Datopian a child of CKAN? Frictionless of CKAN or of Open Knowledge Foundation?), so each needs your yes before it is printed. A force-directed network graph (D3) would look clever and read worse than this tree.</p>
<div class="frame">${optD()}</div>

<h2>Tools considered</h2>
<div class="tw"><table>
<tr><th>Tool</th><th>What it gives</th><th>Verdict</th></tr>
<tr><td>Plain HTML and CSS from a build script</td><td>All four options above are this. No JavaScript on the page, site fonts and colours for free, fast, readable by search engines.</td><td><b>Use.</b> One script, <code>scripts/build-projects.mjs</code>, reads the JSON and writes the page.</td></tr>
<tr><td>Flowershow <code>&lt;List /&gt;</code></td><td>Lists the notes in a folder from their frontmatter.</td><td>No: most of the history (Open Knowledge Foundation, CKAN…) has no note on the site, and it cannot do tiers, themes or the timeline.</td></tr>
<tr><td>Observable Plot</td><td>Good timeline bars in a few lines of code.</td><td>Not needed: the CSS timeline above does the job; Plot adds a script, its own fonts and weaker phone behaviour.</td></tr>
<tr><td>D3 network graph, Mermaid</td><td>Node-and-arrow lineage diagrams.</td><td>No: with ${I.length} nodes and ${I.filter(i => i.from).length} links a tree reads better than a graph; Mermaid's styling fights the site's.</td></tr>
<tr><td>TimelineJS, vis-timeline</td><td>Interactive, zoomable timelines.</td><td>No: heavy, their own look, and built for events, which is the other page's subject.</td></tr>
</table></div>

<h2>Decisions needed</h2>
<ol class="dec">
<li><b>Brief OK?</b> Readers, entry fields, four-theme grouping, public-only scope. <i>Recommend: yes.</i></li>
<li><b>Presentation.</b> <i>Recommend: A as shown (featured six, small strip, then themes).</i> Alternatives: A without the strip; or the full timeline B as a second section lower down.</li>
<li><b>The featured six.</b> Open Knowledge Foundation, CKAN, Datopian, Life Itself, Flowershow, Second Renaissance. <i>Recommend: these.</i></li>
<li><b>Pictures.</b> The old gallery leads with site screenshots; they exist only for recent products, date fast and some show cookie banners. <i>Recommend: none; type carries the page.</i> Alternative: screenshots on current featured items only.</li>
<li><b>Old screenshot gallery</b> at /projects/catalog.html. <i>Recommend: redirect it to /projects.</i></li>
<li><b>Data check</b> (table below): correct years, roles and lineage; say what is missing or should go. Candidates I left out for lack of public facts: Open Data Handbook, Global Open Data Index, Open Economics, Open Knowledge Festival, 2RCon, Wiser Societies, the fellowships. Is Art Earth Tech best shown as Life Itself's former name?</li>
</ol>
<h3>Entries to check</h3>
<p class="note">My estimate in each case. Reply with corrections in any form; a bare “ok” on a row is enough.</p>
<div class="tw"><table><tr><th>Initiative</th><th>Years</th><th>Role</th><th>From</th></tr>${I.filter(i => i.check).map(i => `<tr><td>${esc(i.title)}</td><td>${years(i)}</td><td>${esc(i.role)}</td><td>${i.from ? esc(by[i.from].title) : ''}</td></tr>`).join('')}</table></div>

</main></body></html>`;
fs.writeFileSync(outPath, html);
console.log(html.length);
