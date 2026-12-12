import { chromium } from 'playwright-core'; import fs from 'fs';
const S = JSON.parse(process.argv[2]); const out = process.argv[3];
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
for (const [name, files, w] of S) {
  const p = await b.newPage({ viewport: { width: w || 1400, height: 800 } });
  const html = `<body style="margin:0;background:#d9d5cf"><div id=s style="display:flex;gap:3px;padding:26px;align-items:flex-start">` + files.map(f => `<img src="file://${f}" style="flex:1;min-width:0;width:10px;display:block;box-shadow:0 1px 5px rgba(0,0,0,.25)">`).join('') + `</div>`;
  fs.writeFileSync('/private/tmp/claude-502/s/671230008080/scratchpad/b2/sp.html', html);
  await p.goto('file:///private/tmp/claude-502/s/671230008080/scratchpad/b2/sp.html'); await p.waitForTimeout(700);
  await (await p.$('#s')).screenshot({ path: `${out}/${name}.jpg`, type: 'jpeg', quality: 78 }); await p.close();
}
await b.close();
