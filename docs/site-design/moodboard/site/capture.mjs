// Usage: node cap.mjs <outdir> <targets.json>   targets: [[name,url,[offsets]],...]
import { chromium } from 'playwright-core';
import fs from 'fs';
const out = process.argv[2]; const targets = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
fs.mkdirSync(out, { recursive: true });
const mk = async () => { const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true }); return [b, await b.newContext({ viewport: { width: 1440, height: 900 }, userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' })]; };
const NOCLEAN = process.argv[4] === 'noclean';
const clean = () => {
  const kw = /cookie|consent|subscribe|newsletter|sign up|signup|privacy|donate|support us|accept/i;
  for (const el of document.querySelectorAll('body *')) {
    const s = getComputedStyle(el);
    if ((s.position === 'fixed' || s.position === 'sticky') && (kw.test(el.innerText || '') || /cookie|consent|modal|popup|overlay|onetrust|cmp/i.test(el.id + ' ' + el.className)) ) {
      const r = el.getBoundingClientRect();
      if (!(r.top <= 0 && r.height < 140 && !/cookie|consent/i.test(el.innerText||''))) el.remove();
    }
  }
  document.documentElement.style.overflow = 'auto'; document.body.style.overflow = 'auto';
};
for (const [name, url, offs] of targets) {
  const [b, ctx] = await mk(); const p = await ctx.newPage();
  try {
    await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await p.waitForTimeout(3500);
    // trigger lazy images
    const H = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < Math.min(H, 6000); y += 700) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(250); }
    if (!NOCLEAN) await p.evaluate(clean);
    for (const o of (offs || [0, 900, 1800])) {
      await p.evaluate(y => scrollTo(0, y), o); await p.waitForTimeout(900); if (!NOCLEAN) await p.evaluate(clean);
      await p.screenshot({ path: `${out}/${name}-${o}.jpg`, type: 'jpeg', quality: 82 });
    }
    console.log('ok', name, H);
  } catch (e) { console.log('FAIL', name, String(e).slice(0, 120)); }
  await b.close().catch(()=>{});
}
