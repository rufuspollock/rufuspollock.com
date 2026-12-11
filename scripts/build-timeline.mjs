#!/usr/bin/env node
// Builds the Now / Recent / This year parts of timeline.md.
//   Now and This year: data/timeline.json (hand-edited).
//   Recent weeks:      changelog/YYYY-MM-DD.md (the weekly digests), newest first.
// Writes plain HTML between <!-- timeline:start --> and <!-- timeline:end --> in timeline.md.
// The long view sits between <!-- longview:start --> and <!-- longview:end --> and is filled by
// scripts/build-projects.mjs (projects catalog); this script never touches it.
// Usage: node scripts/build-timeline.mjs   (run after editing the data file or adding a digest)
import fs from 'node:fs';
import path from 'node:path';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const data = JSON.parse(fs.readFileSync(path.join(root, 'data/timeline.json'), 'utf8'));
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// tiny inline markdown: [text](url), **bold**, *italic*
const md = s => esc(s)
  .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, u) => `<a href="${u.replace(/"/g, '%22')}">${t}</a>`)
  .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
  .replace(/\*([^*]+)\*/g, '<em>$1</em>');
const plain = s => s.replace(/\[([^\]]+)\]\([^)]*\)/g, '$1');
// first sentence of a digest bullet, cut at an em dash if that comes sooner
function lead(text) {
  let t = plain(text).trim();
  const m = t.match(/^(.*?[.!?])(\s+(?=[A-Z"“(])|$)/s);
  if (m) t = m[1];
  const dash = t.search(/\s[—–]\s/);
  if (dash > 12) t = t.slice(0, dash).replace(/[,;:]$/, '') + '.';
  if (t.length > 150) { t = t.replace(/\s*\([^)]*\)/g, ''); const c = t.indexOf(',', 60); if (c > 0) t = t.slice(0, c) + '.'; }
  return t;
}
function weeks() {
  const dir = path.join(root, 'changelog');
  return fs.readdirSync(dir).filter(f => /^\d{4}-\d{2}-\d{2}\.md$/.test(f)).sort().reverse()
    .slice(0, data.recentWeeks || 6).map(f => {
      const src = fs.readFileSync(path.join(dir, f), 'utf8');
      const title = (src.match(/^title:\s*"?(.+?)"?\s*$/m) || [, f])[1].replace(/^Week of\s+/i, '');
      const year = f.slice(0, 4);
      const items = [];
      for (const line of src.split('\n')) {
        const m = line.match(/^- \*\*(?:\[([^\]]+)\]\(([^)]+)\)|([^:*]+))(?::\*\*|\*\*:)?\s*(.*)$/);
        if (!m) continue;
        let rest = m[4].replace(/^\(.*?\)\s*[—–-]\s*/, '').replace(/^[“"][^”"]+[”"]:?\*{0,2}\s*/, '').replace(/^\*\*:?\s*/, '');
        items.push({ name: (m[1] || m[3]).trim(), url: m[2], text: lead(rest) });
      }
      return { slug: f.replace(/\.md$/, ''), title, year, items };
    });
}
const out = [];
out.push('<section class="tl-now" id="now">', '<h2>Now</h2>',
  `<p class="tl-note">What I am focused on. Updated ${esc(data.nowUpdated)}. More on the <a href="/now">now page</a>.</p>`, '<ul class="tl-now-list">');
for (const n of data.now) out.push(`<li><a href="${n.href}">${esc(n.title)}</a><span>${md(n.line)}</span></li>`);
out.push('</ul>', '</section>');
out.push('<section class="tl-recent" id="recent">', '<h2>Recent weeks</h2>',
  '<p class="tl-note">What shipped, week by week, from the <a href="/changelog">changelog</a>.</p>', '<ol class="tl-rows">');
for (const w of weeks()) {
  out.push(`<li><a class="tl-when" href="/changelog/${w.slug}">${esc(w.title)}<i> ${w.year}</i></a><div>`);
  for (const it of w.items) out.push(`<p><strong>${it.url ? `<a href="${it.url}">${esc(it.name)}</a>` : esc(it.name)}</strong> ${md(it.text)}</p>`);
  out.push('</div></li>');
}
out.push('</ol>', '<p class="tl-more"><a href="/changelog">Every week in the changelog</a></p>', '</section>');
for (const y of Object.keys(data.year).sort().reverse()) {
  out.push(`<section class="tl-year" id="y${y}">`, `<h2>${y}</h2>`, '<ol class="tl-rows">');
  let last = '';
  for (const e of data.year[y]) {
    out.push(`<li><span class="tl-when">${e.month === last ? '' : esc(e.month)}</span><div><p>${md(e.text)}</p></div></li>`);
    last = e.month;
  }
  out.push('</ol>', '</section>');
}
const file = path.join(root, 'timeline.md');
const page = fs.readFileSync(file, 'utf8');
const re = /(<!-- timeline:start -->)[\s\S]*?(<!-- timeline:end -->)/;
if (!re.test(page)) { console.error('timeline.md: markers not found'); process.exit(1); }
fs.writeFileSync(file, page.replace(re, (_, a, b) => `${a}\n${out.join('\n')}\n${b}`));
console.log(`timeline.md: ${data.now.length} now, ${weeks().length} weeks, ${Object.values(data.year).flat().length} year lines`);
