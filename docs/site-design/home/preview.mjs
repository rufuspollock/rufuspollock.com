// Faithful preview of the new home page before it is published: loads the LIVE site (real Flowershow
// navbar, footer and theme), swaps in the local index.md body as a `layout: plain` page, applies the
// local custom.css and js/home.js, and saves screenshots. The ```list block cannot run locally, so a
// stand-in list is shown in its place (marked "preview stand-in").
// Needs: flowerstall running on :3111 (renders index.md), playwright-core, Google Chrome.
// Usage: node preview.mjs <outdir> [before]
import { chromium } from 'playwright-core';
import fs from 'fs';
const root = new URL('../../../', import.meta.url).pathname;
const out = process.argv[2] || '.', before = process.argv[3] === 'before';
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
let home = '';
if (!before) {
  const p0 = await b.newPage();
  await p0.goto('http://localhost:3111/', { waitUntil: 'load' });
  home = await p0.evaluate(() => {
    const h = document.querySelector('.home');
    const pre = h.querySelector('pre');
    if (pre) pre.outerHTML = '<ul class="preview-standin"><li><time>16 Nov 2026</time><a href="#">The French Wars of Religion in ten minutes</a></li><li><time>16 Nov 2026</time><a href="#">The Democrats won. The culture war isn\'t over.</a></li><li><time>14 Nov 2026</time><a href="#">What the French Wars of Religion tell us about today\'s culture war</a></li><li><time>12 Nov 2026</time><a href="#">The Mug, the Doughnut and the DAO</a></li><li><time>4 Aug 2026</time><a href="#">Designing Beautiful Websites with AI</a></li><li><em>preview stand-in for the list block</em></li></ul>';
    return h.outerHTML;
  });
  await p0.close();
}
for (const [w, h] of [[1440, 900], [390, 844]]) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: w < 500 ? 2 : 1 });
  const p = await ctx.newPage();
  // pictures not yet published are served from the working copy
  await p.route('**/images/home/**', r => { const f = root + 'images/home/' + r.request().url().split('/images/home/')[1]; return fs.existsSync(f) ? r.fulfill({ path: f }) : r.continue(); });
  await p.goto('https://rufuspollock.com/', { waitUntil: 'load' });
  await p.waitForTimeout(2000);
  if (!before) {
    await p.addStyleTag({ content: fs.readFileSync(root + 'custom.css', 'utf8') + '.preview-standin{list-style:none;margin:0;padding:0}.preview-standin li{display:flex;gap:16px;padding:8px 0;border-top:1px solid var(--rs-rule);font-size:18px;line-height:1.3}.preview-standin time{font:13px var(--rs-ui);color:var(--rs-muted);white-space:nowrap;min-width:6.5em;padding-top:4px}' });
    const info = await p.evaluate((html) => {
      const body = document.querySelector('.site-body');
      const keep = [...body.children].filter(c => c.matches('.site-footer, footer') || c.querySelector(':scope .site-footer'));
      const chain = [...body.children].map(c => c.tagName + '.' + c.className).join(' | ');
      [...body.children].forEach(c => { if (!keep.includes(c)) c.remove(); });
      const d = document.createElement('div'); d.className = 'rendered-mdx is-plain'; d.innerHTML = html; body.prepend(d);
      return chain;
    }, home);
    if (w === 1440) console.log('site-body children were:', info);
    await p.addScriptTag({ content: fs.readFileSync(root + 'js/home.js', 'utf8') });
    await p.evaluate(async () => { for (const i of document.querySelectorAll('.home img')) { i.loading = 'eager'; if (!i.complete) await new Promise(r => { i.onload = i.onerror = r; }); } });
    await p.waitForTimeout(1200);
  }
  const tag = before ? 'before' : 'after';
  await p.screenshot({ path: `${out}/home-${tag}-${w}.jpg`, type: 'jpeg', quality: 80 });
  await p.screenshot({ path: `${out}/home-${tag}-${w}-full.jpg`, type: 'jpeg', quality: 72, fullPage: true });
  if (!before && w === 1440) {
    await p.hover('.hs-e[data-id="ckan"]'); await p.waitForTimeout(400);
    const el = await p.$('.home-work'); await el.screenshot({ path: `${out}/home-after-1440-hover.jpg`, type: 'jpeg', quality: 80 });
    console.log(JSON.stringify(await p.evaluate(() => ({ hot: document.querySelector('.home-streams').classList.contains('is-hot'), on: document.querySelectorAll('.hs-e.is-on').length, lines: document.querySelectorAll('.hs-lin.is-on').length, h1: getComputedStyle(document.querySelector('.home h1')).fontSize, overflowX: document.documentElement.scrollWidth > innerWidth }))));
  }
  if (!before && w === 390) console.log(JSON.stringify(await p.evaluate(() => ({ overflowX: document.documentElement.scrollWidth, svgShown: getComputedStyle(document.querySelector('.home-streams')).display }))));
  await ctx.close();
}
await b.close();
