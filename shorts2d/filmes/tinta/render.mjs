// node render.mjs <filme> <saida> <a-b|lista> [largura] [k/n]   (rodar de ~/tinta; TINTA=pasta deste arquivo)
import { chromium } from 'playwright-core'; import http from 'http'; import fs from 'fs'; import path from 'path';
const [,, ep, out, spec, w='1440', part='0/1']=process.argv; const [K,N]=part.split('/').map(Number);
let fr=[]; for(const s of spec.split(',')){ if(s.includes('-')){const[a,b]=s.split('-').map(Number);for(let f=a;f<=b;f++)fr.push(f)}else fr.push(+s)} fr=fr.filter((f,i)=>i%N===K);
fs.mkdirSync(out,{recursive:true}); const R=process.env.TINTA, F=path.join(R,'../../motor/web/ArchivoBlack.ttf');
const srv=http.createServer((q,r)=>{let u=decodeURIComponent(q.url.split('?')[0]); const f=u==='/ArchivoBlack.ttf'?F:u.startsWith('/three/')?path.join(process.cwd(),'node_modules',u):path.join(R,u);
 if(!fs.existsSync(f)){r.writeHead(404);return r.end()} r.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0);
await new Promise(r=>srv.on('listening',r)); const port=srv.address().port;
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});
const p=await b.newPage(); p.on('console',m=>{if(!/GPU stall/.test(m.text()))console.log('[pg]',m.text())}); p.on('pageerror',e=>{console.log('[err]',e.message,e.stack);process.exit(1)});
await p.goto(`http://localhost:${port}/index.html?ep=${ep}&w=${w}${process.env.CAPA?"&capa=1":""}`); await p.waitForFunction('window.done',null,{timeout:120000});
const t0=Date.now(); let n=0; for(const f of fr){const d=await p.evaluate(f=>window.frameJpeg(f),f); fs.writeFileSync(path.join(out,`f${String(f).padStart(5,'0')}.jpg`),Buffer.from(d.split(',')[1],'base64')); n++}
console.log(`[${K}] ${n} quadros ${((Date.now()-t0)/n/1000).toFixed(2)} s/q`); await b.close(); srv.close();
