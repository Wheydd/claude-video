// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: torre2k/torre_d.js
// torre_d.js: planos D1 a D5 (quadros 985 a 1440). Volta, perseguição, Alcatraz, certidão e loop.
import * as C from "./cine_misto.js";
import * as A from "./torre2k_m_a.js";
const { W, H, BK, PAL, EX, CAST, TAU, cl, lerp, ss, keys, mix, pulse, settle, hs, wob, plane, breathe, dof, lit, glow, beam, shape, line, dot, oval, box, grad, hgrad, text, actor, hand, tower, trace } = C;
const G = CAST.golpista;
const ez = (a, b, x) => .5 - .5 * Math.cos(Math.PI * cl((x - a) / (b - a)));
// ---------- auxiliares do arquivo ----------
const shade = (g, x0, y0, x1, y1, st) => { const q = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => q.addColorStop(k, c)); g.fillStyle = q; };
const mixc = (a, b, t) => `rgb(${a.map((v, i) => Math.round(lerp(v, b[i], t))).join(",")})`;
const veil = (g, st, y0 = 0, y1 = H) => { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = grad(g, y0, y1, st); g.fillRect(0, 0, W, H); g.restore(); };
// braço extra, um pouco mais longo, para alcançar a aba do chapéu (use com nearHidden). Coordenadas locais do ator.
function reach(g, K, P, t, L = 100, b = -1, pose = "relax", side = 1) {
  const c = Math.cos(P.lean || 0), s = Math.sin(P.lean || 0), S = [50 * c + 112 * s, 50 * s - 112 * c], dx = t[0] - S[0], dy = t[1] - S[1], d = Math.min(Math.hypot(dx, dy), 2 * L * .995), k = d / 2, h = Math.sqrt(L * L - k * k) * b, m = Math.hypot(dx, dy) || 1, u = [dx / m, dy / m], e = [S[0] + u[0] * k - u[1] * h, S[1] + u[1] * k + u[0] * h], T = [S[0] + u[0] * d, S[1] + u[1] * d], a = Math.atan2(T[1] - e[1], T[0] - e[0]), q = [T[0] - Math.cos(a) * 24, T[1] - Math.sin(a) * 24];
  g.save(); g.translate(P.x, P.y); g.scale(P.s, P.s); line(g, [S, e, T], 31, BK); line(g, [S, e, q], 19, K.coat); line(g, [[q[0] - Math.sin(a) * 9, q[1] + Math.cos(a) * 9], [q[0] + Math.sin(a) * 9, q[1] - Math.cos(a) * 9]], 8, K.shirt); hand(g, T[0], T[1], 23, pose, a, side); g.restore();
}
// mão do kit segurando uma borda (d = 1 esquerda, -1 direita). a = direção dos dedos; tap = tamborilar (quadro) ou null
const grip = (g, x, y, r, d = 1, a = d > 0 ? 0 : Math.PI, tap = null, k = 1) => { let D = C.HANDS.hold; if (tap !== null) D = D.map(([t, l, c], i) => { const w = i < 3 ? Math.max(0, Math.sin(tap * .62 - i * .9)) ** 2 * k : 0; return [t, l * (1 - .3 * w), c - .5 * w]; }); hand(g, x, y, r, D, a, d); };
// telas cheias das emendas
const flood = (g, col, a) => { if (a <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = Math.min(1, a); g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); };
// clarão que toma a tela a partir de (x,y): k 0..1
const flare = (g, x, y, k) => { if (k <= 0) return; if (k >= .995) return flood(g, "#ffeebb", 1); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); const R = 40 + 1650 * k ** 1.7, q = g.createRadialGradient(x, y, 0, x, y, R), c = cl(k * 1.05 - .1); q.addColorStop(0, "rgba(255,238,187,1)"); q.addColorStop(Math.max(.02, c * .8), "rgba(255,238,187,1)"); q.addColorStop(Math.min(.99, c * .8 + .2), `rgba(255,238,187,${.25 + .75 * k})`); q.addColorStop(1, `rgba(255,238,187,${ss(.7, 1, k)})`); g.fillStyle = q; g.fillRect(0, 0, W, H); g.restore(); };
// nuvens que se abrem: k 0 (tudo coberto) .. 1 (céu livre)
const partCloud = (g, k, col) => { if (k >= 1) return; const [R, G_, B] = col, c = (a) => `rgba(${R},${G_},${B},${a})`; if (k <= .001) return flood(g, `rgb(${R},${G_},${B})`, 1); flood(g, `rgb(${R},${G_},${B})`, 1 - ss(.02, .5, k)); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); for (let i = 0; i < 22; i++) { const x0 = 80 + hs(i * 3 + 5) * 920, y0 = 40 + i / 21 * 1840, d = x0 < 540 ? -1 : 1, x = x0 + d * 1000 * k * k * (.7 + .6 * hs(i)), y = y0 - 420 * k * k, r = 330 + 170 * hs(i * 7), q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, c(1)); q.addColorStop(.6, c(.85)); q.addColorStop(1, c(0)); g.globalAlpha = 1 - ss(.55, 1, k); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); } g.restore(); };
const lines = (g, x, y, w, n, gap, seed, col = "rgba(60,45,60,.42)", t = 6) => { for (let i = 0; i < n; i++) line(g, [[x, y + i * gap], [x + w * (i % 5 === 4 ? .6 : .88 + .12 * hs(seed + i)), y + i * gap]], t, col); };
// primeira página (centro cx, topo ty), com dobra, leve curvatura e foto
function front(g, cx, ty, w, h, title, pic, sz, bend = 0) {
  g.save(); g.translate(cx, ty); const e = (x) => bend * (1 - (2 * x / w) ** 2);
  const P = []; for (let i = 0; i <= 12; i++) { const x = -w / 2 + w * i / 12; P.push([x, e(x)]); } for (let i = 12; i >= 0; i--) { const x = -w / 2 + w * i / 12; P.push([x, h + e(x)]); }
  shape(g, P, { fill: PAL.paper, sharp: 1, w: 11, inside: (g) => { g.fillStyle = hgrad(g, -w / 2, w / 2, [[0, "rgba(120,80,90,.22)"], [.12, "rgba(255,255,255,.18)"], [.47, "rgba(255,255,255,.1)"], [.5, "rgba(110,70,90,.2)"], [.54, "rgba(255,255,255,.14)"], [1, "rgba(120,80,90,.22)"]]); g.fillRect(-w / 2, -40, w, h + 80); } });
  text(g, "O JORNAL", 0, 46, 44); line(g, [[-w * .45, 80], [w * .45, 80]], 5);
  title.forEach((t, i) => text(g, t, 0, 132 + i * sz * 1.08, sz)); const y0 = 132 + title.length * sz * 1.08 - sz * .3;
  lines(g, -w * .45, y0 + 16, w * .24, 14, 24, 3); lines(g, w * .21, y0 + 16, w * .24, 14, 24, 40);
  box(g, -w * .17, y0, w * .34, 190, { fill: "#d9c9a4", w: 6 }); g.save(); g.beginPath(); g.rect(-w * .17, y0, w * .34, 190); g.clip(); g.translate(0, y0 + 95); pic(g); g.restore(); lines(g, -w * .17, y0 + 216, w * .34, 6, 24, 70); g.restore();
}
const sunPic = (g) => { for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; line(g, [[Math.cos(a) * 52, 6 + Math.sin(a) * 52], [Math.cos(a) * 76, 6 + Math.sin(a) * 76]], 9, "#5b4a52"); } dot(g, 0, 6, 40, "#5b4a52"); dot(g, 0, 6, 30, "#f0e2bf"); };
const flowerPic = (g) => { line(g, [[0, 95], [0, 0]], 8, "#5b4a52"); for (let i = 0; i < 6; i++) { const a = i / 6 * TAU; dot(g, Math.cos(a) * 30, -14 + Math.sin(a) * 30, 22, "#5b4a52"); } dot(g, 0, -14, 17, "#f0e2bf"); };
const crowd = (g, x, y, s, col) => { dot(g, x, y - 88 * s, 26 * s, col); g.fillStyle = col; g.beginPath(); g.roundRect(x - 30 * s, y - 62 * s, 60 * s, 90 * s, 22 * s); g.fill(); g.fillRect(x - 40 * s, y - 108 * s, 80 * s, 9 * s); g.fillRect(x - 22 * s, y - 132 * s, 44 * s, 26 * s); };
// letreiro grande com duas cordas (D1): x,y = centro do topo da placa
function board(g, x, y, s, rot, slack, top = -900) {
  g.save(); g.translate(x, y); g.rotate(rot); for (const d of [-1, 1]) { const P = [[d * 205 * s, 12]]; for (let i = 1; i <= 8; i++) { const k = i / 8; P.push([d * 205 * s + d * Math.sin(k * Math.PI) * slack, lerp(12, top, k)]); } line(g, P, 19, BK); line(g, P, 9, "#b98a5a"); }
  box(g, -250 * s, 0, 500 * s, 170 * s, { fill: PAL.red, r: 18 * s, w: 13 }); g.save(); g.beginPath(); g.roundRect(-250 * s, 0, 500 * s, 170 * s, 18 * s); g.clip(); g.fillStyle = "rgba(90,10,50,.22)"; g.fillRect(-250 * s, 142 * s, 500 * s, 40 * s); g.fillStyle = "rgba(255,220,190,.16)"; g.fillRect(-250 * s, 0, 500 * s, 16 * s); g.restore(); box(g, -232 * s, 18 * s, 464 * s, 134 * s, { r: 10 * s, w: 7, line: "#ffe9c4" }); text(g, "VENDE-SE", 0, 88 * s, 80 * s, "#fff6e2"); for (const d of [-1, 1]) { dot(g, d * 205 * s, 14, 15, BK); dot(g, d * 205 * s - 3, 10, 5, "#d8a94a"); } g.restore();
}
// ---------- D1 ----------
function d1a(g, f, F) {
  const br = breathe(F, 5), cam = { x: lerp(-26, 30, ss(0, 66, f)) + br.x, y: lerp(8, -6, ss(0, 66, f)) - 330 * (1 - ss(-9, 19, f)) + br.y, r: br.r, z: lerp(0, .07, ss(0, 66, f)) }, sol = ss(35, 57, f);
  plane(g, cam, 9, (g) => { g.fillStyle = grad(g, 0, 1100, [[0, "#5f8fcb"], [.45, "#a9c6e0"], [.8, "#fbd9ae"], [1, "#fde8c0"]]); g.fillRect(-900, -900, 2900, 3700); glow(g, 980, 520, 700, "#ffe0a0", .55); C.cloud(g, 180 + f * .25, 420, 1, "#fff3e2", 3, .75); C.cloud(g, 640 + f * .2, 300, .8, "#fff3e2", 8, .6); });
  plane(g, cam, 6, (g) => dof(g, 3, (g) => { tower(g, { yaw: .5, dist: 17, h: 1.2, ty: 4.4, fov: 1500, cx: 880, cy: 560 }, { front: "#b77d5f", mid: "#94604f", back: "#7a5058", edge: "#5c3d4c", ew: 1.3 }); }));
  plane(g, cam, 4.5, (g) => dof(g, 3, (g) => C.rooftops(g, 1060, -500, 1700, 5, { wall: "#cfa58f", roof: "#7c6a8c", h: 210, lit: .1, win: "#fff0c8" })));
  plane(g, cam, 2.6, (g) => dof(g, 4, (g) => { g.fillStyle = "#c9a08d"; g.fillRect(-700, 1010, 2500, 1700); g.fillStyle = "#b58a80"; g.fillRect(-700, 1010, 2500, 22); C.lamp(g, 1010, 1130, 1.15, 0); crowd(g, 120 + f * .8, 1070, 1.3, "#6d5472"); crowd(g, 215 + f * .8, 1075, 1.15, "#8a5b66"); crowd(g, 760 - f * .6, 1066, 1.1, "#5d5a80"); }));
  plane(g, cam, 1.7, (g) => { shape(g, [[-700, -500], [1800, -500], [1800, 60], [-700, 60]], { fill: "#8f3140", sharp: 1, w: 0 }); for (let i = 0; i < 20; i++) { const x = -640 + i * 120, sw = wob(F, i * .5) * 3; shape(g, [[x, 40], [x + 120, 40], [x + 120, 158], [x + 90, 182 + sw], [x + 60, 188 + sw], [x + 30, 182 + sw], [x, 158]], { fill: i % 2 ? "#d9545c" : "#fbeed6", sharp: 1, w: 8 }); } g.fillStyle = "rgba(60,20,60,.22)"; g.fillRect(-700, 40, 2500, 26); });
  // cadeira de palhinha
  const low = ss(37, 53, f), sw = ss(13, 31, f), x = 470, y = 1185, s = 2.3, ex = keys(f, [[0, { ...EX.calm, lid: .74 }], [28, { ...EX.think, lid: .7 }], [42, { ...EX.think, browY: .7, browT: .1, lid: .85, side: -.2 }], [58, { ...EX.sly, lid: .66, browY: .55 }]]);
  const scan = .5 * Math.sin(f * .2) * (1 - ss(33, 40, f)), look = [scan + .95 * ss(40, 48, f), lerp(.75, -.25, ss(39, 47, f))], P = { x, y, s, F, seed: 2, sit: 1, f: lerp(-.04, .3, ss(44, 58, f)), ht: lerp(.02, .05, ss(44, 60, f)), nod: lerp(.35, -.1, ss(40, 52, f)), ex, look, hL: [-138, -20 + 45 * low], hR: [138, -20 + 45 * low], bL: 1, bR: -1, key: .8, keyA: lerp(.12, .3, sol), hatSh: lerp(.26, .2, sol), hatDrop: lerp(38, 16, ss(40, 54, f)) };
  const pw = 700, ph = 640, ty = 756 + 118 * low + Math.sin(f * .07) * 3;
  const sx1 = -70 * sw, sy1 = 900 * sw ** 1.6;
  plane(g, cam, 1, (g) => {
    lit(g, (g) => { shape(g, [[210, 1300], [196, 900], [250, 800], [470, 770], [690, 800], [744, 900], [730, 1300]], { fill: "#a8673f", w: 13, inside: (g) => { for (let i = 0; i < 14; i++) { line(g, [[150 + i * 50, 760], [150 + i * 50, 1320]], 5, "rgba(70,30,30,.35)"); line(g, [[150, 770 + i * 44], [800, 770 + i * 44]], 5, "rgba(70,30,30,.35)"); } } }); actor(g, G, P); }, { mul: `rgb(${Math.round(lerp(214, 255, sol))},${Math.round(lerp(218, 240, sol))},${Math.round(lerp(236, 222, sol))})`, rim: "#fff0c0", rx: 6, ry: -5 });
    front(g, x, ty, pw, ph, ["HOJE:", "SOL EM PARIS"], sunPic, 74, 10);
    if (sw < 1) { g.save(); g.translate(x - pw / 2 + sx1, ty + 330 + sy1); g.rotate(-.42 * sw); g.translate(pw / 2, -330); front(g, 0, 0, pw, ph, ["BAILE DAS", "FLORES HOJE"], flowerPic, 74, 10); g.restore(); }
    const hy = ty + 330, gx = x - pw / 2 - 2, bk = ss(22, 38, f); grip(g, gx + sx1 * (1 - bk), hy + sy1 * (1 - bk), 44, 1); grip(g, x + pw / 2 + 2, hy, 44, -1, Math.PI, F, pulse(38, 43, 58, 62, f));
  });
  plane(g, cam, .82, (g) => { shape(g, oval(500, 1420, 640, 150, 26), { fill: "#f4ead8", w: 13, sh: [0, -34, "rgba(120,70,110,.28)"] }); g.fillStyle = "#f4ead8"; g.fillRect(-140, 1424, 1280, 0); shape(g, [[-140, 1424], [1140, 1424], [1120, 1700], [980, 2400], [20, 2400], [-120, 1700]], { fill: "#e6d6c6", w: 0, sharp: 1 }); line(g, [[-140, 1424], [-120, 1800]], 13); line(g, [[1140, 1424], [1120, 1800]], 13); for (let i = 0; i < 7; i++) line(g, [[40 + i * 165, 1550 - Math.abs(i - 3) * 14], [50 + i * 158, 2300]], 8, "rgba(120,70,110,.22)"); shape(g, oval(500, 1420, 640, 150, 26), { fill: "#f4ead8", w: 13 });
    g.save(); g.translate(890, 1400); dot(g, 6, 42, 120, "rgba(80,40,90,.2)", 26); shape(g, oval(0, 34, 112, 25), { fill: "#fff8ea", w: 10 }); shape(g, [[-62, -52], [62, -52], [48, 18], [24, 34], [-24, 34], [-48, 18]], { fill: "#fff8ea", w: 10, sh: [-12, -4, "rgba(120,80,130,.25)"] }); line(g, [[58, -36], [92, -30], [86, 4], [48, 10]], 11); shape(g, oval(0, -52, 62, 14), { fill: "#5a3428", w: 9 }); g.restore(); for (let i = 0; i < 2; i++) { const P = []; for (let k = 0; k <= 6; k++) P.push([876 + i * 32 + Math.sin(k * .9 + F * .08 + i) * 13, 1330 - k * 22]); g.save(); g.globalAlpha = .4; line(g, P, 9, "#fff"); g.restore(); } });
  // o sol sai de trás da nuvem junto com a ideia
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "multiply"; g.globalAlpha = .46 * (1 - sol); g.fillStyle = "#a9b6d2"; g.fillRect(0, 0, W, H); g.restore();
  beam(g, 1180, -160, lerp(1100, 330, sol), 1500, 90, 460, "#ffe3a0", .46 * sol); glow(g, 1040, 120, 760, "#ffd98a", .42 * sol);
  C.motes(g, F, 10, "#fff2cc", .3); partCloud(g, cl((f + 1.2) / 14) * (f ? 1 : 0), [185, 198, 214]);
}
function d1b(g, f, F) { // f: 0..48
  const acc = ss(17, 31, f);
  const br = breathe(F, 5), t = ss(0, 50, f), cam = { x: lerp(30, -14, t) + br.x, y: br.y + lerp(-26, 0, t), r: br.r, z: lerp(.12, .02, t) }, y = 1200, s = 2.3, x = 540;
  const dn = ss(1, 19, f), ry = lerp(628, 958, dn) - 16 * Math.sin(cl((f - 19) / 9) * Math.PI) * (1 - ss(19, 28, f)) , sl = lerp(120, 0, ss(1, 18, f)), rot = Math.exp(-Math.max(0, f - 24) * .05) * Math.sin((f - 24) * .24) * .022 * ss(24, 28, f) + lerp(-.035, 0, ss(2, 20, f));
  plane(g, cam, 10, (g) => { C.sky(g, "dusk", 1350); glow(g, 300, 1000, 760, "#ffd890", .6); C.cloud(g, 160 + f * .3, 330, 1.15, "#c9788f", 5, .55); C.cloud(g, 940 + f * .25, 560, 1, "#f2a98e", 9, .6); });
  plane(g, cam, 5, (g) => dof(g, 4, (g) => tower(g, { yaw: .5 + f * .0015, dist: 15, h: 1, ty: 4.6, fov: 2050, cx: 215, cy: 720 }, { edge: "#38223a", ew: 1.4 })));
  plane(g, cam, 3.6, (g) => dof(g, 4, (g) => { C.rooftops(g, 1300, -500, 1700, 11, { h: 230, lit: .55 }); C.lamp(g, 985, 1380, 1.55, 0); if (acc > 0) { g.save(); g.globalAlpha = acc; C.lamp(g, 985, 1380, 1.55); g.restore(); } }));
  const rel = ss(29, 36, f), zoom = f < 32 ? 1 : f < 37 ? 1 - .035 * ss(32, 37, f) : .965 * Math.exp(2.05 * cl((f - 37) / 10) ** 1.7), tip = ss(20, 33, f), ex = keys(f, [[4, { ...EX.sly, lid: .62 }], [16, { ...EX.proud, lid: .7 }], [27, { ...EX.sly, smile: 1, side: .5, browY: .45, lid: .6 }]]), ht = .02 + .075 * tip, P = { x, y, s, F, seed: 2, ex, look: [lerp(-.1, 0, ss(18, 26, f)), lerp(.8, .05, ss(16, 25, f))], nod: lerp(.4, 0, ss(8, 24, f)), ht, f: .06, hL: [-140 - 26 * rel, (ry - y) / s + 26 + 40 * rel], hR: [140, (ry - y) / s + 26], bL: -1, bR: 1, nearHidden: tip > 0, hatLift: 0, key: lerp(-.5, .9, acc), keyA: .3, hatSh: lerp(.36, .22, acc), hatDrop: lerp(44, 20, ss(6, 24, f)), sway: .25 * Math.sin(f * .2) * Math.exp(-f * .05) };
  plane(g, cam, 1, (g) => {
    lit(g, (g) => actor(g, G, P), { mul: mixc([214, 176, 214], [255, 224, 206], acc), rim: "#ffd28a", rx: 7, ry: -4 });
    if (tip > 0) { const tx = mix([140, (ry - y) / s + 26], [104, -300], tip); lit(g, (g) => reach(g, G, P, [tx[0] + Math.sin(tip * Math.PI) * 34, tx[1]], lerp(74, 104, tip), 1, mix(C.HANDS.relax, C.HANDS.pinch, ss(.4, 1, tip)), 1), { mul: mixc([214, 176, 214], [255, 224, 206], acc) }); }
    if (zoom <= 1) board(g, x, ry, 1.42, rot, sl, -1400);
    const gx = 300 + 66 * rel; grip(g, x - gx, ry - 6 + rot * -gx + 92 * rel, 43, 1, lerp(1.15, 1.7, rel), F, pulse(18, 22, 27, 30, f)); if (tip <= .02) grip(g, x + 300, ry - 6 + rot * 300, 43, -1, Math.PI - 1.15);
  });
  plane(g, cam, .86, (g) => { // parapeito de pedra
    g.fillStyle = grad(g, 1290, 1900, [[0, "#6f5a86"], [1, "#3d3360"]]); g.fillRect(-700, 1300, 2500, 1500); box(g, -700, 1262, 2500, 74, { fill: "#a98aa6", w: 12 }); g.fillStyle = "rgba(255,214,160,.4)"; g.fillRect(-700, 1268, 2500, 12); box(g, -700, 1700, 2500, 90, { fill: "#8a7096", w: 12 });
    for (let i = 0; i < 13; i++) { const bx = -420 + i * 165; shape(g, [[bx - 34, 1342], [bx + 34, 1342], [bx + 24, 1392], [bx + 50, 1500], [bx + 40, 1590], [bx + 22, 1640], [bx + 36, 1694], [bx - 36, 1694], [bx - 22, 1640], [bx - 40, 1590], [bx - 50, 1500], [bx - 24, 1392]], { fill: "#a98aa6", w: 11, sh: [-16, 0, "rgba(50,20,90,.35)"] }); } });
  glow(g, 1010, 700, 520, "#ffc86a", .42 * acc); C.motes(g, F, 16, "#ffe0a0", .45);
  if (zoom > 1) plane(g, cam, 1, (g) => { g.translate(x, lerp(ry + 120, 960, cl((zoom - 1) / 4))); g.scale(zoom, zoom); g.translate(-x, -(ry + 120)); board(g, x, ry, 1.42, rot, sl, -1400); });
  flood(g, PAL.red, ss(43.6, 46.8, f));
}
const d1 = (g, f, F) => f < 62 ? d1a(g, f, F) : d1b(g, f - 62, F);
// ---------- D2 ----------
const SA = C.canvas(), sil = (g, col, a, fn) => { const q = SA.getContext("2d"), m = g.getTransform(); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = "source-over"; q.clearRect(0, 0, W, H); q.setTransform(m); fn(q); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = "source-in"; q.fillStyle = col; q.fillRect(0, 0, W, H); q.globalCompositeOperation = "source-over"; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.filter = "blur(3.5px)"; g.drawImage(SA, 0, 0); g.restore(); };
function facade(g) {
  g.fillStyle = grad(g, -400, 1190, [[0, "#2c2c5c"], [1, "#574a80"]]); g.fillRect(-700, -700, 2600, 1890);
  for (let r = 0; r < 26; r++) for (let c = 0; c < 18; c++) if (hs(r * 41 + c * 7) < .3) { g.fillStyle = hs(r + c * 3) < .5 ? "rgba(255,220,255,.05)" : "rgba(10,8,40,.1)"; g.beginPath(); g.roundRect(-680 + c * 145 + (r % 2) * 72, -640 + r * 72, 136, 63, 8); g.fill(); }
  g.fillStyle = "rgba(20,14,50,.35)"; g.fillRect(-700, 300, 2600, 26); g.fillStyle = "#6a5b94"; g.fillRect(-700, 284, 2600, 18);
  for (const x of [-420, 60, 640, 1180]) { box(g, x, -140, 230, 350, { fill: x === 640 ? "#ffcf7d" : "#1d1f45", w: 12 }); line(g, [[x + 115, -140], [x + 115, 210]], 10); line(g, [[x, 20], [x + 230, 20]], 10); for (const d of [-1, 1]) { box(g, x + (d < 0 ? -104 : 242), -140, 92, 350, { fill: "#3f6b7c", w: 10 }); for (let i = 0; i < 9; i++) line(g, [[x + (d < 0 ? -88 : 258), -112 + i * 36], [x + (d < 0 ? -28 : 318), -112 + i * 36]], 6, "rgba(10,10,40,.4)"); } box(g, x - 30, 210, 290, 26, { fill: "#7b6ca5", w: 10 }); }
  // porta
  box(g, 1010, 560, 330, 640, { fill: "#6a5b94", w: 12 }); box(g, 1050, 610, 250, 590, { fill: "#34507a", w: 11 }); for (const yy of [650, 900]) box(g, 1086, yy, 178, 200, { fill: "#2a4066", w: 8 });
  g.fillStyle = "#453a6b"; g.fillRect(-700, 1090, 2600, 100); line(g, [[-700, 1090], [1900, 1090]], 8);
}
const tag = (g, k = 1, rot = -.045) => { dot(g, 206, 1212, 172, "rgba(10,6,30,.5)", 16); C.saleTag(g, 204, 1094, .62, rot); };
const cop = (x, y, s, ph, arm) => ({ x, y: y + C.walk(ph).bob * s, s, F: 0, f: .55, fL: C.walk(ph).fL, fR: C.walk(ph).fR, hL: [-40 - 30 * C.walk(ph).swing, 0], hR: arm ? [150, -96] : [60 + 26 * C.walk(ph).swing, -6], noBlink: 1 });
function d2(g, f, F) {
  const br = breathe(F, 5), t = ss(0, 75, f), cam = { x: lerp(-34, 70, t) + br.x, y: br.y, r: br.r, z: lerp(0, .06, t) }, grow = ss(0, 66, f);
  const go = Math.max(0, f - 43), x = 645 + (go < 12 ? go * go * 1.3 : 187 + (go - 12) * 31.2), ph = x / 330, w = C.walk(ph, 74), wk = ss(42, 50, f), hitL = pulse(24, 33, 47, 58, f);
  // luz das lanternas: varre a parede, passa por ele e termina na placa esquecida
  const L1 = keys(f, [[0, [120, 640]], [26, [360, 600]], [50, [650, 720]], [70, [250, 1005]], [75, [250, 1010]]]), L2 = keys(f, [[0, [-120, 1080]], [17, [330, 1040]], [33, [635, 520]], [43, [655, 520]], [60, [860, 620]], [75, [700, 760]]]);
  plane(g, cam, 1.7, (g) => { facade(g);
    g.save(); g.globalCompositeOperation = "screen"; for (const [p, r, a] of [[L1, 430, .72], [L2, 340, .5]]) { const q = g.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); q.addColorStop(0, `rgba(255,206,120,${a})`); q.addColorStop(.72, `rgba(255,170,84,${a * .66})`); q.addColorStop(.86, `rgba(255,180,110,${a * .14})`); q.addColorStop(1, "rgba(255,180,110,0)"); g.fillStyle = q; g.fillRect(p[0] - r, p[1] - r, 2 * r, 2 * r); } g.restore();
    glow(g, 200, 760, lerp(620, 1050, grow), "#ff9d4a", .42 + .26 * grow);
    sil(g, "#17112f", .62 + .24 * grow, (g) => { for (const [x0, x1, s0, s1, a, o] of [[-260, 60, .8, 1.36, 0, .3], [-40, 735, .74, 1.3, 1, .62], [-150, 385, .86, 1.6, 0, 0]]) { const s = lerp(s0, s1, grow); actor(g, CAST.policial, cop(lerp(x0, x1, grow), 1192 - 158 * s, s, f * .026 + o, a)); g.save(); g.translate(lerp(x0, x1, grow), 1192 - 158 * s); g.scale(s, s); shape(g, [[-78, -322], [-70, -404], [78, -404], [84, -322], [150, -296], [146, -280], [60, -290], [-80, -300]], { fill: "#000", sharp: 1, w: 8 }); g.restore(); } });
    g.fillStyle = grad(g, 1190, 1900, [[0, "#3c3563"], [1, "#191638"]]); g.fillRect(-700, 1188, 2600, 1500); line(g, [[-700, 1190], [1900, 1190]], 9);
    // placa esquecida, encostada na parede
    if (f >= 13) tag(g); });
  plane(g, cam, 1.25, (g) => { for (let r = 0; r < 12; r++) for (let c = 0; c < 22; c++) { const yy = 1270 + r * r * 7 + r * 44, ww = 118 + r * 14; g.fillStyle = hs(r * 17 + c) < .5 ? "rgba(150,130,205,.2)" : "rgba(10,8,40,.22)"; g.beginPath(); g.roundRect(-700 + c * ww + (r % 2) * ww / 2, yy, ww - 14, 34 + r * 6, 14); g.fill(); } g.save(); g.translate(905, 1420); g.scale(1, .55); glow(g, 0, 0, 520, "#ffb765", .42); g.restore(); g.save(); g.translate(L1[0], 1400); g.scale(1, .5); glow(g, 0, 0, 560, "#ff9d4a", .34); g.restore(); });
  plane(g, cam, 1.12, (g) => { C.lamp(g, 962, 1200, 1.85, 1); });
  const hold = ss(33, 50, f), ff = keys(f, [[17, .18], [25, -.42], [30, -.42], [43, .62]]), ex = keys(f, [[8, { ...EX.sly, lid: .7 }], [22, { ...EX.worry, lid: .94, browY: .75, browT: -.25, smile: -.1 }], [33, { ...EX.serious, lid: .56, browT: .3, smile: -.05 }], [40, { ...EX.serious, lid: .72, browT: .2, smile: .05 }], [46, { ...EX.sly, smile: .55, lid: .7 }]]), look = [keys(f, [[11, .4], [18, -1], [31, -1], [37, .9]]), keys(f, [[11, 0], [18, -.35], [31, -.35], [37, .05]])];
  const s = 1.8, y = 938 + w.bob * wk * s, lean = .02 * Math.sin(f * .06) - .035 * pulse(22, 30, 32, 40, f) + .13 * wk, P = { x, y, s, F, seed: 2, f: ff, lean, ht: .05 * hold - .03 * pulse(26, 33, 36, 42, f), ex, look, key: -1, keyA: lerp(.4, .16, hitL), hatSh: lerp(.32, .12, hitL), hatDrop: lerp(46, 8, hitL), sway: -.85 * ss(45, 54, f) - .25 * w.swing * wk + .3 * pulse(24, 29, 31, 38, f), poseL: "fist", fL: mix([-34, 150], [w.fL[0], w.fL[1] - w.bob * wk], wk), fR: mix([34, 150], [w.fR[0], w.fR[1] - w.bob * wk], wk), hL: mix([-88, 6], [-70 - 16 * w.swing, 4], wk), hR: [88, 6], bL: 1, nearHidden: ff >= 0 && hold > 0, propL: (g, a, b) => C.suitcase(g, a, b + 74, .68, { rot: .05 * wob(F, 3) + .05 * wk * w.swing }) };
  plane(g, cam, 1, (g) => { dot(g, x + 30, 1214, 170, "rgba(8,5,28,.45)", 20);
    if (x < 1700) lit(g, (g) => { actor(g, G, P); if (P.nearHidden) { const T = mix([88, 6], [116 + 34 * wk, -292 + 26 * wk], hold); reach(g, G, P, [T[0] + Math.sin(hold * Math.PI) * 40, T[1]], lerp(74, 104, hold), lerp(-1, 1, ss(0, .55, hold)), mix(C.HANDS.relax, C.HANDS.pinch, ss(.4, 1, hold)), 1); } }, { mul: mixc([172, 160, 218], [255, 232, 204], hitL), rim: "#ffc777", rx: -8, ry: -2 }); });
  plane(g, cam, .55, (g) => dof(g, 7, (g) => { g.fillStyle = "#0d0b22"; g.fillRect(-900, 1830, 2900, 900); for (let i = 0; i < 11; i++) { line(g, [[-420 + i * 190, 1900], [-420 + i * 190, 1600]], 26, "#0d0b22"); shape(g, [[-446 + i * 190, 1600], [-420 + i * 190, 1530], [-394 + i * 190, 1600]], { fill: "#0d0b22", w: 4, line: "#0d0b22", sharp: 1 }); } for (const y of [1650, 1780]) line(g, [[-700, y], [1900, y]], 20, "#0d0b22"); }));
  beam(g, -160, 1250 + 40 * wob(F, 3), L1[0] - 20, L1[1], 16, 250, "#ffe2a0", .3); beam(g, -160, 1020 + 30 * wob(F, 9), L2[0], L2[1], 14, 200, "#ffd890", .22);
  glow(g, L2[0], L2[1], 420, "#ffd890", .3 * hitL);
  if (f < 13) { const k = 1 - (1 - cl(f / 13)) ** 3, z = Math.exp(lerp(Math.log(9), Math.log(.62), k)); plane(g, cam, 1.7, (g) => { g.globalAlpha = 1; dot(g, 206, 1212, 172, `rgba(10,6,30,${.5 * k})`, 16); C.saleTag(g, lerp(540, 204, k), lerp(960 - 108 * 9, 1094, (1 - z / 9) / (1 - .62 / 9)), z, -.045 * k); }); }
  veil(g, [[0, "rgba(14,12,46,.4)"], [.3, "rgba(14,12,46,0)"], [1, "rgba(14,12,46,.1)"]]);
  flood(g, PAL.red, 1 - ss(.3, 4, f));
  const fl = cl((f - 63) / 10.6) ** 1.35; flare(g, lerp(-160, 540, ss(0, .8, fl)), lerp(1180, 900, ss(0, .8, fl)), fl); if (f >= 74) flood(g, "#ffeebb", 1);
}
// ---------- D3 ----------
const stars = (g, F, n, y1) => { for (let i = 0; i < n; i++) { g.globalAlpha = .35 + .45 * Math.sin(F * .05 + i * 1.7) ** 2; dot(g, -400 + hs(i * 3) * 1900, -400 + hs(i * 5) * y1, 1.6 + 2.6 * hs(i * 7), "#dfe6ff"); } g.globalAlpha = 1; };
const wave = (g, y, amp, F, k, col, hi) => { const P = []; for (let i = 0; i <= 180; i++) { const x = -900 + i * 16; P.push([x, y + Math.sin(x * .011 * k + F * .045 + k * 7) * amp + Math.sin(x * .023 * k - F * .031 + k) * amp * .5]); } trace(g, [...P, [2000, y + 1800], [-900, y + 1800]]); g.fillStyle = col; g.fill(); line(g, P, 5, hi, false); };
// igual a plane(), mas sem limite de aproximação (para atravessar a janela)
const deep = (g, cam, d, fn) => { const s = d / Math.max(.01, d - cam.z); g.save(); g.translate(W / 2, H / 2); g.rotate(cam.r || 0); g.scale(s, s); g.translate(-W / 2 - cam.x / d, -H / 2 - cam.y / d); fn(g); g.restore(); };
const WN = [556, 604, 33, 52]; // janela: centro e meia-largura/altura
function cell(g, f, F) { // interior, f local do plano
  const sweep = pulse(70, 80, 84, 95, f);
  g.fillStyle = grad(g, 0, 1200, [[0, "#262c52"], [1, "#3f4872"]]); g.fillRect(-900, -900, 2900, 3700);
  for (let r = 0; r < 24; r++) for (let c = 0; c < 16; c++) { g.fillStyle = `rgba(${hs(r * 13 + c * 5) < .5 ? "210,220,255,.05" : "8,8,34,.13"})`; g.beginPath(); g.roundRect(-800 + c * 178 + (r % 2) * 89, -760 + r * 84, 168, 74, 8); g.fill(); }
  // luar recortado pela grade
  g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .5 + .35 * sweep; const q = [[215, 150], [700, 210], [760, 930], [275, 870]]; for (let i = 0; i < 4; i++) { const a = i / 4 + .018, b = (i + 1) / 4 - .018, m = (k) => [lerp(q[0][0], q[1][0], k), lerp(q[0][1], q[1][1], k)], n = (k) => [lerp(q[3][0], q[2][0], k), lerp(q[3][1], q[2][1], k)]; trace(g, [m(a), m(b), n(b), n(a)]); g.fillStyle = grad(g, 150, 930, [[0, "#8fa6e6"], [1, "#5a6cae"]]); g.fill(); } g.restore();
  // desenho a giz: a torre à venda, e risquinhos dos dias
  g.save(); g.translate(872, 560); g.rotate(.03); g.globalAlpha = .82; const ck = "#e9e6da", l = (P, w = 7) => line(g, P, w, ck, false); line(g, [[-88, 150], [-46, 20], [-20, -90], [0, -230]], 7, ck); line(g, [[88, 150], [46, 20], [20, -90], [0, -230]], 7, ck); l([[-60, 58], [60, 58]]); l([[-32, -50], [32, -50]]); line(g, [[-52, 150], [-36, 96], [0, 78], [36, 96], [52, 150]], 6, ck); l([[-46, 20], [32, -50]], 4); l([[46, 20], [-32, -50]], 4); l([[-14, -110], [11, -165]], 4); l([[14, -110], [-11, -165]], 4); g.restore();
  g.save(); g.translate(872, 770); g.rotate(-.03); g.globalAlpha = .9; g.lineWidth = 6; g.strokeStyle = "#e58a8a"; g.lineJoin = "round"; g.strokeRect(-104, -34, 208, 66); text(g, "VENDE-SE", 0, 1, 33, "#f0c4b8"); g.restore();
  g.save(); g.globalAlpha = .5; for (let k = 0; k < 4; k++) { for (let i = 0; i < 4; i++) line(g, [[64 + k * 0 + i * 17, 330 + k * 84], [60 + i * 17, 384 + k * 84]], 5, "#e9e6da"); if (k < 3) line(g, [[52, 372 + k * 84], [130, 340 + k * 84]], 5, "#e9e6da"); } g.restore();
  // chão
  g.fillStyle = grad(g, 1180, 1800, [[0, "#2a2f55"], [1, "#12142e"]]); g.fillRect(-900, 1180, 2900, 1600); line(g, [[-900, 1180], [2000, 1180]], 8, "#14162f");
  for (let i = 0; i < 9; i++) line(g, [[540 + (i - 4) * 210, 1184], [540 + (i - 4) * 420, 1960]], 5, "rgba(8,8,34,.4)", false); for (const yy of [1262, 1390, 1580]) line(g, [[-900, yy], [2000, yy]], 5, "rgba(8,8,34,.4)", false);
  g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .34 + .3 * sweep; for (let i = 0; i < 4; i++) { const a = i / 4 + .02, b = (i + 1) / 4 - .02; trace(g, [[lerp(300, 700, a), 1330], [lerp(300, 700, b), 1330], [lerp(330, 960, b), 1800], [lerp(330, 960, a), 1800]]); g.fillStyle = grad(g, 1330, 1800, [[0, "#7288cc"], [1, "#39467e"]]); g.fill(); } g.restore();
  // cama
  const y = 985; dot(g, 500, 1262, 560, "rgba(6,6,26,.4)", 34); for (const x of [-10, 940]) { line(g, [[x, 860], [x, 1262]], 30, BK); line(g, [[x, 868], [x, 1254]], 14, "#6a7296"); } box(g, -20, 1000, 970, 92, { fill: "#8791b8", r: 34, w: 12 }); g.save(); g.beginPath(); g.roundRect(-20, 1000, 970, 92, 34); g.clip(); for (let i = 0; i < 12; i++) { g.fillStyle = "rgba(40,46,90,.3)"; g.fillRect(-10 + i * 88, 990, 30, 110); } g.restore(); box(g, -26, 1080, 982, 32, { fill: "#4e5680", w: 10 }); shape(g, [[-4, 1002], [10, 926], [150, 916], [200, 960], [190, 1008]], { fill: "#c5cce6", w: 11, sh: [-10, -12, "rgba(40,46,100,.3)"] });
  const s = 2.1, x = 440, up = ss(62, 78, f), sm = ss(90, 106, f), tch = ss(82, 95, f), ex = mix(mix({ ...EX.shame, smile: -.25, browT: -.5, lid: .4 }, { ...EX.calm, lid: .72, smile: .05, browT: -.25 }, up), { ...EX.sly, smile: .5, lid: .6, browT: 0, browY: .3 }, sm);
  const sd = ss(76, 85, f), hR = mix([40, 36], [lerp(150, 166, ss(96, 114, f)), lerp(-134, -162, ss(96, 114, f))], tch), P = { x, y, s, F, seed: 5, sit: 1, front: 1, ex, look: [lerp(-.1, .95, sd), lerp(.8, -.15, up) + .1 * sd], nod: lerp(.75, .05, up), ht: lerp(-.05, .035, ss(66, 90, f)), f: lerp(.02, .34, ss(80, 94, f)), lean: lerp(-.02, .015, up) + .03 * tch, hL: [-36, 34], hR: [hR[0] + 14 * Math.sin(tch * Math.PI), hR[1]], bL: 1, bR: lerp(-1, 1, ss(.05, .5, tch)), poseR: mix(C.HANDS.relax, C.HANDS.point, ss(.35, .9, tch)), key: lerp(-.7, .8, ss(72, 92, f)), keyA: .34 };
  lit(g, (g) => { // pernas sentadas de frente
    g.save(); g.translate(x, y); g.scale(s, s); for (const d of [-1, 1]) { const T = [[d * 24, -6], [d * 44, 40], [d * 42, 122]]; line(g, T, 42, BK, false); line(g, T, 26, "#a2a6b6", false); for (let i = 0; i < 3; i++) line(g, [[d * 43 - 12, 62 + i * 20], [d * 43 + 12, 62 + i * 20]], 8, "#5a6078"); shape(g, [[d * 42 - 22, 112], [d * 42 + 22, 112], [d * 46 + 26, 132], [d * 46 - 26, 132]], { fill: BK, w: 5 }); } g.restore(); actor(g, CAST.preso, P); }, { mul: "#c4cdf2", rim: "#e6eeff", rx: -9, ry: -7 });
  // lampião
  glow(g, 905, 1130, 420, "#ff9d4a", .4 + .04 * wob(F, 3, 3)); g.save(); g.translate(905, 1170); box(g, -62, 14, 124, 92, { fill: "#6b4632", w: 11 }); line(g, [[-24, -92], [0, -118], [24, -92]], 8); box(g, -26, -92, 52, 78, { fill: "#ffcf80", r: 10, w: 9 }); dot(g, 0, -48, 9, "#fff6d8", 18 + 2 * wob(F, 1, 3)); box(g, -34, -16, 68, 28, { fill: "#3a3d55", w: 9, r: 6 }); box(g, -28, -106, 56, 16, { fill: "#3a3d55", w: 8, r: 4 }); g.restore();
  beam(g, 150, -200, 560, 1100, 150, 330, "#a9bdf5", .16 + .2 * sweep); C.motes(g, F, 14, "#dfe6ff", .35);
  // o facho do farol atravessa a cela uma única vez, com a sombra das grades
  if (f > 66 && f < 100) { const k = (f - 67) / 32, cx = lerp(-520, 1640, .5 - .5 * Math.cos(Math.PI * cl(k)) * .8 - (.5 - k) * .2), a = pulse(67, 73, 92, 99, f) * .5; g.save(); g.globalCompositeOperation = "screen"; g.transform(1, 0, -.16, 1, 150, 0); g.fillStyle = hgrad(g, cx - 430, cx + 430, [[0, "rgba(255,226,160,0)"], [.38, `rgba(255,226,160,${a})`], [.62, `rgba(255,226,160,${a})`], [1, "rgba(255,226,160,0)"]]); g.fillRect(cx - 430, -900, 860, 3800); g.restore(); }
  // o luar da parede cresce e vira a folha da certidão
  const mo = cl((f - 107.4) / 11.8) ** 2.1; if (mo > 0) { const A0 = [[215, 150], [700, 210], [760, 930], [275, 870]], B0 = [[-160, -220], [1240, -220], [1240, 2300], [-160, 2300]], Q = A0.map((p, i) => mix(p, B0[i], mo)); g.save(); g.globalAlpha = ss(-.06, .72, mo) * ss(0, .03, mo); trace(g, Q); g.fillStyle = mixc([143, 166, 230], [243, 230, 200], ss(.05, .6, mo)); g.fill(); g.restore(); if (f >= 117.5) flood(g, "#f3e6c8", 1); }
}
function d3(g, f, F) {
  const br = breathe(F, 4), d = 4, e = ez(3, 64, f), S = Math.exp(Math.log(35) * e) * (1 + .12 * f / 63), z = d - d / S, k = ss(7, 50, f), [wx, wy, ww, wh] = WN, px = lerp(wx, 540, k), py = lerp(wy + 40, 830, ss(18, 60, f)), cam = { x: d * (wx - 540 - (px - 540) / S) - br.x * d / S, y: d * (wy - 960 - (py - 960) / S) - br.y * d / S, z, r: br.r }, th = F * .105 - 1.2;
  if (S < 35.5) {
    plane(g, { ...cam, z: z * .5 }, 30, (g) => { C.sky(g, "night", 1000); stars(g, F, 70, 1150); glow(g, 830, 330, 420, "#aebcff", .6); dot(g, 830, 330, 78, "#f4f1e2"); dot(g, 806, 312, 13, "#d9d6d2"); dot(g, 852, 352, 18, "#d9d6d2"); C.cloud(g, 780 + f * .5, 420, 1.2, "#3c4478", 4, .85); C.cloud(g, 180 + f * .4, 260, 1.3, "#333a6c", 7, .75); g.fillStyle = "#28325f"; g.fillRect(-900, 860, 2900, 1500); });
    plane(g, cam, 4.4, (g) => { wave(g, 880, 3, F, 1.6, "#2d3a6b", "rgba(170,190,240,.35)"); g.save(); g.globalAlpha = .5; for (let i = 0; i < 16; i++) line(g, [[830 + (hs(i) - .5) * (60 + i * 14) - 40, 892 + i * 13], [830 + (hs(i) - .5) * (60 + i * 14) + 40, 892 + i * 13]], 5, "#dfe4ff"); g.restore(); });
    deep(g, cam, 4, (g) => { // ilha, farol e prisão
      const lx = 262, ly = 392, c = Math.cos(th), sn = Math.sin(th);
      if (S < 9) for (const q of [1, -1]) { const L = 1100 * c * q; if (Math.abs(c) > .06) beam(g, lx, ly, lx + L, ly - 40 * sn * q, 8, 40 + 100 * Math.abs(c), "#ffeebb", .75 * Math.min(1, Math.abs(c) * 2.2)); }
      shape(g, [[lx - 34, 760], [lx - 22, 430], [lx + 22, 430], [lx + 34, 760]], { fill: "#cfd3ea", sharp: 1, w: 8, inside: (g) => { g.fillStyle = "#b5525f"; g.fillRect(lx - 60, 500, 120, 56); g.fillRect(lx - 60, 620, 120, 56); g.fillStyle = "rgba(30,30,80,.34)"; g.fillRect(lx - 60, 400, 52, 400); } }); box(g, lx - 34, 418, 68, 16, { fill: "#454c78", w: 6 }); box(g, lx - 18, 372, 36, 46, { fill: "#ffe9a8", w: 6 }); shape(g, [[lx - 28, 372], [lx, 344], [lx + 28, 372]], { fill: "#b5525f", sharp: 1, w: 6 }); if (S < 9) glow(g, lx, ly, 90 + 110 * Math.max(0, sn) ** 3, "#ffe9a8", .95);
      box(g, 356, 520, 420, 280, { fill: "#6b729c", w: 8 }); g.fillStyle = "rgba(24,24,70,.28)"; g.fillRect(360, 524, 60, 270); shape(g, [[338, 520], [352, 494], [780, 494], [794, 520]], { fill: "#454c78", sharp: 1, w: 7 }); box(g, 776, 600, 130, 200, { fill: "#5a618c", w: 8 }); box(g, 768, 584, 146, 18, { fill: "#454c78", w: 6 }); box(g, 730, 420, 34, 76, { fill: "#6b729c", w: 7 });
      for (let r = 0; r < 26; r++) for (let q = 0; q < 24; q++) if (hs(r * 31 + q * 3) < .35) { g.fillStyle = "rgba(20,20,60,.13)"; g.fillRect(362 + q * 17 + (r % 2) * 8, 528 + r * 10.4, 15, 8.6); }
      const win = (x, y, w, h) => { box(g, x - w, y - h, 2 * w, 2 * h, { fill: "#1b1e42", w: 5 }); for (const a of [-.45, 0, .45]) line(g, [[x + a * w, y - h], [x + a * w, y + h]], 2.6); }; for (const x of [420, 712]) win(x, 604, 25, 40); for (const x of [420, 488, 556, 624, 712]) win(x, 736, 19, 27); win(842, 676, 20, 30);
      // janela dele
      const m = g.getTransform(), pt = m.transformPoint(new DOMPoint(wx, wy)); g.save(); g.beginPath(); g.rect(wx - ww, wy - wh, 2 * ww, 2 * wh); g.fillStyle = "#ffcf80"; g.fill(); g.clip(); const inA = ss(1.6, 4.5, S); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.translate(pt.x, pt.y); const kI = lerp(.3, 1, ss(0, 1, Math.log(S) / Math.log(35))) * 1; g.scale(kI, kI); g.translate(-540, -830); if (inA > 0) { g.globalAlpha = 1; cell(g, f, F); } g.restore(); if (inA < 1) { g.globalAlpha = 1 - inA; g.fillStyle = "#ffcf80"; g.fillRect(wx - ww, wy - wh, 2 * ww, 2 * wh); } g.restore();
      box(g, wx - ww - 3, wy - wh - 3, 2 * ww + 6, 2 * wh + 6, { w: 6, line: BK, r: 2 }); box(g, wx - ww - 11, wy + wh + 3, 2 * ww + 22, 9, { fill: "#8b92bd", w: 4 });
      for (const a of [-27.5, -19, 19, 27.5]) { line(g, [[wx + a, wy - wh], [wx + a, wy + wh]], 4.6); line(g, [[wx + a - .7, wy - wh], [wx + a - .7, wy + wh]], 1.5, "#7f88b5"); }
      if (S < 7) glow(g, wx, wy, 130, "#ffb45a", .45 * (1 - ss(3, 7, S)));
      if (S < 9) { shape(g, [[60, 910], [130, 812], [220, 770], [300, 752], [420, 790], [560, 782], [700, 796], [820, 772], [930, 806], [1010, 860], [1060, 914], [560, 960]], { fill: "#353a63", w: 8, sh: [-14, -22, "rgba(10,10,40,.4)"] }); for (const [a, b, c2] of [[180, 830, 60], [400, 848, 90], [640, 840, 80], [860, 836, 60]]) line(g, [[a, b], [a + c2 * .5, b - 16], [a + c2, b + 6]], 6, "rgba(180,195,240,.3)"); }
    });
    if (S < 9) for (const [D, y, a, c, h] of [[3.5, 912, 5, "#2b3767", ".4"], [2.9, 962, 9, "#26315e", ".36"], [2.2, 1040, 14, "#202a54", ".34"], [1.6, 1150, 20, "#1a2348", ".3"], [1.1, 1310, 28, "#141b3b", ".28"]]) {
      plane(g, cam, D, (g) => wave(g, y, a, F, 2.4 / D ** .4, c, `rgba(170,190,240,${h})`));
      plane(g, cam, D - .15, (g) => { for (let i = 0; i < 4; i++) { const x = -300 + ((i * 520 + F * (1 + i * .3) + D * 300) % 2100); g.save(); g.globalAlpha = .13 * (1 - ss(5, 9, S)); g.translate(x, y - 30); g.scale(1, .2); const q = g.createRadialGradient(0, 0, 0, 0, 0, 420); q.addColorStop(0, "#c4cff5"); q.addColorStop(1, "rgba(196,207,245,0)"); g.fillStyle = q; g.fillRect(-420, -420, 840, 840); g.restore(); } });
    }
  } else { g.save(); const kI = (1 + .035 * ss(60, 118, f)); g.translate(540 + br.x, 830 + br.y); g.rotate(br.r); g.scale(kI, kI); g.translate(-540, -830); cell(g, f, F); g.restore(); }
  if (f < 13) { const k = (1 - cl((f - .6) / 11)) ** 1.6; flare(g, lerp(262, 540, k * k), lerp(392, 900, k * k), k); }
}
// ---------- D4 ----------
const T1 = "APRENDIZ DE", T2 = "VENDEDOR", K1 = [...T1].map((_, i) => 36 + i * 2), K2 = [...T2].map((_, i) => 64 + i * 2.25), MONO = "'Liberation Mono','DejaVu Sans Mono',monospace", CW = 72, X0 = 172;
const typed = (g, s, K, x, y, f, sd) => { [...s].forEach((c, i) => { if (f < K[i] || c === " ") return; const a = hs(sd + i); g.save(); g.globalAlpha = .86 + .14 * a; g.translate(x + i * CW, y + (hs(sd * 3 + i) - .5) * 5); g.rotate((hs(sd * 5 + i) - .5) * .02); g.font = `bold 118px ${MONO}`; g.textAlign = "center"; g.textBaseline = "alphabetic"; g.fillStyle = "#221a2c"; g.strokeStyle = "#221a2c"; g.lineWidth = 3.4; g.lineJoin = "round"; g.fillText(c, 0, 0); g.strokeText(c, 0, 0); g.restore(); }); };
function certificate(g, f) { // origem: papel com topo em y=0, largura 940 (x 70..1010)
  g.save(); g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 40; g.shadowOffsetY = 18; g.fillStyle = "#f3e6c8"; g.fillRect(70, 0, 940, 2400); g.restore();
  g.save(); g.beginPath(); g.rect(70, 0, 940, 2400); g.clip(); for (let i = 0; i < 26; i++) { g.globalAlpha = .06; dot(g, 70 + hs(i * 3) * 940, hs(i * 7) * 1300, 20 + hs(i) * 80, "#a5713f"); } g.globalAlpha = 1; g.restore();
  g.lineWidth = 11; g.strokeStyle = BK; g.strokeRect(70, 0, 940, 2400); g.lineWidth = 6; g.strokeStyle = "#8a6a55"; g.strokeRect(100, 30, 880, 2400); g.lineWidth = 2.5; g.strokeRect(112, 42, 856, 2400);
  g.save(); g.translate(540, 122); for (const d of [-1, 1]) line(g, [[d * 52, 0], [d * 150, 0], [d * 300, 0]], 5, "#8a6a55"); dot(g, 0, 0, 32, "#8a6a55"); dot(g, 0, 0, 24, "#f3e6c8"); shape(g, Array.from({ length: 10 }, (_, i) => { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 8 : 18; return [Math.cos(a) * r, Math.sin(a) * r]; }), { fill: "#8a6a55", w: 0, sharp: 1 }); g.restore();
  text(g, "CERTIDÃO", 540, 228, 128, "#2b2030"); text(g, "DE ÓBITO", 540, 356, 128, "#2b2030"); line(g, [[150, 446], [930, 446]], 6, "#8a6a55");
  const row = (l, y) => { text(g, l, 150, y, 46, "#5d4450", { align: "left" }); }; row("NOME:", 510); line(g, [[350, 536], [930, 536]], 4, "#a58a72"); g.fillStyle = "#221a2c"; g.beginPath(); g.roundRect(366, 484, 520, 44, 6); g.fill();
  row("IDADE:", 604); line(g, [[350, 630], [930, 630]], 4, "#a58a72"); g.font = `bold 60px ${MONO}`; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = "#221a2c"; g.fillText("57 ANOS", 372, 622);
  text(g, "PROFISSÃO:", 150, 728, 74, "#a5313f", { align: "left" }); line(g, [[150, 916], [930, 916]], 4, "#a58a72"); line(g, [[150, 1046], [930, 1046]], 4, "#a58a72"); typed(g, T1, K1, X0 + 8, 900, f, 11); typed(g, T2, K2, X0 + 8, 1030, f, 47);
  for (let i = 0; i < 6; i++) line(g, [[150, 1170 + i * 100], [930, 1170 + i * 100]], 4, "#a58a72");
}
function machine(g, sx, up, side, F) { // corpo da máquina; sx = ponto da batida (batida em y 900)
  g.save(); g.translate(sx, 0);
  shape(g, [[-1500, 1090], [-430, 1090], [-330, 1130], [-190, 1010], [190, 1010], [330, 1130], [430, 1090], [1500, 1090], [1500, 2700], [-1500, 2700]], { fill: "#23253f", sharp: 1, w: 13, inside: (g) => { g.fillStyle = grad(g, 1000, 1500, [[0, "rgba(255,196,120,.28)"], [.16, "rgba(255,196,120,.06)"], [1, "rgba(0,0,0,.3)"]]); g.fillRect(-1500, 1000, 3000, 700); } });
  shape(g, [[-186, 1090], [0, 1040], [186, 1090], [230, 1230], [0, 1290], [-230, 1230]], { fill: "#0f1022", w: 11 }); for (let i = -9; i <= 9; i++) { const a = i / 9; line(g, [[a * 196, 1218 - Math.abs(a) * 22], [a * 120, 1098 - Math.abs(a) * 4]], 7, i % 2 ? "#8b90ad" : "#6b708f"); }
  for (const d of [-1, 1]) { dot(g, d * 390, 1128, 104, BK, 40); dot(g, d * 390, 1122, 94, "#3b3f63", 33); dot(g, d * 390, 1120, 60, "#1a1b30", 20); dot(g, d * 390, 1118, 14, "#c8a45a", 6); line(g, [[d * 300, 1108], [d * 140, 990], [d * 52, 948]], 20, "#17131c"); line(g, [[d * 300, 1104], [d * 140, 986], [d * 52, 944]], 7, "#a5313f"); }
  // martelinho (só aparece quando sobe)
  if (up > .1) {
  const bx = side * 120, ex = lerp(side * 104, 0, up), ey = lerp(1172, 908, up); line(g, [[bx * .8, 1180], [lerp(bx * .8, bx * .35, up), lerp(1150, 1040, up)], [ex, ey]], 19, BK); line(g, [[bx * .8, 1180], [lerp(bx * .8, bx * .35, up), lerp(1150, 1040, up)], [ex, ey]], 9, "#c3c7da"); g.save(); g.translate(ex, ey - 4); g.rotate(side * (1 - up) * .7); box(g, -21, -34, 42, 48, { fill: "#d5d8e6", w: 8, r: 5 }); g.restore(); }
  // guia
  for (const d of [-1, 1]) { shape(g, [[d * 30, 1010], [d * 62, 1010], [d * 56, 926], [d * 40, 918]], { fill: "#9aa0bd", w: 9, sharp: 1 }); } box(g, -72, 1000, 144, 34, { fill: "#6b708f", w: 9, r: 8 });
  // teclas
  for (let r = 0; r < 3; r++) for (let i = 0; i < 17; i++) { const x = -960 + i * 120 + r * 40, y = 1500 + r * 116; dot(g, x, y + 14, 48, BK, 42); dot(g, x, y, 47, "#c8a45a", 39); dot(g, x, y - 1, 38, "#f2e8cf", 31); } g.restore();
}
function d4(g, f, F) {
  const br = breathe(F, 3), dn = ss(10, 34, f), push = ss(82, 140, f), foc = ss(84, 104, f), acd = ss(3, 22, f), far0 = 1 - ss(-3, 15, f), n1 = K1.filter((k) => f >= k).length, n2 = K2.filter((k) => f >= k).length;
  const step = (K) => K.reduce((a, k) => a + ss(k + .2, k + 2.1, f), 0), ret = ss(57.6, 63.4, f), pos = step(K1) * (1 - ret) + step(K2), sx = X0 + 8 + pos * CW, roll = 130 * ret + 34 * ss(86, 112, f);
  const all = [...K1, ...K2], last = all.filter((k) => f >= k).pop(), next = all.find((k) => f < k), up = Math.max(last !== undefined ? 1 - ss(0, 1.9, f - last) * .92 : 0, next !== undefined && next - f < 1.3 ? .35 : 0) * (T1.length && last === K1[8] ? .3 : 1), side = hs((n1 + n2) * 7 + 3) < .5 ? -1 : 1, thump = last !== undefined ? Math.max(0, 1 - (f - last) / 2) * 2 : 0;
  const cam = { x: lerp(-16, 12, ss(0, 140, f)) + br.x, y: lerp(-430, -104, dn) + 14 * push - 70 * far0 + br.y, r: br.r + lerp(-.022, 0, dn) - .008 * push, z: lerp(0, .012, dn) + .03 * push + .3 * far0 };
  plane(g, cam, 3, (g) => { g.fillStyle = grad(g, -900, 1400, [[0, "#1a1734"], [.5, "#3a2745"], [1, "#4d3040"]]); g.fillRect(-1000, -1500, 3100, 4500); for (let i = 0; i < 18; i++) { g.fillStyle = "rgba(255,190,150,.035)"; g.fillRect(-900 + i * 170, -1500, 84, 4000); } });
  plane(g, cam, 2, (g) => dof(g, 6, (g) => { // abajur e o chapéu pendurado
    glow(g, 900, 330, 1000, "#ffae5a", .55); line(g, [[985, 900], [1000, 500], [960, 250]], 24, "#b98a45"); shape(g, [[780, 300], [860, 110], [1040, 110], [1130, 300]], { fill: "#2f7f63", sharp: 1, w: 12 }); g.fillStyle = "#ffe9ae"; g.fillRect(790, 296, 332, 22);
    line(g, [[270, -70], [270, -30]], 16, "#b98a45"); g.save(); g.translate(270, 66); g.rotate(-.1); shape(g, [[-92, 0], [-90, -84], [-58, -124], [0, -106], [58, -124], [90, -84], [92, 0]], { fill: "#2b3a70", w: 12 }); shape(g, [[-90, -2], [90, -2], [90, -34], [-90, -34]], { fill: PAL.red, w: 6, sharp: 1 }); shape(g, [[-158, -14], [0, 6], [158, -14], [132, 18], [0, 28], [-132, 18]], { fill: "#33447c", w: 12 }); g.restore();
    g.fillStyle = "#4a2c33"; g.fillRect(-1000, 900, 3100, 1500); }));
  plane(g, cam, 1, (g) => { // cilindro atrás do papel, papel, barra e máquina
    box(g, -60, 850, 1200, 190, { fill: "#17182c", r: 26, w: 13 }); g.fillStyle = "rgba(255,200,140,.16)"; g.fillRect(-50, 872, 1180, 20); for (const d of [-1, 1]) { box(g, 540 + d * 650 - 52, 880, 104, 130, { fill: "#2b2d4d", r: 20, w: 12 }); for (let i = 0; i < 4; i++) line(g, [[540 + d * 650 - 34 + i * 22, 896], [540 + d * 650 - 34 + i * 22, 994]], 6, "rgba(0,0,0,.4)"); }
    g.save(); g.beginPath(); g.rect(-900, -3000, 3000, 4036); g.clip(); g.translate(0, -roll - thump * .5); certificate(g, f); g.restore();
    g.fillStyle = grad(g, 930, 1036, [[0, "rgba(40,16,40,0)"], [1, "rgba(40,16,40,.55)"]]); g.fillRect(70, 930, 940, 106);
    machine(g, sx, up, side, F); });
  // luz: poça quente no papel, sombra nas bordas
  g.save(); g.globalCompositeOperation = "multiply"; const lx = lerp(620, 520, dn), ly = lerp(700, 900, foc), q = g.createRadialGradient(lx, ly, lerp(260, 190, foc), lx, ly + 60, lerp(1250, 900, foc)); q.addColorStop(0, "#fff4e0"); q.addColorStop(.45, "#f0c9a4"); q.addColorStop(.8, "#7d5a78"); q.addColorStop(1, "#3a2c58"); g.fillStyle = q; g.fillRect(0, 0, W, H); g.restore();
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "multiply"; g.globalAlpha = .55 * (1 - acd); g.fillStyle = "#6f6a9e"; g.fillRect(0, 0, W, H); g.restore();
  glow(g, 880, 260, 900, "#ffb765", .24 * acd * (1 - .5 * foc) + .012 * wob(F, 2, 2)); C.motes(g, F, 14, "#ffe2ae", .32);
  veil(g, [[0, "rgba(14,10,34,.2)"], [.25, "rgba(14,10,34,0)"], [.62, "rgba(14,10,34,0)"], [1, "rgba(14,10,34,.5)"]]); flood(g, "#f3e6c8", 1 - ss(.3, 7, f));
}
// ---------- D5 ---------- (termina exatamente no quadro 0 de A1: A.V0, balanço contínuo e entardecer de volta)
const VN = { yaw: .3, dist: 15.5, h: .34, ty: 3.15, fov: 1700, cx: 640, cy: 800, roll: 0 };
const fallenHat = (g, x, y, s, rot) => { g.save(); g.translate(x, y); g.scale(s, s); g.rotate(rot); shape(g, [[-72, -10], [-72, -74], [-46, -104], [0, -88], [46, -104], [72, -74], [72, -10], [0, 4]], { fill: G.hatC, w: 12, sh: [-14, 0, "rgba(10,5,40,.34)"] }); shape(g, [[-72, -34], [0, -26], [72, -34], [73, -9], [0, 2], [-73, -9]], { fill: G.band, w: 6 }); shape(g, [[-124, -18], [-70, -10], [0, -3], [70, -10], [124, -18], [106, 10], [0, 18], [-106, 10]], { fill: G.hatC, w: 12 }); g.restore(); };
function d5(g, f, F) {
  const q = F - 1500, e = .5 * ez(0, 70, f) + .5 * ss(0, 70, f), V = mix(VN, A.V0, e), n = 1 - ss(20, 64, f), b = 1 - e; V.dist = Math.exp(lerp(Math.log(VN.dist), Math.log(A.V0.dist), e)); V.cy += wob(F, 4) * 5 * b; V.cx += wob(F, 1) * 5 * b;
  const L = 1 - ss(18, 60, f); A.cenaTorre(g, V, q, { noite: n, semPlaca: 1 });
  if (L > .002) { const m = C.project(V, [0, 3, 0]); g.save(); g.globalAlpha = L; lit(g, (g) => tower(g, V, { front: "rgba(255,196,96,.5)", mid: "rgba(255,166,76,.34)", back: "rgba(255,150,60,.2)", edge: null, lights: 1, F })); g.restore(); glow(g, m[0], m[1], lerp(900, 1300, e), "#ffb14e", .42 * L); }
  A.placa(g, V, q); A.passaros(g, V, q); C.motes(g, q, 16, "#ffe3b0", .45 * ss(10, 60, f));
  const p = C.project({ ...V, yaw: 0 }, [-.62, 0, VN.dist - 4.9]);
  if (p[2] > .25) dot(g, p[0] + 14, p[1] + p[3] * .055, p[3] * .7, `rgba(14,8,40,.5)`, p[3] * .08);
  if (p[2] > .25) lit(g, (g) => fallenHat(g, p[0], p[1], p[3] * .0047, -.05 + .012 * wob(F, 5)), { mul: C.SKIES && `rgb(${Math.round(lerp(255, 176, n))},${Math.round(lerp(226, 172, n))},${Math.round(lerp(222, 232, n))})`, rim: "#ffcf86", rx: 6, ry: -5 });
}
export const shots = [{ a: 985, b: 1095, draw: d1 }, { a: 1095, b: 1170, draw: d2 }, { a: 1170, b: 1290, draw: d3 }, { a: 1290, b: 1430, draw: d4 }, { a: 1430, b: 1500, draw: d5 }];
