#!/usr/bin/env node
// Builds the /projects catalog from the project pages themselves.
// Source of truth: the frontmatter of each projects/*.md page that has a `theme` field. Schema: docs/catalog.md.
// Run from the repo root after adding or editing a project page:  node scripts/build-projects.mjs
// It writes: projects/index.md (the catalog), projects/initiatives.json (same data, for the home page chart),
// the facts block at the top of each project page (between <!-- project:start --> and <!-- project:end -->),
// the long-view chart in the pages listed in EMBEDS, and the year classes in custom.css.
// Pages are plain HTML with no inline styles and no script (Flowershow's Markdown drops style attributes):
// positions on the timeline come from the classes y2004… (start year) and w1… (width in years).
import fs from 'node:fs';
import path from 'node:path';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const dir = path.join(root, 'projects');
const T = [
  { id: 'policy', title: 'Information policy and open knowledge', line: 'Principles, institutions and campaigns for an open information age.' },
  { id: 'sensemaking', title: 'Tools for sensemaking', line: 'Software and infrastructure for finding, sharing and making sense of information.' },
  { id: 'renaissance', title: 'Paradigm change and a second renaissance', line: 'Inquiry, writing and community for a wiser culture.' },
  { id: 'design', title: 'Systemic design and social innovation', line: 'Real-world experiments in how we live, organise and work together.' },
];
const STATUS = ['active', 'independent', 'complete', 'archived'];
const NOW = new Date().getFullYear();

// ----- read the pages. Frontmatter fields are read one per line: `key: value`, value a number, true/false, a string or [a, b].
function value(v) {
  v = v.trim();
  if (v === '') return null;
  if (/^-?\d+$/.test(v)) return Number(v);
  if (v === 'true' || v === 'false') return v === 'true';
  if (v[0] === '"') { try { return JSON.parse(v); } catch { return v.slice(1, -1); } }
  if (v[0] === "'") return v.slice(1, -1);
  if (v[0] === '[') return v.slice(1, -1).split(',').map(x => x.trim().replace(/^["']|["']$/g, '')).filter(Boolean);
  return v;
}
function read(file) {
  const src = fs.readFileSync(path.join(dir, file), 'utf8');
  const m = src.match(/^---\n([\s\S]*?)\n---/);
  const f = {};
  if (m) for (const l of m[1].split('\n')) { const k = l.match(/^([A-Za-z_]+):(.*)$/); if (k) f[k[1]] = value(k[2]); }
  return f;
}
const year = v => v == null ? null : Number(String(v).slice(0, 4)) || null;
const kebab = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const files = fs.readdirSync(dir).filter(f => f.endsWith('.md') && f !== 'index.md');
const errors = [];
const I = [];
for (const file of files) {
  const f = read(file), name = file.slice(0, -3);
  if (!f.theme) continue;
  const i = {
    slug: f.slug || kebab(name), title: f.title || name, line: f.description || '', theme: f.theme, role: f.role || '',
    start: year(f.start), end: year(f.end), status: f.status, url: f.homepage || undefined, page: '/projects/' + name,
    from: f.from || undefined, shot: f.shot || undefined, tier: f.tier == null ? 3 : Number(f.tier), featured: f.featured === true || undefined,
    lead_end: year(f.lead_end) || undefined, milestones: f.milestones ? [].concat(f.milestones).map(String) : undefined, involved_start: year(f.involved_start) || undefined, pause_start: year(f.pause_start) || undefined, pause_end: year(f.pause_end) || undefined, involved_end: year(f.involved_end) || undefined, check: f.check || undefined,
  };
  if (!T.some(t => t.id === i.theme)) errors.push(`${file}: theme "${i.theme}" is not one of ${T.map(t => t.id).join(', ')}`);
  if (!i.start) errors.push(`${file}: start (a year) is missing`);
  if (!STATUS.includes(i.status)) errors.push(`${file}: status "${i.status}" is not one of ${STATUS.join(', ')}`);
  if (!i.line) errors.push(`${file}: description (one line) is missing`);
  if (!i.role) errors.push(`${file}: role is missing`);
  if (![1, 2, 3].includes(i.tier)) errors.push(`${file}: tier "${f.tier}" is not 1, 2 or 3`);
  if (i.start && i.end && i.end < i.start) errors.push(`${file}: end ${i.end} is before start ${i.start}`);
  if (i.featured && i.tier !== 1) errors.push(`${file}: featured needs tier: 1`);
  if (i.shot && !fs.existsSync(path.join(dir, 'catalog-assets', i.shot + '.webp'))) console.warn(`${file}: no screenshot projects/catalog-assets/${i.shot}.webp, none shown`);
  I.push(i);
}
// `from` names the parent's page (its file name without .md); the data file carries the parent's slug
const byPage = Object.fromEntries(I.map(i => [i.page.slice(10).toLowerCase(), i]));
for (const i of I) {
  if (!i.from) continue;
  const p = byPage[String(i.from).toLowerCase()] || I.find(x => x.slug === i.from);
  if (!p) errors.push(`${i.page.slice(10)}.md: from "${i.from}" matches no project page`); else i.from = p.slug;
}
const seen = {};
for (const i of I) { if (seen[i.slug]) errors.push(`slug "${i.slug}" is used by both ${seen[i.slug]} and ${i.page}`); seen[i.slug] = i.page; }
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
const order = Object.fromEntries(T.map((t, k) => [t.id, k]));
I.sort((a, b) => order[a.theme] - order[b.theme] || a.start - b.start || a.tier - b.tier || a.title.localeCompare(b.title));

const by = Object.fromEntries(I.map(i => [i.slug, i]));
const Y0 = Math.min(2004, ...I.map(i => i.start)); // the timeline starts at the earliest project
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

const pageHref = p => encodeURI(p).replace(/%20/g, '+');
const name = i => `<a href="${pageHref(i.page)}">${esc(i.title)}</a>`;
const noteLink = i => i.url ? ` <a class="cat-note" href="${i.url}">site</a>` : '';
const span = i => i.end ? (i.end === i.start ? `${i.start}` : `${i.start}–${String(i.end).slice(2)}`) : i.status === 'complete' ? `${i.start}` : `${i.start}–`;
const years = i => (i.check === true ? 'c. ' : '') + span(i);
const tail = i => i.status === 'independent' ? ' · now independent' : i.status === 'archived' ? ' · archived' : '';
const inTheme = t => I.filter(i => i.theme === t);
const NF = I.filter(i => i.featured).length, nf = ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'][NF] || String(NF);

// ----- the six shown first
function band() {
  const F = I.filter(i => i.featured).sort((a, b) => a.start - b.start);
  return `<div class="cat-band">${F.map(i => `<article class="th-${i.theme}"><p class="cat-meta">${years(i)}</p><h2>${name(i)}</h2><p>${esc(i.line)}</p><p class="cat-meta">${esc(i.role)}${noteLink(i)}</p></article>`).join('')}</div>`;
}

// ----- timeline rows. A bar is made of segments: solid (leading it), light (less involved), dashed (an outline: it carries on without me),
// gap (paused: nothing drawn). Widths use classes yrs1… (not w1…: Flowershow's own styles define .w1… as fixed widths and win).
// Milestones (a published book, a launch) are diamonds on the bar.
function segments(i) {
  const last = i.end || (i.status === 'complete' ? i.start : NOW);
  if (i.status !== 'independent') {
    const ps = i.pause_start, pe = i.pause_end; // paused after ps, picked up again in pe: nothing drawn in between
    if (ps && pe && ps >= i.start && pe > ps && pe <= last) return [['solid', ps - i.start + 1], ['gap', pe - ps - 1], ['solid', last - pe + 1]].filter(s => s[1] > 0);
    return [['solid', last - i.start + 1]];
  }
  const lead = Math.min(i.lead_end || i.start + 1, last);
  const inv = Math.min(Math.max(i.involved_end || lead, lead), last);
  const back = Math.min(Math.max(i.involved_start || lead, lead), inv); // a gap before coming back in a lesser role
  return [['solid', lead - i.start + 1], ['dashed', back - lead], ['light', inv - back], ['dashed', last - inv]].filter(s => s[1] > 0);
}
const miles = i => (i.milestones || []).map(m => { const k = String(m).match(/^(\d{4})\s*(.*)$/); return k ? { year: +k[1], label: k[2] || 'milestone' } : null; }).filter(Boolean);
const row = i => `<div class="cat-row t${i.tier} th-${i.theme}"><span class="cat-label">${name(i)}</span><span class="cat-track"><span class="cat-bar y${i.start}">${segments(i).map(([k, w]) => `<i class="${k} yrs${w}"></i>`).join('')}</span>${miles(i).map(m => `<b class="cat-mile y${m.year}" title="${m.year}: ${esc(m.label)}"></b>`).join('')}</span></div>`;
const axis = () => `<div class="cat-row cat-axis" aria-hidden="true"><span class="cat-label"></span><span class="cat-track">${[2005, 2010, 2015, 2020, 2025].filter(y => y >= Y0 && y <= NOW).map(y => `<b class="y${y}">${y}</b>`).join('')}</span></div>`;
function timeline(full) {
  const F = I.filter(i => i.featured).sort((a, b) => a.start - b.start);
  const all = T.map(t => `<h3 class="th-${t.id}">${esc(t.title)}</h3>` + inTheme(t.id).sort((a, b) => a.start - b.start || a.tier - b.tier).map(row).join('')).join('');
  const key = `<p class="cat-key"><span>${T.map(t => `<span class="th-${t.id}"><i class="solid"></i>${esc(t.title)}</span>`).join('')}</span><span><span><i class="solid"></i>leading it</span><span><i class="light"></i>less involved</span><span><i class="dashed"></i>carries on without me</span><span><b class="cat-mile"></b>milestone (hover for what)</span></span></p>`;
  if (full) return `<div class="cat-time cat-open"><div class="cat-chart cat-full">${axis()}${all}</div>${key}</div>`;
  return `<div class="cat-time"><div class="cat-chart cat-short">${axis()}${F.map(row).join('')}</div><details><summary><span class="more">Show all ${I.length} on the timeline</span><span class="less">Show the ${nf} only</span></summary><div class="cat-chart cat-full">${axis()}${all}</div></details>${key}</div>`;
}

// ----- everything, by theme
function themes() {
  return T.map(t => {
    const L = inTheme(t.id).sort((a, b) => a.tier - b.tier || a.start - b.start);
    const t1 = L.filter(i => i.tier === 1 && !i.featured), t2 = L.filter(i => i.tier === 2), t3 = L.filter(i => i.tier === 3), f = L.filter(i => i.featured);
    return `<section class="cat-theme th-${t.id}" id="${t.id}"><div class="cat-theme-head"><h2>${esc(t.title)}</h2><p>${esc(t.line)}</p>${f.length ? `<p class="cat-meta">Above: ${f.map(i => esc(i.title)).join(', ')}</p>` : ''}</div>`
      + (t1.length ? `<div class="cat-major">${t1.map(i => `<article><h3>${name(i)}</h3><p class="cat-meta">${esc(i.role)} · ${years(i)}${tail(i)}${noteLink(i)}</p><p>${esc(i.line)}</p></article>`).join('')}</div>` : '')
      + (t2.length ? `<ul class="cat-list">${t2.map(i => `<li><span class="cat-y">${years(i)}</span><span><strong>${name(i)}</strong> <em>${esc(i.role)}${tail(i)}</em>${noteLink(i)}<br>${esc(i.line)}${i.from ? ` <em>From ${esc(by[i.from].title)}.</em>` : ''}</span></li>`).join('')}</ul>` : '')
      + (t3.length ? `<p class="cat-also"><b>Also</b> ${t3.map(i => `${name(i)} <span>${years(i)}</span>`).join(' · ')}</p>` : '')
      + `</section>`;
  }).join('');
}

// ----- other pages in /projects that are not catalog entries (no `theme` field)
function otherNotes() {
  const used = new Set(I.map(i => i.page.slice(10)));
  const skip = /^(\d{4} Year Plan|year planning)$/i;
  const names = files.map(f => f.slice(0, -3)).filter(n => !used.has(n) && !skip.test(n)).sort((a, b) => a.localeCompare(b));
  return names.length ? `<section class="cat-other"><h2>Notes and smaller experiments</h2><p>${names.map(n => `<a href="${pageHref('/projects/' + n)}">${esc(n)}</a>`).join(' · ')}</p></section>` : '';
}

const first = Math.min(...I.map(i => i.start));
const page = `---
title: Projects
description: Organisations, tools, books and communities I have started or helped build since ${first}.
layout: plain
showToc: false
showSidebar: false
---

<!-- Generated by scripts/build-projects.mjs from the project pages in this folder. Do not edit by hand: edit a project page's fields and run the script. -->
<div class="catalog">
<header class="cat-head"><h1>Projects</h1><p>Organisations, tools, books and communities I have started or helped build since ${first}. ${nf[0].toUpperCase() + nf.slice(1)} to begin with, then everything by area of work.</p></header>
${band()}
${timeline()}
${themes()}
${otherNotes()}
</div>
`;
fs.writeFileSync(path.join(root, 'projects/index.md'), page);

// ----- the same data as one file, for the home page chart (docs/site-design/home/build-home.py)
const clean = i => Object.fromEntries(Object.entries(i).filter(([, v]) => v !== undefined));
fs.writeFileSync(path.join(dir, 'initiatives.json'), `{\n  "note": "Generated by scripts/build-projects.mjs from the frontmatter of the project pages in this folder. Do not edit: edit the page and run the script. Fields: docs/catalog.md.",\n  "themes": [\n${T.map(t => '    ' + JSON.stringify(t)).join(',\n')}\n  ],\n  "initiatives": [\n${I.map(i => '    ' + JSON.stringify(clean(i))).join(',\n')}\n  ]\n}\n`);

// ----- the facts block at the top of each project page
const host = u => u.replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '');
const state = i => ({ active: 'active', independent: 'now independent', complete: 'complete', archived: 'archived' })[i.status];
const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
function facts(i) {
  const kids = I.filter(k => k.from === i.slug).sort((a, b) => a.start - b.start);
  const kin = [i.from ? `Grew out of ${name(by[i.from])}.` : '', kids.length ? `Led to ${list(kids.map(name))}.` : ''].filter(Boolean).join(' ');
  const t = T.find(t => t.id === i.theme);
  const shot = i.shot && fs.existsSync(path.join(dir, 'catalog-assets', i.shot + '.webp')) ? `<img class="proj-shot" src="/projects/catalog-assets/${i.shot}.webp" alt="Screenshot of the ${esc(i.title)} site" loading="lazy">` : '';
  return `<div class="proj th-${i.theme}">\n<p class="proj-meta"><span>${esc(i.role)}</span><span>${years(i)}</span><span>${state(i)}</span>${miles(i).map(m => `<span>${esc(m.label)} ${m.year}</span>`).join('')}${i.url ? `<span><a href="${i.url}">${esc(host(i.url))}</a></span>` : ''}</p>\n${kin ? `<p class="proj-kin">${kin}</p>\n` : ''}${shot ? shot + '\n' : ''}<p class="proj-back"><a href="/projects#${t.id}">${esc(t.title)}</a> · <a href="/projects">All projects</a></p>\n</div>`;
}
for (const i of I) {
  const p = path.join(root, i.page.slice(1) + '.md'), A = '<!-- project:start -->', B = '<!-- project:end -->';
  const s = fs.readFileSync(p, 'utf8');
  if (!s.includes(A) || !s.includes(B)) { console.warn(`${i.page}.md: no project:start / project:end markers, facts block not written`); continue; }
  const out = s.slice(0, s.indexOf(A) + A.length) + '\n' + facts(i) + '\n' + s.slice(s.indexOf(B));
  if (out !== s) fs.writeFileSync(p, out);
}

// ----- the same chart, fully open, written into other pages between <!-- longview:start --> and <!-- longview:end -->
const EMBEDS = ['timeline.md'];
for (const f of EMBEDS) {
  const p = path.join(root, f), A = '<!-- longview:start -->', B = '<!-- longview:end -->';
  if (!fs.existsSync(p)) { console.log(`${f}: not in this checkout, long view skipped`); continue; }
  const s = fs.readFileSync(p, 'utf8');
  if (!s.includes(A) || !s.includes(B)) { console.warn(`${f}: no longview markers`); continue; }
  fs.writeFileSync(p, s.slice(0, s.indexOf(A) + A.length) + `\n<div class="catalog cat-embed">${timeline(true)}</div>\n` + s.slice(s.indexOf(B)));
  console.log(`${f}: long view written`);
}

// ----- timeline position classes, written into custom.css between markers
const n = NOW - Y0 + 1;
let css = `.catalog { --cat-n: ${n}; }\n`;
css += Array.from({ length: n }, (_, k) => `.catalog .y${Y0 + k}{--s:${k}}`).join(' ') + '\n';
css += Array.from({ length: n }, (_, k) => `.catalog .yrs${k + 1}{--w:${k + 1}}`).join(' ') + '\n';
const cssPath = path.join(root, 'custom.css');
const src = fs.readFileSync(cssPath, 'utf8');
const A = '/* catalog-years:start (generated by scripts/build-projects.mjs) */', B = '/* catalog-years:end */';
if (src.includes(A)) fs.writeFileSync(cssPath, src.slice(0, src.indexOf(A) + A.length) + '\n' + css + src.slice(src.indexOf(B)));
else console.warn('custom.css has no catalog-years markers: year classes not written');
console.log(`projects/index.md: ${I.length} initiatives, ${I.filter(i => i.check === true).length} with unconfirmed years (printed with "c.")`);
