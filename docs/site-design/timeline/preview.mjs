// Preview of /timeline before it is published: loads the LIVE site (real navbar, footer, theme),
// swaps in the HTML body of the local timeline.md as a `layout: plain` page, applies the local
// custom.css, and saves screenshots at 1440 and 390.
// Needs: playwright-core, Google Chrome. Usage: node preview.mjs <outdir>
import { chromium } from 'playwright-core';
import fs from 'fs';
const root = new URL('../../../', import.meta.url).pathname;
const out = process.argv[2] || '.';
const html = fs.readFileSync(root + 'timeline.md', 'utf8').replace(/^---[\s\S]*?---\s*/, '');
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
for (const [w, h] of [[1440, 900], [390, 844]]) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: w < 500 ? 2 : 1 });
  const p = await ctx.newPage();
  await p.goto('https://rufuspollock.com/', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(2000);
  await p.addStyleTag({ content: fs.readFileSync(root + 'custom.css', 'utf8') });
  await p.evaluate((html) => {
    const body = document.querySelector('.site-body');
    const keep = [...body.children].filter(c => c.matches('.site-footer, footer') || c.querySelector(':scope .site-footer'));
    [...body.children].forEach(c => { if (!keep.includes(c)) c.remove(); });
    const d = document.createElement('div'); d.className = 'rendered-mdx is-plain'; d.innerHTML = html; body.prepend(d);
  }, html);
  await p.waitForTimeout(1200);
  await p.screenshot({ path: `${out}/timeline-${w}.jpg`, type: 'jpeg', quality: 80 });
  await p.screenshot({ path: `${out}/timeline-${w}-full.jpg`, type: 'jpeg', quality: 74, fullPage: true });
  console.log(w, JSON.stringify(await p.evaluate(() => ({ scrollW: document.documentElement.scrollWidth, h1: getComputedStyle(document.querySelector('.tl h1')).fontSize, h1shown: document.querySelector('.tl h1').offsetHeight > 0, sections: document.querySelectorAll('.tl section').length }))));
  await ctx.close();
}
await b.close();
