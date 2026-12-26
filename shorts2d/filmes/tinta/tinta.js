// TINTA: cenário 3D com contorno de nanquim, textura desenhada, luz real; personagem desenhado dentro do espaço 3D.
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };
export const TAU = Math.PI * 2, V = (x, y, z) => new THREE.Vector3(x, y, z);
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), mix = (a, b, t) => a + (b - a) * t;
export const ss = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x) };
export const back = (a, b, x) => { x = cl((x - a) / (b - a)); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2) };
export const hs = i => { const s = Math.sin(i * 127.1 + 3.7) * 43758.5453; return s - Math.floor(s) };
// curva suave por pontos-chave: [[quadro, valor|[valores]], ...]
export const kf = (t, K) => { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t <= K[i][0]) { const k = ss(K[i - 1][0], K[i][0], t), a = K[i - 1][1], b = K[i][1]; return Array.isArray(a) ? a.map((v, j) => mix(v, b[j], k)) : mix(a, b, k) } return K[K.length - 1][1] };
export const NANQ = 0x17101c, nanq = new THREE.MeshBasicMaterial({ color: NANQ, fog: false });

export function tex(w, h, fn, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.lineJoin = g.lineCap = 'round'; fn(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep) } return t }

// material pintado: cor + pincelada + degradê suave no próprio objeto
export function tinta(cor, o = {}) { const m = new THREE.MeshLambertMaterial({ color: o.map ? 0xffffff : cor, map: o.map || null, side: o.side || THREE.FrontSide, transparent: !!o.transparent, alphaTest: o.alphaTest || 0, emissive: o.emissive || 0, emissiveIntensity: o.ei ?? 1 });
  const n = o.pinc ?? .1, gy = o.grad ?? 0;
  m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vLP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvLP=position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vLP; float hh(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}`)
      .replace('#include <color_fragment>', `#include <color_fragment>
{float a=vn(vLP*vec3(3.,1.6,3.)+4.)*.6+vn(vLP*vec3(14.,5.,14.))*.4; diffuseColor.rgb*=1.+(a-.5)*${(n * 2).toFixed(3)}; diffuseColor.rgb*=1.+clamp(vLP.y,-1.,1.)*${gy.toFixed(3)};}`) };
  m.customProgramCacheKey = () => 'tinta' + n + '_' + gy; return m }

// contorno: casco invertido
const cascos = {}; const casco = e => cascos[e] ||= (() => { const m = new THREE.MeshBasicMaterial({ color: NANQ, side: THREE.BackSide }); m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', `vec3 transformed=position+normal*${e.toFixed(4)};`) }; m.customProgramCacheKey = () => 'casco' + e; return m })();
// geometria lisa só para o casco (sem isso o contorno abre em farpas)
const lisas = new Map(); export const lisa = g => { if (!lisas.has(g)) { let c = g.clone(); c.deleteAttribute('uv'); c.deleteAttribute('normal'); c = mergeVertices(c, 1e-4); c.computeVertexNormals(); lisas.set(g, c) } return lisas.get(g) };
export function malha(geo, mat, e = .014, li) { const m = new THREE.Mesh(geo, mat); m.castShadow = m.receiveShadow = true; if (e) m.add(new THREE.Mesh(li ? lisa(geo) : geo, casco(e))); return m }
// linha de nanquim com espessura viva
export function risco(pts, r = .012, fecha = false, seg) { const c = new THREE.CatmullRomCurve3(pts, fecha, 'catmullrom', .0001); const g = new THREE.TubeGeometry(c, seg || Math.max(8, pts.length * 3), r, 6, fecha); return new THREE.Mesh(g, nanq) }
export function reta(a, b, r = .012) { const d = b.clone().sub(a), L = d.length(), g = new THREE.CylinderGeometry(r, r, L, 6); const m = new THREE.Mesh(g, nanq); m.position.copy(a).addScaledVector(d, .5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); return m }
// caixa com as 12 quinas riscadas
export function caixa(w, h, d, mat, r = .012) { const G = new THREE.Group(); G.add(malha(new THREE.BoxGeometry(w, h, d), mat, 0)); const X = w / 2, Y = h / 2, Z = d / 2;
  for (const s of [-1, 1]) for (const t of [-1, 1]) G.add(reta(V(-X, s * Y, t * Z), V(X, s * Y, t * Z), r), reta(V(s * X, -Y, t * Z), V(s * X, Y, t * Z), r), reta(V(s * X, t * Y, -Z), V(s * X, t * Y, Z), r));
  for (const a of [-1, 1]) for (const b of [-1, 1]) for (const c of [-1, 1]) { const q = new THREE.Mesh(new THREE.SphereGeometry(r, 6, 5), nanq); q.position.set(a * X, b * Y, c * Z); G.add(q) } return G }
// caixa macia (estofado) com friso desenhado na frente
export function macia(w, h, d, r, mat, e = .018, friso = 0) { const G = new THREE.Group(); G.add(malha(new RoundedBoxGeometry(w, h, d, 5, r), mat, e)); if (friso) { const p = [], X = w / 2 - r * .35, Y = h / 2 - r * .35, R = r; for (const [cx, cy, a] of [[X - R, Y - R, 0], [-X + R, Y - R, 1], [-X + R, -Y + R, 2], [X - R, -Y + R, 3]]) for (let i = 0; i <= 5; i++) { const t = (a + i / 5) * TAU / 4; p.push(V(cx + Math.cos(t) * R, cy + Math.sin(t) * R, d / 2 - r * .18)) } G.add(risco(p, friso, true, 90)) } return G }
export function torno(perfil, mat, e = .014, aneis = []) { const G = new THREE.Group(); G.add(malha(new THREE.LatheGeometry(perfil.map(p => new THREE.Vector2(...p)), 40), mat, e)); for (const [r, y, k] of aneis) { const t = new THREE.Mesh(new THREE.TorusGeometry(r, k || .01, 6, 48), nanq); t.rotation.x = Math.PI / 2; t.position.y = y; G.add(t) } return G }
export function por(o, x, y, z, ry = 0, s = 1) { o.position.set(x, y, z); o.rotation.y = ry; o.scale.setScalar(s); return o }
export function quadro2(w, h, map, o = {}) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), o.luz ? tinta(0, { map, pinc: 0, transparent: o.transparent, alphaTest: o.alphaTest }) : new THREE.MeshBasicMaterial({ map, transparent: !!o.transparent, fog: false, depthWrite: !o.transparent, blending: o.add ? THREE.AdditiveBlending : THREE.NormalBlending })); m.receiveShadow = !!o.luz; return m }

// ---------- personagem ----------
const RH = .43;
function folha(w, h, W, H, bojo) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const geo = new THREE.PlaneGeometry(W, H, 14, 14), p = geo.attributes.position, n = geo.attributes.normal; for (let i = 0; i < p.count; i++) { const v = V(p.getX(i) / W * 2 * bojo, p.getY(i) / H * 2 * bojo, 1).normalize(); n.setXYZ(i, v.x, v.y, v.z) }
  const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: t, transparent: true, alphaTest: .35 })); m.castShadow = true; return { g, t, m, w, h } }
export class Gente { constructor(o) { this.o = o; this.G = new THREE.Group(); this.c = folha(1024, 1024, 1024 / 330 * RH, 1024 / 330 * RH, 1); this.t = folha(512, 768, .9, 1.35, .9); this.G.add(this.c.m, this.t.m); this.L = [0, 1, 2, 3].map(() => { const m = new THREE.Mesh(new THREE.BufferGeometry(), nanq); m.castShadow = true; this.G.add(m); return m }); this.B = [0, 1].map(() => { const m = new THREE.Mesh(new THREE.SphereGeometry(.062, 20, 14), nanq); m.castShadow = true; this.G.add(m); return m });
    this.F = [0, 1].map(() => { const m = new THREE.Mesh(new THREE.SphereGeometry(.036, 16, 12), nanq); m.scale.set(1.5, .85, 1.7); m.castShadow = true; this.G.add(m); return m }); const br = new THREE.MeshBasicMaterial({ color: 0x5a4a66 }); this.K = this.B.map(b => { const k = new THREE.Mesh(new THREE.SphereGeometry(.018, 8, 6), br); k.scale.set(1.5, .7, .5); k.position.set(-.02, .03, .05); b.add(k); return k }) }
  membro(i, a, b, dob, r) { const m = V((a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2), dx = b.x - a.x, dy = b.y - a.y, L = Math.hypot(dx, dy) || 1; m.x += -dy / L * dob; m.y += dx / L * dob; const c = new THREE.QuadraticBezierCurve3(a, m, b); this.L[i].geometry.dispose(); this.L[i].geometry = new THREE.TubeGeometry(c, 18, r, 8) }
  // p: x,z,hip,lean,tilt,cab[dx,dy],mE,mD,pE,pD (locais), dob[4], ex, vira
  poe(p, cam) { const P = { x: 0, y: 0, z: 0, hip: .72, lean: 0, tilt: 0, cab: [0, 0], mE: [-.42, .75, .05], mD: [.42, .75, .05], pE: [-.13, 0, 0], pD: [.13, 0, 0], dob: [.1, -.1, .03, -.03], ex: {}, esc: 1, ...p };
    this.G.position.set(P.x, P.y, P.z); this.G.scale.setScalar(P.esc); this.G.rotation.y = P.ry ?? Math.atan2(cam.x - P.x, cam.z - P.z) * .9; const c = Math.cos(P.lean), s = Math.sin(P.lean), R = (x, y, z) => V(x * c - y * s, P.hip + x * s + y * c, z);
    const e = this.t; e.g.clearRect(0, 0, 512, 768); e.g.save(); this.o.corpo(e.g, P); e.g.restore(); e.t.needsUpdate = true; e.m.position.copy(R(0, .36, 0)); e.m.rotation.z = P.lean; e.m.scale.y = P.sq || 1;
    const k = this.c; k.g.clearRect(0, 0, 1024, 1024); k.g.save(); k.g.lineJoin = k.g.lineCap = 'round'; this.o.cabeca(k.g, P.ex); k.g.restore(); k.t.needsUpdate = true; const h = R(P.cab[0], .74 + RH * .86 + P.cab[1], .05); k.m.position.copy(h); k.m.rotation.z = P.tilt;
    const w = this.o.lar ?? .2; this.membro(0, R(-w, .58, P.costE ? -.04 : .06), V(...P.mE), P.dob[0], .027); this.membro(1, R(w, .58, P.costD ? -.04 : .06), V(...P.mD), P.dob[1], .027); this.membro(2, R(-.1, .04, -.02), V(...P.pE), P.dob[2], .029); this.membro(3, R(.1, .04, -.02), V(...P.pD), P.dob[3], .029);
    this.F[0].position.set(P.pE[0], P.pE[1] + .02, P.pE[2] + .02); this.F[1].position.set(P.pD[0], P.pD[1] + .02, P.pD[2] + .02); this.B[0].position.set(...P.mE); this.B[1].position.set(...P.mD) } }

const INK = '#17101c';
export function tra(g, fn, fill, lw = 20, st = INK) { g.beginPath(); fn(g); if (fill) { g.fillStyle = fill; g.fill() } if (lw) { g.lineWidth = lw; g.strokeStyle = st; g.stroke() } }
export const elip = (x, y, a, b, r = 0) => g => g.ellipse(x, y, a, b, r, 0, TAU);
export function cabecaBase(g, pele = ['#ffffff', '#f3ecec', '#b9a7c4']) { const d = g.createRadialGradient(440, 440, 60, 512, 512, 345); d.addColorStop(0, pele[0]); d.addColorStop(.72, pele[1]); d.addColorStop(1, pele[2]); tra(g, g => { g.moveTo(512, 182); g.bezierCurveTo(720, 182, 846, 330, 842, 520); g.bezierCurveTo(838, 716, 700, 842, 508, 842); g.bezierCurveTo(316, 842, 182, 712, 182, 514); g.bezierCurveTo(182, 326, 308, 182, 512, 182) }, d, 27) }
// rosto: lx,ly olhar; lid 0..1; arr olhos arregalados; bE,bD inclinação da sobrancelha; bh altura; boca
export function rosto(g, e, cor = INK) { const E = { lx: 0, ly: 0, lid: 0, arr: 0, bE: 0, bD: 0, bh: 0, boca: 'reta', fx: 0, fy: 0, ...e }; g.save(); g.translate(512 + E.fx * 90, 530 + E.fy * 80); g.strokeStyle = g.fillStyle = cor;
  for (const s of [-1, 1]) { const x = s * 96; if (E.arr) { tra(g, elip(x, 0, 62, 66 * (1 - E.lid * .8)), '#fff', 13); tra(g, elip(x + E.lx * 26, E.ly * 24, 15, 17), INK, 0) }
    else if (E.lid > .85) { g.lineWidth = 16; g.beginPath(); g.moveTo(x - 46, 0); g.quadraticCurveTo(x, E.feliz ? -38 : 26, x + 46, 0); g.stroke() }
    else { const ab = 1 - E.lid; g.save(); g.beginPath(); g.rect(x - 80, -46 + E.lid * 70, 160, 150); g.clip(); tra(g, elip(x + E.lx * 30, 6 + E.ly * 20, 27, 40), INK, 0); tra(g, elip(x + E.lx * 30 + 9, -8 + E.ly * 20, 8, 10), '#fff', 0); g.restore(); g.lineWidth = 15; g.beginPath(); g.moveTo(x - 52, -42 + E.lid * 66 + (s < 0 ? 4 : 0)); g.lineTo(x + 52, -42 + E.lid * 66 + (s > 0 ? 4 : 0)); if (E.lid > .12) g.stroke() }
    const b = s < 0 ? E.bE : E.bD; g.save(); g.translate(x, -96 - E.bh * 34); g.rotate(-b * s * .5); g.beginPath(); g.moveTo(-56, 12); g.quadraticCurveTo(0, -26, 58, 6); g.quadraticCurveTo(0, 0, -56, 12); g.lineWidth = 13; g.fill(); g.stroke(); g.restore() }
  g.translate(E.lx * 14, 152); g.lineWidth = 16; g.beginPath(); const B = E.boca;
  if (B === 'reta') { g.moveTo(-52, 4); g.quadraticCurveTo(0, -4, 52, 2); g.stroke() } else if (B === 'triste') { g.moveTo(-58, 22); g.quadraticCurveTo(0, -36, 58, 22); g.stroke() } else if (B === 'malicia') { g.moveTo(-64, 6); g.quadraticCurveTo(20, 46, 84, -26); g.stroke(); g.beginPath(); g.moveTo(74, -40); g.lineTo(98, -20); g.stroke() }
  else if (B === 'o') tra(g, elip(0, 14, 26 + (E.ab || 0) * 12, 24 + (E.ab || 0) * 30), '#5a1626', 14); else if (B === 'dentes') { tra(g, g => g.roundRect(-70, -26, 140, 66, 26), '#fff', 14); g.lineWidth = 8; g.beginPath(); for (const x of [-35, 0, 35]) { g.moveTo(x, -26); g.lineTo(x, 40) } g.moveTo(-70, 7); g.lineTo(70, 7); g.stroke() }
  else if (B === 'riso') { tra(g, g => { g.moveTo(-76, -18); g.quadraticCurveTo(0, 6, 82, -24); g.quadraticCurveTo(70, 74, 4, 72); g.quadraticCurveTo(-62, 68, -76, -18) }, '#fff', 14); g.lineWidth = 8; g.beginPath(); g.moveTo(-58, 22); g.quadraticCurveTo(0, 34, 66, 18); g.stroke() } g.restore() }
export function capsula(g, cores, pinta) { g.lineJoin = 'round'; const f = g => { g.moveTo(256, 100); g.bezierCurveTo(350, 100, 392, 150, 398, 250); g.bezierCurveTo(408, 380, 410, 470, 396, 540); g.bezierCurveTo(384, 596, 330, 610, 256, 610); g.bezierCurveTo(182, 610, 128, 596, 116, 540); g.bezierCurveTo(102, 470, 104, 380, 114, 250); g.bezierCurveTo(120, 150, 162, 100, 256, 100) };
  const d = g.createLinearGradient(110, 0, 405, 0); d.addColorStop(0, cores[2]); d.addColorStop(.22, cores[1]); d.addColorStop(.42, cores[0]); d.addColorStop(.7, cores[1]); d.addColorStop(1, cores[2]); tra(g, f, d, 0); g.save(); g.beginPath(); f(g); g.clip(); pinta && pinta(g); const s = g.createLinearGradient(0, 380, 0, 620); s.addColorStop(0, 'rgba(30,10,60,0)'); s.addColorStop(1, 'rgba(30,10,60,.38)'); g.fillStyle = s; g.fillRect(90, 90, 340, 540); g.fillStyle = 'rgba(255,255,255,.35)'; g.beginPath(); g.roundRect(140, 200, 16, 210, 8); g.fill(); g.restore(); tra(g, f, null, 22) }
