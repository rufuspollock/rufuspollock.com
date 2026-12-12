import { chromium } from 'playwright-core';
const out = 'raw';
const mk = async () => { const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true }); return [b, await b.newContext({ viewport: { width: 1440, height: 900 }, userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' })]; };
const T = [
 ['wip-issue', 'https://worksinprogress.co/issue-21/', [0, 300], 'gift'],
 ['wip-art2', 'https://worksinprogress.co/issue/the-forgotten-formula-for-lovable-cities/', [0, 380, 2300, 3200], 'gift'],
 ['wip-art3', 'https://worksinprogress.co/issue/the-tragedy-of-emmanuel-macron/', [0, 420], 'gift'],
 ['wip-home2', 'https://worksinprogress.co/', [0, 500, 2700, 3600, 4500], 'gift'],
 ['lowtech-home2', 'https://solar.lowtechmagazine.com/', [0, 260], null],
 ['lowtech-art3', 'https://solar.lowtechmagazine.com/2026/04/rediscovering-the-handcart/', [330, 560], null],
 ['longnow-home2', 'https://longnow.org/', [700, 820, 960], null],
 ['longnow-pace', 'https://longnow.org/ideas/pace-layers/', [0, 120, 500], null],
 ['cur-essay', 'https://rufuspollock.com/everything-is-so-difficult-marcello-fellinis-la-dolce-vita', [0, 700, 1600], null],
 ['cur-essay2', 'https://rufuspollock.com/An+avalanche+theory+of+politics', [0, 700], null],
 ['marginalian2', 'https://www.themarginalian.org/', [0, 500], null],
];
for (const [name, url, offs, kill] of T) {
  const [b, ctx] = await mk(); const p = await ctx.newPage();
  try {
    await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); await p.waitForTimeout(4000);
    const H = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < Math.min(H, 6000); y += 700) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(250); }
    for (const o of offs) {
      await p.evaluate(y => scrollTo(0, y), o); await p.waitForTimeout(1000);
      if (kill) await p.evaluate(() => { for (const el of document.querySelectorAll('body *')) { const s = getComputedStyle(el); if (s.position === 'fixed' && /gift/i.test(el.innerText || '') && el.getBoundingClientRect().width < 500) el.remove(); } });
      await p.screenshot({ path: `${out}/${name}-${o}.jpg`, type: 'jpeg', quality: 85 });
    }
    console.log('ok', name, H);
  } catch (e) { console.log('FAIL', name, String(e).slice(0, 100)); }
  await b.close().catch(() => {});
}
