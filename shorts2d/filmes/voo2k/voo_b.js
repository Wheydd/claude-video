// voo_b.js: B1 a maleta e o pedido, B2 a troca na pista e a decolagem, B3 o salto
import * as C from "./cine.js"; import * as K from "./voo_kit.js";
const { W, H, BK, PAL, EX, TAU, ss, keys, mix, lerp, cl, hs, wob, pulse, settle, plane, breathe, dof, lit, glow, beam, shape, line, dot, box, text, oval, grad, hgrad, actor, trace } = C;
const M = K.CAST.homem, A = K.CAST.aeromoca, ex = (o, b = EX.calm) => ({ ...b, ...o });
// ---------- auxiliares ----------
const full = (g, fn) => { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); fn(g); g.restore(); };
const flat = (g, col, a) => { if (a > 0) full(g, (g) => { g.globalAlpha = cl(a); g.fillStyle = col; g.fillRect(0, 0, W, H); }); };
const tint = (g, col, a) => { if (a > 0) full(g, (g) => { g.globalCompositeOperation = "multiply"; g.globalAlpha = cl(a); g.fillStyle = col; g.fillRect(0, 0, W, H); }); };
const mc = (a, b, t) => `rgb(${a.map((v, i) => Math.round(lerp(v, b[i], t))).join(",")})`;
// luz colorida só sobre o que já está na camada do lit
const wash = (g, x0, y0, x1, y1, rgb, a) => { if (a <= 0) return; g.save(); g.globalCompositeOperation = "source-atop"; const q = g.createLinearGradient(x0, y0, x1, y1); q.addColorStop(0, `rgba(${rgb},${a})`); q.addColorStop(.5, `rgba(${rgb},${a * .55})`); q.addColorStop(1, `rgba(${rgb},0)`); g.fillStyle = q; g.fillRect(-4000, -4000, 9000, 9000); g.restore(); };
// nuvens que tomam a tela: k 0..1
const veil = (g, col, k, dx, dy, F, sd = 1) => { if (k <= 0) return; full(g, (g) => { for (let i = 0; i < 26; i++) { const d = .7 + hs(sd + i * 3) * .9, u = 1 - k, x = (i % 4) * 340 + hs(sd + i) * 200 - 40 + dx * u * d + wob(F, i) * 14, y = Math.floor(i / 4) * 330 + hs(sd + i * 7) * 180 - 60 + dy * u * d, r = 300 + hs(sd + i * 5) * 260; glow(g, x, y, r, col, .8 * cl(k * 3), "source-over"); glow(g, x + r * .3, y + r * .2, r * .7, col, .6 * cl(k * 3), "source-over"); } }); flat(g, col, cl((k - .4) / .6) ** 1.6); };

// =============== B1: a maleta e o pedido ===============
const chute = (g, s, F) => { g.save(); g.scale(s, s); g.rotate(Math.sin(F * .06) * .05); // paraquedas aberto com a mochila
  for (const x of [-92, -46, 0, 46, 92]) line(g, [[x, -22], [x * .22, 62]], 5); shape(g, [[-100, -16], [-96, -62], [-56, -102], [0, -114], [56, -102], [96, -62], [100, -16], [68, -30], [34, -16], [0, -28], [-34, -16], [-68, -30]], { fill: "#d9545c", w: 10, sh: [-13, -7, "rgba(60,10,60,.28)"], inside: (g) => { g.fillStyle = "#fbeed6"; for (const d of [-1, 1]) { g.beginPath(); g.moveTo(0, -118); g.quadraticCurveTo(d * 62, -90, d * 68, -10); g.lineTo(d * 34, -8); g.quadraticCurveTo(d * 32, -80, 0, -118); g.fill(); } } });
  box(g, -29, 54, 58, 56, { fill: "#6d7d4e", r: 13, w: 9 }); box(g, -17, 74, 34, 24, { fill: "#8a9b62", r: 6, w: 5 }); g.restore(); };
const bubble = (g, x, y, r, k, F, sd, tail, fn) => { if (k <= .01) return; g.save(); g.translate(x, y + Math.sin(F * .055 + sd) * 7); g.scale(k, k); g.rotate(Math.sin(F * .04 + sd) * .025); glow(g, 0, 0, r * 2, "#ffe0a0", .4);
  tail.forEach(([a, b, q]) => { dot(g, a, b, q + 5, BK); dot(g, a, b, q - 4, "#fff8ea"); }); dot(g, 12, 16, r + 2, "rgba(30,12,50,.32)"); shape(g, oval(0, 0, r, r * .97), { fill: "#fff8ea", w: 12, sh: [-14, -12, "rgba(210,150,110,.28)"] }); fn(g); g.restore(); };
function B1(g, f, F) {
  const br = breathe(F, 4), cam = { x: br.x + keys(f, [[0, 26], [44, -34], [70, -30], [98, 0], [150, 6]]), y: br.y + keys(f, [[0, 20], [44, 10], [70, 8], [98, -14], [150, -20]]), z: keys(f, [[0, .02], [46, .12], [68, .13], [100, .02], [150, .06]]), r: br.r };
  const eve = ss(56, 146, f), op = keys(f, [[24, 0], [42, .34], [60, .30], [76, 0]]), red = cl(op / .3) * (.92 + .08 * Math.sin(F * .11)), shut = pulse(74, 78, 79, 84, f);
  const HX = 792, SX = 292, Y = 1166, S = 1.6;
  // parede com o sol descendo nas janelas
  plane(g, cam, 2.4, (g) => { g.save(); g.translate(90, 224); K.cabine(g, { ceu: mc([255, 172, 96], [86, 62, 128], eve) }); g.restore();
    for (let i = -1; i < 4; i++) { const x = 540 + (i - 1) * 330; g.save(); g.beginPath(); g.roundRect(x - 64, 598, 128, 194, 58); g.clip(); g.fillStyle = `rgba(24,22,66,${.72 * eve})`; g.fillRect(x - 80, 580, 160, 230); const sy = lerp(676, 832, ss(0, 118, f)); if (i === 1) { glow(g, x, sy, 190, "#ffd07a", 1 - eve * .6); dot(g, x, sy, 31, mc([255, 244, 206], [255, 150, 96], eve)); } C.cloud(g, x - 90 + ((f * .5 + i * 60) % 210), 756 - (i % 2) * 40, .3, mc([255, 214, 170], [112, 84, 150], eve), i + 4, .75); for (let s = 0; s < 4; s++) dot(g, x - 44 + hs(i * 9 + s) * 90, 616 + hs(i * 5 + s) * 80, 2.6, `rgba(255,246,220,${ss(100, 140, f)})`); g.restore(); }
    g.fillStyle = grad(g, 1500, 1700, [[0, "#6d3d3f"], [1, "#4a2a3a"]]); g.fillRect(-900, 1500, 2900, 1500); line(g, [[-900, 1500], [1980, 1500]], 11); });
  beam(g, 540, 690, 470, 1500, 60, 330, "#ffc070", .42 * (1 - eve));
  // poltronas e os dois
  plane(g, cam, 1.12, (g) => { for (const x of [SX, HX]) K.poltrona(g, x, 1196, 1.46, x === HX ? "#c98242" : "#c98242", "#93543a"); });
  plane(g, cam, 1, (g) => {
    const mul = mc([255, 236, 214], [176, 160, 216], eve);
    const note = (g) => { g.save(); g.translate(4, 0); g.rotate(-.08); box(g, -32, -36, 64, 44, { fill: PAL.paper, w: 6, r: 3 }); line(g, [[-32, -14], [32, -15]], 3, "rgba(90,60,70,.5)"); g.restore(); };
    // ela
    const look = keys(f, [[0, [.8, .2]], [22, [.8, .75]], [70, [.85, .7]], [82, [.85, -.05]], [90, [.35, -.95]], [102, [.4, -.9]], [111, [.95, -.75]], [126, [.95, -.7]], [138, [.9, 0]]]);
    const lean = keys(f, [[0, 0], [34, .03], [50, -.055], [76, -.045], [100, 0]]);
    lit(g, (g) => { actor(g, A, { x: SX, y: Y, s: S, sit: 1, front: 1, F, seed: 1.3, f: keys(f, [[0, .5], [30, .6], [80, .55], [96, .28], [114, .55]]), lean, ht: keys(f, [[0, .02], [36, .06], [54, -.03], [90, -.05], [116, .03]]), nod: keys(f, [[0, .1], [30, .5], [74, .4], [92, -.6], [116, -.45], [140, 0]]), look, ex: keys(f, [[0, ex({ browT: -.5, smile: -.1 })], [30, ex({ browT: -.6, smile: -.2, lid: .9 })], [44, ex({ lid: 1.16, browY: .7 }, EX.worry)], [80, EX.worry], [96, ex({ lid: 1.05, browY: .7, browT: -.5, smile: -.15 })], [130, ex({ lid: .85, browT: -.55, smile: -.2 })]]), hL: [-26, 4 - 10 * ss(36, 50, f) * (1 - ss(78, 92, f))], hR: [32, 4 - 10 * ss(36, 50, f) * (1 - ss(78, 92, f))], bL: 1, bR: -1, key: 1, keyA: lerp(.18, .3, eve),
      propL: (g) => { shape(g, [[-66, 0], [66, 0], [84, 74], [74, 128], [0, 134], [-74, 128], [-84, 74]], { fill: A.coat, w: 12, sh: [-12, -14] }); for (const d of [-1, 1]) line(g, [[d * 32, 132], [d * 30, 300]], 30); g.save(); g.translate(0, 0); note(g); g.restore(); } });
      wash(g, SX + 330, Y + 60, SX - 90, Y - 560, "255,58,44", .62 * red); }, { mul, rim: red > .1 ? "#ff8a6a" : "#ffd9a0", rx: -7, ry: -4 });
    // ele e a maleta
    const L1 = ss(80, 94, f), L2 = ss(96, 110, f), top = 8 - .78 * (84 + op * 120), hl = mix([-74, top + 6], [-124, -132 + 5 * Math.sin(F * .055)], L1), hr = mix([74, top + 6 + shut * 5], [122, -134 + 5 * Math.sin(F * .055 + 2)], L2), hf = keys(f, [[0, -.18], [26, -.1], [64, -.12], [80, -.5], [104, -.34], [120, .1], [138, -.4]]), prop = (g) => {
      for (const d of [-1, 1]) { shape(g, [[d * 6, -6], [d * 62, -6], [d * 78, 62], [d * 70, 122], [d * 38, 134], [d * 8, 120]], { fill: M.coat, w: 12, sh: [-9, -10] }); line(g, [[d * 40, 128], [d * 38, 300]], 44); line(g, [[d * 40, 128], [d * 38, 300]], 24, M.coatD); } K.maleta(g, 0, 8, .78, op); if (op > .02) { g.save(); g.globalCompositeOperation = "screen"; g.fillStyle = grad(g, 8 - 66, 8 - 66 - op * 94, [[0, `rgba(255,120,80,${.95 * red})`], [1, "rgba(255,60,40,0)"]]); g.fillRect(-86, 8 - 66 - op * 94, 172, op * 94); g.restore(); } };
    lit(g, (g) => { actor(g, M, { x: HX, y: Y, s: S, sit: 1, front: 1, F, seed: 4.2, f: hf, lean: keys(f, [[0, 0], [80, 0], [96, -.03], [112, .01]]), ht: keys(f, [[0, 0], [30, .02], [84, -.05], [108, .04], [140, -.02]]), nod: keys(f, [[0, 0], [28, .25], [70, .3], [84, -.1], [140, .15]]), ex: ex({ smile: .3, browY: .1 + .2 * pulse(84, 92, 120, 134, f) }), hL: hl, hR: hr, bL: lerp(1, -1, L1), bR: lerp(-1, 1, L2), key: -.8, keyA: lerp(.16, .3, eve), brilho: pulse(6, 13, 16, 24, f), [hf < 0 ? "propR" : "propL"]: prop });
      wash(g, HX, Y - 40, HX - 20, Y - 330, "255,58,44", .5 * red); }, { mul, rim: "#ffd9a0", rx: 7, ry: -4 });
    // a luz vermelha sai pela fresta em leque
    if (red > 0) { const hx = HX, hy = Y + S * (8 - 66); beam(g, hx - 30, hy, SX + 70, 640, 70, 260, "#ff4a36", .5 * red); beam(g, hx, hy, HX - 20, 560, 110, 230, "#ff4a36", .24 * red); glow(g, hx, hy, 330, "#ff5a40", .5 * red); }
  });
  tint(g, "#3a2f6e", .42 * eve); glow(g, 540, 380, 900, "#ffb765", .13 * eve);
  // o pedido: surge acima de cada mão
  const pop = (a) => settle(a, 17, f, .5) * (1 - ss(139, 148, f)), kA = pop(86), kB = pop(102);
  plane(g, cam, .84, (g) => { const u = 1 - ss(86, 100, f), v = 1 - ss(102, 116, f);
    bubble(g, lerp(330, 560, u), lerp(432, 900, u), 142, kA, F, 1, [[128, 128, 21], [176, 186, 12]], (g) => { g.translate(0, 88); K.saco(g, 0, 0, 1.02); });
    bubble(g, lerp(766, 930, v), lerp(432, 900, v), 142, kB, F, 3, [[58, 168, 21], [88, 232, 12]], (g) => { g.save(); g.translate(-22, 0); chute(g, .9, F); g.restore(); C.text(g, "4x", 78, 74, 62, "#ffce54", { stroke: 14 }); }); });
  C.motes(g, F, 16, "#ffe6b8", .4 * (1 - .5 * eve));
  // encostos da fileira da frente
  dof(g, 8, (g) => plane(g, cam, .56, (g) => { for (const x of [60, 620, 1180]) { box(g, x - 250, 1580, 480, 900, { fill: "#5d3040", r: 90, w: 15 }); box(g, x - 190, 1600, 360, 130, { fill: mc([190, 150, 128], [96, 80, 128], eve), r: 40, w: 9 }); } }));
  // o papel do bilhete sai da lente
  if (f < 15) full(g, (g) => { const k = ss(-3, 14, f) ** 1.25; g.translate(540 + 120 * k, 960 + 2700 * k); g.rotate(-.3 * k); g.fillStyle = "rgba(40,15,40,.3)"; g.fillRect(-1130, -1460, 2300, 2900); g.fillStyle = "#f3e6c8"; g.fillRect(-1100, -1420, 2200, 2800); line(g, [[-1100, -1420], [1100, -1420]], 12); }); if (f < 1) flat(g, "#f3e6c8", 1);
  // anoitece: a sombra fecha
  if (f > 132) { const k = ss(134, 149, f), r = lerp(1700, 260, k); full(g, (g) => { const q = g.createRadialGradient(540, 760, r * .2, 540, 760, r); q.addColorStop(0, "rgba(23,19,28,0)"); q.addColorStop(1, "rgba(23,19,28,1)"); g.globalAlpha = ss(133, 140, f); g.fillStyle = q; g.fillRect(0, 0, W, H); }); flat(g, "#17131c", ss(138, 148.6, f)); }
}

// =============== B2: a troca na pista e a decolagem ===============
const hair = (cor, long) => ({ under: long ? (g, hy) => shape(g, [[-108, hy + 58], [-118, hy - 20], [-88, hy - 100], [0, hy - 124], [88, hy - 100], [118, hy - 20], [108, hy + 58], [66, hy + 84], [-66, hy + 84]], { fill: cor, w: 12 }) : undefined, over: (g, hy, p) => shape(g, [[-104, hy + 6], [-100, hy - 60], [-56, hy - 108], [0, hy - 120], [56, hy - 108], [100, hy - 60], [104, hy + 6], [84, hy - 34], [40 + p.f * 20, hy - 66], [-30 + p.f * 20, hy - 60], [-84, hy - 30]], { fill: cor, w: 9 }) });
const PX = [["#c9763f", "#e0b04a", "#6b3f2c", 0], ["#4f7a6b", "#e9dcc0", "#2b2430", 1], ["#8a4a62", "#f0d9a8", "#c98a45", 1], ["#4b5b8f", "#d98a5a", "#8b8794", 0], ["#b5a05a", "#7a3f4a", "#3b2a26", 0], ["#7b5a8c", "#f3e6c8", "#a5522f", 1]].map(([c, v, h, l]) => ({ coat: c, coatD: mc([30, 20, 50], [120, 90, 110], .5), vest: v, shirt: "#fff8ea", tie: l ? "none" : "tie", tieC: "#5c2f3f", hat: "none", stache: 0, w: l ? .9 : 1, ...hair(h, l) }));
const JL = C.canvas(), GY = 1010, JX = 556, JY = 760, JS = .62;
const wheel = (g, x, y, r) => { dot(g, x, y, r + 5, BK); dot(g, x, y, r * .5, "#7d88aa"); };
const pack = (g, x, y, rot, i) => { g.save(); g.translate(x, y); g.rotate(rot); i === 1 ? K.saco(g, 0, 0, .56) : K.paraquedas(g, 0, 0, .56); g.restore(); };
const jetScene = (g, f, F) => {
  // escada: a fila desce; o jato visto de lado, parado
  K.jato(g, JX, JY, JS, { F, ab: 1, frente: (g) => { const q = .66, T = []; for (let i = 0; i < 6; i++) T.push([i, -30 + f * 7.6 - i * 178 + 420]); T.reverse(); for (const [i, d] of T) { const L = 600, on = d < L, t = cl(d / L), [ex_, ey] = K.escada(t, 1), x = on ? ex_ - 24 : ex_ - 24 + (d - L), y = on ? ey : K.escada(1, 1)[1]; if (d < -120 || x > 1500) continue; const w = C.walk(d / 190 + i * .37, 40), up = on ? .75 : 1; actor(g, PX[i], { x, y: y - 150 * q + w.bob * q - 6 - (i === 1 ? 0 : 0), s: q, F, seed: i * 2, f: .55, lean: .03, fL: [w.fL[0] * up, w.fL[1]], fR: [w.fR[0] * up, w.fR[1]], hL: [-52 - 26 * w.swing, -6], hR: [58 + 26 * w.swing, -6], bL: 1, bR: -1, ht: Math.sin(F * .06 + i) * .03, look: [.6, .2], ex: ex({ smile: .55, browT: -.3, browY: .3 }), sway: w.swing * .3 }); } } });
  // ele fica: silhueta de óculos na janela
  g.save(); g.translate(JX, JY); g.scale(JS, JS); { const wx = -170 - 2 * 108; box(g, wx, -262, 46, 54, { fill: "#ffe2a0", w: 8, r: 18 }); }
  // porão de carga aberto e trem de pouso
  shape(g, [[-505, -150], [-345, -150], [-345, 2], [-505, 2]], { fill: "#ffcf7a", w: 12, sharp: 1 }); g.fillStyle = "rgba(90,40,40,.35)"; g.fillRect(-499, -144, 60, 142); line(g, [[-170, 8], [-170, 350]], 34); line(g, [[-170, 8], [-170, 350]], 14, "#8d97b8"); wheel(g, -204, 362, 42); wheel(g, -130, 362, 42); g.restore();
  // esteira de carga: o pedido sobe
  const a = [-6, GY - 26], b = [276, 752], u = (t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)], an = Math.atan2(b[1] - a[1], b[0] - a[0]);
  line(g, [[90, GY - 6], [176, 850]], 16); line(g, [[200, GY - 6], [110, 906]], 16); line(g, [a, b], 40); line(g, [a, b], 20, "#e0a83f"); for (let i = 0; i < 9; i++) { const p = u(((i + f * .05) % 9) / 9); dot(g, p[0], p[1], 6, BK); } box(g, 30, GY - 44, 200, 34, { fill: "#c9503f", w: 9, r: 8 }); wheel(g, 70, GY - 8, 17); wheel(g, 192, GY - 8, 17);
  g.save(); g.beginPath(); g.rect(-400, 0, 400 + JX - 345 * JS - 8, 1400); g.clip(); for (let i = 0; i < 3; i++) { const t = .62 + f * .0125 - i * .42 * 1.02; if (t < -.4 || t > 1.5) continue; const p = u(Math.min(t, 1.0)), q = t > 1 ? (t - 1) * 380 : 0; pack(g, p[0] + 4 + q, p[1] - 14, lerp(an * .55, 0, cl((t - .92) * 9)), i); } g.restore();
};
const mast = (g, x, y, d, on) => { line(g, [[x, GY + 30], [x, y]], 20); line(g, [[x, GY + 30], [x, y]], 8, "#4a5380"); g.save(); g.translate(x, y); g.rotate(d * .22); box(g, -76, -40, 152, 78, { fill: "#2b3158", w: 10, r: 10 }); for (const i of [-1, 0, 1]) dot(g, i * 46, 2, 17, on > .5 ? "#fff6d8" : mc([70, 78, 120], [255, 246, 216], on)); g.restore(); glow(g, x, y, 330, "#ffe9b0", .85 * on); };
const wet = (g, gs, F) => { full(g, (g) => { // reflexo no chão molhado
  g.save(); g.beginPath(); g.rect(0, gs, W, H - gs); g.clip(); g.setTransform(1, 0, 0, -.82, 0, gs * 1.82); g.globalAlpha = .5; g.filter = "blur(5px)"; g.drawImage(JL, 0, 0); g.filter = "none"; g.restore();
  g.fillStyle = grad(g, gs, gs + 620, [[0, "rgba(16,18,46,.10)"], [.55, "rgba(16,18,46,.55)"], [1, "rgba(14,14,36,.95)"]]); g.fillRect(0, gs, W, H - gs);
  for (let i = 0; i < 46; i++) { const y = gs + 14 + (i / 46) ** 1.5 * 760, w = 60 + hs(i * 3) * 260, x = hs(i * 7) * 1300 - 120 + wob(F, i, 1.4) * 22; g.globalAlpha = .10 + .10 * hs(i); g.fillStyle = i % 3 ? "#0c0f2a" : "#ffdca0"; g.beginPath(); g.ellipse(x, y, w, 2.5 + (y - gs) * .012, 0, 0, TAU); g.fill(); } g.globalAlpha = 1; }); };
function B2a(g, f, F) {
  const br = breathe(F, 4), cam = { x: br.x + lerp(-34, 40, ss(-20, 90, f)), y: br.y + lerp(-10, 8, ss(0, 84, f)), z: lerp(.0, .13, ss(-20, 90, f)), r: br.r }, on = ss(3, 13, f), on2 = ss(9, 20, f);
  plane(g, cam, 9, (g) => { g.fillStyle = grad(g, -100, 1050, [[0, "#0f1430"], [.55, "#222a5c"], [1, "#55508c"]]); g.fillRect(-900, -900, 2900, 3400); for (let i = 0; i < 7; i++) C.cloud(g, ((hs(i * 4) * 1700 + F * (.4 + hs(i) * .4)) % 1700) - 300, 150 + hs(i * 9) * 420, 1.2 + hs(i) * .9, i % 2 ? "#2b3468" : "#3a427c", i * 3 + 2, .5); glow(g, 760, 960, 620, "#ff9d5a", .32); });
  plane(g, cam, 5, (g) => dof(g, 3, (g) => { box(g, -300, 860, 1700, 190, { fill: "#2a2c58", w: 0 }); for (let i = 0; i < 34; i++) box(g, -280 + i * 48, 892, 32, 46, { fill: hs(i * 3) > .35 ? "#ffcf86" : "#3b3f74", w: 0 }); box(g, 940, 600, 60, 300, { fill: "#2a2c58", w: 0 }); shape(g, [[900, 610], [916, 536], [1024, 536], [1040, 610]], { fill: "#ffd890", w: 9, sharp: 1, line: "#1c1e44" }); }));
  plane(g, cam, 2, (g) => { g.fillStyle = grad(g, GY - 30, 1700, [[0, "#3d4377"], [.35, "#252a56"], [1, "#12132e"]]); g.fillRect(-900, GY - 26, 2900, 2000); for (let i = 0; i < 16; i++) { const x = -300 + i * 120; dot(g, x, GY - 18, 7, i % 2 ? "#6fb4ff" : "#ffd27a"); glow(g, x, GY - 18, 46, i % 2 ? "#4f8cff" : "#ffb64a", .7 * ss(i * .6, 5 + i * .6, f)); } });
  plane(g, cam, 1.7, (g) => mast(g, 60, 400, 1, on));
  // jato numa camada própria (serve também ao reflexo)
  const s = 1.25 / (1.25 - cam.z), j = JL.getContext("2d"); j.setTransform(1, 0, 0, 1, 0, 0); j.clearRect(0, 0, W, H); let gs = GY; const shade = lerp(.62, .12, Math.max(on * .6, on2)); plane(j, cam, 1.25, (j) => { jetScene(j, f, F); const m = j.getTransform(); gs = m.b * 540 + m.d * GY + m.f; }); j.setTransform(1, 0, 0, 1, 0, 0); j.globalCompositeOperation = "source-atop"; j.fillStyle = `rgba(22,20,66,${shade})`; j.fillRect(0, 0, W, H); j.fillStyle = hgrad(j, 0, W, [[0, `rgba(255,220,150,${.16 * on})`], [.5, "rgba(20,20,70,.12)"], [1, "rgba(20,20,70,.26)"]]); j.fillRect(0, 0, W, H); j.globalCompositeOperation = "source-over";
  wet(g, gs, F); full(g, (g) => { g.fillStyle = "rgba(8,8,28,.4)"; for (const [x, w] of [[830, 160], [140, 190], [450, 90]]) { g.beginPath(); g.ellipse(x, gs + 4, w * s, 15, 0, 0, TAU); g.fill(); } g.drawImage(JL, 0, 0); });
  plane(g, cam, 1.25, (g) => { beam(g, 70, 400, 520, GY + 60, 40, 420, "#ffe6ae", .34 * on); beam(g, 1130, 330, 720, GY + 60, 40, 380, "#ffe6ae", .34 * on2); g.save(); g.translate(560, GY + 40); g.scale(1, .2); glow(g, 0, 0, 720, "#ffd58a", .34 * on2); g.restore(); });
  plane(g, cam, 1.05, (g) => mast(g, 1046, 318, -1, on2));
  full(g, (g) => C.rain(g, F, 46, .26, .1));
  dof(g, 7, (g) => plane(g, cam, .5, (g) => { for (const x of [110, 560, 1010]) { shape(g, [[x - 46, 1900], [x - 34, 1700], [x + 34, 1700], [x + 46, 1900]], { fill: "#e0703a", w: 12, sharp: 1 }); box(g, x - 39, 1770, 78, 34, { fill: "#f3e6c8", w: 0 }); } }));
  flat(g, "#17131c", 1 - ss(0, 9, f));
}
// jato por trás, simples: subindo na noite
const rear = (g, x, y, s, F, o = {}) => { const { gear = 0, roll = 0 } = o; g.save(); g.translate(x, y); g.rotate(roll); g.scale(s, s); const met = grad(g, -90, 95, [[0, "#aab6d8"], [.5, "#7480ab"], [1, "#39406c"]]);
  for (const d of [-1, 1]) shape(g, [[d * 60, 34], [d * 470, -22], [d * 474, -10], [d * 200, 44], [d * 60, 70]], { fill: d < 0 ? "#7480ab" : "#616c98", w: 12, sharp: 1 });
  if (gear > .02) for (const d of [-1, 1]) { line(g, [[d * 92, 50], [d * 96, 50 + 100 * gear]], 20); for (const k of [-15, 15]) box(g, d * 96 + k - 13, 50 + 78 * gear, 26, 60 * gear, { fill: BK, r: 10, w: 4 }); }
  shape(g, [[-11, -80], [-7, -330], [7, -330], [11, -80]], { fill: "#c9503f", w: 12, sharp: 1 }); shape(g, [[-190, -334], [0, -346], [190, -334], [190, -322], [0, -326], [-190, -322]], { fill: "#aab6d8", w: 11, sharp: 1 });
  shape(g, oval(0, 0, 98, 96), { fill: met, w: 13, sh: [-16, 12, "rgba(20,14,60,.3)"] }); g.fillStyle = "#c9503f"; g.save(); trace(g, C.spline(oval(0, 0, 93, 91))); g.clip(); g.fillRect(-100, -10, 200, 15); g.fillStyle = "#f6c453"; g.fillRect(-100, 8, 200, 6); g.restore();
  for (const [a, b, r] of [[-140, -36, 46], [140, -36, 46], [0, -86, 40]]) { dot(g, a, b, r + 6, BK); dot(g, a, b, r - 4, "#4b5580"); dot(g, a, b, r - 15, "#ffb458"); dot(g, a, b, r - 26, "#fff0c0"); glow(g, a, b, r * 3.4, "#ff9a44", .75 + .08 * Math.sin(F * .5 + a)); }
  shape(g, [[-34, 62], [34, 62], [24, 92], [-24, 92]], { fill: "#39406c", w: 8, sharp: 1 }); const bl = Math.max(0, Math.sin(F * .2)); dot(g, -472, -16, 9, "#ff6a5a"); glow(g, -472, -16, 100, "#ff4a3a", .8); dot(g, 472, -16, 9, "#7dffb0"); glow(g, 472, -16, 100, "#3ae08a", .8); glow(g, 0, -340, 120, "#ff5a4a", bl); g.restore(); };
const RUN = (() => { const T = [0]; for (let i = 0; i < 90; i++) T.push(T[i] + lerp(.22, 1.75, ss(-6, 40, i))); return (u) => { const i = Math.floor(cl(u, 0, 88)); return lerp(T[i], T[i + 1], cl(u, 0, 88) - i); }; })();
function B2b(g, u, F) {
  const br = breathe(F, 5), up = ss(24, 62, u), hor = lerp(905, 1500, up) + br.y, D = RUN(u), fl = 1150, camH = 1.5 + 2.2 * up, pj = (X, Y, Z) => [540 + br.x + X * fl / Z, hor + (camH - Y) * fl / Z, fl / Z], bolt = pulse(30, 34, 36, 54, u);
  full(g, (g) => { g.translate(540, 960); g.rotate(br.r - .035 * up); g.scale(1.06, 1.06); g.translate(-540, -960);
    g.fillStyle = grad(g, hor - 1500, hor, [[0, "#0b1030"], [.5, "#1c2458"], [.85, "#3d3f7c"], [1, "#7a5a86"]]); g.fillRect(-100, -900, 1300, 3400);
    glow(g, 700, hor - 760, 700, "#b8ccff", .8 * bolt); for (let i = 0; i < 12; i++) { const y = hor - 180 - hs(i * 9) * 1150; C.cloud(g, hs(i * 4) * 1300 - 100 + F * .35 * (i % 2 ? 1 : -.6), y, 1.4 + hs(i) * 1.5, i % 3 ? "#262e62" : "#363f7c", i * 3 + 1, .55); if (bolt > 0) C.cloud(g, hs(i * 4) * 1300 - 100 + F * .35 * (i % 2 ? 1 : -.6), y - 8, 1.3 + hs(i) * 1.45, "#a9bcf4", i * 3 + 1, .22 * bolt); }
    C.rooftops(g, hor + 4, -60, 1160, 31, { wall: "#23274f", roof: "#1b1e42", h: 42, lit: .6 }); glow(g, 540, hor, 620, "#ffae66", .30);
    g.fillStyle = grad(g, hor, hor + 900, [[0, "#3a3c6c"], [.12, "#262a56"], [1, "#0f1130"]]); g.fillRect(-100, hor, 1300, 2600);
    g.fillStyle = grad(g, hor, hor + 700, [[0, "#30335f"], [1, "#171a3c"]]); trace(g, [pj(-7, 0, 160), pj(7, 0, 160), pj(7, 0, 1.2), pj(-7, 0, 1.2)]); g.fill();
    // faixa central e luzes correndo, com reflexo no chão molhado
    for (let i = 0; i < 26; i++) { const z = ((i * 7 - D * 3 + 9e3) % 182) + 1.6, z1 = z + 3, w = .28; g.globalAlpha = cl(1.3 - z / 120) * .85; g.fillStyle = "#e9e2d6"; trace(g, [pj(-w, 0, z), pj(w, 0, z), pj(w, 0, z1), pj(-w, 0, z1)]); g.fill(); } g.globalAlpha = 1;
    const v = (RUN(u + 1) - RUN(u)) * 3 * .8; for (let i = 0; i < 24; i++) for (const d of [-1, 1]) { const z = ((i * 7.5 - D * 3 + 9e3) % 180) + 1.3, p = pj(d * 7.6, .25, z), q = pj(d * 7.6, .25, z + v), r = Math.min(26, .11 * p[2]); if (p[0] < -300 || p[0] > 1380) continue; const c = z > 90 ? "#ff7a5a" : "#ffd58a"; g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .5; line(g, [p.slice(0, 2), [p[0], p[1] + r * 9]], r * 1.5, c === "#ffd58a" ? "rgba(255,190,110,.4)" : "rgba(255,110,80,.4)"); g.restore(); line(g, [p.slice(0, 2), q.slice(0, 2)], Math.max(2.5, r), c); glow(g, p[0], p[1], r * 7 + 14, "#ffb64a", .6); }
    // o jato
    const jz = lerp(8.2, 26, ss(6, 74, u) ** .8), jy = lerp(1120, 640, ss(22, 60, u)) , js = lerp(.98, .40, ss(8, 72, u)), jx = 540 + 130 * ss(40, 74, u) + br.x * .6, air = ss(20, 32, u);
    g.save(); g.globalAlpha = .5 * (1 - air); dot(g, jx, jy + 178 * js + 160 * air, 330 * js, "rgba(6,8,28,.8)", 26 * js); g.restore();
    if (air < 1) { g.save(); g.globalAlpha = .30 * (1 - air); g.translate(0, 2 * (jy + 186 * js)); g.scale(1, -1); g.filter = "blur(6px)"; rear(g, jx, jy - 60 * air, js, F, { gear: 1 }); g.filter = "none"; g.restore(); }
    for (const d of [-1, 1]) for (let i = 0; i < 3; i++) glow(g, jx + d * 140 * js, jy + (20 + i * 60) * js, (90 + i * 40) * js, "#ff9a5a", .16);
    rear(g, jx, jy + Math.sin(F * .3) * 1.5 * (1 - air), js, F, { gear: 1 - ss(36, 56, u), roll: .07 * ss(42, 72, u) + br.r * 2 });
  });
  full(g, (g) => C.rain(g, F, 80, .4, .05)); dof(g, 5, (g) => full(g, () => 0));
  veil(g, "#0f1430", ss(56, 73, u), 0, -1500, F, 9); flat(g, "#0f1430", ss(66, 72.6, u));
}
function B2(g, f, F) {
  if (f < 77) B2a(g, f, F); else B2b(g, f - 77, F);
  // caminhão que passa junto à lente e troca o cenário
  if (f > 64 && f < 92) dof(g, 7, (g) => full(g, (g) => { const x = 1300 - (f - 66) * 262; g.translate(x, 0); g.fillStyle = "#11122c"; g.beginPath(); g.roundRect(0, -60, 3000, 2100, 60); g.fill(); g.fillStyle = "#1c1f45"; g.fillRect(0, 300, 3000, 60); g.fillRect(0, 1500, 3000, 40); glow(g, 60, 380, 460, "#ffb04a", .7); glow(g, 2940, 380, 460, "#ffb04a", .7); g.fillStyle = "#c9503f"; g.fillRect(0, 1340, 3000, 36); }));
}

// =============== B3: o salto ===============
// mundo em metros: X direita, Y para baixo (0 = piso), Z para fora (0 = porta da cauda). Câmera com inclinação real.
const J = 134, UN = 267, SL = 2.55, DW = .96, FL = 1500, CY = 880;
const tab = (fn) => { const T = [0]; for (let i = 0; i < 230; i++) T.push(T[i] + fn(i)); return (f) => { f = cl(f, 0, 228); const i = Math.floor(f); return lerp(T[i], T[i + 1], f - i); }; };
const wind = tab((f) => lerp(.12, 1, ss(8, 40, f)) * lerp(1, .2, ss(82, 104, f)) + 1.0 * ss(128, 146, f)); // vento: quase para no silêncio
const puffSpr = (sd, a, b, c) => C.cached(`voob${sd}${a}`, 720, 480, (g) => { const L = []; for (let i = 0; i < 26; i++) { const q = i / 25 * 2 - 1; L.push([360 + q * 225 + (hs(sd + i) - .5) * 60, 262 - (1 - q * q) * 92 * (.4 + hs(sd + i * 3) * .8) + (hs(sd + i * 11) - .3) * 70, 58 + (1 - q * q) * 62 * (.6 + .6 * hs(sd + i * 7))]); } L.sort((p, q) => p[1] - q[1]); for (const [x, y, r] of L) { const q = g.createLinearGradient(0, y - r, 0, y + r); q.addColorStop(0, b); q.addColorStop(.55, a); q.addColorStop(.8, a); q.addColorStop(1, a.replace("1)", "0)")); g.fillStyle = q; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.globalAlpha = .55; g.lineWidth = 2.6; g.strokeStyle = c; g.beginPath(); g.arc(x, y, r - 1.5, -2.7, -.55); g.stroke(); g.globalAlpha = 1; } });
const NIGHT = ["rgba(24,31,76,1)", "rgba(48,60,122,1)", "rgba(104,122,188,1)"], BRIGHT = ["rgba(92,112,186,1)", "rgba(170,190,244,1)", "rgba(240,246,255,1)"];
const camera = (x, y, z, p) => { const cp = Math.cos(p), sp = Math.sin(p), T = (q) => { const a = q[0] - x, b = q[1] - y, c = q[2] - z; return [a, b * cp - c * sp, c * cp + b * sp]; }, S = (v) => [540 + v[0] * FL / v[2], CY + v[1] * FL / v[2], FL / v[2]], nr = .14;
  return { x, y, z, p, T, at: (q) => { const v = T(q); return v[2] < nr ? null : S(v); }, poly: (P) => { const V = P.map(T), o = []; for (let i = 0; i < V.length; i++) { const a = V[i], b = V[(i + 1) % V.length]; if (a[2] >= nr) o.push(S(a)); if ((a[2] >= nr) !== (b[2] >= nr)) { const t = (nr - a[2]) / (b[2] - a[2]); o.push(S(a.map((q, k) => lerp(q, b[k], t)))); } } return o; } }; };
const quad = (g, c, P, fill, w = 0, lc = BK) => { const S = c.poly(P); if (S.length < 3) return; trace(g, S); g.fillStyle = fill; g.fill(); g.lineJoin = "round"; g.lineWidth = w || 1.4; g.strokeStyle = w ? lc : fill; g.stroke(); };
const seg3 = (g, c, a, b, w, col) => { const S = c.poly([a, b, b]); if (S.length < 2) return; const k = Math.min(S[0][2], 1600); line(g, [[S[0][0], S[0][1]], [S[1][0], S[1][1]]], w * k, col); };
const step = (u, op) => { const a = lerp(1.44, -.62, op); return [-Math.sin(a) * SL * u, .03 + Math.cos(a) * SL * u]; }; // [Y, Z] ao longo da escada
const arch = (hw, h, n = 14) => { const P = [[-hw, 0], [-hw, -h * .5]]; for (let i = 1; i < n; i++) { const a = Math.PI * (1 - i / n); P.push([Math.cos(a) * hw, -h * .5 - Math.sin(a) * h * .5]); } P.push([hw, -h * .5], [hw, 0]); return P; };
const RING = arch(1.62, 2.95), DOOR = arch(DW, 2.42);
// estado do homem e da câmera em cada quadro
const FALL = (t) => t <= 0 ? 0 : .0117 * t * t * (1 - .0016 * t) + .012 * t;
const manAt = (f) => { const t = f - J, w = ss(42, 78, f), un = lerp(0, .86, w), [sy, sz] = step(un, 1), back = ss(J - 9, J + 1, f); return { Y: lerp(0, sy, ss(0, .16, w)) + FALL(t), Z: lerp(-.62, sz, w) + .22 * back + (t > 0 ? .075 * t * (1 - ss(10, 60, t) * .4) : 0), w, t, back }; };
const camAt = (f, F) => { const m = manAt(f), b = breathe(F, 1), calm = lerp(1, .35, ss(88, 104, f) * (1 - ss(126, 138, f))), t = m.t, go = ss(J - 1, J + 19, f), mY = m.Y - .75;
  let z = keys(f, [[0, -5.7], [30, -5.15], [90, -1.36], [128, -1.12]]), y = keys(f, [[0, -1.22], [40, -1.25], [90, -.42], [128, -.40]]), p = keys(f, [[0, -.02], [40, .0], [90, .115], [128, .105]]), D = keys(t, [[0, 1.0], [18, 4.3], [40, 8.2], [64, 21], [76, 27]]);
  z = lerp(z, m.Z - .15, go); y = lerp(y, mY - D, ss(J + 2, J + 20, f)); p = lerp(p, Math.atan2(mY - y, Math.max(.05, m.Z - z)), ss(J - 1, J + 9, f)); const orb = ss(J + 10, 215, f);
  return { c: camera(b.x * .035 * calm + .5 * Math.sin(orb * 3) * ss(J + 10, J + 30, f) * D * .12, y + b.y * .03 * calm, z, p), m, roll: b.r * calm * 2 + orb * .95 - .05 * pulse(J - 2, J + 8, J + 10, J + 26, f), D }; };
const FLASH = (f) => Math.max(.75 * pulse(28, 33, 35, 54, f), .55 * pulse(100, 107, 110, 132, f), .95 * pulse(168, 173, 175, 194, f));
function heavens(g, c, f, F, fl) {
  const hy = CY - Math.tan(Math.min(1.5, c.p)) * FL, W0 = wind(f);
  g.fillStyle = "#121840"; g.fillRect(-900, -900, 2900, 3800);
  if (hy > -1700) { g.fillStyle = grad(g, hy - 1100, hy + 1300, [[0, "#0b0f2c"], [.28, "#18204e"], [.44, "#39447f"], [.5, "#5a66a6"], [.62, "#2a3368"], [1, "#121840"]]); g.fillRect(-900, Math.max(-900, hy - 2500), 2900, 5000); glow(g, 760, hy - 120, 900, "#a9c0ff", .85 * fl); }
  else { glow(g, 540, CY, 1100, "#33407c", .8, "source-over"); glow(g, 640, 760, 900, "#a9c0ff", .5 * fl); }
  const L = []; const add = (x, y, z, r, i, a) => { const v = c.T([x, y, z]); if (v[2] < 1.2) return; const k = FL / v[2]; L.push([v[2], 540 + v[0] * k, CY + v[1] * k, r * k, i, a * ss(1.2, 6, v[2])]); };
  for (let i = 0; i < 34; i++) { const z = ((hs(i * 5) * 110 + W0 * .75) % 110) + 7, sd = i % 2 ? 1 : -1; add(sd * (4 + hs(i * 3) * 30), i % 3 ? -13 + hs(i * 7) * 14 : 3 + hs(i * 7) * 12, z, 7 + hs(i) * 9, i, .8 * ss(7, 22, z) * (1 - ss(92, 117, z)) * (1 - ss(J + 2, J + 22, f))); }
  // mar de nuvens lá embaixo, em três alturas
  for (const [n, y, r, sd] of [[26, 66, 20, 300], [30, 50, 13, 100], [20, 34, 8.5, 200]]) for (let i = 0; i < n; i++) { const z = ((hs(sd + i * 5) * 130 + W0 * .38) % 130) - 48, x = (hs(sd + i * 3) - .5) * 76, hole = y < 40 ? cl((Math.hypot(x, z - 8) - 7) / 5) : 1; add(x, y + hs(sd + i) * 7, z, r * (.75 + hs(sd + i * 7) * .7), sd + i, (y < 40 ? .85 : 1) * ss(-48, -34, z) * (1 - ss(62, 82, z)) * hole); }
  L.sort((a, b) => b[0] - a[0]); for (const [z, x, y, r, i, a] of L) { if (a < .02 || x + r < -500 || x - r > 1600 || y + r < -500 || y - r > 2500) continue; const s = 1 + i % 4, w = r * 2.1, h = w * .667, hz = cl(z / 130); g.globalAlpha = a * (1 - hz * .45); g.drawImage(puffSpr(s * 17, ...NIGHT), x - w / 2, y - h / 2, w, h); if (fl > .02) { g.globalAlpha = a * fl * (.3 + .5 * hs(i + 2)); g.drawImage(puffSpr(s * 17, ...BRIGHT), x - w / 2, y - h / 2, w, h); } } g.globalAlpha = 1;
}
// chuva em 3D: corre para trás do avião e, na queda, passa por nós
function rain3(g, c, f, a) { if (a <= 0) return; const dz = wind(f) * .9, fall = ss(J + 4, J + 26, f), dy = f > J ? FALL(f - J) * .6 : 0, R = 9, wr = (v) => ((v % R) + R) % R - R / 2; g.save(); g.lineCap = "round"; for (let i = 0; i < 90; i++) { const v = [wr(hs(i * 3) * R - c.x), wr(hs(i * 5) * R + f * .05 - c.y - dy * .2), wr(hs(i * 7) * R + dz - c.z)], p = [c.x + v[0], c.y + v[1], c.z + v[2]]; if (p[2] < .6 && c.z < 0) continue; const A_ = c.at(p), B_ = c.at([p[0], p[1] - .32 * fall + .05, p[2] + .42 * (1 - fall)]); if (!A_ || !B_) continue; g.globalAlpha = a * .5 * (1 - Math.abs(v[2]) / R * 1.4 * (1 - fall)); g.strokeStyle = "#cfdcff"; g.lineWidth = cl(A_[2] * .004, 1.2, 4); g.beginPath(); g.moveTo(A_[0], A_[1]); g.lineTo(B_[0], B_[1]); g.stroke(); } g.restore(); }
function stairs(g, c, op, warm) {
  const P = (x, u, up = 0) => { const [y, z] = step(u, op); return [x, y - up, z]; }, hw = .80, n = 9;
  // paredes laterais do cone da cauda
  for (const d of [-1, 1]) quad(g, c, [[d * DW, 0, 0], [d * DW, -2.0, 0], [d * (DW - .02), -1.5, .85], [d * (DW - .06), .35, .95]], d < 0 ? "#352f55" : "#2a2748", 7);
  quad(g, c, [P(-hw, 0), P(hw, 0), P(hw, 1), P(-hw, 1)], "#2b2f58", 9);
  for (let i = n - 1; i >= 0; i--) { const u = (i + .12) / n, v = (i + .86) / n, k = cl(1 - i / n * 1.05) * warm; quad(g, c, [P(-hw + .05, u, .02), P(hw - .05, u, .02), P(hw - .05, v, .02), P(-hw + .05, v, .02)], mc([92, 104, 158], [236, 176, 104], k), 5); quad(g, c, [P(-hw + .05, v, .02), P(hw - .05, v, .02), P(hw - .05, v, -.05), P(-hw + .05, v, -.05)], mc([150, 166, 214], [255, 220, 150], k), 4); }
  const h = .78 * ss(.25, 1, op); for (const d of [-1, 1]) { const x = d * hw; for (const u of [.08, .5, .94]) { seg3(g, c, P(x, u), P(x, u, h), .055, BK); seg3(g, c, P(x, u), P(x, u, h), .026, "#8d97c0"); } seg3(g, c, P(x, .02, h), P(x, .97, h), .085, BK); seg3(g, c, P(x, .02, h), P(x, .97, h), .045, mc([140, 156, 206], [240, 188, 120], warm * .5)); }
}
function cabin(g, c, op, f, F, fl) {
  if (c.z > -.12) return; const Z = [-7, -6.1, -5.2, -4.3, -3.4, -2.5, -1.65, -.8, 0].map((z) => z);
  // antepara com a porta
  const O = c.poly(RING.map(([x, y]) => [x, y, 0])), D = c.poly(DOOR.map(([x, y]) => [x, y, 0])); g.beginPath(); O.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); D.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); const top = c.at([0, -2.9, 0]), bot = c.at([0, 0, 0]); if (!top || !bot) return; g.fillStyle = grad(g, top[1], bot[1], [[0, "#8a5f5c"], [.4, "#5b4263"], [1, "#352c52"]]); g.fill("evenodd"); const lw = Math.min(40, top[2] * .05); trace(g, D); g.lineWidth = lw * 1.5; g.strokeStyle = BK; g.stroke(); g.lineWidth = lw * .7; g.strokeStyle = mc([150, 104, 90], [150, 176, 240], op * .6 + fl * .4); g.stroke();
  // luz fria que entra pela porta desenhando o piso
  for (let i = Z.length - 2; i >= 0; i--) { const a = Z[i], b = Z[i + 1]; if (b < c.z + .16) continue; const dk = i / 8; quad(g, c, [[-1.62, 0, a], [1.62, 0, a], [1.62, 0, b], [-1.62, 0, b]], mc([30, 24, 48], [66, 50, 84], dk), 0); quad(g, c, [[-.62, 0, a], [.62, 0, a], [.62, 0, b], [-.62, 0, b]], mc([70, 32, 52], [138, 62, 74], dk), 0);
    for (let k = 0; k < RING.length - 1; k++) { const p = RING[k], q = RING[k + 1], u = Math.abs(k - (RING.length - 2) / 2) / 8, wl = lerp(1, .42, u); quad(g, c, [[p[0], p[1], a], [q[0], q[1], a], [q[0], q[1], b], [p[0], p[1], b]], mc([22, 18, 42], [150, 104, 100], cl((.25 + dk * .6) * wl)), 0); } }
  if (op > 0) { g.save(); g.globalCompositeOperation = "screen"; const S = c.poly([[-DW, -.01, 0], [DW, -.01, 0], [1.7, -.01, -4.4], [-1.7, -.01, -4.4]]); trace(g, S); const e = c.at([0, 0, -3.6]); g.fillStyle = grad(g, bot[1], Math.max(bot[1] + 10, e ? e[1] : 2200), [[0, `rgba(130,160,250,${(.42 + .4 * fl) * op})`], [1, "rgba(130,160,250,0)"]]); g.fill(); g.restore(); }
  // piso perto da porta: frisos, faixa de segurança e notas caídas
  const fk = ss(-3.6, -2.2, c.z); if (fk > 0) { g.save(); g.globalAlpha = fk;
    for (let i = 0; i < 16; i++) { const z = -.30 - i * .085; if (z < c.z + .16) break; quad(g, c, [[-1.6, 0, z], [1.6, 0, z], [1.6, 0, z + .022], [-1.6, 0, z + .022]], "rgba(20,14,44,.34)", 0); quad(g, c, [[-1.6, 0, z + .022], [1.6, 0, z + .022], [1.6, 0, z + .034], [-1.6, 0, z + .034]], `rgba(190,170,240,${.16 + .2 * fl})`, 0); }
    quad(g, c, [[-1.6, 0, -.20], [1.6, 0, -.20], [1.6, 0, -.03], [-1.6, 0, -.03]], "#d9a23f", 6); for (let i = -11; i < 12; i++) quad(g, c, [[i * .15, 0, -.196], [i * .15 + .075, 0, -.196], [i * .15 + .135, 0, -.034], [i * .15 + .06, 0, -.034]], "#2a2036", 0);
    [[-.40, -.52, .5], [.30, -.44, -.35], [.05, -.74, 1.1], [-.62, -.36, -.8], [.58, -.66, .25]].forEach(([x, z, a], i) => { if (z < c.z + .25) return; const w = .10, h = .046, co = Math.cos(a), si = Math.sin(a), R = (u, v) => [x + u * co - v * si, -.004, z + u * si + v * co]; quad(g, c, [R(-w, -h), R(w, -h), R(w, h), R(-w, h)], "#7fae90", 6); quad(g, c, [R(-w * .8, -h * .66), R(w * .8, -h * .66), R(w * .8, h * .66), R(-w * .8, h * .66)], "#9cc8a6", 0); quad(g, c, [R(-w * .2, -h * .5), R(w * .2, -h * .5), R(w * .2, h * .5), R(-w * .2, h * .5)], "#d9ecd6", 0); });
    g.restore(); }
  // cavernas e lâmpadas âmbar
  for (let i = Z.length - 1; i >= 0; i--) { if (Z[i] < c.z + .3) continue; const R = RING.map(([x, y]) => c.at([x, y, Z[i]])).filter(Boolean).map((p) => [p[0], p[1]]), k = c.at([0, 0, Z[i]])[2]; line(g, R, Math.min(64, .13 * k), BK, false); line(g, R, Math.min(36, .07 * k), mc([64, 48, 84], [150, 108, 106], i / 8), false); const l = c.at([0, -2.78, Z[i] - .38]); if (l && Z[i] - .38 > c.z + .5) { const on = lerp(1, .35, op); shape(g, oval(l[0], l[1], .30 * l[2], .055 * l[2]), { fill: mc([150, 110, 90], [255, 226, 160], on), w: 7 }); glow(g, l[0], l[1] + .1 * l[2], .95 * l[2], "#ffb865", .55 * on); } }
  // letreiro
  const s = c.at([0, -2.63, -.03]); if (s) { const k = s[2] / 273; box(g, s[0] - 74 * k, s[1] - 23 * k, 148 * k, 46 * k, { fill: mc([70, 28, 40], [190, 48, 52], ss(2, 12, f)), w: 7 * k, r: 8 * k }); text(g, "SAÍDA", s[0], s[1] + 2 * k, 33 * k, "#fff0d0"); glow(g, s[0], s[1], 190 * k, "#ff5a44", .55 * ss(2, 12, f)); }
}
// abas do paletó ao vento, atrás do corpo. o = abertura 0..1
const flaps = (g, o, F, sp, dir = 0) => { const w = (a, b) => Math.sin(F * .21 * sp + a) * b; for (const d of [-1, 1]) { const k = o * (1 + d * dir * .7); if (k < .05) continue; const e = 60 + 92 * k; shape(g, [[d * 30, -128], [d * 62, -96], [d * (56 + 66 * k), -62 + w(d, 9 * k)], [d * (e + 8), 8 + w(d + 1.2, 18 * k)], [d * (e - 6), 62 - 40 * k + w(d + 2, 20 * k)], [d * (e * .6), 66 - 10 * k + w(d + 3, 13 * k)], [d * 24, 34]], { fill: M.coatD, w: 12, inside: (g) => { shape(g, [[d * 30, -110], [d * (46 + 50 * k), -48], [d * (e - 26), 10 + w(d + 1.2, 16 * k)], [d * e * .5, 44], [d * 20, 30]], { fill: "#7a2f45", w: 0 }); } }); } };
// gravata solta no vento: ângulo e ondulação (coordenadas da cabeça; nó em 0,4)
const tieFly = (a, F, sp, len = 86) => (g) => { const n = 5, P = [], Q = [], c = Math.cos(a), s = Math.sin(a); for (let i = 0; i <= n; i++) { const t = i / n, q = Math.sin(F * .26 * sp - t * 3.4) * 13 * t, w = i === n ? 1 : lerp(8, 15, t), x = t * len; P.push([x * c - (q - w) * s, 8 + x * s + (q - w) * c]); Q.unshift([x * c - (q + w) * s, 8 + x * s + (q + w) * c]); } shape(g, [...P, ...Q], { fill: M.tieC, w: 5, line: "#3f4568" }); };
const strap = (g, T, o) => { for (const d of [-1, 1]) { line(g, [T(d * 38 + o * .6, -150), T(d * 42 + o * .6, -60), T(d * 50, 20)], 17, "#23291c"); line(g, [T(d * 38 + o * .6, -150), T(d * 42 + o * .6, -60), T(d * 50, 20)], 9, "#6d7d4e"); } line(g, [T(-60, -58), T(60, -58)], 13, "#23291c"); line(g, [T(-60, -58), T(60, -58)], 6, "#8a9b62"); };
function man(g, f, F, st, S0, sq) {
  const { m } = st, t = m.t, x = S0[0], y = S0[1], s = S0[2] / UN, turn = ss(78, 94, f), front = turn > .5, air = ss(0, 14, t), sp = lerp(.75, 1.35, air) * lerp(1, .55, pulse(94, 106, 124, 134, f)), wk = C.walk(m.w * 2.02 + .02, 36), mv = pulse(42, 50, 70, 80, f), tf = front ? lerp(.95, 0, ss(.5, 1, turn)) : lerp(0, .95, ss(0, .5, turn)), sx = 1 - .20 * Math.sin(turn * Math.PI);
  // mão ao nó da gravata: sobe, dois pequenos ajustes, desce
  const up = ss(99, 109, f) * (1 - ss(121, 131, f)), adj = Math.sin(cl((f - 109) / 11) * TAU) * 5 * (f > 109 ? 1 : 0), dw = Math.sin(F * .09) * 4;
  const spread = [[-158 + 8 * Math.sin(F * .10), -196 + 12 * Math.sin(F * .13)], [156 + 8 * Math.sin(F * .11 + 2), -178 + 12 * Math.sin(F * .12 + 1)]];
  let hL = mix([-88, 2 + dw], [-80 - 10 * wk.swing, 2], mv), hR = mix(mix([88, 2 - dw], [80 - 10 * wk.swing, 2], mv), [10 + adj, -110 + Math.abs(adj) * .8], up); hL = mix(hL, [-116, -70], pulse(J - 7, J + 1, J + 3, J + 12, f)); hL = mix(hL, spread[0], air); hR = mix(hR, spread[1], air);
  const stepB = pulse(J - 9, J - 3, J + 2, J + 12, f); let fL = mix([-33, 150], [wk.fL[0], wk.fL[1] - wk.bob], mv), fR = mix([33, 150], [wk.fR[0], wk.fR[1] - wk.bob], mv); fR = mix(fR, [46, 116], stepB); fL = mix(fL, [-66 + 6 * Math.sin(F * .12), 128 + 8 * Math.sin(F * .14)], air); fR = mix(fR, [62 + 6 * Math.sin(F * .13 + 1), 112 + 8 * Math.sin(F * .12 + 2)], air);
  const flapsO = lerp(.24 + .1 * Math.sin(F * .08), .95, air) * (front ? 1 : .8), ta = lerp(lerp(1.2, 1.42, ss(94, 106, f)), -.72, air) + .12 * Math.sin(F * .12 * sp), Kf = { ...M, tie: "fly", over: (g, hy, p, Fx, ny) => { M.over(g, hy, p, Fx, ny); } };
  const fl = FLASH(f), warm = front ? (1 - air) : 0, mul = front ? mc(mix([255, 226, 188], [214, 222, 255], air), [255, 255, 255], fl * .5) : mc([128, 118, 176], [176, 190, 240], ss(20, 60, f) * .7 + fl * .3);
  g.save(); g.translate(x, y); g.scale(s, s); // tudo em coordenadas do personagem
  lit(g, (g) => { g.save(); g.scale(sx, sq); if (front) { const by = -146; box(g, -72, by, 144, 128, { fill: "#6d7d4e", r: 26, w: 12 }); } flaps(g, flapsO, F, sp, lerp(.8, 0, air)); if (front) { /* gravata sai de trás do queixo */ }
    actor(g, Kf, { x: 0, y: (wk.bob + 3) * mv, s: 1, F, seed: 3.1, back: !front, f: front ? tf + .06 * Math.sin(F * .03) : tf, lean: .02 * wob(F, 2) * (1 - up) - .05 * stepB + .02 * mv * wk.swing, ht: front ? keys(f, [[90, .02], [104, .0], [112, .055], [122, .03], [130, -.02], [150, .05], [200, -.04]]) : .02 * wk.swing * mv, nod: front ? keys(f, [[94, .15], [108, -.25], [120, -.1], [128, .25], [140, -.3]]) : 0, hL, hR, bL: air > .5 ? -1 : 1, bR: lerp(up > .02 || f > 121 ? -1 : -1, 1, air), fL, fR, ex: ex({ smile: keys(f, [[100, .22], [124, .45], [170, .3]]), browY: .15 }), sway: .5 * Math.sin(F * .13 * sp) * lerp(1, .4, up), key: front ? .5 : 0, keyA: lerp(.16, .26, air), brilho: Math.max(pulse(103, 110, 112, 124, f), pulse(168, 173, 176, 188, f)), deco: front ? (g, T, o) => { strap(g, T, o); } : 0, noBlink: 1,
      under: front ? (g, hy) => { tieFly(ta, F, sp, lerp(74, 104, air))(g); } : 0 });
    if (!front) { g.save(); g.scale(1 - .15 * Math.abs(tf), 1); K.paraquedas(g, tf * 26, 2, .92); g.restore(); }
    g.save(); g.translate(front ? -52 : 54, 14); g.rotate((front ? 1 : -1) * (.1 + .08 * Math.sin(F * .14 * sp)) + .5 * air); K.saco(g, 0, 70, .46); g.restore(); line(g, [[-58, 2], [0, 13], [58, 2]], 9, "#8a5438"); g.restore();
    wash(g, 0, -40, 0, -420, "90,120,220", front ? 0 : .2); if (front && warm > 0) wash(g, -160, 0, 140, 0, "24,20,84", .30 * warm); }, { mul, rim: front ? mc([140, 176, 255], [236, 244, 255], fl) : mc([120, 156, 255], [236, 244, 255], cl(fl + .2)), rx: (front ? -8 : 6) * cl(s, .4, 1), ry: -5 * cl(s, .4, 1) });
  g.restore();
}
// papéis e notas: rodopiam na cabine e são levados para fora
function papers(g, c, f, F, near) { const W0 = wind(f), out = ss(J, J + 22, f); if (out >= 1) return; const D = []; for (let i = 0; i < 40; i++) { const life = 13, q = ((hs(i * 3) * life + W0 * (.085 + .05 * hs(i))) % life), z = -6.2 + q, k = ss(-5, .4, z), a = hs(i * 7) * TAU + W0 * .035 * (i % 2 ? 1 : -1), R = lerp(1.25, .62, k) + Math.max(0, z) * .28, p = [Math.cos(a) * R * 1.05, -1.25 + Math.sin(a) * R * .95 + Math.max(0, z) * .22, z], v = c.at(p); if (!v) continue; const dz = c.T(p)[2]; if ((dz < 1.5) !== near || dz < .32) continue; D.push([dz, v, i, ss(-6.2, -5.2, z) * (1 - ss(4.8, 6.8, z)) * ss(4, 26, f) * (1 - out)]); } D.sort((a, b) => b[0] - a[0]);
  const w3 = (g) => { for (const [dz, v, i, a] of D) { if (a < .02) continue; note(g, v[0], v[1], v[2] * .30, i, W0, a); } }; near ? dof(g, 6, w3, .92) : w3(g); }
const note = (g, x, y, w, i, W0, a = 1) => { const fp = Math.cos(W0 * .16 * (.7 + hs(i)) + i * 2), r = i * 1.7 + W0 * .045 * (i % 2 ? 1 : -1); g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(r); g.transform(1, 0, .3 * fp, .22 + .78 * Math.abs(fp), 0, 0); g.scale(w / 150, w / 150); if (i % 5 < 3) C.bill(g, 0, 0, 150, 0); else { box(g, -58, -78, 116, 156, { fill: "#f6ecd6", w: 6 }); for (let k = 0; k < 5; k++) line(g, [[-38, -48 + k * 24], [k === 4 ? 4 : 38, -48 + k * 24]], 5, "rgba(70,55,80,.45)"); } if (fp < 0) { g.fillStyle = "rgba(24,20,80,.28)"; g.fillRect(-76, -80, 152, 160); } g.restore(); };
// notas que giram atrás dele na queda
function trail(g, c, st, f, F, near) { const t = st.m.t; if (t < 2) return; const D = [], Hd = c.at([0, st.m.Y - 1.42, st.m.Z]); for (let i = 0; i < 40; i++) { const born = hs(i * 13) * 30, u = t - 2 - born * .7; if (u < 0) continue; const up = Math.min(u * .085 * (.5 + hs(i * 3)), st.D * .80 + 2), a = i * 2.4 + F * .035 * (.6 + hs(i)), R = lerp(.35, 1.0 + 2.6 * hs(i * 5), ss(0, 34, u)), sg = i % 4 === 0 ? .6 : -1, p = [Math.cos(a) * R, st.m.Y - .7 + sg * up, st.m.Z + Math.sin(a) * R], v = c.at(p); if (!v) continue; const dz = c.T(p)[2]; if ((sg < 0) !== near || dz < .7) continue; const hd = near && Hd ? ss(.42, .75, Math.hypot(v[0] - Hd[0], v[1] - Hd[1]) / Hd[2]) : 1; D.push([dz, v, i, ss(0, 6, u) * hd]); } D.sort((a, b) => b[0] - a[0]); for (const [dz, v, i, a] of D) note(g, v[0], v[1], Math.min(300, v[2] * .34), i * 5 + i % 3, F * 1.3, a); }
function B3(g, f, F) {
  const st = camAt(f, F), { c, m, roll } = st, op = ss(8, 46, f), fl = FLASH(f), t = m.t, inCab = m.Z < 0, sunk = ss(183, 199, f);
  g.save(); g.translate(540, CY); g.rotate(roll); const zz = 1 + .12 * Math.abs(roll); g.scale(zz, zz); g.translate(-540, -CY);
  heavens(g, c, f, F, fl); rain3(g, c, f, op * (1 - sunk));
  const body = () => { const hipY = m.Y - 150 / UN, v = c.at([0, hipY, m.Z]); if (!v) return; const lead = .5 * pulse(J, J + 5, J + 8, J + 22, f), sq = Math.cos(lead); g.save(); g.globalAlpha = 1 - sunk; if (t > 1) glow(g, v[0], v[1] - 60, 700 * v[2] / 400, "#7f9dff", .35 * ss(4, 20, t) + .4 * fl); g.restore(); if (sunk < 1) { if (sunk > 0) { const q = SOL.getContext("2d"); q.setTransform(1, 0, 0, 1, 0, 0); q.clearRect(0, 0, W, H); q.setTransform(g.getTransform()); man(q, f, F, st, v, sq); full(g, (g) => { g.globalAlpha = 1 - sunk; g.drawImage(SOL, 0, 0); }); } else man(g, f, F, st, v, sq); } };
  if (t > 2) { trail(g, c, st, f, F, false); body(); }
  if (c.z < 2.4) stairs(g, c, op, lerp(1, .55, ss(60, 100, f)));
  if (t <= 2 && !inCab) { const v = c.at([0, m.Y, m.Z]); g.save(); g.globalAlpha = .4 * (1 - m.back); dot(g, v[0], v[1] + 4, .42 * v[2], "#0b0c26", .10 * v[2]); g.restore(); body(); }
  // luz âmbar da cabine derramada sobre a escada
  if (!inCab && c.z < 1) { const v = c.at([0, m.Y - 1.2, m.Z]); if (v) glow(g, v[0], v[1], 1.7 * v[2], "#ffb765", .16 * (1 - ss(J, J + 10, f)) * ss(60, 90, f)); }
  cabin(g, c, op, f, F, fl);
  papers(g, c, f, F, false);
  if (inCab) { const v = c.at([0, 0, m.Z]); dot(g, v[0], v[1] + 4, .46 * v[2], "rgba(10,8,30,.5)", .08 * v[2]); body(); }
  if (t > 2) { g.save(); g.globalAlpha = 1 - sunk * .85; trail(g, c, st, f, F, true); g.restore(); }
  papers(g, c, f, F, true); g.restore();
  // moldura escura e quente do interior na lente
  full(g, (g) => { const k = ss(56, 92, f) * (1 - ss(J - 2, J + 8, f)); if (k > 0) { const q = g.createRadialGradient(540, 760, 430, 540, 900, 1150); q.addColorStop(0, "rgba(14,10,34,0)"); q.addColorStop(1, `rgba(14,10,34,${.62 * k})`); g.fillStyle = q; g.fillRect(0, 0, W, H); } });
  if (f < 26) { full(g, (g) => { const q = g.createRadialGradient(540, 560, 60, 540, 700, 1100), a = 1 - ss(4, 26, f); q.addColorStop(0, `rgba(15,20,48,${a * .3})`); q.addColorStop(1, `rgba(15,20,48,${a})`); g.fillStyle = q; g.fillRect(0, 0, W, H); }); flat(g, "#0f1430", 1 - ss(0, 9, f)); }
  if (f > 190) veil(g, "#0f1430", ss(191, 209, f), 0, 1300, F, 4); flat(g, "#0f1430", ss(201, 208.6, f));
}
const SOL = C.canvas();
export const shots = [{ a: 480, b: 630, draw: B1 }, { a: 630, b: 780, draw: B2 }, { a: 780, b: 990, draw: B3 }];
