import { chromium } from 'playwright-core';
const T = [['wip-art3-tall', 'https://worksinprogress.co/issue/the-tragedy-of-emmanuel-macron/', 190, 1090]];
for (const [name, url, o, h] of T) {
  const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
  const p = await (await b.newContext({ viewport: { width: 1440, height: h }, userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' })).newPage();
  try { await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); await p.waitForTimeout(4000);
    for (let y = 0; y < 5000; y += 700) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(250); }
    await p.evaluate(y => scrollTo(0, y), o); await p.waitForTimeout(1200);
    await p.evaluate(() => { for (const el of document.querySelectorAll('body *')) { const s = getComputedStyle(el); if (s.position === 'fixed' && /gift|cookie/i.test(el.innerText || '') && el.getBoundingClientRect().height < 400) el.remove(); } });
    await p.waitForTimeout(300); await p.screenshot({ path: `raw/${name}-${o}.jpg`, type: 'jpeg', quality: 85 }); console.log('ok', name, o);
  } catch (e) { console.log('FAIL', name, String(e).slice(0, 100)); }
  await b.close().catch(() => {});
}
