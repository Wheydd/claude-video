// torre_a.js: abertura. A1 gancho (placa -> recuo em órbita), A2 ele se vira, A3 café / jornal / ideia.
import * as C from "./cine.js";
const { W, H, PAL, EX, CAST, ss, keys, mix, lerp, cl, wob, hs, line, dot, box, shape, text, glow, grad, hgrad, plane, dof, lit, actor, tower, project, oval, trace, settle, pulse } = C;

// ================= CENÁRIO DA TORRE (entardecer), reutilizável no D5 =================
// V0 = câmera exata do quadro 0 (placa grande). V1 = plano aberto.
export const V0 = { yaw: -.36, dist: 5.9, h: 2.15, ty: 3.18, fov: 1700, cx: 540, cy: 800, roll: 0 };
export const V1 = { yaw: .3, dist: 17, h: .32, ty: 3.2, fov: 1700, cx: 664, cy: 800, roll: 0 };
export const balanco = (f) => .03 * Math.sin(f * .075 + .5) + .009 * Math.sin(f * .041);
const P = (V, a, y, r) => project(V, [Math.sin(a) * r, y, -Math.cos(a) * r]);
export function placa(g, V, f, o = {}) {   // placa de madeira presa ao segundo andar, no plano real da face da torre
  const sw = o.sw ?? balanco(f), z = 1, y0 = 3.9, u = 1 / 210, O = project(V, [0, y0, z]), X = project(V, [1, y0, z]), Y = project(V, [0, y0 - 1, z]);
  if (O[2] < .2) return; const c = Math.cos(sw), s = Math.sin(sw);
  for (const d of [-1, 1]) { const A = project(V, [d * .5, 3.97, .66]), bx = d * 196 * c - 100 * s, by = d * 196 * s + 100 * c, B = [O[0] + ((X[0] - O[0]) * bx + (Y[0] - O[0]) * by) * u, O[1] + ((X[1] - O[1]) * bx + (Y[1] - O[1]) * by) * u], k = O[3] / 210; line(g, [A, B], 15 * k, BK_, false); line(g, [A, B], 7 * k, "#e2b37c", false); dot(g, A[0], A[1], 13 * k, BK_); dot(g, A[0], A[1], 6 * k, "#f6c453"); }
  g.save(); g.transform((X[0] - O[0]) * u, (X[1] - O[1]) * u, (Y[0] - O[0]) * u, (Y[1] - O[1]) * u, O[0], O[1]); g.transform(c, s, -s, c, 0, 0);
  g.fillStyle = "rgba(20,8,40,.32)"; g.beginPath(); g.roundRect(-262, 104, 548, 214, 22); g.fill();
  box(g, -270, 98, 540, 208, { fill: "#8f2333", r: 22, w: 14 }); box(g, -270, 86, 540, 208, { fill: PAL.red, r: 22, w: 12 });
  g.save(); g.beginPath(); g.roundRect(-264, 92, 528, 196, 18); g.clip(); g.fillStyle = grad(g, 86, 294, [[0, "rgba(255,190,130,.42)"], [.5, "rgba(255,160,120,0)"], [1, "rgba(70,10,60,.3)"]]); g.fillRect(-270, 80, 540, 220);
  const q = o.brilho ?? ((f + 20) % 150) / 46; if (q > 0 && q < 1) { const x = lerp(-420, 420, q); g.globalAlpha = .34 * Math.sin(q * Math.PI); trace(g, [[x - 60, 60], [x + 30, 60], [x - 40, 320], [x - 130, 320]]); g.fillStyle = "#fff2d0"; g.fill(); trace(g, [[x + 50, 60], [x + 72, 60], [x + 2, 320], [x - 20, 320]]); g.fill(); g.globalAlpha = 1; } g.restore();
  box(g, -246, 110, 492, 160, { r: 12, w: 6, line: "#ffe9c4" }); text(g, "VENDE-SE", 3, 196, 86, "#7a1626"); text(g, "VENDE-SE", 0, 190, 86, "#fff6e2");
  for (const d of [-1, 1]) { dot(g, d * 196, 102, 11, BK_); dot(g, d * 196 - 2, 100, 5, "#f6c453"); } g.restore(); }
const BK_ = C.BK;
const NIGHT = "#5b62b4";
// o: {noite 0..1, luzes 0..1}. noite=0 é exatamente o entardecer do quadro 0
export function cenaTorre(g, V, f, o = {}) {
  const n = o.noite || 0, hz = P(V, 0, V.h, 400)[1], far = 60;
  C.sky(g, "dusk", hz + 60); if (n) { g.globalAlpha = n; C.sky(g, "night", hz + 60); g.globalAlpha = 1; }
  if (n) for (let i = 0; i < 46; i++) { const p = P(V, hs(i) * 2.4 - 1.2, 8 + hs(i + 50) * 60, far); g.globalAlpha = n * (.5 + .5 * Math.sin(f * .07 + i)); dot(g, p[0], p[1], 2 + 3 * hs(i + 9), "#fff3d0"); } g.globalAlpha = 1;
  const sun = P(V, -.29, 15.5, far); glow(g, sun[0], sun[1], 900, "#ffd08a", .75 * (1 - n)); dot(g, sun[0], sun[1], 6.4 * sun[3], `rgba(255,240,196,${.95 * (1 - n)})`); glow(g, sun[0], sun[1], 330, "#fff0c0", .7 * (1 - n));
  g.save(); g.globalAlpha = 1 - .72 * n; const CL = [[-.62, 30, 1.5, "#c9728f"], [-.2, 37, 1.2, "#b0668f"], [.1, 24, 1.7, "#f0a08d"], [.42, 33, 1.4, "#c0708f"], [-.42, 17, 1.3, "#ffc79a"], [.72, 19, 1.5, "#ffc096"], [-.95, 22, 1.4, "#f0a08d"], [.24, 14, 1, "#ffd6a4"]];
  CL.forEach(([a, y, s, c], i) => { const p = P(V, a + f * .00012 * (1 + i % 3), y, far); C.cloud(g, p[0], p[1], s * p[3] / 24, c, i * 7 + 1, .8); C.cloud(g, p[0] + 20, p[1] + 16 * s, s * .8 * p[3] / 24, "#ffd9ae", i * 7 + 2, .35); }); g.restore();
  // cidade em duas camadas
  for (const [r, sd, wall, roof, h, L, y] of [[46, 5, "#a9617f", "#8b4f7a", 200, .25, .4], [26, 3, "#6d4274", "#4d3566", 250, .42, .1]]) { const c = P(V, 0, y, r), k = c[3] / (V.fov / (17 + r)); g.save(); g.translate(c[0], c[1]); g.scale(k * .72, k * .72); C.rooftops(g, 0, -2700, 2500, sd, { wall: C.PAL && wall, roof, h, lit: L + .3 * n }); g.restore(); }
  // chão
  const G = P(V, 0, 0, 26)[1]; g.fillStyle = grad(g, G, Math.max(G + 700, 1920), [[0, "#c9788a"], [.12, "#96577f"], [.5, "#5d3c72"], [1, "#3a2a5c"]]); g.fillRect(-900, G, 2900, 3200);
  const seg = (a, b, w, col) => { const p = project(V, a), q = project(V, b); if (p[2] < .25 || q[2] < .25) return; g.lineWidth = cl(w * (p[3] + q[3]) / 2, 1, 5); g.strokeStyle = col; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); };
  const cy = Math.cos(V.yaw), sy = Math.sin(V.yaw), D = V.dist; // malha do piso alinhada à torre
  for (let i = -9; i <= 9; i++) for (let j = -6; j < 26; j++) { const x = i * .9, z = j * .9; seg([x, 0, z], [x, 0, z + .9], .018, "rgba(255,190,170,.20)"); if (i < 9) seg([x, 0, z], [x + .9, 0, z], .018, "rgba(255,190,170,.16)"); }
  // reflexo do sol no piso
  const s2 = project(V, [0, 0, 3]); g.save(); g.globalCompositeOperation = "screen"; g.beginPath(); g.rect(-900, G, 3000, 2000); g.clip(); g.translate(sun[0], G); g.scale(1, .62); glow(g, 0, 0, 760, "#ff9f6e", .75 * (1 - n)); g.scale(.45, 1); glow(g, 0, 0, 900, "#ffc58a", .55 * (1 - n)); g.restore();
  // árvores ao longo da avenida
  const T = []; for (const d of [-1, 1]) for (let i = 0; i < 6; i++) T.push([d * (3.7 + .2 * (i % 2)), -3.2 + i * 1.75, d * 9 + i]);
  const tv = T.map((t) => [project(V, [t[0], 0, t[1]]), t[2]]).filter((t) => t[0][2] > 2.2 && !o.semArv).sort((a, b) => b[0][2] - a[0][2]);
  const tree = ([p, sd]) => { g.save(); g.translate(p[0], p[1]); g.scale(p[3] / 100, p[3] / 100); dot(g, 0, 2, 60, "rgba(30,12,50,.3)", 10); line(g, [[0, 0], [0, -60]], 14, "#33223f"); const w = wob(f, sd, .8) * 2; shape(g, oval(w, -104, 52, 62, 12).map(([x, y], i) => [x + hs(i + sd * 7 + 40) * 7 - 3, y + hs(i * 3 + sd + 90) * 7 - 3]), { fill: "#5b3f6e", w: 5, sh: [-13, 9, "rgba(255,160,130,.45)"] }); g.restore(); };
  tv.filter((t) => t[0][2] > D).forEach(tree);
  const base = (front) => { const L = [[1, 1], [1, -1], [-1, 1], [-1, -1]].map(([a, b]) => [a * 1.7, b * 1.7]).filter(([x, z]) => (x * sy + z * cy > 0) === front).sort((a, b) => (a[0] * sy + a[1] * cy) - (b[0] * sy + b[1] * cy)); for (const [x, z] of L) { const r = .48, hh = .2, Q = [[r, r], [r, -r], [-r, -r], [-r, r]], F = []; for (let k = 0; k < 4; k++) { const a = Q[k], b = Q[(k + 1) % 4], q = [[x + a[0], 0, z + a[1]], [x + b[0], 0, z + b[1]], [x + b[0], hh, z + b[1]], [x + a[0], hh, z + a[1]]].map((p) => project(V, p)); if (q.every((p) => p[2] > .2)) F.push([(q[0][2] + q[1][2]) / 2, q, k]); } F.sort((a, b) => b[0] - a[0]).forEach(([, q, k]) => shape(g, q, { fill: ["#8a5a78", "#b57886", "#8a5a78", "#a86d80"][k], w: Math.max(2, .035 * q[0][3]), sharp: 1 })); const t = Q.map(([a, b]) => project(V, [x + a, hh, z + b])); if (t.every((p) => p[2] > .2)) shape(g, t, { fill: "#d79a94", w: Math.max(2, .035 * t[0][3]), sharp: 1 }); } };
  base(false); base(true); tower(g, V, { front: "#d08f60", mid: "#80493f", back: "#4d2f40", lights: o.luzes || 0, F: f }); tv.filter((t) => t[0][2] <= D).forEach(tree);
  if (n) { g.save(); g.globalCompositeOperation = "multiply"; g.globalAlpha = n * .8; g.fillStyle = NIGHT; g.fillRect(-900, -900, 3000, 4000); g.restore(); if (o.luzes) { tower(g, V, { front: "rgba(255,190,90,.35)", mid: "rgba(255,160,70,.25)", back: "rgba(255,150,60,.18)", edge: null, lights: o.luzes, F: f }); const m = project(V, [0, 3, 0]); glow(g, m[0], m[1], 760, "#ffb14e", .4 * o.luzes * n); } }
  if (!o.semPlaca) placa(g, V, f, o); }
// quadro 0 do filme (f continua o balanço: passe F-1440 no fim do D5 e a placa casa)
export const placa0 = (g, f = 0, o = {}) => { cenaTorre(g, V0, f, o); passaros(g, V0, f); };

// ---------- V2: luz, tecido, mãos ----------
const mc = (a, b, t) => { const h = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)), A = h(a), B = h(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], cl(t)))).join(",")})`; };
const atraso = (f, f0, k = 1) => { const t = f - f0; return t <= 0 ? 0 : k * Math.sin(t * .2) * Math.exp(-t / 15); };   // roupa chega depois do corpo
const PAPEL = "#f3e6c8", punho = [[0, .3, 0], [0, .3, 0], [0, .3, 0], [0, .3, 0]];
// faixa de sombra de nuvem que atravessa a cena; força zero no quadro 0
const nuvem = (g, V, f) => { const a = ss(3, 24, f), x = -800 + f * 25.5, hz = P(V, 0, 0, 26)[1], q = (k) => hgrad(g, x - 760, x + 700, [[0, "rgba(72,56,140,0)"], [.32, `rgba(72,56,140,${k * a})`], [.66, `rgba(72,56,140,${k * a})`], [1, "rgba(72,56,140,0)"]]); if (a <= 0) return; g.save(); g.globalCompositeOperation = "multiply"; g.fillStyle = q(.34); g.fillRect(-100, -100, 1300, 2200); g.fillStyle = q(.42); g.fillRect(-100, hz, 1300, 2000); g.restore(); };
// ponto da aba do chapéu (coordenadas do ator), acompanhando cabeça, inclinação e hatLift
const aba = (a, px, py) => { const br = Math.sin(a.F * .07 + a.seed), hy = -90 + br * 1.6, r1 = (a.hatLift || 0) * -.22, x1 = px * Math.cos(r1) - py * Math.sin(r1) + a.f * 8, y1 = px * Math.sin(r1) + py * Math.cos(r1) + hy - 74 - (a.hatLift || 0) * 70, r = a.lean * .45 + a.ht, x2 = x1 * Math.cos(r) - y1 * Math.sin(r), y2 = x1 * Math.sin(r) + y1 * Math.cos(r); return [x2 + 138 * Math.sin(a.lean), y2 - 138 * Math.cos(a.lean)]; };
// folha de jornal levada pelo vento: cobre a tela em 167/168
export function varre(g, F) { const x = 1270 - 160 * (F - 158), w = 1560; if (x > 1250 || x + w < -260) return; const e = (y, k) => Math.sin(y * .0026 + k + F * .12) * 34 + (y - 960) * .1; const L = [], R = []; for (let y = -80; y <= 2000; y += 80) { L.push([x + e(y, 0), y]); R.unshift([x + w + e(y, 1.2), y]); } const pg = [...L, ...R];
  g.save(); g.save(); g.translate(-46, 26); trace(g, pg); g.fillStyle = "rgba(40,16,60,.24)"; g.fill(); g.restore(); shape(g, pg, { fill: PAPEL, w: 13, sharp: 1, inside: (g) => { const vis = F < 167.5 ? 1 - ss(162.5, 167, F) : ss(168, 172.5, F); g.globalAlpha = .34 * vis; for (let q = 0; q < 4; q++) for (let i = 0; i < 34; i++) line(g, [[x + 110 + q * 370, 60 + i * 56], [x + 110 + q * 370 + 210 + 80 * hs(i + q * 40), 60 + i * 56]], 12, "#6d5a64"); g.globalAlpha = .5 * vis; for (const [a, b] of [[x, 150], [x + w, -150]]) { g.fillStyle = hgrad(g, a, a + b, [[0, "rgba(110,60,90,.7)"], [1, "rgba(110,60,90,0)"]]); g.fillRect(Math.min(a, a + b) - 60, -100, Math.abs(b) + 120, 2200); } g.globalAlpha = 1; } }); g.restore(); }

// ================= A1 =================
const E1 = (f) => { const a = ss(-24, 80, 0); return (ss(-24, 80, f) - a) / (1 - a); };
export const camA1 = (f) => { const e = E1(f), V = mix(V0, V1, e); V.h = lerp(V0.h, V1.h, ss(0, 1, e)); V.dist += Math.max(0, f - 40) * .004; V.yaw += f * .0004; return V; };
const balaustrada = (g, y, x0 = -700, x1 = 1800, s = 1) => { for (let x = x0; x < x1; x += 104 * s) shape(g, [[-22, 40], [-14, 70], [-30, 130], [-18, 200], [-24, 240], [24, 240], [18, 200], [30, 130], [14, 70], [22, 40]].map(([a, b]) => [x + a * s, y + b * s]), { fill: "#a56f8c", w: 9 * s, sh: [-12 * s, 0, "rgba(40,14,70,.35)"] }); box(g, x0, y + 232 * s, x1 - x0, 400 * s, { fill: "#7c5078", w: 10 * s }); box(g, x0, y, x1 - x0, 46 * s, { fill: "#d0909a", w: 10 * s }); g.fillStyle = "rgba(255,214,170,.55)"; g.fillRect(x0, y + 7 * s, x1 - x0, 9 * s); };
function A1(g, f, F) {
  const V = camA1(f); cenaTorre(g, V, f); passaros(g, V, f); nuvem(g, V, f); const sol = ss(62, 90, f); { const q = P(V, -.29, 15.5, 60); glow(g, q[0], q[1], 620, "#ffc27a", .5 * sol); }
  const U = { ...V, yaw: 0 }, dep = lerp(1.05, 4, ss(28, 86, f)) + Math.max(0, f - 60) * .003, p = f > 28 ? project(U, [-.9, 0, V.dist - dep]) : null;
  if (p) { const s = p[3] * .00222, nod = ss(58, 92, f);
    // sombra longa vindo na nossa direção
    g.save(); g.translate(p[0], p[1] + 2 * s); g.transform(s, 0, -.32 * s, .62 * s, 0, 0); g.globalAlpha = .34; g.fillStyle = "#1c0d36"; g.beginPath(); g.ellipse(0, 6, 80, 26, 0, 0, 7); g.fill(); trace(g, [[-52, 0], [52, 0], [84, 330], [110, 520], [-90, 520], [-70, 330]]); g.fillStyle = grad(g, 0, 520, [[0, "#1c0d36"], [1, "#1c0d3600"]]); g.fill(); g.restore();
    const a = { x: p[0], y: p[1] - 160 * s, s, back: 1, F, seed: 2, f: .001, lean: lerp(.0, -.035, nod), ht: lerp(.02, -.05, nod) + wob(F, 3) * .008, hL: [-88, 2], hR: mix([88, 2], [92, 0], nod), poseL: "fist", poseR: "fist", sway: atraso(f, 50, .7) + atraso(f, 74, -.35), key: .9, keyA: lerp(.34, .16, sol), hatSh: lerp(.42, .3, sol), hatDrop: lerp(46, 24, nod) };
    const px = cl(Math.round(8 / dep - 1.6), 1, 6); lit(g, (l) => dof(l, px, (q) => { actor(q, CAST.golpista, a); nuca(q, a); costas(q, a); }), { mul: mc("#a892cf", "#fbdcdc", sol), rim: `rgba(255,208,154,${lerp(.35, 1, sol)})`, rx: 7, ry: 6 }); }
  const by = project(U, [0, 0, V.dist - 1.9]); dof(g, 5, (q) => { q.save(); q.translate(540, 1640 + (1 - E1(f)) * 700); balaustrada(q, 0, -900, 1000, 1.25); q.restore(); });
  C.motes(g, F, 16, "#ffe3b0", .45); }
// pássaros ao longe
export const passaros = (g, V, f) => { for (let i = 0; i < 5; i++) { const p = P(V, -.02 - f * .0035 + i * .035 + hs(i) * .02, 26 + i * 1.3 + hs(i + 4) * 3 + f * .05, 40), b = Math.sin(f * .34 + i * 1.4), s = p[3] / 26; line(g, [[p[0] - 24 * s, p[1] - 9 * b * s], [p[0] - 9 * s, p[1] - (5 + 5 * b) * s], [p[0], p[1]], [p[0] + 9 * s, p[1] - (5 + 5 * b) * s], [p[0] + 24 * s, p[1] - 9 * b * s]], 5 * s, "#3a2450"); } };
// cabelo penteado na nuca, colarinho e sombra do chapéu
const nuca = (g, a) => { const br = Math.sin(a.F * .07 + a.seed), hy = -90 + br * 1.6; g.save(); g.translate(a.x, a.y); g.scale(a.s, a.s); g.translate(138 * Math.sin(a.lean), -138 * Math.cos(a.lean)); g.rotate(a.lean * .45 + a.ht);
  shape(g, [[-88, hy - 57], [-99, hy - 28], [-99, hy + 8], [-88, hy + 42], [-62, hy + 60], [-30, hy + 67], [0, hy + 69], [30, hy + 67], [62, hy + 60], [88, hy + 42], [99, hy + 8], [99, hy - 28], [88, hy - 57], [0, hy - 50]], { fill: "#3a2b3d", w: 7, inside: (g) => { for (const d of [-1, 1]) for (let i = 0; i < 4; i++) line(g, [[d * (8 + i * 25), hy - 52], [d * (10 + i * 25), hy - 6], [d * (7 + i * 17), hy + 46 - i * 5]], 4, i % 2 ? "#5d4660" : "#4b384f"); g.fillStyle = "rgba(16,8,30,.5)"; g.beginPath(); g.moveTo(-110, hy - 70); g.lineTo(110, hy - 70); g.lineTo(110, hy - 34); g.quadraticCurveTo(0, hy - 8, -110, hy - 34); g.fill(); } });
  g.restore(); g.save(); g.translate(a.x, a.y); g.scale(a.s, a.s); g.rotate(a.lean); shape(g, [[-46, -142], [0, -130], [46, -142], [50, -122], [0, -106], [-50, -122]], { fill: "#1f2c57", w: 7 }); line(g, [[-38, -145], [0, -135], [38, -145]], 7, "#fff8ea"); g.restore(); };
// costura do paletó nas costas
const costas = (g, a) => { g.save(); g.translate(a.x, a.y); g.scale(a.s, a.s); g.rotate(a.lean); line(g, [[0, -112], [2, -50], [0, 16]], 5, "#1b264d"); line(g, [[-34, -30], [0, -26], [34, -30]], 5, "#1b264d"); g.restore(); };


// ================= A2: ele se vira para nós =================
function A2(g, f, F) {
  const cam = { x: lerp(26, -14, ss(-20, 90, f)) + C.breathe(F, 3).x, y: C.breathe(F, 3).y, z: lerp(0, .1, ss(-25, 95, f)), r: C.breathe(F).r };
  const V = { yaw: .42 - f * .0009, dist: 15, h: .5, ty: 3.4, fov: 2350 * (1 + cam.z * .25), cx: 892 - cam.x * .3, cy: 760 }; dof(g, 6, (q) => cenaTorre(q, V, F, { brilho: 2 })); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(g.canvas, 14, 25, W - 28, H - 50, 0, 0, W, H); g.restore();   // tira a borda do desfoque
  g.save(); g.fillStyle = grad(g, 900, 1920, [[0, "rgba(60,26,84,0)"], [1, "rgba(60,26,84,.5)"]]); g.fillRect(0, 900, W, 1100); g.restore();
  const tn = ss(9, 34, f), up = ss(27, 47, f), lev = pulse(46, 51, 51, 57, f), tip = ss(51, 61, f), sol = ss(14, 44, f), vento = ss(58, 70, f), u = 1 - up;
  const a = { x: 404, y: 1318, s: 2.6, F, seed: .108, f: lerp(.86, .04, tn), look: keys(f, [[3, [.95, -.55]], [16, [-.35, .1]], [32, [.12, .12]], [50, [.1, .05]], [62, [.06, -.12]]]), nod: keys(f, [[6, -.55], [30, .1], [48, .02], [61, .4], [72, .32]]), lean: keys(f, [[0, .03], [32, -.025], [48, -.03], [61, .02], [72, .015]]), ht: keys(f, [[8, .05], [34, -.035], [50, -.045], [61, .085], [72, .07]]), hatLift: lev * .07 - tip * .1,
    hL: [-104, 41], bL: 1, bR: 1, poseL: "hold", sway: atraso(f, 14, -.8) + atraso(f, 50, .4) + vento * (.45 + .2 * Math.sin(f * .5)), key: keys(f, [[8, .95], [36, .55]]), keyA: lerp(.36, .2, sol), hatSh: lerp(.24, .42, tip), hatDrop: keys(f, [[8, 30], [34, 22], [50, 14], [61, 64], [72, 60]]), ex: keys(f, [[0, EX.proud], [14, EX.proud], [36, EX.calm], [58, EX.sly], [72, EX.sly]]) };
  { const q = aba(a, 97, 6), B = [178, -120], A0 = [106, 40], E = [q[0] + 9, q[1] + 27]; a.hR = [0, 1].map((i) => u * u * A0[i] + 2 * u * up * B[i] + up * up * E[i]); a.poseR = mix(mix(C.HANDS.relax, C.HANDS.open, pulse(28, 36, 38, 47, f) * .55), [[-.3, 1.5, .25], [.12, 1.55, .25], [.54, 1.36, .3], [-1.5, 1.35, .2]], ss(40, 50, f)); }
  plane(g, cam, 1, (g) => { lit(g, (l) => actor(l, CAST.golpista, a), { mul: mc("#dcc9e6", "#fff0ea", sol), rim: `rgba(255,207,150,${lerp(.45, 1, sol)})`, rx: 9, ry: -5 }); box(g, -700, 1460, 2500, 380, { fill: "#3d2a5e", w: 0 }); balaustrada(g, 1446, -700, 1800, 1.5); });
  plane(g, cam, .55, (g) => dof(g, 7, (q) => { for (const [x, y, k] of [[-10, 1900, 1], [1090, 1860, -1]]) for (let i = 0; i < 9; i++) { const an = -1.57 + (i - 4) * .28, L = 210 + hs(i + x) * 130, w = wob(F, i, .9) * 8, ex = x + Math.cos(an) * L + w, ey = y + Math.sin(an) * L; line(q, [[x, y], [x + Math.cos(an) * L * .5 + w * .3, y + Math.sin(an) * L * .55], [ex, ey]], 16, "#3c2a5c"); dot(q, ex, ey, 40, i % 2 ? "#d9566f" : "#f29a86"); dot(q, ex, ey, 15, "#ffe0a0"); } }));
  C.motes(g, F, 20, "#ffe3b0", .5); varre(g, F); }

// ================= A3: café, manhã de 1925 =================
const JW = 680, JH = 800, jornal = () => C.cached("a3jornal", JW, JH, (g) => { box(g, 6, 6, JW - 12, JH - 12, { fill: PAL.paper, w: 11 }); const c = JW / 2;
  text(g, "O JORNAL", c, 62, 66); line(g, [[36, 108], [JW - 36, 108]], 6); text(g, "PARIS, 1925", c, 132, 26, "#4a3a48"); line(g, [[36, 156], [JW - 36, 156]], 4);
  text(g, "TORRE EIFFEL", c, 214, 74); text(g, "CUSTA CARO", c, 298, 84); text(g, "DEMAIS", c, 392, 104, "#b32f3c");
  const y = 462; g.save(); g.beginPath(); g.rect(230, y, 412, 300); g.clip(); g.fillStyle = grad(g, y, y + 300, [[0, "#c9b28c"], [1, "#ecdcb6"]]); g.fillRect(230, y, 412, 300); C.cloud(g, 330, y + 90, .5, "#f3e6c8", 3, .8); C.cloud(g, 570, y + 70, .45, "#f3e6c8", 5, .8); g.save(); g.translate(436, y + 276); g.scale(.34, .34); C.rooftops(g, 0, -800, 800, 8, { wall: "#a08a70", roof: "#7d6956", h: 130, lit: 0 }); g.restore(); g.fillStyle = "#8a765f"; g.fillRect(230, y + 270, 412, 40);
  tower(g, { yaw: .4, dist: 17, h: .4, ty: .4, fov: 440, cx: 436, cy: y + 262 }, { front: "#5c4a40", mid: "#4b3b36", back: "#3b2e2e", edge: "#2b2024" }); g.restore(); box(g, 230, y, 412, 300, { w: 7 });
  for (let i = 0; i < 12; i++) line(g, [[40, y + 10 + i * 25.5], [40 + 160 * (.72 + .28 * hs(i + 3)), y + 10 + i * 25.5]], 7, "rgba(60,45,60,.42)"); });
// papel com curvatura: tiras verticais com flecha e sombra
function pagina(g, x, y, sy, rot, bow, f) { const im = jornal(), n = 40, w = JW / n; g.save(); g.translate(x, y); g.rotate(rot); g.transform(1, 0, 0, sy, 0, 0);
  const dy = (t) => bow * (1 - (2 * t - 1) ** 2) + Math.sin(t * 5 + f * .045) * 3; g.save(); g.translate(16, 24); g.beginPath(); for (let i = 0; i <= n; i++) g.lineTo(-JW / 2 + i * w, -JH / 2 + dy(i / n)); for (let i = n; i >= 0; i--) g.lineTo(-JW / 2 + i * w, JH / 2 + dy(i / n)); g.fillStyle = "rgba(40,16,50,.25)"; g.fill(); g.restore();
  for (let i = 0; i < n; i++) { const t = (i + .5) / n; g.drawImage(im, i * w, 0, w, JH, -JW / 2 + i * w, -JH / 2 + dy(t), w + .8, JH); }
  g.beginPath(); for (let i = 0; i <= n; i++) g.lineTo(-JW / 2 + i * w, -JH / 2 + dy(i / n)); for (let i = n; i >= 0; i--) g.lineTo(-JW / 2 + i * w, JH / 2 + dy(i / n)); g.closePath(); g.fillStyle = hgrad(g, -JW / 2, JW / 2, [[0, "rgba(90,40,80,.22)"], [.3, "rgba(255,240,210,.0)"], [.49, "rgba(90,40,80,.16)"], [.51, "rgba(255,250,230,.25)"], [.8, "rgba(255,244,214,.12)"], [1, "rgba(90,40,80,.12)"]]); g.fill(); g.restore(); }
const JN = [612, 236, 420, 760];   // janela: x, y, w, h (no plano 2.6)
function A3(g, f, F) {
  const br = C.breathe(F, 3), pz = ss(-30, 122, f), z0 = ss(-30, 122, 0), k = (pz - z0) / (1 - z0), cam = { x: lerp(-60, -84, k) + br.x, y: lerp(0, -24, k) + br.y, z: lerp(-.04, .2, k), r: br.r };
  const mg = cl((f - 116) / 15) ** 1.7, mv = ss(114, 127, f); if (mg > 0) { const s0 = 1 / (1 - cam.z); cam.z = 1 - 1 / (s0 * Math.pow(13.6 / s0, mg)); cam.x = lerp(cam.x, -232, mv); cam.y = lerp(cam.y, 236, mv); cam.r *= 1 - mv; }
  const luz = ss(86, 110, f), pen = ss(30, 62, f) * (1 - luz);   // nuvem escurece o café enquanto ele lê; a janela acende com a ideia
  const low = ss(38, 74, f), idea = ss(90, 108, f), S = 2.3, AX = 392, AY = 1240;
  // parede
  plane(g, cam, 2.6, (g) => { g.fillStyle = hgrad(g, -300, 1300, [[0, "#c77b63"], [.55, "#eaa67d"], [1, "#f7c795"]]); g.fillRect(-900, -700, 3000, 3600); for (let i = 0; i < 24; i++) { g.fillStyle = "rgba(160,70,70,.10)"; g.fillRect(-900 + i * 120, -700, 56, 1760); }
    box(g, -900, 1060, 3000, 1900, { fill: "#4f5f5a", w: 9 }); box(g, -900, 1040, 3000, 40, { fill: "#6d8076", w: 8 }); for (let i = 0; i < 12; i++) box(g, -880 + i * 230, 1120, 190, 700, { w: 6, line: "#3a4745", r: 8 });
    // cartaz
    box(g, 30, 330, 250, 350, { fill: "#2f7f86", w: 11 }); box(g, 50, 350, 210, 310, { w: 5, line: "#f3e6c8" }); text(g, "CAFÉ", 155, 408, 62, "#fbf1dc"); shape(g, [[95, 500], [215, 500], [202, 580], [175, 604], [135, 604], [108, 580]], { fill: "#fbf1dc", w: 8 }); line(g, [[210, 520], [240, 524], [232, 560], [203, 566]], 9); line(g, [[86, 622], [224, 622]], 10); for (let i = 0; i < 2; i++) line(g, [[138 + i * 34, 482], [130 + i * 34, 466], [144 + i * 34, 450]], 7, "#f6c453"); });
  // vista da janela
  { const m = g.getTransform(), s = 2.6 / (2.6 - cam.z); g.save(); g.translate(W / 2, H / 2); g.rotate(cam.r); g.scale(s, s); g.translate(-W / 2 - cam.x / 2.6, -H / 2 - cam.y / 2.6); g.beginPath(); g.moveTo(JN[0], JN[1] + JN[3]); g.lineTo(JN[0], JN[1] + 130); g.quadraticCurveTo(JN[0] + JN[2] / 2, JN[1] - 60, JN[0] + JN[2], JN[1] + 130); g.lineTo(JN[0] + JN[2], JN[1] + JN[3]); g.setTransform(m); g.clip();
    plane(g, cam, 9, (g) => { g.fillStyle = grad(g, 200, 960, [[0, "#6fb0e0"], [.6, "#bfe0ee"], [1, "#fff0cf"]]); g.fillRect(-300, -300, 1800, 2400); C.cloud(g, 700 + f * .16, 430, .75, "#ffffff", 4, .9); C.cloud(g, 1010 + f * .12, 560, .8, "#fff6e6", 9, .9); });
    plane(g, cam, 6, (g) => { g.save(); g.translate(860, 960); g.scale(.55, .55); C.rooftops(g, 0, -900, 900, 11, { wall: "#c9b7c9", roof: "#8f8fb8", win: "#7d86ab", h: 190, lit: .9 }); g.restore();
      const V = { yaw: .5 - f * .0012, dist: 17, h: .4, ty: .4, fov: 985, cx: 864, cy: 930 }; glow(g, 864, 660, 420, "#ffd873", idea * .85); tower(g, V, { front: "#d99a68", mid: "#a2654e", back: "#7a5160", ew: 1.5 });
      if (idea > .01) { const q = settle(90, 24, f, .5), c = project(V, [0, 3, 0]); g.save(); g.globalAlpha = ss(90, 100, f); g.translate(c[0], c[1]); g.rotate(-.03); g.scale(1.36 * q, 1.36 * q); g.translate(-c[0], -c[1]); placa(g, { ...V, yaw: 0 }, F, { brilho: (f - 102) / 26 }); g.restore(); } });
    // carro antigo passando na rua
    plane(g, cam, 4.6, (g) => { box(g, 300, 962, 1200, 400, { fill: "#b9a3b4", w: 7 }); const x = 1140 - f * 6.2, y = 944 + Math.sin(f * .5) * 1.2; shape(g, [[x - 110, y], [x - 104, y - 44], [x - 34, y - 50], [x - 22, y - 104], [x + 74, y - 104], [x + 82, y - 48], [x + 100, y]], { fill: "#7a2f45", w: 8, sharp: 1 }); box(g, x - 10, y - 90, 32, 36, { fill: "#fbe6b8", w: 5 }); box(g, x + 32, y - 90, 32, 36, { fill: "#fbe6b8", w: 5 }); for (const d of [-66, 58]) { dot(g, x + d, y + 6, 27, BK_); dot(g, x + d, y + 6, 13, "#e8c98a"); for (let i = 0; i < 3; i++) line(g, [[x + d + Math.cos(i * 1.05 - f * .23) * 13, y + 6 + Math.sin(i * 1.05 - f * .23) * 13], [x + d - Math.cos(i * 1.05 - f * .23) * 13, y + 6 - Math.sin(i * 1.05 - f * .23) * 13]], 3); } });
    g.restore(); }
  // moldura, cortina
  plane(g, cam, 2.6, (g) => { const [x, y, w, h] = JN, fr = () => { g.beginPath(); g.moveTo(x, y + h); g.lineTo(x, y + 130); g.quadraticCurveTo(x + w / 2, y - 60, x + w, y + 130); g.lineTo(x + w, y + h); g.closePath(); }; g.lineJoin = "round"; fr(); g.lineWidth = 48; g.strokeStyle = BK_; g.stroke(); fr(); g.lineWidth = 30; g.strokeStyle = "#8a5438"; g.stroke(); line(g, [[x, y + 150], [x + w, y + 150]], 24, BK_, false); line(g, [[x, y + 150], [x + w, y + 150]], 10, "#a5694a", false); box(g, x - 46, y + h - 6, w + 92, 44, { fill: "#a5694a", w: 10 });
    const c = wob(F, 5) * 5; shape(g, [[x + w - 64, y - 70], [x + w + 190, y - 70], [x + w + 190, y + h + 330], [x + w + 40 + c, y + h + 330], [x + w + 30, y + 560], [x + w - 6, y + 300]], { fill: "#a83a4e", w: 11, sh: [-22, 0, "rgba(60,8,50,.3)"] }); for (const d of [26, 84]) line(g, [[x + w + d, y - 60], [x + w + d - 6 + c * .5, y + 420], [x + w + d + 8 + c, y + h + 320]], 6, "#7d2440"); box(g, x - 90, y - 96, w + 400, 30, { fill: PAL.gold, w: 9, r: 15 }); });
  // luminária pendente
  plane(g, cam, 1.9, (g) => { const sw = wob(F, 9, .7) * 5; line(g, [[150, -500], [150 + sw * .4, 150]], 9); shape(g, [[70 + sw, 236], [104 + sw, 166], [150 + sw, 142], [196 + sw, 166], [230 + sw, 236]], { fill: "#e8b04c", w: 10, sh: [-10, -6] }); dot(g, 150 + sw, 246, 26, "#fff3c8"); glow(g, 150 + sw, 250, 230, "#ffd98a", .55); });
  g.save(); g.globalCompositeOperation = "multiply"; g.fillStyle = hgrad(g, 0, W, [[0, `rgba(96,72,140,${.62 * pen + .12 * luz})`], [.62, `rgba(120,90,150,${.3 * pen})`], [1, "rgba(120,90,150,0)"]]); g.fillRect(0, 0, W, H); g.restore();
  C.beam(g, 1180 - cam.x, -260, 60, 1700, 260, 480, "#ffe6b0", .34 - .16 * pen + .1 * luz); glow(g, 900 - cam.x, 620, 760, "#ffcf80", .14 * luz);
  // ele, cadeira, jornal
  const bob = Math.sin(F * .07) * 3, py = lerp(806, 1196, low) + bob + pulse(24, 32, 34, 44, f) * -9, psy = lerp(1, .6, low), rot = lerp(-.018, .022, low) + wob(F, 2) * .005, hy = lerp(906, 1232, low) + bob, HL = [AX - 352, hy], HR = [AX + 352, hy + 4], loc = (p) => [(p[0] - AX) / S, (p[1] - AY) / S];
  const a = { x: AX, y: AY, s: S, F, seed: 2.676, sit: 1, f: keys(f, [[0, .02], [74, .02], [92, .5], [102, .5], [116, .12]]), look: keys(f, [[0, [0, .75]], [60, [0, .7]], [68, [0, .5]], [79, [1, -.3]], [101, [.95, -.35]], [109, [.05, .05]], [132, [0, .05]]]), nod: keys(f, [[0, .45], [70, .4], [94, -.3], [102, -.3], [115, .12]]), ht: keys(f, [[0, 0], [24, -.03], [70, .02], [96, -.05], [103, -.05], [116, .035]]), lean: keys(f, [[40, 0], [70, -.015], [96, .03], [132, .0]]), hL: loc(HL), hR: loc(HR), bL: -1, bR: 1,
    ex: keys(f, [[0, EX.serious], [58, EX.think], [76, EX.think], [92, { ...EX.awe, lid: .9, browY: 1, open: 0, smile: .05 }], [99, { ...EX.awe, lid: .88, browY: .95, open: 0, smile: .3 }], [112, EX.sly]]), poseL: punho, poseR: punho, sway: atraso(f, 46, .5), key: .85, keyA: .2 + .08 * pen - .06 * luz, hatSh: lerp(.36, .26, luz), hatDrop: keys(f, [[60, 40], [94, 16], [104, 16], [116, 34]]) };
  plane(g, cam, 1, (g) => { for (const d of [-1, 1]) line(g, [[AX + d * 190, 1500], [AX + d * 176, 1010], [AX + d * 90, 930], [AX, 916]], 38, BK_); for (const d of [-1, 1]) line(g, [[AX + d * 190, 1500], [AX + d * 176, 1010], [AX + d * 90, 930], [AX, 916]], 20, "#8a5438");
    lit(g, (l) => actor(l, CAST.golpista, a), { mul: mc("#fdeee0", "#dfd0e4", pen), rim: `rgba(255,240,192,${lerp(.7, 1, luz) - .3 * pen})`, rx: 9 + 5 * luz, ry: -5 });
    // tampo
    shape(g, [[-900, 1312], [1900, 1312], [2100, 2600], [-1100, 2600]], { fill: "#a5603f", w: 12, sharp: 1 }); g.fillStyle = grad(g, 1312, 1900, [[0, "rgba(255,214,160,.5)"], [.4, "rgba(255,190,140,.08)"], [1, "rgba(70,20,60,.35)"]]); g.fillRect(-900, 1319, 2900, 1200); for (let i = 0; i < 6; i++) line(g, [[-300 + hs(i) * 200, 1470 + i * 74], [500, 1474 + i * 74 + hs(i) * 14], [1500, 1468 + i * 74]], 4, "rgba(90,40,50,.28)");
    pagina(g, AX, py, psy, rot, lerp(16, 7, low), f); const tb = pulse(62, 68, 82, 89, f), solta = pulse(90, 98, 104, 113, f);
    for (const [q, d] of [[HL, 1], [HR, -1]]) { const po = C.HANDS.hold.map(([t, l, c], i) => { const e = d < 0 && i < 3 ? tb * Math.max(0, Math.sin(f * .62 - i * 1.15)) ** 1.5 : 0; return [t * (1 + .25 * solta) - .3 * e, l * (1.16 - .5 * e), c + e * .6 - .2 * solta]; }); C.hand(g, q[0], q[1], 50, po, d > 0 ? .06 : Math.PI - .06, d > 0 ? 1 : -1); }
    if (mg > 0) { g.globalAlpha = ss(124.5, 131, f); g.fillStyle = PAPEL; g.fillRect(-900, -600, 3200, 3600); g.globalAlpha = 1; } });
  // xícara e prato na mesa
  plane(g, cam, .9, (g) => { g.save(); g.translate(704, 1592); dot(g, 14, 32, 158, "rgba(50,14,50,.28)", 36); shape(g, oval(0, 16, 148, 34), { fill: "#fbf1dc", w: 11 }); line(g, [[78, -92], [140, -92], [138, -30], [66, -18]], 34); line(g, [[78, -92], [140, -92], [138, -30], [66, -18]], 14, "#fbf1dc"); shape(g, [[-94, -124], [94, -124], [82, -40], [46, 10], [-46, 10], [-82, -40]], { fill: "#fbf1dc", w: 11, sh: [16, -6, "rgba(120,60,110,.25)"] }); line(g, [[-86, -84], [0, -72], [86, -84]], 11, "#d43f4b"); shape(g, oval(0, -124, 94, 20), { fill: "#5d3630", w: 10 }); for (let i = 0; i < 2; i++) { const Q = []; for (let j = 0; j < 8; j++) Q.push([-24 + i * 48 + Math.sin(j * .9 - F * .06 + i * 2) * (5 + j * 3), -150 - j * 26]); g.globalAlpha = .3; line(g, Q, 15, "#fff6e6"); g.globalAlpha = 1; } g.restore(); });
 C.motes(g, F, 26, "#fff0c4", (.55 + .3 * luz) * (1 - ss(118, 126, f))); if (f > 129) { g.fillStyle = PAPEL; g.globalAlpha = f > 130 ? 1 : .5; g.fillRect(0, 0, W, H); g.globalAlpha = 1; }
  // primeiro plano: encosto de cadeira, desfocado (já fora do quadro no fim)
  if (f < 90) plane(g, cam, .5, (g) => dof(g, 8, (q) => { line(q, [[-150, 2000], [-90, 1690], [60, 1640], [190, 1700], [230, 2000]], 54, "#3c1f33"); line(q, [[-150, 2000], [-90, 1690], [60, 1640], [190, 1700], [230, 2000]], 26, "#6d3b40"); })); varre(g, F); }

export const shots = [{ a: 0, b: 96, draw: A1 }, { a: 96, b: 168, draw: A2 }, { a: 168, b: 300, draw: A3 }];
