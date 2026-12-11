#!/usr/bin/env node
// Writes the /projects catalog page (projects/index.md) from projects/initiatives.json.
// Run from the repo root after editing the data:  node scripts/build-projects.mjs
// Layout and decisions: docs/site-design/catalog.md. Styles: the CATALOG section of custom.css.
// The page is plain HTML with no inline styles and no script (Flowershow's Markdown drops style attributes):
// positions on the timeline come from the classes y2004… (start year) and w1… (width in years).
import fs from 'node:fs';
import path from 'node:path';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const d = JSON.parse(fs.readFileSync(path.join(root, 'projects/initiatives.json'), 'utf8'));
const I = d.initiatives, T = d.themes;
const by = Object.fromEntries(I.map(i => [i.slug, i]));
const Y0 = 2004, NOW = new Date().getFullYear();
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');

const pageHref = p => encodeURI(p).replace(/%20/g, '+');
const href = i => i.url || (i.page ? pageHref(i.page) : null);
const name = i => href(i) ? `<a href="${href(i)}">${esc(i.title)}</a>` : esc(i.title);
const noteLink = i => i.url && i.page ? ` <a class="cat-note" href="${pageHref(i.page)}">notes</a>` : '';
const span = i => i.end ? (i.end === i.start ? `${i.start}` : `${i.start}–${String(i.end).slice(2)}`) : i.status === 'complete' ? `${i.start}` : `${i.start}–`;
const years = i => (i.check === true ? 'c. ' : '') + span(i);
const tail = i => i.status === 'independent' ? ' · now independent' : i.status === 'archived' ? ' · archived' : '';
const inTheme = t => I.filter(i => i.theme === t);

// ----- the six shown first
function band() {
  const F = I.filter(i => i.featured).sort((a, b) => a.start - b.start);
  return `<div class="cat-band">${F.map(i => `<article class="th-${i.theme}"><p class="cat-meta">${years(i)}</p><h2>${name(i)}</h2><p>${esc(i.line)}</p><p class="cat-meta">${esc(i.role)}${noteLink(i)}</p></article>`).join('')}</div>`;
}

// ----- timeline rows. A bar is up to three segments: solid (leading it), light (less involved), dashed (carries on without me)
function segments(i) {
  const last = i.end || (i.status === 'complete' ? i.start : NOW);
  if (i.status !== 'independent') return [['solid', last - i.start + 1]];
  const lead = Math.min(i.lead_end || i.start + 1, last);
  const inv = Math.min(i.involved_end || lead, last);
  return [['solid', lead - i.start + 1], ['light', inv - lead], ['dashed', last - inv]].filter(s => s[1] > 0);
}
const row = i => `<div class="cat-row t${i.tier} th-${i.theme}"><span class="cat-label">${name(i)}</span><span class="cat-track"><span class="cat-bar y${i.start}">${segments(i).map(([k, w]) => `<i class="${k} w${w}"></i>`).join('')}</span></span></div>`;
const axis = () => `<div class="cat-row cat-axis" aria-hidden="true"><span class="cat-label"></span><span class="cat-track">${[2005, 2010, 2015, 2020, 2025].filter(y => y <= NOW).map(y => `<b class="y${y}">${y}</b>`).join('')}</span></div>`;
function timeline(full) {
  const F = I.filter(i => i.featured).sort((a, b) => a.start - b.start);
  const all = T.map(t => `<h3 class="th-${t.id}">${esc(t.title)}</h3>` + inTheme(t.id).sort((a, b) => a.start - b.start || a.tier - b.tier).map(row).join('')).join('');
  const key = `<p class="cat-key"><span>${T.map(t => `<span class="th-${t.id}"><i class="solid"></i>${esc(t.title)}</span>`).join('')}</span><span><span><i class="solid"></i>leading it</span><span><i class="light"></i>less involved</span><span><i class="dashed"></i>carries on without me</span></span></p>`;
  if (full) return `<div class="cat-time cat-open"><div class="cat-chart cat-full">${axis()}${all}</div>${key}</div>`;
  return `<div class="cat-time"><div class="cat-chart cat-short">${axis()}${F.map(row).join('')}</div><details><summary><span class="more">Show all ${I.length} on the timeline</span><span class="less">Show the six only</span></summary><div class="cat-chart cat-full">${axis()}${all}</div></details>${key}</div>`;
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

// ----- other notes in /projects that are not catalog entries
function otherNotes() {
  const used = new Set(I.map(i => i.page).filter(Boolean).map(p => p.split('/').pop()));
  const skip = /^(index|\d{4} Year Plan|year planning)$/i;
  const names = fs.readdirSync(path.join(root, 'projects')).filter(f => f.endsWith('.md')).map(f => f.slice(0, -3)).filter(n => !used.has(n) && !skip.test(n)).sort((a, b) => a.localeCompare(b));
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

<!-- Generated by scripts/build-projects.mjs from projects/initiatives.json. Do not edit by hand: edit the data and run the script. -->
<div class="catalog">
<header class="cat-head"><h1>Projects</h1><p>Organisations, tools, books and communities I have started or helped build since ${first}. Six to begin with, then everything by area of work.</p></header>
${band()}
${timeline()}
${themes()}
${otherNotes()}
</div>
`;
fs.writeFileSync(path.join(root, 'projects/index.md'), page);

// ----- the same chart, fully open, written into other pages between <!-- longview:start --> and <!-- longview:end -->
const EMBEDS = ['timeline.md'];
for (const f of EMBEDS) {
  const p = path.join(root, f), A = '<!-- longview:start -->', B = '<!-- longview:end -->';
  if (!fs.existsSync(p)) continue;
  const s = fs.readFileSync(p, 'utf8');
  if (!s.includes(A) || !s.includes(B)) { console.warn(`${f}: no longview markers`); continue; }
  fs.writeFileSync(p, s.slice(0, s.indexOf(A) + A.length) + `\n<div class="catalog cat-embed">${timeline(true)}</div>\n` + s.slice(s.indexOf(B)));
  console.log(`${f}: long view written`);
}

// ----- timeline position classes, written into custom.css between markers
const n = NOW - Y0 + 1;
let css = `.catalog { --cat-n: ${n}; }\n`;
css += Array.from({ length: n }, (_, k) => `.catalog .y${Y0 + k}{--s:${k}}`).join(' ') + '\n';
css += Array.from({ length: n }, (_, k) => `.catalog .w${k + 1}{--w:${k + 1}}`).join(' ') + '\n';
const cssPath = path.join(root, 'custom.css');
const src = fs.readFileSync(cssPath, 'utf8');
const A = '/* catalog-years:start (generated by scripts/build-projects.mjs) */', B = '/* catalog-years:end */';
if (src.includes(A)) fs.writeFileSync(cssPath, src.slice(0, src.indexOf(A) + A.length) + '\n' + css + src.slice(src.indexOf(B)));
else console.warn('custom.css has no catalog-years markers: year classes not written');
console.log(`projects/index.md: ${I.length} initiatives, ${I.filter(i => i.check === true).length} with unconfirmed years (printed with "c.")`);
