// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: torre2k/torre_b.js
// torre_b.js: B1 carimbo falso (300-390), B2 reunião secreta (390-520), B3 entrada no olho (520-640)
import * as C from "./cine_misto.js";
const { W, H, BK, PAL, EX, CAST, TAU, cl, lerp, ss, keys, mix, settle, wob, hs, plane, lit, glow, beam, breathe, cached, shape, line, dot, oval, box, grad, hgrad, text, actor, tower, project } = C;

// desfoque com sobra em volta do quadro (sem borda escura nas laterais)
const BM = 8, BF = {}; const dofE = (g, k, fn) => { const w = Math.ceil(W / k) + BM * 2, h = Math.ceil(H / k) + BM * 2, a = BF[k + "a"] ||= C.canvas(w, h), b = BF[k + "b"] ||= C.canvas(w, h), q = a.getContext("2d"), r = b.getContext("2d"), m = g.getTransform(); q.setTransform(1, 0, 0, 1, 0, 0); q.globalAlpha = 1; q.clearRect(0, 0, w, h); q.setTransform(m.a / k, m.b / k, m.c / k, m.d / k, m.e / k + BM, m.f / k + BM); fn(q); r.setTransform(1, 0, 0, 1, 0, 0); r.clearRect(0, 0, w, h); r.filter = "blur(1.3px)"; r.drawImage(a, 0, 0); r.filter = "none"; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.imageSmoothingQuality = "high"; g.drawImage(b, -BM * k, -BM * k, w * k, h * k); g.restore(); };
const flat = (g, col, a) => { if (a <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = cl(a); g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); };
// braço do kit (mesma conta), para desenhar por cima da mesa ou saber o ângulo da mão. Coordenadas do ator, sem inclinação.
const elbow = (S, T, bend, a = 74) => { const dx = T[0] - S[0], dy = T[1] - S[1], d = Math.hypot(dx, dy) || 1, q = Math.min(d, 2 * a * .998), h = Math.sqrt(Math.max(0, a * a - q * q / 4)) * bend; return [S[0] + dx / d * q / 2 - dy / d * h, S[1] + dy / d * q / 2 + dx / d * h]; };
const armOver = (g, K, P, S, T, bend, pose, side) => { const e = elbow(S, T, bend), a = Math.atan2(T[1] - e[1], T[0] - e[0]), c = Math.cos(a), n = Math.sin(a), b = (d, o) => [T[0] - c * d - n * o, T[1] - n * d + c * o]; g.save(); g.translate(P.x, P.y); g.scale(P.s, P.s); line(g, [S, e, T], 31, BK); line(g, [S, e, b(24, 0)], 19, K.coat); line(g, [b(25, 9), b(25, -9)], 8, K.shirt); C.hand(g, T[0], T[1], 23, pose, a, side); g.restore(); };
// ================= B1: tampo da mesa em perspectiva real =================
// câmera sobre a mesa: (u,v) = tampo, z = altura. a = inclinação (90° = de cima)
const TA = 1.13, TF = 1900, CA = Math.cos(TA), SA = Math.sin(TA), CY = 800;
const TP = (c, u, v, z = 0) => { const dv = v - c.v, dz = z - c.h, d = -dv * CA - dz * SA, up = -dv * SA + dz * CA, k = TF / d; return [540 + (u - c.u) * k, CY - up * k, k]; };
const TV = (c, sy) => { const t = (CY - sy) / TF; return c.v + c.h * (t * SA + CA) / (t * CA - SA); };
const TX = -420, TY = -900, TW = 1940, TH = 3000, TS = 1.35;
const DOC = { u: 470, v: 760, r: -.035 }, MK = { u: 492, v: 836, r: -.13 };
function warp(g, tex, c) { for (let y = -60; y < H + 60; y += 3) { const v0 = TV(c, y), v1 = TV(c, y + 3), [x0, , k] = TP(c, TX, v0); g.drawImage(tex, 0, (v0 - TY) * TS, TW * TS, Math.max(.5, (v1 - v0) * TS), x0, y, TW * k, 3.8); } }
const txLines = (g, x, y, w, n, dy, seed, a = .5) => { for (let i = 0; i < n; i++) line(g, [[x, y + i * dy], [x + w * (i === n - 1 ? .55 : .9 + .1 * hs(seed + i)), y + i * dy]], 7, `rgba(70,50,70,${a})`); };
const emblem = (g, x, y, s, col) => { g.save(); g.translate(x, y); g.scale(s, s); line(g, [[-34, 50], [-14, 4], [-5, -30], [0, -62], [5, -30], [14, 4], [34, 50]], 8, col); line(g, [[-22, 18], [22, 18]], 8, col); line(g, [[-11, -8], [11, -8]], 6, col); line(g, [[-20, 50], [-12, 34], [0, 28], [12, 34], [20, 50]], 6, col); g.restore(); };
function deskTex(g, marked) {
  g.scale(TS, TS); g.translate(-TX, -TY); g.fillStyle = "#7d4632"; g.fillRect(TX, TY, TW, TH);
  for (let i = 0; i < 9; i++) { const x = TX + i * 230; g.fillStyle = ["#83492f", "#774130", "#8b5035"][i % 3]; g.fillRect(x, TY, 230, TH); for (let k = 0; k < 7; k++) { const q = x + 20 + hs(i * 9 + k) * 190, y = TY + hs(i * 7 + k * 3) * 2600; line(g, [[q, y], [q + 8, y + 160], [q - 4, y + 330]], 4, "rgba(60,24,30,.28)"); } line(g, [[x, TY], [x, TY + TH]], 7, "#4b2529"); }
  // risque-rabisque de couro
  g.fillStyle = "rgba(20,8,30,.35)"; g.fillRect(-52, 216, 1100, 1240); box(g, -80, 190, 1100, 1240, { fill: "#2f5a55", r: 26, w: 10 }); box(g, -56, 214, 1052, 1192, { r: 16, w: 4, line: "#d8a94a" });
  // planta azul da torre
  C.sheet(g, 800, 330, 560, 700, { rot: .2, fill: "#3c5fa8", w: 8, draw: (g) => { for (let i = 1; i < 9; i++) { line(g, [[-280 + i * 62, -344], [-280 + i * 62, 344]], 2, "rgba(255,255,255,.16)"); line(g, [[-274, -350 + i * 78], [274, -350 + i * 78]], 2, "rgba(255,255,255,.16)"); } tower(g, { yaw: .5, dist: 17, h: 1.2, ty: 4.8, fov: 960, cx: 0, cy: 10 }, { front: "#e9f1ff", mid: "#b9cdf2", back: "#7f9cd6", edge: null }); } });
  // papéis espalhados
  C.sheet(g, 60, 500, 480, 640, { rot: -.24, fill: "#e6d4b2", w: 8, draw: (g) => { txLines(g, -190, -230, 380, 9, 44, 4, .35); } });
  C.sheet(g, 150, 1290, 560, 420, { rot: .16, fill: "#ead9b8", w: 8, draw: (g) => { txLines(g, -220, -140, 430, 7, 44, 14, .35); } });
  C.sheet(g, 860, 1340, 460, 320, { rot: -.12, fill: "#d9b487", w: 8, draw: (g) => { line(g, [[-230, -160], [0, 30], [230, -160]], 8, BK, false); dot(g, 0, 28, 36, BK); dot(g, 0, 28, 29, PAL.red); } });
  // documento falso
  C.sheet(g, DOC.u, DOC.v, 660, 860, { rot: DOC.r, fill: "#f8edd2", w: 10, draw: (g) => {
    box(g, -304, -404, 608, 808, { w: 4, line: "#c9a15a", r: 6 }); emblem(g, 0, -322, .95, "#7a4f8c"); text(g, "MINISTÉRIO", 0, -212, 82, "#2b2340"); text(g, "VENDA DA TORRE", 0, -138, 41, "#7a4f8c"); line(g, [[-262, -100], [262, -100]], 6, "#c9a15a");
    txLines(g, -262, -58, 524, 9, 37, 31, .42); line(g, [[-250, 338], [-20, 338]], 5, "#2b2340"); line(g, [[-236, 322], [-206, 284], [-196, 330], [-164, 290], [-150, 326], [-116, 304], [-92, 326], [-40, 310]], 6, "#33447c"); dot(g, 196, 322, 60, BK); dot(g, 196, 322, 52, "#b8323f"); dot(g, 196, 322, 38, "#d43f4b"); emblem(g, 196, 326, .42, "#8c2431"); } });
  if (marked) { g.save(); g.translate(MK.u, MK.v); g.rotate(MK.r); g.globalAlpha = .94; box(g, -232, -66, 464, 132, { r: 14, w: 11, line: "#c8202f", fill: "rgba(248,237,210,.55)" }); box(g, -214, -49, 428, 98, { r: 7, w: 4, line: "#c8202f" }); text(g, "CONFIDENCIAL", 0, 3, 47, "#c8202f"); g.globalAlpha = .5; for (let i = 0; i < 46; i++) dot(g, (hs(i * 3) - .5) * 440, (hs(i * 5) - .5) * 118, 1.4 + hs(i) * 2.6, "#f8edd2"); g.restore(); }
}
const poly = (g, c, P, col, w = 9) => shape(g, P.map((p) => TP(c, ...p)), { fill: col, w, sharp: 1 });
const discZ = (c, u, v, z, r, n = 22) => oval(u, v, r, r, n).map(([a, b]) => TP(c, a, b, z));
function shadow(g, c, P, a) { g.save(); g.globalAlpha *= a; g.fillStyle = "#1c0b26"; C.trace(g, P.map((p) => TP(c, p[0], p[1], 0))); g.fill(); g.restore(); }
// bloco do carimbo: base giratória com altura real
function stampBlock(g, c, u, v, z, r) {
  const co = Math.cos(r), si = Math.sin(r), R = (x, y) => [u + x * co - y * si, v + x * si + y * co], hw = 246, hh = 80, K = [[-hw, -hh], [hw, -hh], [hw, hh], [-hw, hh]].map(([x, y]) => R(x, y));
  const face = (z0, z1, col, top) => { for (let i = 0; i < 4; i++) { const a = K[i], b = K[(i + 1) % 4], q = [[...a, z0], [...b, z0], [...b, z1], [...a, z1]].map((p) => TP(c, ...p)), ar = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]); if (ar > 0) shape(g, q, { fill: col[i % 2], w: 9, sharp: 1 }); } if (top) shape(g, K.map((k) => TP(c, ...k, z1)), { fill: top, w: 10, sharp: 1, inside: (g) => { for (let i = -2; i < 3; i++) line(g, [TP(c, ...R(-hw, i * 30 + 6), z1), TP(c, ...R(0, i * 30 - 4), z1), TP(c, ...R(hw, i * 30 + 8), z1)], 4, "rgba(90,40,30,.3)"); } }); };
  face(z, z + 16, ["#8c2431", "#a82b39"]); face(z + 16, z + 70, ["#9c5a38", "#8a4c33"], "#c98a5c");
}
function bigHand(g, c, u, v, z, el) { // punho segurando a haste + manga até fora do quadro
  const [x, y, k] = TP(c, u, v, z), s = k, E = TP(c, ...el), a = Math.atan2(E[1] - y, E[0] - x), at = (d, o = 0) => [x + Math.cos(a) * d * s - Math.sin(a) * o * s, y + Math.sin(a) * d * s + Math.cos(a) * o * s];
  line(g, [at(66), at(150), E], 150 * s, BK); line(g, [at(118), at(170), E], 124 * s, "#2c3e73"); line(g, [at(124, 42), at(200, 44), [E[0] - Math.sin(a) * 46 * s, E[1] + Math.cos(a) * 46 * s]], 30 * s, "#1f2c57");
  shape(g, [at(50, -58), at(96, -64), at(96, 64), at(50, 58)], { fill: "#fff8ea", w: 10 * s, sharp: 1 }); dot(g, ...at(78, 26), 9 * s, PAL.gold);
  return { x, y, s, a, at };
}
const kitHand = (g, h, d, r, pose, side) => { const [x, y] = h.at(d); line(g, [h.at(d), h.at(62)], 92 * h.s, BK); shape(g, [h.at(54, -56), h.at(96, -64), h.at(96, 64), h.at(54, 56)], { fill: "#fff8ea", w: 10 * h.s, sharp: 1 }); dot(g, ...h.at(78, 26), 9 * h.s, PAL.gold); C.hand(g, x, y, r * h.s, pose, h.a + Math.PI, side); };
function lampB1(g) { // cúpula do abajur, bem perto da lente
  shape(g, [[-260, -260], [330, -300], [420, 60], [300, 150], [-60, 210], [-320, 170]], { fill: "#2f8a72", w: 26, sh: [-60, -40, "rgba(5,20,40,.35)"] }); line(g, [[-300, 176], [-60, 206], [290, 146], [414, 62]], 22, "#ffeab0"); }
const SB = () => cached("b1sh", W, H, () => {});
function shotB1(g, f, F) {
  const br = breathe(F, 5), hit = f >= 38 ? Math.exp(-(f - 38) * .2) * Math.sin((f - 38) * .55) : 0, back = 1 - ss(-7, 23, f);
  const ch = lerp(keys(f, [[0, 1720], [40, 1600], [90, 1270]]) - f * .8, 700, back) + hit * 9, c = { u: lerp(keys(f, [[0, 560], [40, 505], [90, 488]]), 470, back) + br.x, v: lerp(keys(f, [[0, 800], [38, 770], [90, 788]]), 800, back) + br.y + ch * CA / SA, h: ch };
  // abajur balança de leve: a poça de luz e as sombras andam juntas
  const sw = Math.sin(f * .078 - .9) * (1 - .25 * ss(50, 90, f)), SX = .5 - .42 * sw, SY = .36 + .06 * sw;
  // ponto da borda vermelha do carimbo onde a câmera mergulha
  const mk = (x, y) => TP(c, MK.u + x * Math.cos(MK.r) - y * Math.sin(MK.r), MK.v + x * Math.sin(MK.r) + y * Math.cos(MK.r)), P0 = mk(30, 66), dv = cl((f - 66) / 23), zoom = Math.exp(Math.log(70) * dv ** 2.6), go = ss(66, 84, f), rot = br.r + keys(f, [[0, .028], [66, -.018], [89, .1]]);
  const view = () => { g.translate(lerp(P0[0], 540, go), lerp(P0[1], 800, go)); g.rotate(rot); g.scale(zoom, zoom); g.translate(-P0[0], -P0[1]); if (back > 0) { const q = 1 + back * .9; g.translate(540, 800); g.scale(q, q); g.translate(-540, -800); } };
  g.save(); view();
  warp(g, cached(f >= 39 ? "b1m" : "b1", Math.ceil(TW * TS), Math.ceil(TH * TS), (q) => deskTex(q, f >= 39)), c);
  // almofada de tinta
  const PU = 1010, PV = 1010, pr = -1.32, pc = (x, y) => [PU + x * Math.cos(pr) - y * Math.sin(pr), PV + x * Math.sin(pr) + y * Math.cos(pr)];
  shadow(g, c, [pc(-270, -70), pc(270, -70), pc(262, 122), pc(-278, 122)], .35);
  poly(g, c, [[-270, -100], [270, -100], [270, 100], [-270, 100]].map((p) => [...pc(...p), 0]), "#2b2f63"); poly(g, c, [[-270, -100], [270, -100], [270, 100], [-270, 100]].map((p) => [...pc(...p), 24]), "#4a5596"); poly(g, c, [[-240, -74], [240, -74], [240, 74], [-240, 74]].map((p) => [...pc(...p), 24]), "#a02936", 7);
  // xícara com café: anéis de onda no impacto, vapor
  { const u = 6, v = 640; shadow(g, c, oval(u + 30, v + 28, 124, 124), .32); shape(g, discZ(c, u, v, 6, 122), { fill: "#f6ead8", w: 9 }); shape(g, discZ(c, u, v, 6, 100), { w: 4, line: "#d43f4b" }); const Q = [[62, 0, 66], [104, 4, 62], [124, 26, 50], [104, 46, 38], [58, 44, 34]].map(([a, b, z]) => TP(c, u + a, v + b, z)); line(g, Q, 28); line(g, Q, 12, "#fff8ea"); const lo = discZ(c, u, v, 10, 58), up = discZ(c, u, v, 84, 84); shape(g, [...lo.slice(0, 12), ...up.slice(0, 12).reverse()], { fill: "#eadbc8", w: 9, sharp: 1 }); shape(g, up, { fill: "#fff8ea", w: 9 }); shape(g, discZ(c, u, v, 78, 68), { fill: "#5a2f22", w: 5 }); for (let i = 0; i < 2; i++) { const t = (f - 38 - i * 7) / 24; if (t > 0 && t < 1) shape(g, discZ(c, u, v, 78, 8 + 56 * t), { w: 4, line: `rgba(214,150,96,${.7 * (1 - t)})` }); } const [sx, sy, k] = TP(c, u, v, 90); for (let i = 0; i < 3; i++) { const P = []; for (let j = 0; j < 8; j++) P.push([sx + (i - 1) * 32 * k + Math.sin(j * .8 - F * .07 + i * 2) * (6 + j * 3), sy - j * 26 * k]); g.save(); g.globalAlpha = .2; g.filter = "blur(6px)"; line(g, P, 17, "#fff2dc"); g.restore(); } }
  // tinteiro e pena
  { const u = 520, v = 196; shadow(g, c, oval(u + 26, v + 26, 74, 70), .35); const lo = discZ(c, u, v, 0, 66), up = discZ(c, u, v, 70, 60); shape(g, [...lo.slice(0, 12), ...up.slice(0, 12).reverse()], { fill: "#33447c", w: 9, sharp: 1 }); shape(g, up, { fill: "#4b61a8", w: 9 }); shape(g, discZ(c, u, v, 80, 32), { fill: BK, w: 6 }); const s = wob(F, 3) * 5, b = TP(c, u, v, 80), t = [b[0] + 150 + s, b[1] - 280]; line(g, [b, [b[0] + 60, b[1] - 130], t], 9); shape(g, [[b[0] + 34, b[1] - 66], [b[0] + 26, b[1] - 170], [b[0] + 96 + s * .6, b[1] - 280], [t[0] + 16, t[1] - 34], [t[0] + 4 + s, t[1] + 100], [b[0] + 104, b[1] - 110]], { fill: "#fff2dc", w: 9, sh: [-14, -4] }); line(g, [[b[0] + 34, b[1] - 66], [b[0] + 76, b[1] - 170], t], 5, "#b99a86"); }
  // chapéu dele, visto de cima
  { const u = 452, v = 1690, el = (z, rx, ry, dv = 0) => oval(u, v + dv, rx, ry, 24, -.12).map(([a, b]) => TP(c, a, b, z)); shadow(g, c, oval(u + 40, v + 36, 262, 214), .4); shape(g, el(14, 256, 208), { fill: "#5c78cc", w: 11, sh: [-14, -12] }); shape(g, el(20, 232, 186), { w: 4, line: "#86a0ea" }); shape(g, el(34, 164, 132), { fill: "#ff5a62", w: 10 }); shape(g, el(70, 156, 122), { fill: "#5470c0", w: 8 }); shape(g, el(128, 134, 104), { fill: "#6a86d8", w: 9, sh: [-16, -14] }); shape(g, el(126, 92, 34), { fill: "#43589c", w: 7 }); }
  // mão esquerda firma o papel
  const lh = bigHand(g, c, 128 + wob(F, 5) * 2, 1136 + ss(28, 40, f) * -8, 26, [-330, 1900, 120]);   const pr2 = ss(24, 36, f) * (1 - ss(50, 66, f)), HP = C.HANDS, tapL = HP.open.map((q, i) => i > 2 ? q : [q[0], q[1] - .1 * Math.max(0, Math.sin(f * .3 - i * .9)) * (1 - pr2), q[2] + .22 * Math.max(0, Math.sin(f * .3 - i * .9)) * (1 - pr2)]); kitHand(g, lh, 8, 64, mix(tapL, HP.open, pr2), 1);
  // carimbo: sai da almofada, faz um arco, antecipa, desce com peso, solta
  const K = keys(f, [[8, [PU, PV, 26, pr]], [28, [MK.u + 12, MK.v + 6, 250, -.2]], [33, [MK.u, MK.v, 268, MK.r - .02]]]), dn = f < 33 ? 0 : cl((f - 33) / 5) ** 2.4, up = ss(47, 70, f);
  const u = K[0] + up * 330, v = K[1] + up * 300, z = f < 33 ? K[2] : lerp(268, 0, dn) + up * 250 + Math.max(0, hit) * 0, r = K[3] + up * -.5, drift = ss(64, 90, f);
  const U = u + drift * 90, V = v + drift * 60, off = z * SX, offy = z * SY, co = Math.cos(r), si = Math.sin(r), sq = f >= 38 && f < 47 ? Math.sin((f - 38) / 9 * Math.PI) : 0;
  // sombra única de carimbo, punho e manga: corre pelo papel quando a luz balança e fecha no toque
  { const q = SB().getContext("2d"); q.setTransform(1, 0, 0, 1, 0, 0); q.clearRect(0, 0, W, H); q.setTransform(g.getTransform()); const S = (x, y, zz) => TP(c, x + zz * SX, y + zz * SY, 0), col = "#1c0b26", H0 = z + 176, k = TP(c, U, V, 0)[2];
    C.trace(q, [[-246, -80], [246, -80], [246, 80], [-246, 80]].map(([x, y]) => S(U + x * co - y * si + 10, V + x * si + y * co + 12, z + 24))); q.fillStyle = col; q.fill(); line(q, [S(U, V, z), S(U, V + 8, H0)], 90 * k, col); const a = S(U + 4, V + 16, H0), b = S(U * .35 + 930, V * .45 + 1560, 420); line(q, [a, b], 136 * k, col); dot(q, a[0], a[1], 78 * k, col); dot(q, ...S(U, V, z + 240).slice(0, 2), 56 * k, col);
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = lerp(.42, .3, cl(z / 260)); g.filter = `blur(${lerp(1.5, 7, cl(z / 260)).toFixed(1)}px)`; g.drawImage(SB(), 0, 0); g.restore(); }
  if (f >= 38 && f < 54) { const t = (f - 38) / 16; for (let i = 0; i < 14; i++) { const a = i / 14 * TAU + hs(i), e = 1 - (1 - t) ** 2.5, p = TP(c, U + Math.cos(a) * (240 + e * 120), V + Math.sin(a) * (84 + e * 110), 6 + e * 20); g.globalAlpha = .5 * (1 - t); dot(g, p[0], p[1], (5 + hs(i * 3) * 9) * (1 - t * .3), "#ffedc6"); } g.globalAlpha = 1; }
  stampBlock(g, c, U, V, z, r);
  const hz = z + 176 - sq * 10, arm = bigHand(g, c, U + 4, V + 16, hz, [U * .35 + 930, V * .45 + 1560, 420]), t0 = TP(c, U, V, z + 70), t1 = TP(c, U, V, z + 250); 
  line(g, [t0, t1], 62 * t0[2], BK); line(g, [t0, t1], 42 * t0[2], "#a8623a"); shape(g, discZ(c, U, V, z + 72, 36), { fill: PAL.gold, w: 8 }); line(g, [TP(c, U, V, z + 90), t1], 42 * t0[2], "#a8623a"); dot(g, t1[0], t1[1], 60 * t1[2], BK); dot(g, t1[0], t1[1], 50 * t1[2], "#c4794a"); dot(g, t1[0] - 16 * t1[2], t1[1] - 18 * t1[2], 15 * t1[2], "#eab68a"); kitHand(g, arm, -6, 66, mix(C.HANDS.hold, C.HANDS.fist, .55 + .45 * ss(30, 38, f) - .5 * ss(48, 60, f)), 1); g.restore();
  // luz do abajur
  g.save(); g.globalCompositeOperation = "multiply"; g.globalAlpha = 1 - .75 * back; const lx = 470 + sw * 190, q = g.createRadialGradient(lx, 700 - sw * 40, 210, lx, 760, 1120); q.addColorStop(0, "#fff6e0"); q.addColorStop(.42, "#f0c49a"); q.addColorStop(.74, "#7a5a88"); q.addColorStop(1, "#30294f"); g.fillStyle = q; g.fillRect(-200, -200, 1500, 2400); g.restore();
  glow(g, 200 + sw * 120, 260, 900, "#ffc873", .34); C.motes(g, F, 16, "#ffe9b8", .4);
  const lp = back + go * 1.4; if (lp < 1.9) plane(g, { x: (c.u - 500) * .6, y: 0, z: .02 + f * .0004 }, .5, (g) => { g.translate(70 - lp * 620, 96 - lp * 420); g.rotate(sw * .055); dofE(g, 7, lampB1); }); glow(g, 170 - lp * 500 + sw * 30, 290 - lp * 300, 460, "#ffe2a0", .5);
  // borda do carimbo em traço vivo: mantém o vermelho nítido durante o mergulho
  if (f > 68) { g.save(); view(); g.globalAlpha = ss(68, 78, f); const Q = [[-232, 59], [232, 59], [232, 73], [-232, 73]].map(([x, y]) => mk(x, y)); C.trace(g, Q); g.fillStyle = PAL.red; g.fill(); g.restore(); }
  flat(g, "#f3e6c8", f < 1 ? 1 : 1 - ss(-1, 10, f)); flat(g, PAL.red, f >= 89 ? 1 : ss(77, 90, f));
}

// ================= B2: salão do hotel =================
const goldSky = (g, y1) => { g.fillStyle = grad(g, 100, y1, [[0, "#6f7fc4"], [.4, "#c78fb0"], [.75, "#f7b98a"], [1, "#fde3ae"]]); };
function salonBack(g) { // parede + janelão (coordenadas de tela, com sobra)
  g.fillStyle = grad(g, -400, 1500, [[0, "#3c2550"], [.5, "#7c3f63"], [1, "#9c5668"]]); g.fillRect(-900, -900, 2900, 3700);
  for (const x of [-520, -180, 1010, 1350]) { box(g, x, 120, 250, 900, { r: 14, w: 8, line: "#d8a45a", fill: "rgba(60,25,70,.28)" }); }
  // moldura do janelão em arco
  const arc = (d) => { g.beginPath(); g.moveTo(230 - d, 1120); g.lineTo(230 - d, 420); g.bezierCurveTo(230 - d, 60 - d, 850 + d, 60 - d, 850 + d, 420); g.lineTo(850 + d, 1120); g.closePath(); };
  arc(34); g.fillStyle = "#e8bd74"; g.fill(); g.lineWidth = 9; g.strokeStyle = BK; g.stroke(); g.save(); arc(0); g.clip(); goldSky(g, 1100); g.fillRect(100, 0, 900, 1200); C.cloud(g, 340, 420, .8, "#ffd9b8", 3, .8); C.cloud(g, 790, 560, .7, "#ffe2c2", 8, .7); glow(g, 700, 760, 520, "#ffe1a0", .8); C.rooftops(g, 1010, 180, 920, 5, { wall: "#a46a86", roof: "#7c5180", h: 90, lit: .3 }); tower(g, { yaw: .45, dist: 17, h: 1, ty: 4.6, fov: 1130, cx: 716, cy: 700 }, { front: "#c98258", mid: "#96566a", back: "#6e4468", edge: "#4b2f4a" }); g.restore(); arc(0); g.lineWidth = 9; g.strokeStyle = BK; g.stroke();
  for (const x of [436, 644]) { line(g, [[x, 170], [x, 1120]], 20); line(g, [[x, 172], [x, 1120]], 9, "#f0cd8c"); } for (const y of [430, 780]) { line(g, [[230, y], [850, y]], 20); line(g, [[234, y], [846, y]], 9, "#f0cd8c"); }
  box(g, -900, 1090, 2900, 60, { fill: "#d8a45a", w: 9 }); g.fillStyle = "#4e2a4a"; g.fillRect(-900, 1155, 2900, 1400);
}
function curtain(g, d, F) { g.save(); g.translate(540, 0); g.scale(d, 1); const w = wob(F, 2) * 6; shape(g, [[250, -420], [760, -420], [800, 1250], [560 + w * .4, 1250], [470 + w, 1000], [430 + w * .7, 830], [340 + w * .4, 420], [262, 60]], { fill: "#a83248", w: 12, sharp: 0, sh: [22, 0, "rgba(50,5,50,.32)"], inside: (g) => { for (let i = 0; i < 5; i++) line(g, [[330 + i * 92, -300], [390 + i * 74, 420], [470 + i * 54 + w * .5, 850], [520 + i * 50, 1250]], 16, i % 2 ? "rgba(70,10,50,.35)" : "rgba(255,150,130,.22)"); } }); line(g, [[436 + w * .7, 820], [560, 868], [760, 858]], 34); line(g, [[438 + w * .7, 820], [560, 868], [760, 858]], 17, PAL.gold); g.restore(); }
function chandelier(g, F) { g.save(); g.translate(540, -260); g.rotate(wob(F, 6, .8) * .012); line(g, [[0, -500], [0, 330]], 13); for (let r = 0; r < 2; r++) { const y = 470 + r * -120, R = 330 - r * 130; for (const q of [-1, -.52, .52, 1]) line(g, [[0, y - 130], [q * R * .55, y + 44], [q * R, y + 20], [q * R, y - 20]], 17); for (const q of [-1, -.52, .52, 1]) line(g, [[0, y - 130], [q * R * .55, y + 44], [q * R, y + 20], [q * R, y - 20]], 7, PAL.gold); }
  for (let i = -5; i <= 5; i++) { const x = i * 56, y = 500 - Math.abs(i) * 5; line(g, [[x, y - 26], [x, y]], 4, "#f0cd8c"); shape(g, [[x, y], [x + 10, y + 18], [x, y + 36], [x - 10, y + 18]], { fill: "#fff1cf", w: 4, sharp: 1 }); } shape(g, oval(0, 440, 52, 44), { fill: PAL.gold, w: 10, sh: [-10, -8] }); shape(g, oval(0, 330, 28, 26), { fill: PAL.gold, w: 9 });
  for (let r = 0; r < 2; r++) for (const q of [-1, -.52, .52, 1]) { const x = q * (330 - r * 130), y = 450 - r * 120; box(g, x - 11, y - 46, 22, 48, { fill: "#fff8ea", w: 6 }); const w = wob(F, x, 2.4), v = wob(F, x + 3, 1.7); shape(g, [[x + w * 6, y - 86 - v * 7], [x + 10 + w * 3, y - 62], [x, y - 48], [x - 10 + w * 3, y - 62]], { fill: "#ffd566", w: 4 }); dot(g, x + w, y - 57, 4, "#fff8dc", 7); glow(g, x, y - 62, 140 + v * 14, "#ffcf70", .66 + .16 * v); } g.restore(); }
const palmTree = (g, x, y, s, F) => { g.save(); g.translate(x, y); g.scale(s, s); for (let i = 0; i < 9; i++) { const a = -Math.PI * (.08 + i * .105) + wob(F, i) * .02, L = 280 + hs(i) * 90, e = [Math.cos(a) * L, Math.sin(a) * L + 70]; shape(g, [[0, 0], [e[0] * .5 - 10, Math.sin(a) * L * .72 - 14], e, [e[0] * .5 + 12, Math.sin(a) * L * .56 + 22]], { fill: i % 2 ? "#3f7d5a" : "#2f6650", w: 8 }); } shape(g, [[-80, 0], [80, 0], [56, 170], [-56, 170]], { fill: "#d8a45a", w: 10, sharp: 1, sh: [-18, 0] }); g.restore(); };
function tableB2(g, F) {
  const top = oval(540, 1330, 680, 140, 40); shape(g, [[-140, 1330], [1220, 1330], [1250, 2700], [-170, 2700]], { fill: "#d9c3c8", w: 11, sharp: 1, inside: (g) => { for (let i = 0; i < 12; i++) { const x = -80 + i * 112; g.fillStyle = i % 2 ? "rgba(110,60,110,.2)" : "rgba(255,250,240,.35)"; C.trace(g, [[x, 1400], [x + 50, 1400], [x + 76, 2700], [x - 20, 2700]]); g.fill(); } } });
  shape(g, top, { fill: "#fbeedd", w: 11, sh: [0, 26, "rgba(255,255,255,.0)"] }); shape(g, oval(540, 1330, 640, 122, 40), { w: 4, line: "#e0b8a0" }); }
// contrato com o mesmo carimbo de B1, deitado na mesa
const deal = (g) => { g.save(); g.translate(540, 1292); g.transform(1.16, 0, -.1, .44, 0, 0); g.fillStyle = "rgba(60,20,60,.25)"; g.fillRect(-150, -122, 320, 270); box(g, -160, -135, 320, 270, { fill: "#f8edd2", w: 10 }); text(g, "MINISTÉRIO", 0, -92, 42, "#2b2340"); txLines(g, -126, -48, 250, 5, 34, 3, .4); g.save(); g.translate(16, 46); g.rotate(-.13); box(g, -128, -30, 256, 60, { w: 7, line: "#c8202f", r: 6, fill: "#f8edd2" }); text(g, "CONFIDENCIAL", 0, 2, 27, "#c8202f"); g.restore(); g.restore(); };
const glass = (g, x, y, s, F, col = "#b8405a") => { g.save(); g.translate(x, y); g.scale(s, s); dot(g, 10, 4, 52, "rgba(80,30,70,.22)", 14); line(g, [[0, -4], [0, -84]], 11); shape(g, oval(0, 0, 36, 9), { fill: "#f3e3ec", w: 6 }); shape(g, [[-40, -176], [40, -176], [36, -112], [0, -82], [-36, -112]], { fill: "rgba(255,246,250,.55)", w: 8, inside: (g) => { g.fillStyle = col; g.fillRect(-60, -142 + wob(F, x) * 1.5, 120, 80); } }); line(g, [[-22, -160], [-22, -124]], 6, "rgba(255,255,255,.8)"); g.restore(); };
const chair = (g, x, y, s, col) => shape(g, [[-120, 40], [-128, -160], [-86, -300], [0, -336], [86, -300], [128, -160], [120, 40]].map(([a, b]) => [x + a * s, y + b * s]), { fill: col, w: 13, sh: [-16, -8] });
const candle = (g, x, y, s, F, on = 1) => { g.save(); g.translate(x, y); g.scale(s, s); const w = wob(F, 9, 2.2); dot(g, 8, 4, 62, "rgba(80,30,70,.25)", 16); shape(g, oval(0, 0, 50, 13), { fill: PAL.gold, w: 8 }); box(g, -15, -122, 30, 122, { fill: "#fff3df", w: 8, r: 5 }); line(g, [[0, -122], [w * 2, -134]], 5); shape(g, [[w * 5, -186 - w * 5], [14 + w * 2, -148], [0, -128], [-14 + w * 2, -148]], { fill: "#ffd566", w: 6 }); shape(g, [[w * 3, -164], [6, -145], [0, -134], [-6, -145]], { fill: "#fff6d8", w: 0 }); glow(g, 0, -150, 300, "#ffbe5c", (.62 + .07 * w) * on); g.restore(); };
function shotB2(g, f, F) {
  const br = breathe(F, 5), cam = { x: keys(f, [[0, -78], [70, 6], [130, 26]]) + br.x, y: keys(f, [[0, -26], [60, 0], [130, 12]]) + br.y, z: keys(f, [[0, -.1], [46, -.03], [112, .075]]) + f * .0002, r: br.r };
  const rz = 1 - ss(-9, 25, f), zm = Math.exp(Math.log(46) * rz), cs = 1 / (1 - cam.z), PX = 540 + (555.5 - 540 - cam.x) * cs, PY = 960 + (1325.3 - 960 - cam.y) * cs; // sai do vermelho do carimbo e sobe até o grupo
  const dive = () => { g.translate(PX, lerp(PY, 800, Math.min(1, rz * 1.25))); g.scale(zm, zm); g.rotate(-.05 * rz); g.translate(-PX, -PY); }; g.save(); if (rz > 0) dive();
  plane(g, cam, 8, (g) => g.drawImage(cached("b2bk", 2900, 3700, (q) => { q.translate(900, 900); salonBack(q); }), -900, -900));
  plane(g, cam, 6, (g) => { beam(g, 650, 300, 180, 1500, 120, 330, "#ffdca0", .3); beam(g, 480, 260, -120, 1400, 60, 200, "#ffdca0", .2); });
  plane(g, cam, 5, (g) => { curtain(g, 1, F); curtain(g, -1, F + 60); });
  plane(g, cam, 3.4, (g) => { palmTree(g, 60, 1010, .95, F); palmTree(g, 1040, 1010, .9, F + 90); });
  plane(g, cam, 2.6, (g) => chandelier(g, F));
  // --- atuação ---
  const lean = ss(44, 82, f), hush = ss(52, 78, f), near = ss(66, 104, f), R1 = `rgba(255,223,156,${1 - ss(.03, .25, rz)})`, mul = "#ffeadf";
  const HR = mix(mix([84, 14], [8, -26], ss(46, 63, f)), [15 + wob(F, 8), -124 + 2.5 * Math.sin(ss(88, 104, f) * TAU)], hush), PT = [[-.1, 2.2, 0], [.3, .7, 1], [.62, .64, 1], [-1, .7, .9]];
  // dedos da mão do sucateiro: tamborilam em sequência e param quando ele se convence
  const drum = 1 - ss(76, 92, f), DR = C.HANDS.relax.map((q, i) => { if (i > 2) return q; const u = Math.max(0, Math.sin(F * .42 - i * 1.05)) * drum; return [q[0] - .1 * u, q[1] + .22 + .16 * u, lerp(.55, -.25, u)]; });
  const tieT = ss(24, 38, f) * (1 - ss(60, 78, f)), tug = Math.sin(ss(40, 56, f) * TAU * 2) * ss(38, 42, f) * (1 - ss(54, 58, f));
  const gol = (g) => actor(g, CAST.golpista, { x: 540 + wob(F, 3) * 2, y: lerp(1168, 1206, lean), s: lerp(1.46, 1.55, lean), F, seed: 2, noBlink: f > 14 && f < 52, f: keys(f, [[14, -.05], [27, -.34], [34, -.3], [47, .34], [53, .3], [72, .1], [100, .1], [118, .04]]), ht: keys(f, [[16, 0], [28, -.035], [47, .035], [76, .02], [118, -.02]]), nod: keys(f, [[46, 0], [54, -.12], [80, .55]]), key: keys(f, [[20, .5], [80, -.7]]), keyA: keys(f, [[20, .16], [84, .32]]), hatSh: keys(f, [[44, .24], [84, .4], [130, .36]]), hatDrop: keys(f, [[44, 18], [84, 42], [130, 36]]), sway: keys(f, [[18, 0], [28, .3], [40, -.35], [52, .3], [66, -.4], [88, .22], [102, 0]]), look: keys(f, [[0, [0, .1]], [10, [0, .1]], [19, [-.95, .1]], [32, [-.95, .1]], [41, [.95, .1]], [54, [.9, .1]], [66, [0, .25]], [90, [-.5, .3]], [104, [-.5, .3]], [116, [.55, .3]]]),
    ex: keys(f, [[0, EX.calm], [18, { ...EX.serious, lid: .6, smile: 0 }], [48, { ...EX.serious, lid: .62, smile: .05 }], [74, { ...EX.talk, lid: .72, browY: .35, open: 0, smile: .25 }], [98, EX.sly]]), talk: 0,
    hL: keys(f, [[0, [-84, 14]], [50, [-84, 14]], [82, [-92, 18]]]), bL: 1, hR: HR, bR: -1, poseR: mix(C.HANDS.relax, PT, ss(60, 78, f)), propR: (g, x, y) => { const k = ss(68, 80, f); if (k < .02) return; const S = [50, -112 + Math.sin(F * .07 + 2) * 1.5], e = elbow(S, HR, -1), a = Math.atan2(y - e[1], x - e[0]) - .1, c = Math.cos(a), n = Math.sin(a); g.save(); g.globalAlpha = k; line(g, [[x + c * 14, y + n * 14], [x + c * 57, y + n * 57]], 25, "#fdf3ee"); g.restore(); } });
  const men = [
    [CAST.sucateiroA, { x: lerp(862, 826, near), y: lerp(1066, 1080, near), s: 1.2, seed: 21, f: -.62, look: keys(f, [[0, [-.6, .1]], [14, [-.2, .2]], [58, [-.7, .1]]]), lean: lerp(.02, -.15, ss(72, 108, f)), ex: keys(f, [[0, EX.calm], [30, EX.think], [82, { ...EX.think, lid: .95, browY: .7, smile: .1 }]]), hR: [70, 20], hL: [-70, 14] }],
    [CAST.comprador, { x: lerp(176, 194, near), y: lerp(1240, 1246, near), s: 1.36, seed: 40, f: .68, look: keys(f, [[0, [.7, -.3]], [60, [.8, -.35]], [90, [.8, -.2]]]), lean: lerp(-.03, .15, near), ht: lerp(0, .03, near), ex: keys(f, [[0, EX.calm], [52, EX.calm], [84, { ...EX.awe, lid: .95, open: .05, browY: .8, smile: .3 }]]), hR: mix(mix([84, -10], [112, -18], near), [16 + tug * 4, -94 + tug * 7], tieT), poseR: mix(C.HANDS.relax, C.HANDS.pinch, tieT), sway: tug * .5 + keys(f, [[62, 0], [74, .35], [96, -.3], [116, 0]]), key: .8, keyA: .16 + .14 * near, hatSh: lerp(.3, .16, near), hL: [-52, 2] }],
    [CAST.sucateiroB, { x: lerp(934, 896, ss(70, 110, f)), y: 1262, s: 1.26, seed: 77, f: -.7, look: keys(f, [[0, [-.7, -.3]], [70, [-.8, -.3]]]), lean: lerp(.05, -.13, ss(70, 110, f)), ex: keys(f, [[0, { ...EX.think, browT: .3 }], [60, EX.think], [96, { ...EX.happy, open: 0, smile: .5, lid: .8 }]]), hR: [52, 0], nearHidden: 1, sway: keys(f, [[70, 0], [90, -.35], [112, 0]]), key: -.7, keyA: .26 }]];
  plane(g, cam, 1.16, (g) => lit(g, (g) => { chair(g, men[0][1].x + 50, 1150, 1.05, "#7a3458"); actor(g, men[0][0], { F, ...men[0][1], sit: 1 }); }, { mul: "#f0d3dc", rim: R1, rx: -6, ry: -6 }));
  plane(g, cam, 1.08, (g) => lit(g, gol, { mul, rim: R1, rx: 7, ry: -6 }));
  plane(g, cam, 1, (g) => { lit(g, (g) => { for (const i of [1, 2]) { chair(g, (i === 1 ? 84 : 1010), 1290, 1.12, "#8c3a5a"); actor(g, men[i][0], { F, ...men[i][1], sit: 1 }); } }, { mul, rim: R1, rx: 0, ry: -8 }); tableB2(g, F); deal(g); if (rz > .2) { g.save(); g.translate(540, 1292); g.transform(1.16, 0, -.1, .44, 0, 0); g.translate(16, 46); g.rotate(-.13); g.globalAlpha = ss(.2, .4, rz); g.fillStyle = PAL.red; g.fillRect(-122, 26, 244, 8); g.restore(); } glass(g, 316, 1330, .9, F); glass(g, 1010, 1372, .95, F); candle(g, 196, 1352, .82, F, .7 + .3 * ss(30, 90, f));
    lit(g, (g) => { const P = men[2][1], le = P.lean; armOver(g, CAST.sucateiroB, P, [-60 * Math.cos(le) - 112 * -Math.sin(le) * 1, -112 * Math.cos(le) - 60 * Math.sin(le) + Math.sin(F * .07 + 77) * 1.5], [-104 + 0 * near, 4], 1, DR, -1); }, { mul, rim: R1, rx: 0, ry: -8 });  });
  g.restore();
  // metade da sala mergulha na sombra enquanto ele conta o segredo; sobra a luz das velas
  { const n = ss(24, 96, f), x = lerp(1560, 640, n); g.save(); g.globalCompositeOperation = "multiply"; g.translate(540, 960); g.rotate(.16); g.translate(-540, -960); g.fillStyle = hgrad(g, x - 170, x + 330, [[0, "#ffffff"], [.45, "#b29cc6"], [1, "#7061a0"]]); g.fillRect(-900, -900, 3000, 3800); g.restore(); g.save(); g.globalCompositeOperation = "multiply"; g.globalAlpha = .5 * n; g.fillStyle = grad(g, 0, 700, [[0, "#6a5590"], [1, "#ffffff"]]); g.fillRect(0, 0, W, 700); g.restore(); glow(g, 230, 1130, 620, "#ffb04e", (.1 + .22 * n) * (1 - rz) * (1 + .1 * wob(F, 9, 2.2))); }
  glow(g, 540, 560, 900, "#ffc890", .16 * (1 - rz)); C.motes(g, F, 20, "#ffe9b8", .5 * (1 - rz)); g.save(); if (rz > 0) dive();
  // primeiro plano desfocado: encosto de poltrona e vela
  plane(g, cam, .55, (g) => dofE(g, 7, (g) => { shape(g, [[-200, 2900], [-170, 1760], [-60, 1600], [130, 1552], [320, 1600], [420, 1760], [450, 2900]], { fill: "#7a2c4e", w: 16, sh: [-26, -10] }); line(g, [[-120, 1790], [-30, 1656], [130, 1610], [286, 1656], [370, 1790]], 13, PAL.gold); for (let i = 0; i < 3; i++) dot(g, 10 + i * 118, 1770 - (i === 1 ? 30 : 0), 13, "#4d1838");
    for (let i = 0; i < 9; i++) { const a = -2.9 + i * .32, x = 900 + Math.cos(a) * 200, y = 1790 + Math.sin(a) * 190 + wob(F, i) * 3; shape(g, [[900, 1880], [x - 34, y + 30], [x, y - 44], [x + 34, y + 30]], { fill: i % 2 ? "#3f7d5a" : "#2f6650", w: 9 }); } for (const [x, y, q] of [[770, 1740, 66], [900, 1680, 78], [1034, 1736, 70], [836, 1812, 66], [972, 1812, 70]]) { shape(g, oval(x, y + wob(F, x) * 3, q, q * .92, 10), { fill: "#e27f86", w: 11, sh: [-14, -10] }); shape(g, oval(x + 4, y - 4 + wob(F, x) * 3, q * .45, q * .4, 9), { fill: "#c8566e", w: 6 }); } shape(g, [[790, 1870], [1010, 1870], [980, 2900], [820, 2900]], { fill: "#5a78b8", w: 14, sharp: 1 }); })); g.restore();
  flat(g, PAL.red, f < 1 ? 1 : 1 - ss(-1, 11, f));
}

// ================= B3: dentro do olho =================
// cena dourada (vive dentro da pupila). Coordenadas de tela 1080x1920; cobre ±1000 x ±1300 em torno do centro.
const GA = 34; // quadro em que o reflexo acende
function goldWorld(g, f, F) {
  const t = ss(GA, 128, f), V = { yaw: .5 + f * .0052, dist: lerp(15.5, 8.9, t) - cl((f - 88) / 32) * .5, h: lerp(1, .42, t), ty: lerp(4.6, 4.75, t), fov: 1500, cx: 540, cy: lerp(960, 850, t) };
  const hz = project(V, [0, 0, -400])[1], L = ss(44, 100, f), q = g.createRadialGradient(540, hz - 420, 60, 540, hz - 300, 1650); [[0, "#fff0b8"], [.2, "#fbc766"], [.45, "#e8824f"], [.72, "#93406a"], [1, "#33224f"]].forEach(([k, c]) => q.addColorStop(k, c)); g.fillStyle = q; g.fillRect(-1200, -1200, 3480, 4300);
  // raios lentos atrás da torre
  g.save(); g.globalCompositeOperation = "screen"; for (let i = 0; i < 14; i++) { const a = i / 14 * TAU + f * .0035, w = .07 + .05 * hs(i); g.globalAlpha = .12 + .08 * wob(F, i * 2); g.fillStyle = "#ffe7a0"; g.beginPath(); g.moveTo(540, hz - 460); g.lineTo(540 + Math.cos(a - w) * 2400, hz - 460 + Math.sin(a - w) * 2400); g.lineTo(540 + Math.cos(a + w) * 2400, hz - 460 + Math.sin(a + w) * 2400); g.fill(); } g.restore();
  for (let i = 0; i < 5; i++) C.cloud(g, -500 + i * 520 + f * (.3 + .2 * hs(i)), hz - 330 - hs(i * 7) * 620, 1.15, i % 2 ? "#ffd58c" : "#f7a873", i * 5 + 2, .5);
  C.rooftops(g, hz + 24, -900 - f * .7, 2100, 9, { wall: "#8a3f62", roof: "#64305c", h: 104, lit: .7, win: "#ffe08a" });
  for (let i = 0; i < 60; i++) dot(g, -1000 + i * 54 - f * .5, hz + 6, 34 + hs(i) * 16, i % 2 ? "#5c2c55" : "#6b3358", 24 + hs(i * 3) * 14);
  g.fillStyle = grad(g, hz, hz + 900, [[0, "#f0a455"], [.35, "#b85a55"], [1, "#4a2650"]]); g.fillRect(-1200, hz, 3480, 3000);
  g.save(); g.globalCompositeOperation = "screen"; for (let i = 0; i < 26; i++) { const d = hs(i * 3), y = hz + 14 + d * d * 700, w = (40 + 200 * hs(i)) * (.3 + d); g.globalAlpha = .3 * (.5 + .5 * wob(F, i * 3, 1.4)); dot(g, 540 + (hs(i * 7) - .5) * 1700 * (.25 + d), y, w, "#ffd884", 4 + 7 * d); } g.restore();
  glow(g, 540, hz - 330, 800, "#ffe39a", .55 + .1 * wob(F, 1));
  // sapatas de pedra: sombra no chão e blocos onde as pernas apoiam
  const FT = [[1, 1], [1, -1], [-1, -1], [-1, 1]].map(([a, b]) => [a * 1.68, b * 1.68]).sort((a, b) => project(V, [b[0], 0, b[1]])[2] - project(V, [a[0], 0, a[1]])[2]), foot = ([x, z]) => { const h = .5, B = [[h, h], [h, -h], [-h, -h], [-h, h]].map(([a, b]) => [x + a, z + b]), P = (p, y) => project(V, [p[0], y, p[1]]); for (let i = 0; i < 4; i++) { const a = B[i], b = B[(i + 1) % 4], q = [P(a, -.1), P(b, -.1), P(b, .2), P(a, .2)]; if ((q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]) > 0) continue; shape(g, q, { fill: i % 2 ? "#c9804e" : "#e6a55c", w: 5, line: "#4a1f3c", sharp: 1 }); } shape(g, B.map((p) => P(p, .2)), { fill: "#ffd890", w: 5, line: "#4a1f3c", sharp: 1 }); };
  g.save(); g.globalAlpha = .4; g.fillStyle = "#5a2348"; C.trace(g, [[-2.3, -2.3], [2.3, -2.3], [3.4, 3.6], [-3, 3.8]].map(([a, b]) => project(V, [a, -.1, b]))); g.fill(); g.restore();
  foot(FT[0]); foot(FT[1]); foot(FT[2]); foot(FT[3]);
  tower(g, V, { front: "#ffd676", mid: "#eda24a", back: "#a85a48", edge: "#4a1f3c", lights: .15 + .85 * L, F });
  const top = project(V, [0, 9.9, 0]); glow(g, top[0], top[1], 260, "#fff3c0", .8 * L); beam(g, top[0], top[1], top[0] + Math.cos(-.35 + f * .016) * 1500, top[1] + Math.sin(-.35 + f * .016) * 700, 6, 150, "#fff0b8", .5 * L);
  for (let i = 0; i < 46; i++) { const p = hs(i * 11), x = -300 + hs(i * 3) * 1680 + wob(F, i) * 26, y = ((hs(i * 5) * 2300 - f * (1.2 + 2 * p)) % 2300 + 2300) % 2300 - 200; g.globalAlpha = (.35 + .5 * Math.sin(F * .06 + i * 2) ** 2) * cl(L * 1.5); dot(g, x, y, 3 + p * 7, "#fff0b0"); } g.globalAlpha = 1;
}
const KF = 104; // escala final (unidades do ator → tela) em que o mundo dourado fica 1:1
function shotB3(g, f, F) {
  // zoom único e contínuo: escala exponencial; o olho desliza até o centro do quadro
  const S0 = 3.7, zt = ss(24, 104, f), push = 1 + .05 * ss(0, 40, f), k = S0 * push * Math.exp(Math.log(KF / S0 / 1.05) * zt), z = k / S0, br = breathe(F, 5), seed = 40;
  const lidK = [[0, .82], [9, .82], [14, .06], [16, .06], [30, 1.38]], ex = { ...keys(f, [[0, EX.calm], [12, EX.calm], [40, { ...EX.awe, open: .16, smile: .3 }]]), lid: keys(f, lidK) };
  const fx = keys(f, [[0, .3], [34, .1]]), nod = keys(f, [[0, .25], [36, -.1]]), look = keys(f, [[0, [.35, .45]], [12, [.35, .45]], [32, [.18, -.32]]]), bre = Math.sin(F * .07 + seed);
  // posição exata das pupilas (mesmas contas do rosto no kit)
  const wide = cl((ex.lid - .95) / .45), ey = -138 - 90 + bre * 1.6 + nod * 16 + 13, prx = lerp(15, 10.5, wide), pry = lerp(20, 13, wide), hh = 21 + 7 * wide, topL = ey - hh * (Math.min(1, ex.lid) * 2 - 1) - (wide ? 8 : 0);
  const eye = (d) => { const kk = d > 0 ? 1 - fx * .18 : 1, x = fx * 38 + d * 37 * (1 - .22 * (d > 0 ? fx : 0)); return { x, kk, px: x + look[0] * 10, py: ey + look[1] * 9, rx: prx * kk, ry: pry }; }, E = eye(-1);
  // âncora: na abertura o rosto está centrado; no fim, o centro da pupila é o centro da tela
  const X0 = 540 + (E.px - fx * 12) * S0, Y0 = 800 + (E.py + 228) * S0, m = ss(18, 82, f), ax = lerp(X0, 540, m) + br.x * (1 - zt), ay = lerp(Y0, 905, m) + br.y * (1 - zt), full = k * E.rx > 1250 && k * E.ry > 1500;
  const world = (g, s) => { g.save(); g.scale(1 / KF * s, 1 / KF * s); g.translate(-540, -905); goldWorld(g, f, F); g.restore(); };
  // fundo: salão desfocado, afasta-se mais devagar (paralaxe)
  if (k * 40 < 1700) { const zb = z ** .45; g.save(); g.translate(540, 900); g.scale(zb, zb); g.translate(-540 - (ax - X0) * -.12, -900); dofE(g, 9, (g) => { g.drawImage(cached("b2bk", 2900, 3700, (q) => { q.translate(900, 900); salonBack(q); }), -900, -900); curtain(g, 1, F); curtain(g, -1, F + 60); for (let i = 0; i < 9; i++) glow(g, 60 + i * 120, 190 + 90 * Math.sin(i * 1.9), 90, "#ffd27a", .6); }); g.fillStyle = `rgba(48,18,62,${.3 + .25 * zt})`; g.fillRect(-900, -900, 2900, 3700); g.restore(); }
  g.save(); g.translate(ax, ay); g.scale(k, k); g.translate(-E.px, -E.py);
  const warm = ss(26, 60, f);
  if (k * 33 < 2600 || true) { if (!(k * E.rx * .9 > 1110 && k * E.ry * .9 > 1290)) {
    lit(g, (g) => { actor(g, CAST.comprador, { x: 0, y: 0, s: 1, F, seed, f: fx, nod, look, ex: { ...ex, lid: Math.min(.95, ex.lid) }, noBlink: 1, sit: 1, hL: [-74, 30], hR: [74, 30], key: lerp(1, -1, ss(2, 24, f)), keyA: .3 * (1 - ss(26, 42, f)), hatSh: .4 * (1 - ss(12, 36, f)), hatDrop: lerp(44, 8, ss(6, 34, f)), sway: keys(f, [[12, 0], [24, .3], [40, 0]]) }); }, { mul: `rgb(255,${Math.round(lerp(232, 240, warm))},${Math.round(lerp(226, 214, warm))})`, rim: f < 44 ? `rgba(255,223,156,${1 - ss(26, 43, f)})` : null, rx: 9, ry: -5 });
    // a vela atravessa: faixa de luz corre pelo rosto antes de os olhos se abrirem
    if (f < 36) { const cx = lerp(1010, 60, ss(-6, 27, f)), a = 1 - ss(17, 35, f), q = hgrad(g, cx - 640, cx + 640, [[0, "#4d3f78"], [.24, "#8d6f9e"], [.42, "#ffe9cc"], [.58, "#ffe9cc"], [.76, "#8d6f9e"], [1, "#4d3f78"]]); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "multiply"; g.globalAlpha = a; g.fillStyle = q; g.fillRect(0, 0, W, H); g.restore(); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); glow(g, cx, 1000, 640, "#ffac48", .34 * (1 - ss(20, 36, f))); g.restore(); }
    // luz dourada que nasce no rosto
    g.save(); g.beginPath(); g.ellipse(0, -228, 98, 95, 0, 0, TAU); g.clip(); glow(g, 40, -250, 190, "#ffb84a", .5 * warm, "multiply"); g.restore();
    for (const d of [-1, 1]) { const e = eye(d), a = ss(GA - 6, GA + 12, f), ir = ss(30, 52, f); if (ex.lid < .13) continue; g.save(); g.beginPath(); g.rect(e.x - 40, topL, 80, 90); g.clip(); if (wide > 0) { const q = (a, b) => lerp(a, b, wide); dot(g, e.x + look[0] * 10 * (1 - wide), ey + look[1] * 9 * (1 - wide), q(15, 29) * e.kk, BK, q(20, 33)); dot(g, e.x + look[0] * 10 * (1 - wide), ey + look[1] * 9 * (1 - wide), q(11, 23) * e.kk, "#fff", q(14, 27)); }
      if (wide > .5) { g.save(); g.beginPath(); g.ellipse(e.x, ey, 23 * e.kk, 27, 0, 0, TAU); g.clip(); g.fillStyle = grad(g, ey - 27, ey + 4, [[0, "rgba(110,70,130,.5)"], [1, "rgba(110,70,130,0)"]]); g.globalAlpha = ir; g.fillRect(e.x - 30, ey - 30, 60, 60);
        // íris âmbar com fibras
        const ix = e.rx * lerp(.98, 1.52, ir), iy = e.ry * lerp(.98, 1.46, ir); g.globalAlpha = 1; g.fillStyle = BK; g.beginPath(); g.ellipse(e.px, e.py, ix + 1.1, iy + 1.1, 0, 0, TAU); g.fill(); const q = g.createRadialGradient(e.px, e.py, 8, e.px, e.py, 20); q.addColorStop(0, "#ffd070"); q.addColorStop(.45, "#c4702e"); q.addColorStop(1, "#6a2f2a"); g.fillStyle = q; g.beginPath(); g.ellipse(e.px, e.py, ix, iy, 0, 0, TAU); g.fill(); for (let i = 0; i < 64; i++) { const A = i / 64 * TAU + hs(i) * .06, r0 = .66, r1 = .8 + .17 * hs(i * 3); g.lineWidth = .16 + .22 * hs(i * 5); g.strokeStyle = i % 3 ? "rgba(255,214,130,.55)" : "rgba(80,28,30,.55)"; g.beginPath(); g.moveTo(e.px + Math.cos(A) * ix * r0, e.py + Math.sin(A) * iy * r0); g.lineTo(e.px + Math.cos(A) * ix * r1, e.py + Math.sin(A) * iy * r1); g.stroke(); } g.restore(); }
      dot(g, e.px, e.py, e.rx, BK, e.ry); g.save(); g.beginPath(); g.ellipse(e.px, e.py, e.rx * .93, e.ry * .94, 0, 0, TAU); g.clip(); g.translate(e.px, e.py); if (a > .01) { world(g, 1); g.globalAlpha = 1 - a; dot(g, 0, 0, e.rx, BK, e.ry); g.globalAlpha = 1; } g.scale(e.rx, e.ry); const v = g.createRadialGradient(0, 0, .5, 0, 0, .96); v.addColorStop(0, "rgba(30,8,36,0)"); v.addColorStop(.75, "rgba(30,8,36,.3)"); v.addColorStop(1, "rgba(23,14,28,.97)"); g.fillStyle = v; g.fillRect(-1, -1, 2, 2); g.restore();
      // brilho do olho: some quando a câmera atravessa
      const sp = 1 - ss(5, 16, z); g.globalAlpha = sp; dot(g, e.px - e.rx * .42, e.py - e.ry * .5, 3.6, "#fff", 4.2, -.4); dot(g, e.px + e.rx * .46, e.py + e.ry * .52, 1.5, "#fff"); g.globalAlpha = 1; g.restore(); }
      if (wide > 0) { const mx = fx * 38, sy = ey - 13 + 60 - 17; shape(g, [[0, -9], [26, -6], [46, 9], [24, 9], [0, 5], [-24, 9], [-46, 9], [-26, -6]].map(([x, y]) => [mx + x, sy + y]), { fill: `rgb(${Math.round(lerp(74, 74, warm))},${Math.round(lerp(39, 40, warm))},${Math.round(lerp(34, 32, warm))})`, w: 5 }); }
    } else { g.translate(E.px, E.py); world(g, 1); } }
  g.restore();
  // mesa em primeiro plano, sai rápido do quadro
  if (z < 2.2) { g.save(); g.translate(ax - X0, 0); g.translate(540, 700); g.scale(z ** 1.2, z ** 1.2); g.translate(-540, -700); dofE(g, 5, (g) => { shape(g, [[-600, 1600], [100, 1566], [540, 1558], [980, 1566], [1700, 1600], [1700, 2600], [-600, 2600]], { fill: "#f3dfd2", w: 13 }); glass(g, 900, 1700, 1.7, F); }); g.restore(); }
  if (f < 30) { const cx = lerp(1010, -240, ss(-6, 31, f)); g.save(); dofE(g, 8, (g) => candle(g, cx, 1960, 3.5, F, .8)); g.restore(); }
  if (f < 40) C.motes(g, F, 14, "#ffe9b8", .5 * (1 - ss(24, 40, f)));
  // o brilho da torre estoura, suave, e vira a lâmpada do plano seguinte
  if (f > 106) { const b = ss(106, 119, f), R = lerp(200, 2600, b); glow(g, 540, 760, R, "#ffdf9a", Math.min(1, b * 1.8)); flat(g, "#ffdf9a", f >= 119 ? 1 : ss(110, 119.6, f)); }
}
export const shots = [{ a: 300, b: 390, draw: shotB1 }, { a: 390, b: 520, draw: shotB2 }, { a: 520, b: 640, draw: shotB3 }];
