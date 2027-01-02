// node render.mjs <ep> <outdir> "<lista ou a-b>" [largura] [k/n]
import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const [,, ep, out, spec, w = '1080', part = '0/1'] = process.argv;
const [K, N] = part.split('/').map(Number);
let frames = [];
for (const s of spec.split(',')) { if (s.includes('-')) { const [a, b] = s.split('-').map(Number); for (let f = a; f <= b; f++) frames.push(f); } else frames.push(+s); }
frames = frames.filter((f, i) => i % N === K);
fs.mkdirSync(out, { recursive: true });
const root = path.resolve('web'); const port = 8200 + K + (+process.env.PORT_OFF || 0);
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : f.endsWith('.json') ? 'application/json' : 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(port);
const b = await chromium.launch({ executablePath: process.env.CHROME || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : '/opt/pw-browsers/chromium'), args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage(); p.on('console', m => console.log('[page]', m.text())); p.on('pageerror', e => console.log('[err]', e.message));
await p.goto(`http://localhost:${port}/index.html?ep=${ep}&w=${w}&dbg=${process.env.DBG||0}&nomir=${process.env.NOMIR||""}`); await p.waitForFunction('window.done', null, { timeout: 120000 });
const t0 = Date.now(); let n = 0;
for (const f of frames) {
  const fn = path.join(out, `f${String(f).padStart(5, '0')}.jpg`);
  if (process.env.RESUME && fs.existsSync(fn)) continue;
  const d = await p.evaluate((f) => window.frameJpeg(f), f);
  fs.writeFileSync(fn + '.tmp', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(fn + '.tmp', fn);
  if (++n % 20 === 0) console.log(`[${K}] ${n}/${frames.length} ${((Date.now() - t0) / n / 1000).toFixed(2)} s/quadro`);
}
console.log(`[${K}] fim ${n} quadros, ${((Date.now() - t0) / Math.max(1, n) / 1000).toFixed(2)} s/quadro`);
await b.close(); srv.close();
