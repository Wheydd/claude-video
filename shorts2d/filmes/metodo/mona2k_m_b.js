// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: mona2k/mona_b.js
// mona_b.js: B1 a porta sem maçaneta, B2 o funcionário prestativo, B3 o vazio que ninguém nota
import * as C from "./cine_misto.js"; import * as K from "./mona2k_m_kit.js";
const { W, H, BK, EX, ss, keys, mix, lerp, cl, hs, wob, plane, dof, lit, glow, beam, shape, line, dot, box, oval, grad, hgrad, actor, trace, pulse } = C;
const flat = (g, col, a) => { if (a <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = cl(a); g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); };
const mc = (a, b, t) => { const p = (s, i) => parseInt(s.slice(1 + i * 2, 3 + i * 2), 16); return "#" + [0, 1, 2].map((i) => Math.round(lerp(p(a, i), p(b, i), cl(t))).toString(16).padStart(2, "0")).join(""); };
const ex = (o, b = EX.calm) => ({ ...b, ...o });
// ponto do plano d visto no plano 1 (a mão encosta mesmo com a câmera andando)
const rel = (cam, d, x, y) => { const z = cam.z || 0, k = d / (d - z) * (1 - z); return [540 + cam.x + k * (x - 540 - cam.x / d), 960 + cam.y + k * (y - 960 - cam.y / d)]; };
const loc = (p, A) => [(p[0] - A.x) / A.s, (p[1] - A.y) / A.s];
const FL = 1350, WD = 1.16, DX0 = 330, DX1 = 750, DY0 = 392, DY1 = 1306, HOLE = [404, 868];

// ---------- a escadaria ----------
const wall = (g) => {
  g.beginPath(); g.rect(-1300, -1300, 3700, 1308 + 1300); g.moveTo(DX0, DY1 + 4); g.lineTo(DX0, DY0); g.lineTo(DX1, DY0); g.lineTo(DX1, DY1 + 4); g.closePath(); g.fillStyle = grad(g, -200, 1310, [[0, "#23264c"], [.45, "#4b5480"], [1, "#363a64"]]); g.fill("evenodd");
  // pedras aparentes, aos poucos
  for (let j = 0; j < 18; j++) for (let i = 0; i < 20; i++) { const x = -900 + i * 170 + (j & 1) * 85, y = -330 + j * 92, a = hs(i * 31 + j * 7); if (a < .55 || (x + 164 > DX0 - 60 && x < DX1 + 60 && y + 84 > DY0 - 90)) continue; box(g, x + 4, y + 4, 162, 84, { fill: a > .78 ? "rgba(150,165,215,.10)" : "rgba(14,12,48,.13)", w: 3, line: "rgba(20,18,56,.28)", r: 10 }); }
  // rodapé e moldura de pedra
  for (const [x, w] of [[-1300, 1300 + DX0 - 44], [DX1 + 44, 1600]]) { box(g, x, 1204, w, 104, { fill: "#2a2c55", w: 8 }); box(g, x, 1196, w, 20, { fill: "#5f6896", w: 6 }); }
  const st = "#7d86ad"; for (const x of [DX0 - 50, DX1]) { for (let i = 0; i < 6; i++) { const y = DY0 + i * 153, o = i % 2 ? 0 : 14; box(g, x - (x < 540 ? o : 0), y, 50 + o, 153, { fill: i % 2 ? "#727ba3" : st, w: 8 }); } }
  shape(g, [[DX0 - 72, DY0 + 4], [DX0 - 56, DY0 - 76], [DX1 + 56, DY0 - 76], [DX1 + 72, DY0 + 4]], { fill: "#8790b6", w: 10, sharp: 1, sh: [0, -14, "rgba(30,20,80,.25)"] }); shape(g, [[500, DY0 + 4], [488, DY0 - 92], [592, DY0 - 92], [580, DY0 + 4]], { fill: "#9aa3c6", w: 9, sharp: 1 });
  // cano e registro à direita
  line(g, [[960, -900], [960, 1196]], 34, BK, false); line(g, [[960, -900], [960, 1196]], 18, "#8a5a48", false); line(g, [[955, -900], [955, 1196]], 4, "rgba(255,220,190,.35)", false); for (const y of [250, 760]) box(g, 936, y, 48, 28, { fill: "#6d4438", w: 7, r: 5 });
};
// folha da porta: op 0 fechada … 1 aberta para fora, dobradiça à direita
const leaf = (g, op, bud = 0, lum = 0) => {
  const fx = lerp(DX0, DX1 - 66, op) + bud, t = op * 58, b = op * 74, P = (u, v) => { const x = lerp(DX1, fx, u); return [x, lerp(DY0 + t * u, DY1 - b * u, v)]; }, q = (u0, v0, u1, v1) => [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)];
  shape(g, q(0, 0, 1, 1), { fill: mc("#2f6b50", "#6fae78", lum), w: 10, sharp: 1 }); for (let i = 1; i < 5; i++) line(g, [P(i / 5, 0), P(i / 5, 1)], 6, "rgba(8,30,34,.55)"); for (let i = 0; i < 5; i++) line(g, [P(i / 5 + .16, .01), P(i / 5 + .16, .99)], 4, "rgba(190,240,200,.14)");
  for (const v of [.1, .46, .82]) { shape(g, q(0, v, .8, v + .062), { fill: "#2b2f4c", w: 7, sharp: 1 }); for (const u of [.08, .28, .48, .68]) dot(g, ...P(u, v + .031), lerp(7, 3, op), "#8b93b8", 7); }
  for (let i = 0; i < 9; i++) for (const u of [.04, .96]) dot(g, ...P(u, .03 + i * .118), lerp(5, 2, op), "#1c3f36", 5);
  // espelho de latão com o furo da maçaneta
  const hu = (DX1 - HOLE[0]) / (DX1 - DX0), hv = (HOLE[1] - DY0) / (DY1 - DY0), [hx, hy] = P(hu, hv), kx = lerp(1, .16, op); box(g, hx - 32 * kx, hy - 62, 64 * kx, 124, { fill: "#d9a441", w: 8, r: 12 * kx }); if (op < .3) { for (const d of [-46, 46]) { dot(g, hx, hy + d, 6, "#8a5a22"); } dot(g, hx, hy, 23, BK); dot(g, hx, hy, 15, mc("#ffe9b8", "#fff6dc", op)); }
  if (op > .02) shape(g, [P(1, 0), [fx - 22 * op, DY0 + t], [fx - 22 * op, DY1 - b], P(1, 1)], { fill: "#e8c47c", w: 7, sharp: 1 });
};
const fora = (g) => { g.fillStyle = grad(g, 200, 1300, [[0, "#ffd98f"], [.55, "#ffefc2"], [1, "#fff7de"]]); g.fillRect(-400, -300, 1900, 2500); C.rooftops(g, 1120, 60, 1080, 4, { wall: "#f3cf8f", roof: "#dba56e", win: "#fff3cf", h: 300 }); g.fillStyle = "#ffe7b0"; g.fillRect(-300, 1100, 1700, 1200); for (let i = -3; i < 9; i++) line(g, [[540 + (i - 3) * 40, 1104], [540 + (i - 3) * 190, 1700]], 4, "rgba(200,130,60,.25)"); };
const chao = (g) => { g.fillStyle = grad(g, 1300, 1900, [[0, "#4a5080"], [.35, "#363a66"], [1, "#191a38"]]); g.fillRect(-1300, 1306, 3700, 1700); for (const y of [1306, 1372, 1470, 1620, 1850]) line(g, [[-1300, y], [2400, y]], 6, "rgba(18,15,46,.55)", false); for (let r = 0; r < 4; r++) { const Y = [1306, 1372, 1470, 1620, 1850], a = Y[r], b = Y[r + 1]; for (let i = -9; i < 10; i++) { const x = (i + (r & 1) * .5) * 190, k = (y) => 540 + x * (.75 + (y - 1306) / 520); line(g, [[k(a), a], [k(b), b]], 5, "rgba(18,15,46,.45)", false); } } };
// degraus: o 0 é o de baixo; pisos em y = FL - 58(i+1)
const ST0 = 172, RUN = 82, RISE = 58;
const escada = (g) => {
  for (let i = 11; i >= 0; i--) { const x1 = ST0 - RUN * i, y = FL - RISE * (i + 1); g.fillStyle = grad(g, y, FL, [[0, "#525b8a"], [1, "#2c3058"]]); g.fillRect(x1 - RUN - 1, y, RUN + 2, FL - y + 6); shape(g, [[x1 - RUN - 4, y - 24], [x1 - 14, y - 24], [x1 + 8, y], [x1 - RUN, y]], { fill: "#98a1c6", w: 6, sharp: 1 }); line(g, [[x1, y], [x1, y + RISE]], 8); box(g, x1 - RUN, y, RUN + 8, 13, { fill: "#7d86b0", w: 5 }); }
  line(g, [[-900, FL + 5], [ST0, FL + 5]], 9, BK, false);
  for (let i = 0; i < 9; i++) for (let j = 0; j < 2; j++) if (i > 2 + j * 2) box(g, ST0 - RUN * (i + 1) + 8, FL - 74 - j * 92, 120, 70, { fill: "rgba(20,18,60,.14)", w: 0, r: 8 });
};
// corrimão de ferro preso à parede, atrás de quem desce
const corr = (g) => { const p = (i) => [ST0 + 20 - RUN * i, FL - RISE * i - 270]; line(g, [p(0), p(11)], 22, BK, false); line(g, [p(0), p(11)], 9, "#c98a5c", false); for (const i of [.6, 3.6, 6.6]) { const [x, y] = p(i); line(g, [[x, y], [x, y + 34], [x - 16, y + 44]], 9); } dot(g, ...p(0), 17, BK); dot(g, ...p(0), 9, "#d9a441"); };
const lampiao = (g, x, y, on) => { line(g, [[x, y - 160], [x, y]], 9); shape(g, [[x - 42, y + 8], [x, y - 28], [x + 42, y + 8]], { fill: "#3a3f66", w: 8, sharp: 1 }); shape(g, [[x - 32, y + 8], [x + 32, y + 8], [x + 24, y + 92], [x - 24, y + 92]], { fill: "#ffe2a0", w: 8, sharp: 1 }); dot(g, x, y + 56, 9, "#fff8dc", 18); glow(g, x, y + 50, 420, "#ffb55e", on); };
// sombra projetada: chapéu-coco, ombros e um alicate pendurado
const sombra = (g, x, y, s, a, sw) => { if (a <= .01) return; dof(g, 5, (g) => { g.save(); g.translate(x, y); g.scale(s, s); g.rotate(-.05 + sw * .025); const c = "#120e30", o = { fill: c, w: 0 };
  shape(g, oval(0, -228, 98, 96), o); shape(g, [[-78, -296], [-72, -362], [-38, -398], [0, -404], [38, -398], [72, -362], [78, -296], [0, -286]], o); shape(g, [[-122, -314], [0, -298], [122, -314], [104, -282], [0, -272], [-104, -282]], o);
  shape(g, [[-70, 40], [-84, -60], [-70, -130], [0, -152], [70, -130], [84, -60], [70, 40]], o); line(g, [[62, -112], [112, -50 + sw * 4], [122, 20 + sw * 8]], 36, c); const hy = 22 + sw * 8; dot(g, 122, hy, 25, c); line(g, [[114, hy], [130, hy + 60], [118, hy + 100]], 13, c); line(g, [[132, hy], [118, hy + 60], [134, hy + 100]], 13, c);
  for (const d of [-1, 1]) line(g, [[d * 30, 20], [d * 34, 400]], 46, c); g.restore(); }, a); };
// ---------- objetos ----------
const macaneta = (g, x, y, r = 0) => { g.save(); g.translate(x, y); g.rotate(r); box(g, -40, -7, 34, 14, { fill: "#aab0c8", w: 6 }); shape(g, oval(-12, 0, 11, 23), { fill: "#c98a34", w: 7 }); shape(g, oval(14, 0, 25, 25), { fill: "#f6c453", w: 8, sh: [-6, -5, "rgba(120,60,20,.35)"] }); dot(g, 9, -9, 6, "#fff1c0"); g.restore(); };
const chave = (g, x, y, r) => { g.save(); g.translate(x, y); g.rotate(r); line(g, [[0, 0], [66, 0]], 15, BK, false); line(g, [[0, 0], [66, 0]], 6, "#c8cfe2", false); shape(g, [[62, -6], [78, -9], [78, 9], [62, 6]], { fill: "#c8cfe2", w: 5, sharp: 1 }); box(g, -40, -13, 56, 26, { fill: "#d43f4b", w: 7, r: 10 }); g.restore(); };
const alicate = (g, x, y, r, ab = .3) => { g.save(); g.translate(x, y); g.rotate(r); for (const d of [-1, 1]) { line(g, [[-30, d * 17], [10, d * 12], [40, 0]], 17, BK); line(g, [[-30, d * 17], [10, d * 12], [40, 0]], 8, "#d43f4b"); g.save(); g.translate(40, 0); g.rotate(d * ab); shape(g, [[-6, -d * 2], [10, d * 15], [46, d * 9], [50, d * 1]], { fill: "#b8c0d8", w: 7, sharp: 1 }); g.restore(); } dot(g, 40, 0, 11, BK); dot(g, 40, 0, 5, "#e8ecf6"); g.restore(); };
// volume retangular do quadro sob o avental
const volume = (g, T, o, p) => { const u = 1 + (p.arf || 0) * .02, P = (x, y) => T(x * u + o * .6, y); shape(g, [P(-43, -116), P(41, -118), P(43, 6), P(-42, 8)], { fill: "#fffdfd", w: 6, line: "#a49dbb", sharp: 1 }); shape(g, [P(28, -108), P(41, -118), P(43, 6), P(29, -4)], { fill: "rgba(110,95,160,.28)", w: 0, sharp: 1 }); shape(g, [P(-42, 8), P(43, 6), P(29, -5), P(-31, -4)], { fill: "rgba(110,95,160,.2)", w: 0, sharp: 1 });
  for (const [a, b] of [[[-43, -116], [-58, -134]], [[41, -118], [56, -134]], [[-42, 8], [-56, 22]], [[43, 6], [56, 18]], [[-43, -50], [-62, -44]], [[43, -56], [62, -50]]]) line(g, [P(...a), P(...b)], 5, "#a49dbb"); for (const y of [-96, -60, -24]) dot(g, ...P(-4, y), 6, "#6d6688"); };
const L = K.CAST.ladrao, Fu = K.CAST.funcionario, Gu = K.CAST.guarda;
// de costas: cabelo cobrindo a nuca inteira, com orelhas
const LC = { ...L, under: (g, hy) => { for (const d of [-1, 1]) shape(g, oval(d * 104, hy + 14, 17, 24, 12), { fill: "#fdf7f2", w: 9 }); }, over: (g, hy) => { shape(g, oval(0, hy - 2, 104, 101, 22), { fill: "#3a2a2c", w: 13 }); for (const x of [-46, 0, 46]) line(g, [[x * .7, hy - 70], [x * 1.1, hy - 10], [x, hy + 38]], 5, "rgba(255,220,200,.16)"); } };
const poeira = (g, x, y, f, t0) => { const t = (f - t0) / 26; if (t <= 0 || t >= 1) return; for (let i = 0; i < 9; i++) { g.globalAlpha = .5 * (1 - t); dot(g, x + hs(i + t0) * 380, y + t * (60 + hs(i * 3) * 150) * (1 + t), 3 + hs(i * 7) * 5, "#cfd6f2"); } g.globalAlpha = 1; };
const chaoSombra = (g, x, y, w, a = .4) => { g.save(); g.globalAlpha = a; dot(g, x, y, w, "#0e0b28", w * .13); g.restore(); };

// =============== B1 ===============
function B1(g, f, F) {
  const br = C.breathe(F, 5), out = ss(-16, 34, f), clo = ss(78, 134, f), cam = { x: br.x + lerp(66, -14, out) + lerp(0, 2, clo) + lerp(0, -4, ss(130, 180, f)), y: br.y + lerp(-20, 0, out) - 92 * clo, z: lerp(.74, .02, out) + .05 * ss(30, 78, f) * (1 - clo) + .41 * clo + .035 * ss(128, 182, f), r: br.r };
  const p1 = pulse(57, 63, 65, 70, f), p2 = pulse(70, 76, 78, 85, f), push = p1 + p2, bud = push * 5;
  // passos: a sombra cresce a cada degrau
  const st = keys(f, [[84, 0], [180, 6]]), stp = Math.floor(st) + ss(.15, .85, st % 1), sa = ss(80, 104, f) * .8, sS = lerp(.95, 1.5, stp / 6), sx = lerp(20, 268, stp / 6), sy = lerp(640, 985, stp / 6);
  const esc = ss(96, 172, f), A = { x: 604, y: FL - 279, s: 1.7 };
  plane(g, cam, WD, (g) => {
    wall(g); leaf(g, 0, bud); line(g, [[DX0 + 8, DY1 + 2], [DX1 - 4, DY1 + 2]], 9, "#ffdf9c", false); glow(g, 540, DY1 + 6, 240, "#ffc873", .5 - .2 * esc);
    glow(g, 60, 430, 640, "#ffad5c", .62 * (1 - .35 * esc)); corr(g);
    sombra(g, sx, sy, sS, sa, Math.sin(st * Math.PI)); poeira(g, 350, DY0 + 10, f, 60); poeira(g, 340, DY0 + 10, f, 73); lampiao(g, 40, 330, .7); });
  plane(g, cam, 1, (g) => { chao(g); escada(g); g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .34; shape(g, [[DX0 + 20, 1310], [DX1 - 10, 1310], [DX1 + 100, 1480], [DX0 - 100, 1480]], { fill: grad(g, 1310, 1480, [[0, "#ffc27a"], [1, "#000000"]]), w: 0, sharp: 1 }); g.restore(); chaoSombra(g, A.x, FL + 6, 190); });
  // raio de luz que passa pelo furo
  const h1 = rel(cam, WD, ...HOLE), h2 = rel(cam, WD, HOLE[0] - 14 + bud, 985), noFuro = 1 - ss(33, 39, f);
  const tw = Math.sin(f * .26) * (1 - ss(28, 34, f)), hOn = [(h1[0] + 34 - A.x) / A.s, (h1[1] + 2 - A.y) / A.s], hPu = [(h2[0] + 38 - A.x) / A.s, (h2[1] - A.y) / A.s], gu = Math.sin(cl((f - 146) / 14) * Math.PI);
  const hL = keys(f, [[30, hOn], [42, [-104, -84]], [52, [-100, -88]], [60, hPu], [80, hPu], [98, [-86, -40]], [120, [-40, -46]]]);
  const worry = ex({ lid: .95, browY: .5, browT: -.6, smile: -.22 }), st1 = { ...A, F, seed: 1.7, front: 1, noBlink: f > 92 && f < 170, f: keys(f, [[0, -.5], [84, -.5], [112, -.62], [150, -.5]]), lean: keys(f, [[0, -.04], [30, -.05], [42, .02], [54, 0]]) - push * .10 + .035 * ss(100, 130, f), ht: keys(f, [[30, -.03], [46, -.08], [58, 0], [96, 0], [124, .05], [180, .03]]) + push * .03, nod: keys(f, [[0, .25], [36, .3], [44, .55], [56, .1], [90, .1], [116, -.25]]) + push * .2 + gu * .12, y: A.y + push * 5,
    fL: [-46 - push * 6, 150], fR: [40 + push * 10, 150], hL, hR: keys(f, [[0, [66, -34]], [84, [70, -30]], [118, [52, -10]]]), bL: keys(f, [[84, -1], [112, 1]]), bR: -1, sway: -push * .5 + Math.sin(f * .09) * .1, key: lerp(-.8, .7, 0) * 1, keyA: .22 + .2 * esc, deco: volume, arf: Math.sin(f * .12) * ss(100, 130, f),
    look: keys(f, [[0, [-.7, .5]], [34, [-.75, .55]], [42, [-.75, .8]], [54, [-.8, .7]], [60, [-.8, 0]], [86, [-.75, .1]], [93, [-1, -.45]], [128, [-1, -.35]], [134, [-.1, .1]], [146, [-.1, .1]], [152, [-1, -.25]]]),
    ex: keys(f, [[0, ex({ lid: .72, smile: .15 })], [34, EX.calm], [46, EX.think], [58, EX.serious], [84, EX.calm], [98, ex({ lid: .95, browY: .3, browT: -.1, smile: .05 })], [138, worry], [180, ex({ browY: .75 }, worry)]]),
    propL: (g, x, y) => macaneta(g, x - 22, y - 3, tw * .5 + .15 * (1 - noFuro)), propR: (g, x, y) => chave(g, x, y, -1.15 + Math.sin(f * .07) * .05) };
  plane(g, cam, 1, (g) => { if (f > 40) beam(g, h1[0], h1[1], h1[0] - 150, h1[1] + 330, 9, 64, "#ffe0a0", .5 * ss(38, 50, f) * (1 - .5 * esc)); lit(g, (g) => actor(g, L, st1), { mul: mc("#cdd0ee", "#a9a8da", esc), rim: mc("#ffd59a", "#e0b48c", esc), rx: -8, ry: -5 }); });
  // a sombra encosta nele
  if (esc > 0) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = hgrad(g, 0, lerp(200, 900, esc), [[0, `rgba(16,12,46,${.42 * esc})`], [1, "rgba(16,12,46,0)"]]); g.fillRect(0, 0, W, H); g.restore(); }
  C.motes(g, F, 14, "#ffe0ae", .3);
  dof(g, 8, (g) => plane(g, cam, .52, (g) => { if (cam.z < .44) { shape(g, [[1010, 2300], [1010, -500], [1500, -500], [1500, 2300]], { fill: "#14122e", w: 0, sharp: 1 }); line(g, [[-300, 1500], [1500, 1760]], 60, "#14122e", false); } }), 1 - ss(84, 104, f));
  if (f < 12) flat(g, "#efeaf3", f < 2 ? 1 : 1 - ss(1, 11, f));
}

// =============== B2 ===============
const pisada = (p, t, N) => { const q = (t + p) / 2, n = Math.floor(q), fr = q - n, a = 2 * n - p, P = (j) => { const i = N - j; return i >= 0 ? [ST0 - RUN * (i + .5), FL - RISE * (i + 1) - 10] : [ST0 + RUN * (-i - .5), FL]; }, u = ss(.42, 1, fr), A = P(a), B = P(a + 2); return [lerp(A[0], B[0], u), lerp(A[1], B[1], ss(.3, 1, u)) - Math.sin(u * Math.PI) * 26]; };
function B2(g, f, F) {
  const br = C.breathe(F, 5), go = ss(90, 122, f), cam = { x: br.x + keys(f, [[-4, -128], [40, -30], [84, -26], [100, 0], [120, 0]]), y: br.y - 60 * go, z: .02 + .06 * ss(0, 66, f) + .40 * go ** 1.3, r: br.r };
  const op = ss(76, 101, f), L0 = ss(74, 98, f), LU = ss(96, 119, f);
  const N = 2, T = 3.7, t = f < 37 ? T * (1 - (1 - cl((f + 2) / 39)) ** 1.35) : T, bx = lerp(ST0 - RUN * 2.5, 188, t / T), aS = 1.72;
  const fy = (() => { const i = lerp(N, -1, cl(t / 3)); return FL - RISE * (i + 1); })(), desc = 1 - ss(2.4, 3.7, t), B = { x: bx, y: fy - 150 * aS + 4 + Math.abs(Math.sin(t * Math.PI)) * 6 * desc, s: aS };
  const hw = rel(cam, WD, ...HOLE), turn = keys(f, [[62, -1.12], [76, -.58], [84, -.58], [92, -.5]]), inn = ss(48, 60, f) * (1 - ss(80, 90, f)), tw = Math.sin(t * Math.PI);
  // o alicate gira em volta do furo; a mão acompanha
  const tip = 92, wH = [hw[0] - Math.cos(turn) * tip, hw[1] - Math.sin(turn) * tip], hR = mix([72, -2 + tw * 5], loc(wH, B), inn), pr = lerp(1.25, turn, inn);
  plane(g, cam, 5, fora); plane(g, cam, WD, (g) => {
    g.save(); g.beginPath(); g.rect(DX0 - 2, DY0 - 4, DX1 - DX0 + 4, DY1 - DY0 + 10); g.clip(); if (op < 1) { g.fillStyle = `rgba(255,239,194,${1 - op})`; g.fillRect(DX0, DY0, 420, 920); } shape(g, [[DX0 - 20, DY1 + 8], [DX0 + 20, DY1 - 50], [DX1 - 20, DY1 - 50], [DX1 + 20, DY1 + 8]], { fill: "#ffe3a6", w: 6, sharp: 1 }); leaf(g, op, 0, op * .8); g.restore();
    wall(g); box(g, DX0, DY0, 420, DY1 - DY0, { w: 9 }); if (op < .05) { line(g, [[DX0 + 8, DY1 + 2], [DX1 - 4, DY1 + 2]], 9, "#ffdf9c", false); glow(g, 540, DY1 + 6, 240, "#ffc873", .5); }
    glow(g, 60, 430, 640, "#ffad5c", .62 * (1 - .4 * L0)); corr(g); sombra(g, B.x + 70, B.y - 60, 1.95, .5 * (1 - ss(12, 34, f)), tw); lampiao(g, 40, 330, .7);
    g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .5 * L0; g.fillStyle = hgrad(g, -200, 1280, [[0, "rgba(255,190,110,0)"], [.38, "#d08a4a"], [.68, "#d08a4a"], [1, "rgba(255,190,110,0)"]]); g.beginPath(); g.rect(-400, -300, 1900, 1612); g.rect(DX0, DY0, 420, DY1 - DY0 + 4); g.fill("evenodd"); g.restore(); });
  plane(g, cam, 1, (g) => { chao(g); escada(g); const e = lerp(DX0 + 20, DX0 - 330, op), d = lerp(DX0 + 40, DX1 + 240, op); g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .3 + .6 * L0; shape(g, [[DX0, 1312], [DX1, 1312], [lerp(DX1 + 60, d + 60, op), lerp(1480, 2250, op)], [lerp(DX0 - 60, e, op), lerp(1480, 2250, op)]], { fill: grad(g, 1310, lerp(1480, 2250, op), [[0, "#f5bd6e"], [.45, "#a06038"], [1, "#000000"]]), w: 0, sharp: 1 }); g.restore(); });
  // ladrão: esconde a maçaneta nas costas, depois sai
  const w = ss(94, 119, f), s = lerp(1.7, 1.16, w), x = lerp(828, 552, ss(93, 112, f)), ft = lerp(FL, 1296, w), ph = (f - 94) / 17, wk = pulse(93, 97, 130, 140, f), k = C.walk(ph, 40), lb = (q) => 150 - Math.max(0, Math.sin(q * C.TAU)) * 22, ny = pulse(83, 89, 91, 97, f), bk = ss(103, 108, f);
  const st = { x, y: ft - 164 * s + k.bob * wk + ny * 3, s, F, seed: 1.7, f: keys(f, [[0, -.5], [60, -.46], [96, -.6], [106, -.75]]), lean: keys(f, [[0, .05], [40, .02], [92, .0], [104, -.03]]) - ny * .07, ht: ny * -.14 + keys(f, [[0, .04], [50, -.02]]), nod: keys(f, [[0, -.05], [46, .1]]) + ny * .95, noBlink: f > 82 && f < 92,
    hR: keys(f, [[1, [84, -44]], [15, [34, -30]], [92, [34, -30]], [104, [60, -8 + k.swing * 6]]]), hL: keys(f, [[0, [-40, -46]], [92, [-40, -46]], [106, [-52, -40]]]), bL: 1, bR: -1, propR: (g, a, b) => macaneta(g, a, b, 1), deco: volume, sway: ny * .4 + k.swing * .3 * wk,
    fL: mix([-34, 150], [k.fL[0], k.fL[1]], wk), fR: mix([36, 150], [k.fR[0], k.fR[1]], wk), key: -.8, keyA: .24 * (1 - .6 * L0), look: keys(f, [[0, [-1, -.35]], [12, [-1, -.2]], [38, [-.9, 0]], [46, [-.9, .3]], [76, [-.95, .3]], [84, [-1, -.05]], [100, [-.8, .1]]]),
    ex: keys(f, [[0, ex({ lid: .95, browY: .6, browT: -.55, smile: -.22 })], [24, ex({ lid: .95, browY: .5, browT: -.5, smile: .1 })], [66, ex({ lid: .95, browY: .4, browT: -.4, smile: .1 })], [84, ex({ lid: .8, browY: .5, browT: -.25, smile: .6 })], [94, ex({ lid: .66, browY: .45, browT: 0, smile: .8, side: .3 })]]) };
  const am = mc("#b4b6e0", "#fff0d4", L0), rim = mc("#d8c0a8", "#fff0bc", L0), thief = (g) => { chaoSombra(g, x + 20 * L0, ft + 4, 150 * s / 1.7, .4 * (1 - LU)); g.save(); g.globalAlpha = 1; lit(g, (g) => bk < 1 && actor(g, L, st), { mul: am, rim, rx: -10, ry: -5 }); g.restore(); if (bk > 0) { g.save(); g.globalAlpha = bk; lit(g, (g) => actor(g, LC, { ...st, f: 0, back: 1, deco: undefined, fL: [-26, lb(ph)], fR: [26, lb(ph + .5)], hR: [62, -14], hL: [-62, -14], propR: null }), { mul: am, rim, rx: -10, ry: -5 }); g.restore(); } };
  // funcionário
  const LF = loc(pisada(0, t, N), B), RF = loc(pisada(1, t, N), B), sl = ss(36, 44, f), fk = (q, ox) => { const p = [q[0], q[1] - 14 + 14]; return mix(p, [ox, 150], sl); };
  const so = { ...B, F, seed: 4.2, f: keys(f, [[0, .42], [30, .5], [44, .55], [84, .55], [96, .4]]), lean: keys(f, [[0, .04], [38, .0], [50, .05], [62, .09], [84, .07], [94, -.02]]) + Math.sin(cl((f - 64) / 12) * Math.PI) * .03, ht: keys(f, [[0, .02], [26, .05], [38, -.05], [50, .05], [84, .04], [96, -.05]]) + tw * .01 * desc, nod: keys(f, [[0, .2], [24, -.05], [40, -.05], [54, .35], [80, .3], [90, -.1]]) + .5 * pulse(92, 96, 97, 103, f),
    fL: fk(LF, -36), fR: fk(RF, 40), hR, bR: lerp(-1, 1, inn), hL: keys(f, [[0, [-84, -12]], [84, [-80, -10]], [95, [-66, -150]], [112, [-70, -148]]]), bL: 1, sway: -tw * .25 * desc + .2 * pulse(62, 68, 76, 84, f), key: keys(f, [[70, -.5], [95, .9]]), keyA: .22,
    look: keys(f, [[0, [.6, .7]], [14, [.95, .05]], [36, [.95, 0]], [43, [.7, .6]], [80, [.75, .55]], [88, [.95, 0]]]), talk: pulse(26, 29, 36, 40, f) * .8, ex: keys(f, [[0, ex({ lid: .75, smile: .1 })], [18, ex({ lid: .9, browY: .5, smile: .3 })], [32, ex({ lid: .72, browY: .55, browT: -.2, smile: .9 })], [50, ex({ lid: .7, browY: .1, browT: .1, smile: .5 })], [84, ex({ lid: .7, browY: .55, browT: -.2, smile: 1, open: .16 })]]),
    propR: (g, x, y) => alicate(g, x, y, pr + (1 - inn) * tw * .06, lerp(.12, .34, inn * (1 - ss(58, 62, f))) + .06) };
  plane(g, cam, 1, (g) => { if (w > .3) thief(g); chaoSombra(g, B.x, fy + 6, 180, .4 * ss(2, 3.4, t)); lit(g, (g) => actor(g, Fu, so), { mul: am, rim: mc("#ffc98a", "#fff0bc", L0), rx: lerp(-7, 11, L0), ry: -5 }); if (w <= .3) thief(g); });
  // a manhã entra
  const dc = rel(cam, WD, 540, 800), z = 1 / (1 - cam.z), sx = 540 + (dc[0] - 540 - cam.x) * z, sy = 960 + (dc[1] - 960 - cam.y) * z; if (L0 > 0) { glow(g, sx, sy, 900, "#ffd58a", .5 * L0); for (let i = 0; i < 3; i++) beam(g, sx - 60 + i * 60, sy - 160, sx - 520 + i * 520, 1900, 60, 170, "#ffe3a2", .2 * L0 * (1 - ss(90, 103, f))); glow(g, sx, sy, 700 + 900 * LU, "#fff0c4", .95 * LU, "source-over"); }
  C.motes(g, F, 20, "#ffe9b8", .3 + .4 * L0);
  dof(g, 8, (g) => plane(g, cam, .52, (g) => { if (cam.z < .4) { shape(g, [[1010, 2300], [1010, -500], [1700, -500], [1700, 2300]], { fill: "#14122e", w: 0, sharp: 1 }); line(g, [[-500, 1500], [1500, 1760]], 60, "#14122e", false); } }), 1 - ss(88, 102, f));
  if (f > 108) flat(g, "#ffefc2", f >= n2 ? 1 : ss(108, n2, f));
}
const n2 = 118;

// =============== B3 ===============
const boina = (g, hy, p) => { const f = p.f * 14; shape(g, [[-102, hy - 14], [-98, hy - 64], [-60, hy - 92], [60, hy - 92], [98, hy - 60], [102, hy - 14], [84, hy - 42], [30 + f, hy - 52], [-30 + f, hy - 52], [-84, hy - 40]], { fill: "#8a5a3a", w: 7 }); shape(g, [[-104, hy - 62], [-126, hy - 100], [-70, hy - 136], [20, hy - 136], [94, hy - 112], [106, hy - 66], [40, hy - 58], [-40, hy - 56]], { fill: "#2f7f86", w: 12, sh: [-12, -6] }); line(g, [[-14, hy - 136], [-10, hy - 158]], 12); };
const pintorK = { coat: "#e3a94c", coatD: "#b77d30", vest: "#e3a94c", shirt: "#fff8ea", tie: "bow", tieC: "#2f7f86", hat: "none", stache: 1, over: boina, w: .96 };
const pav = (g) => { g.fillStyle = grad(g, 1300, 1920, [[0, "#c08a55"], [.4, "#a06a40"], [1, "#5a3530"]]); g.fillRect(-1500, 1362, 4100, 1600); line(g, [[-1500, 1364], [2600, 1364]], 9, BK, false); const Y = [1364, 1408, 1472, 1562, 1690, 1880, 2150]; for (let r = 0; r < 6; r++) { line(g, [[-1500, Y[r + 1]], [2600, Y[r + 1]]], 5, "rgba(70,30,30,.35)", false); for (let i = -16; i < 17; i++) { const k = (y) => 540 + (i + (r & 1) * .5) * 150 * (.7 + (y - 1364) / 420); line(g, [[k(Y[r]), Y[r]], [k(Y[r + 1]), Y[r + 1]]], 4, "rgba(70,30,30,.32)", false); } } };
const cavalete = (g, x, y, F) => { for (const d of [-1, 1]) { line(g, [[x, y - 480], [x + d * 96, y]], 23, BK, false); line(g, [[x, y - 480], [x + d * 96, y]], 11, "#b98046", false); } box(g, x - 112, y - 196, 224, 24, { fill: "#a8683f", w: 8, r: 5 });
  box(g, x - 100, y - 448, 200, 250, { fill: "#fbf3df", w: 11, r: 4 }); // pintou exatamente o que viu: moldura marcada e dois ganchos
  g.save(); g.beginPath(); g.rect(x - 95, y - 443, 190, 240); g.clip(); g.fillStyle = "#c4605c"; shape(g, [[x - 86, y - 430], [x + 84, y - 436], [x + 88, y - 216], [x - 84, y - 212]], { fill: "#c25f5b", w: 0 }); box(g, x - 48, y - 404, 96, 150, { fill: "#d98a7c", w: 5, line: "#7d2f3e" }); for (const d of [-22, 22]) { line(g, [[x + d, y - 388], [x + d, y - 376], [x + d + 7, y - 372]], 6); } g.restore(); };
const poste = (g, x) => { shape(g, oval(x, 1392, 46, 13), { fill: "#c98a34", w: 8 }); line(g, [[x, 1386], [x, 1130]], 24, BK, false); line(g, [[x, 1386], [x, 1130]], 11, "#e0ab4a", false); dot(g, x, 1118, 23, BK); dot(g, x, 1118, 14, "#f6c453"); dot(g, x - 4, 1113, 4, "#fff3c8"); };
function B3(g, f, F) {
  const br = C.breathe(F, 5), cam = { x: br.x + keys(f, [[0, -40], [56, 26], [84, 4], [120, -4]]), y: br.y + lerp(6, -16, ss(40, 110, f)), z: .0 + .05 * ss(48, 116, f), r: br.r }, luz = ss(40, 92, f);
  plane(g, cam, 1.7, (g) => { K.parede(g, { y1: 1180 }); box(g, -1500, 96, 4100, 26, { fill: K.COR.ouro, w: 7 }); g.fillStyle = "rgba(40,8,40,.24)"; g.fillRect(-1500, 126, 4100, 20); g.fillStyle = "rgba(60,12,40,.34)"; g.fillRect(-1500, -900, 4100, 992);
    for (const [x, y, w, h, t] of [[60, 560, 250, 350, 0], [1020, 560, 250, 350, 1], [-330, 520, 330, 430, 2], [1410, 520, 330, 430, 0]]) { for (const d of [-1, 1]) line(g, [[x, 122], [x + d * w * .3, y - h / 2 - 24]], 5, "rgba(35,12,30,.75)"); K.quadro(g, x, y, w, h, t); } K.vazio(g, 540, 560, 520);
    // sol da claraboia caminha até o espaço vazio
    const x = lerp(-60, 540, luz); g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .42; shape(g, [[x - 40, -300], [x + 400, -300], [x + 250, 940], [x - 250, 940]], { fill: grad(g, -300, 940, [[0, "#b06a30"], [.8, "#8a4c28"], [1, "rgba(110,60,30,0)"]]), w: 0, sharp: 1 }); g.restore(); glow(g, x, 560, 520, "#ffcf86", .3 + .12 * luz); });
  plane(g, cam, 1.15, (g) => { pav(g); g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .3; const x = lerp(100, 560, luz); shape(g, [[x - 220, 1372], [x + 220, 1372], [x + 420, 1800], [x - 330, 1800]], { fill: grad(g, 1372, 1800, [[0, "#e8a55c"], [1, "#000000"]]), w: 0, sharp: 1 }); g.restore();
    const cd = (a, b) => { line(g, [[a, 1136], [(a + b) / 2, 1212], [b, 1136]], 24); line(g, [[a, 1136], [(a + b) / 2, 1212], [b, 1136]], 12, "#d43f4b"); }; cd(-160, 270); cd(270, 700); cd(700, 1130); cd(1130, 1560); for (const x of [-160, 270, 700, 1130]) poste(g, x); });
  // pintor
  const cz = Math.sin(f * .42) * pulse(26, 38, 100, 112, f), P = { x: 186, y: 1386 - 164 * 1.38, s: 1.38 }, sP = ss(22, 34, f);
  plane(g, cam, 1, (g) => { chaoSombra(g, 385, 1388, 130, .3); cavalete(g, 385, 1384, F); chaoSombra(g, P.x, 1390, 150, .35);
    lit(g, (g) => actor(g, pintorK, { ...P, F, seed: 3.1, front: 1, f: keys(f, [[0, .5], [92, .5], [106, .62]]), lean: keys(f, [[0, .02], [36, -.03], [100, -.02]]), ht: keys(f, [[0, .05], [36, -.09], [96, -.09], [110, .03]]) + cz * .008, nod: keys(f, [[0, .2], [24, .1], [36, -.55], [66, -.5], [72, .25], [84, .25], [92, -.45], [104, -.05]]), look: keys(f, [[0, [.8, .6]], [18, [.85, -.6]], [62, [.85, -.6]], [68, [.8, .7]], [82, [.8, .7]], [89, [.85, -.6]], [97, [.85, -.6]], [104, [1, .05]]]), ex: keys(f, [[0, EX.calm], [36, EX.think], [104, ex({ lid: .85, browY: .5, smile: -.1 }, EX.think)]]),
      hL: [-52, -44 + wob(F, 2) * 2], bL: 1, hR: mix([96, -74], [97 + cz * 4, -246 + cz * 5], sP), bR: 1, key: .7, keyA: .2, sway: cz * .1, propL: (g, x, y) => { shape(g, oval(x - 6, y + 8, 58, 36, 14, -.15), { fill: "#a8683f", w: 8 }); [["#d43f4b", -34, 2], ["#f6c453", -12, -10], ["#2f7f86", 16, -10], ["#fff8ea", 34, 6]].forEach(([c, a, b]) => dot(g, x + a - 6, y + b + 10, 8, c, 6)); }, propR: (g, x, y) => { const a = lerp(.2, -2.05, sP) + cz * .1; g.save(); g.translate(x, y); g.rotate(a); line(g, [[-52, 0], [50, 0]], 13, BK, false); line(g, [[-52, 0], [30, 0]], 5, "#e0ab4a", false); shape(g, [[34, -8], [62, 0], [34, 8]], { fill: "#d43f4b", w: 5 }); g.restore(); } }), { mul: "#f2dcd6", rim: "#ffe2a8", rx: 7, ry: -7 }); });
  // guarda
  const gS = 1.7, X = (f) => f < 54 ? 80 + 826 * (1 - (1 - cl(f / 54)) ** 1.22) : lerp(906, 812, (ss(59, 70, f) + ss(71, 83, f)) / 2), x = X(f), per = 4 * 62 * gS, mv = 1 - ss(46, 55, f), ph = (X(Math.min(f, 54)) - 80) / per + .1, w = C.walk(ph, 62 * lerp(.55, 1, mv)), r1 = pulse(59, 63, 66, 71, f), r2 = pulse(71, 75, 78, 84, f), sh = pulse(92, 98, 104, 112, f);
  const pA = 906, pM = (a, b, q) => (lerp(pA - 34 * gS, 812 - 34 * gS, ss(a, b, f)) - x) / gS, fA = [mix(w.fL, [pM(59, 71, 0), 150 - r1 * 20], 1 - mv), mix(w.fR, [pM(71, 83, 0) + 72, 150 - r2 * 20], 1 - mv)];
  plane(g, cam, .94, (g) => { chaoSombra(g, x, 1400, 180, .4); lit(g, (g) => actor(g, Gu, { x, y: 1396 - 164 * gS + w.bob * mv + sh * -6, s: gS, F, seed: .8, f: keys(f, [[0, .6], [58, .6], [72, .1], [86, -.42], [106, -.4], [114, -.5]]), lean: .035 * mv - .04 * ss(80, 92, f) + .03 * r1 + .02 * r2, ht: keys(f, [[0, .0], [50, .02], [84, .06], [94, .07], [100, -.09], [112, .02]]) + w.swing * .012 * mv, nod: keys(f, [[0, 0], [80, 0], [90, -.65], [100, -.3], [112, .05]]), fL: fA[0], fR: fA[1],
      hL: mix(mix([-84 - w.swing * 26, -4], [-84, 0], 1 - mv), [-134, -92], sh), hR: mix(mix([84 - w.swing * 26, -4], [84, 0], 1 - mv), [134, -92], sh), bL: lerp(1, -1, sh), bR: lerp(-1, 1, sh), sway: -w.swing * .2 * mv, hatLift: sh * .06, hatDrop: 22, key: -.8, keyA: .22,
      look: keys(f, [[0, [.8, .1]], [44, [.8, .1]], [50, [-.9, -.15]], [64, [-.95, -.2]], [80, [-.9, -.3]], [90, [-.8, -.7]], [103, [-.8, -.65]], [110, [-1, .1]]]), ex: keys(f, [[0, ex({ lid: .62, smile: .35, browY: .1 })], [46, ex({ lid: .62, smile: .35, browY: .1 })], [58, ex({ lid: .85, browY: .5, smile: 0 })], [88, EX.think], [99, ex({ lid: .5, browY: .75, smile: -.35 })], [114, ex({ lid: .6, browY: .3, smile: .1 })]]) }), { mul: "#f0dce0", rim: "#ffe2a8", rx: -8, ry: -7 }); });
  beam(g, lerp(120, 560, luz) - cam.x, -80, lerp(40, 520, luz) - cam.x, 1500, 150, 330, "#ffdf9c", .2); C.motes(g, F, 20, "#ffe9b8", .45);
  dof(g, 8, (g) => plane(g, cam, .55, (g) => { box(g, 560, 1660, 900, 90, { fill: "#6b1f33", w: 12, r: 36 }); box(g, 620, 1740, 60, 400, { fill: "#4a2a26", w: 10 }); shape(g, [[-500, 2300], [-500, -400], [-70, -400], [-40, 2300]], { fill: "#3a1a30", w: 0, sharp: 1 }); }));
  if (f < 11) flat(g, "#ffefc2", f < 2 ? 1 : 1 - ss(1, 11, f));
}
export const shots = [{ a: 480, b: 660, draw: B1 }, { a: 660, b: 780, draw: B2 }, { a: 780, b: 900, draw: B3 }];
