// tunel_a.js: S1 cofre engolindo notas (início e fim do ciclo), S2 a loja, S3 a van, S4 o corte do túnel, S5 o piso do cofre se abre
import * as C from "./cine.js"; import * as K from "./tunel_kit.js";
const { W, H, BK, TAU, PAL, EX, ss, keys, mix, lerp, cl, hs, wob, pulse, plane, dof, lit, glow, beam, shape, line, dot, box, text, oval, grad, hgrad, actor, walk } = C, { CAST, flat, puff, BX, BY } = K;
const ex = (o, b = EX.calm) => ({ ...b, ...o });
export const cavEX = { feliz: ex({ lid: .75, smile: .9, browY: .4, open: .15 }), esforco: ex({ lid: .5, browT: .5, smile: -.1 }) };
// =============== S1 ===============
const NT = 34;
export function S1(g, f, F) {
  const br = C.breathe(F, 5), cam = { x: br.x, y: br.y + keys(f, [[0, 40], [70, 90], [124, 120]]), z: keys(f, [[0, 0], [60, .05], [124, .2]]), r: br.r };
  plane(g, cam, 1.25, (g) => K.parede(g, { cheio: 1, F }));
  plane(g, cam, 1, (g) => { K.piso(g);
    for (const [x, y, c, r, s] of [[-30, 1010, 2, 3, .95], [1115, 1015, 2, 3, .95], [60, 1330, 2, 2, 1.1], [1060, 1340, 2, 2, 1.1]]) K.pilha(g, x, y, c, r, s, x);
    K.buraco(g, 1, .75 + .12 * Math.sin(F * .2));
    // notas em espiral para dentro do buraco
    for (let i = 0; i < NT; i++) { const t = (((f + 8) / 66 + i / NT) % 1), a0 = hs(i * 3) * TAU, R = lerp(1, 0, t ** 1.5), a = a0 + t * (2.2 + hs(i) * 1.2), x = BX + Math.cos(a) * 640 * R, y = BY + 10 + Math.sin(a) * 250 * R - Math.sin(Math.min(1, t * 1.08) * Math.PI) * (330 + hs(i * 7) * 330) + t * t * 40, s = Math.min(1, t * 9) * (1 - ss(.86, 1, t) * .75); K.nota(g, x, y, (118 + hs(i * 5) * 60) * s, a * 1.4 + t * 5, { sx: .35 + .65 * Math.abs(Math.cos(t * 9 + i)) }); }
    // ladrão espia, agarra um maço, mergulha
    const up = keys(f, [[0, 0], [16, 0], [36, 1], [84, 1], [104, 0]]), take = ss(48, 60, f) * (1 - ss(96, 100, f));
    if (up > .01) K.noBuraco(g, (g) => actor(g, CAST.cavador, { x: 540, y: 1360 - up * 250, s: 1.02, f: keys(f, [[0, 0], [38, -.5], [52, .35], [62, 0]]), F, seed: 2, hL: [-96, -70], hR: take > .5 ? [70, -96] : [100, -76], propR: take > .5 ? (g, x, y) => K.maco(g, x + 12, y - 26, .72, .2) : null, look: keys(f, [[36, [-.8, 0]], [50, [.8, 0]], [64, [0, .1]]]), ex: keys(f, [[36, ex({ lid: 1.1, browY: .5 })], [56, cavEX.feliz], [70, ex({ lid: .8, smile: 1, browY: .6, open: .3 })]]) }));
  });
  plane(g, cam, 1, (g) => glow(g, BX, BY, 520, "#ffb14a", .28));
  // notas gigantes desfocadas na frente
  dof(g, 7, (g) => { for (let i = 0; i < 4; i++) { const t = ((f / 80 + i / 4) % 1), x = [-60, 1130, 60, 1010][i] + (540 - [-60, 1130, 60, 1010][i]) * t * .5, y = lerp(-160, 1000, t); K.nota(g, x, y, 330 * (1 - t * .55) * Math.min(1, t * 8) * (1 - ss(.75, 1, t)), t * 5 + i, { sx: .4 + .6 * Math.abs(Math.cos(t * 6 + i)) }); } });
  C.motes(g, F, 12, "#ffe0a0", .35);
}
// =============== rua ===============
export function ceu(g, cam, F) { plane(g, cam, 9, (g) => { g.fillStyle = grad(g, -200, 1250, [[0, "#2f9bd8"], [.55, "#8fd6ee"], [1, "#ffe9b8"]]); g.fillRect(-1200, -900, 3500, 3600); glow(g, 210, 190, 420, "#fff0b0", .8); dot(g, 210, 190, 88, "#fff3c0"); for (let i = 0; i < 4; i++) C.cloud(g, ((i * 420 + F * .5) % 1900) - 300, 260 + hs(i) * 300, 1.05, "#ffffff", i + 3, .85); }); }
export function rua(g, o = {}) { const { y = 1090 } = o; box(g, -1500, y, 4100, 96, { fill: "#e6c9a0", w: 10 }); for (let i = -12; i < 24; i++) line(g, [[i * 110, y + 6], [i * 110 - 18, y + 92]], 5, "rgba(120,70,60,.35)"); box(g, -1500, y + 92, 4100, 30, { fill: "#c9a67d", w: 9 }); g.fillStyle = grad(g, y + 122, 1900, [[0, "#6d6a80"], [1, "#4b4862"]]); g.fillRect(-1500, y + 126, 4100, 1400); for (let i = -6; i < 12; i++) box(g, i * 330, y + 380, 190, 26, { fill: "#f6e3b8", w: 0, r: 8 }); }
function S2(g, f, F) {
  const br = C.breathe(F, 5), cam = { x: br.x + keys(f, [[0, -10], [52, -80], [118, -40], [164, 310]]), y: br.y + keys(f, [[0, -120], [52, 10], [118, 30], [164, -430]]), z: keys(f, [[0, -.24], [56, -.12], [118, -.02], [164, .3], [180, .33]]), r: br.r };
  ceu(g, cam, F);
  plane(g, cam, 4, (g) => { g.fillStyle = "#2f8fb5"; g.fillRect(-1500, 900, 4100, 500); for (let i = 0; i < 12; i++) line(g, [[i * 160 - 400 + wob(F, i) * 30, 930 + hs(i) * 90], [i * 160 - 320 + wob(F, i) * 30, 930 + hs(i) * 90]], 6, "rgba(255,255,255,.6)"); });
  plane(g, cam, 2.1, (g) => { for (const [x, h, c] of [[-420, 520, "#e8a07c"], [-180, 420, "#f2c48a"], [1010, 460, "#d98aa0"], [1240, 560, "#9fc4b0"]]) { box(g, x, 1130 - h, 230, h + 80, { fill: c, w: 10 }); for (let i = 0; i < 6; i++) box(g, x + 34 + (i % 2) * 92, 1130 - h + 50 + (i >> 1) * 110, 54, 64, { fill: "#6fa3b8", w: 7 }); } K.banco(g, 760, 1130, 1.02); });
  plane(g, cam, 1.4, (g) => { box(g, -1500, 1112, 4100, 1500, { fill: "#8fbf5a", w: 10 }); for (let i = 0; i < 40; i++) K.lamina(g, hs(i) * 1900 - 300, 1170 + hs(i * 3) * 500, 3, 30, F, i, "#a9d46a"); K.coqueiro(g, -40, 1130, 640, F, 1); K.coqueiro(g, 1110, 1130, 520, F + 40, .95); });
  const porta = keys(f, [[46, 0], [84, 1]]);
  plane(g, cam, 1, (g) => { rua(g); K.loja(g, 400, 1096, { porta, F });
    // dono desenrola o tapete de grama até a calçada
    const out = ss(62, 98, f), un = ss(88, 128, f); if (un > .01) { const L = 330 * un, x0 = 560, y0 = 1126; shape(g, [[x0 - 40, y0 - 34], [x0 + L, y0 - 34], [x0 + L - 24, y0 + 44], [x0 - 64, y0 + 44]], { fill: "#5fd066", w: 10, sharp: 1 }); K.lamina(g, x0 - 46, y0 - 30, Math.floor(L / 17), 24, F, 3); K.lamina(g, x0 - 60, y0 + 40, Math.floor(L / 17), 24, F, 9); }
    if (out > .01) { const wk = walk(f * .03), x = lerp(400, 510, out); g.save(); if (out < .5) { g.beginPath(); g.rect(190, 640, 420, 460); g.clip(); } actor(g, CAST.grameiro, { x, y: 972 + (out < 1 ? wk.bob : 0), s: .78, f: keys(f, [[62, .3], [90, .75], [128, .7], [146, .1]]), F, seed: 3, ...(out < 1 && out > 0 ? { fL: wk.fL, fR: wk.fR } : {}), hR: keys(f, [[84, [90, 10]], [94, [112, 60]], [124, [130, 40]], [140, [138, -168]]]), bR: keys(f, [[124, -1], [140, 1]]), hL: keys(f, [[124, [-86, 10]], [142, [-70, 0]]]), lean: keys(f, [[84, 0], [98, .2], [122, .2], [136, 0]]), ex: keys(f, [[60, EX.happy], [130, EX.happy], [146, EX.sly]]), look: keys(f, [[80, [.6, .4]], [134, [0, 0]]]), talk: .6 }); g.restore(); }
    const rx = 560 + 330 * un; if (out > .3) { const a = cl((out - .3) * 3); g.save(); g.globalAlpha = a; box(g, rx - 34, 1082, 68, 96, { fill: "#4fb85f", w: 11, r: 30 }); g.lineWidth = 6; g.strokeStyle = "#23652f"; g.beginPath(); g.arc(rx, 1130, 17, 0, 5 + un * 6); g.stroke(); K.lamina(g, rx - 28, 1086, 4, 26, F, 5); g.restore(); }
  });
  if (f > 118) { const a = ss(126, 146, f); plane(g, cam, 2.1, (g) => glow(g, 760, 306, 420, "#ffe9a0", .35 * a)); }
}
// =============== S3 ===============
function S3(g, f, F) {
  if (f < 84) { // a van arriada sai e a vizinha repara
    const br = C.breathe(F, 5), dx = keys(f, [[0, 0], [16, 0], [84, 300]]), cam = { x: br.x + dx * .35, y: br.y + 40, z: keys(f, [[0, -.2], [84, -.12]]), r: br.r + (f > 14 ? Math.sin(f * .8) * .0015 : 0) };
    ceu(g, cam, F); plane(g, cam, 1.5, (g) => { K.coqueiro(g, 1050, 1130, 600, F, 1); K.coqueiro(g, 1330, 1130, 700, F, 1.1); });
    plane(g, cam, 1, (g) => { rua(g); K.loja(g, 240, 1096, { porta: 1, F }); });
    plane(g, cam, .94, (g) => { const x = 200 + dx, b = f > 14 ? Math.abs(Math.sin(f * .42)) * 9 : 0; K.van(g, x, 1180 - b * .3, .98, { peso: 1 + b * .03, F, vel: f > 14 ? f * .12 : 0 }); for (let i = 0; i < 7; i++) { const t = ((f / 34 + i / 7) % 1); if (f > 14) puff(g, x - 400 - t * 190, 1160 - t * 90, 40 + t * 90, 34 + t * 70, "#8d7f86", .5 * (1 - t)); } for (let i = 0; i < 9; i++) { const t = ((f / 22 + i / 9) % 1); dot(g, x - 396 - hs(i) * 20, 1090 + t * t * 86, 7 + hs(i) * 6, "#7a4a2c"); } });
    plane(g, cam, .86, (g) => { const y = 1260; actor(g, CAST.vizinha, { x: 960, y: 1105, s: .98, f: keys(f, [[0, -.8], [50, -.6], [80, -.3]]), F, seed: 5, hL: [-60, -20], hR: keys(f, [[30, [80, 0]], [56, [66, -176]]]), bR: 1, look: keys(f, [[0, [-1, .1]], [80, [-.5, .2]]]), ex: keys(f, [[0, EX.calm], [40, ex({ lid: .55, browT: .5, smile: -.3 })]]), ht: -.06 }); for (let i = 0; i < 10; i++) shape(g, [[700 + i * 84, y + 1100], [700 + i * 84, y - 70], [734 + i * 84, y - 108], [768 + i * 84, y - 70], [768 + i * 84, y + 1100]], { fill: "#fff6e2", w: 10, sharp: 1 }); });
    return;
  }
  if (f < 104) { // close: "Era grama?"
    const q = f - 84, br = C.breathe(F, 4), cam = { x: br.x, y: br.y, z: q * .004, r: br.r }; ceu(g, cam, F); dof(g, 7, (g) => plane(g, cam, 1.6, (g) => { K.coqueiro(g, 940, 1400, 760, F, 1.4); K.loja(g, 130, 1290, { porta: 1, F }); }));
    plane(g, cam, 1, (g) => actor(g, CAST.vizinha, { x: 540, y: 1530, s: 3, f: -.3, F, seed: 5, noBlink: 1, hL: [-100, 30], hR: [70, -178], bR: 1, look: keys(q, [[0, [-.8, .1]], [10, [0, 0]]]), ht: keys(q, [[0, 0], [12, .12]]), ex: ex({ lid: .5, browY: .5, browT: .35, smile: -.35, side: .5 }) })); return; }
  // traseira da van: a porta não aguenta e a terra desaba
  const q = f - 104, op = C.settle(8, 14, q, .3), T = ss(20, 50, q), sh = pulse(26, 30, 40, 56, q) * 7, br = C.breathe(F, 4), cam = { x: br.x + Math.sin(q * 2.1) * sh, y: br.y + Math.cos(q * 2.7) * sh + 40, z: keys(q, [[0, 0], [24, .08], [56, .12]]), r: br.r };
  ceu(g, cam, F); plane(g, cam, 1.5, (g) => { K.coqueiro(g, 100, 1130, 700, F, 1.1); K.coqueiro(g, 980, 1130, 560, F, 1); });
  plane(g, cam, 1, (g) => { rua(g); const X = 540, Y = 1150, w = 330; for (const d of [-1, 1]) { box(g, X + d * 235 - 50, Y - 150, 100, 170, { fill: "#2f2a36", w: 12, r: 22 }); } box(g, X - w, Y - 800, w * 2, 720, { fill: "#f7f1e4", w: 16, r: 46 }); box(g, X - 280, Y - 742, 560, 584, { fill: "#2a1b22", w: 13, r: 20 }); box(g, X - 350, Y - 128, 700, 52, { fill: "#5a6080", w: 13, r: 14 }); for (const d of [-1, 1]) box(g, X + d * 306 - 18, Y - 320, 36, 110, { fill: "#d43f4b", w: 8, r: 8 });
    g.save(); g.beginPath(); g.rect(X - 274, Y - 736, 548, 575); g.clip(); K.monteTerra(g, X, Y - 150, 900, 640 - T * 260, 3); shape(g, [[X - 300, Y - 470 + T * 200], [X - 80, Y - 545 + T * 230], [X + 120, Y - 540 + T * 240], [X + 300, Y - 470 + T * 200], [X + 300, Y - 420 + T * 200], [X - 300, Y - 420 + T * 200]], { fill: "#4fb85f", w: 9 }); K.lamina(g, X - 240, Y - 500 + T * 215, 29, 34, F, 4);
    if (q > 22) actor(g, CAST.cavadorB, { x: X + 90, y: Y - 330 + (1 - ss(24, 36, q)) * 260, s: .86, F, seed: 1, hL: [-104, -100], hR: [104, -110], look: [0, .2], ex: ex({ lid: 1.3, browY: 1, browT: -.6, smile: .5, open: .1 }) }); g.restore();
    // avalanche
    if (T > 0) { K.monteTerra(g, X, Y + 96, 880 * T, 300 * T, 5); for (let i = 0; i < 26; i++) { const t = ((q - 20) / 22 + hs(i)) % 1, a = cl((q - 20) / 8); dot(g, X + (hs(i * 3) - .5) * 460 * (1 + t * .6), Y - 230 + t * t * 320, (9 + hs(i * 5) * 18) * a, i % 2 ? "#6b3d26" : "#9c6238"); } puff(g, X, Y + 60, 620 * T, 170, "#c79a6e", .5 * T); }
    // portas
    for (const d of [-1, 1]) { const k = Math.cos(op * 1.9), x0 = X + d * 284, x1 = x0 - d * 284 * k, sk = Math.sin(op * 1.9) * 34; shape(g, [[x0, Y - 744], [x1, Y - 744 - sk], [x1, Y - 152 + sk], [x0, Y - 152]], { fill: k < 0 ? "#d9cfb8" : "#f7f1e4", w: 13, sharp: 1 }); if (k > .15) { box(g, Math.min(x0, x1) + 4, Y - 340, Math.abs(x0 - x1) - 8, 60, { fill: "#4fb85f", w: 0 }); dot(g, x1 + d * 26, Y - 420, 15, BK); } } if (op < .1) text(g, "GRAMA", X, Y - 540, 128, "#2f8a49"); });
}
// =============== S4: corte do túnel ===============
const TY = 980, TH = 390, X0 = 330, X1 = 2990; // chão do túnel, altura, poço, frente de escavação
const terra = (g) => { g.fillStyle = grad(g, 420, 1900, [[0, "#a06a42"], [.35, "#7f4d31"], [1, "#4a2a22"]]); g.fillRect(-900, 420, 5600, 2200); for (let i = 0; i < 150; i++) { const x = hs(i) * 5400 - 900, y = 480 + hs(i * 3) * 1500; dot(g, x, y, 8 + hs(i * 5) * 20, i % 3 ? "rgba(60,28,24,.4)" : "rgba(230,180,130,.3)", 7 + hs(i * 7) * 13); } for (const y of [560, 1240, 1520]) { const P = []; for (let i = 0; i < 30; i++) P.push([-900 + i * 190, y + hs(i + y) * 40]); line(g, P, 12, "rgba(60,28,24,.28)"); } };
export function tunelVao(g, a, b, luz) { const T = [[a, TY - TH]]; for (let x = a; x <= b; x += 90) T.push([x, TY - TH + (hs(x) - .5) * 16]); T.push([b + 40, TY - TH * .6], [b + 26, TY - 60], [b, TY]); shape(g, [...T, [a, TY]], { fill: grad(g, TY - TH, TY, [[0, "#3a2029"], [1, "#6d4030"]]), w: 13, sharp: 1 }); }
export const lampada = (g, x, y, on, F) => { line(g, [[x, y], [x, y + 46]], 6); dot(g, x, y + 62, 22, BK); dot(g, x, y + 62, 15, on > .3 ? "#fff3c0" : "#6d6480"); if (on > 0) { glow(g, x, y + 66, 330, "#ffcf7a", .8 * on * (1 + wob(F, x) * .05)); glow(g, x, y + 62, 70, "#fff6d8", .9 * on); } };
function S4(g, f, F) {
  const br = C.breathe(F, 4), cx = keys(f, [[0, 0], [30, 0], [86, 760], [118, 1130], [156, 1560], [184, 1950], [220, 1985]]), cam = { x: cx + br.x, y: br.y + keys(f, [[0, -470], [36, -40], [220, -30]]), z: keys(f, [[0, -.05], [38, .27], [100, .2], [180, .27], [220, .32]]), r: br.r };
  const dig = f * .16, face = keys(f, [[0, 2500], [84, X1]]);
  ceu(g, { ...cam, x: cam.x * .1 }, F);
  plane(g, cam, 1.7, (g) => { for (let i = 0; i < 5; i++) K.coqueiro(g, -100 + i * 640, 560, 430, F + i * 30, .8); });
  plane(g, cam, 1, (g) => {
    for (const [x, c] of [[1050, "#e8a07c"], [1500, "#9fc4b0"], [1950, "#f2c48a"]]) { box(g, x, 60, 330, 380, { fill: c, w: 12 }); shape(g, [[x - 30, 64], [x + 165, -70], [x + 360, 64]], { fill: "#b5563f", w: 12, sharp: 1 }); box(g, x + 60, 160, 90, 110, { fill: "#6fa3b8", w: 9 }); box(g, x + 200, 220, 90, 220, { fill: "#7d4d3f", w: 9 }); }
    K.loja(g, X0, 426, { porta: 0, F }); terra(g); box(g, -900, 412, 5600, 34, { fill: "#8fbf5a", w: 11 });
    // coisas enterradas embaixo do túnel
    for (const [x, y] of [[520, 1450], [1500, 1490], [2380, 1440]]) { line(g, [[x - 70, y], [x + 70, y + 20]], 34); line(g, [[x - 70, y], [x + 70, y + 20]], 18, "#f1e3c6"); for (const [a, b] of [[-76, -16], [-82, 14], [76, 6], [70, 36]]) { dot(g, x + a, y + b, 23, BK); dot(g, x + a, y + b, 15, "#f1e3c6"); } }
    for (const x of [1010, 1960]) shape(g, [[x - 40, 1420], [x + 40, 1420], [x + 30, 1450], [x + 66, 1500], [x + 40, 1560], [x - 40, 1560], [x - 66, 1500], [x - 30, 1450]], { fill: "#c9694a", w: 12, inside: (g) => line(g, [[x - 70, 1492], [x - 30, 1508], [x, 1492], [x + 30, 1508], [x + 70, 1492]], 9, "#f6c453") });
    tunelVao(g, X0 - 170, face, 1);
    // poço que liga a loja ao túnel
    box(g, X0 - 95, 440, 190, TY - 440, { fill: "#4a2a2e", w: 13 }); g.fillStyle = "#4a2a2e"; g.fillRect(X0 - 88, TY - TH + 8, 176, TH - 14); for (const d of [-1, 1]) line(g, [[X0 + d * 46, 440], [X0 + d * 46, TY - 10]], 15, "#c98f55"); for (let y = 480; y < TY; y += 56) line(g, [[X0 - 46, y], [X0 + 46, y]], 13, "#c98f55");
    // painéis de madeira entram um a um (narração: "parede de madeira")
    for (let i = 0; i < 17; i++) { const x = X0 + 190 + i * 160; if (x > face - 170) break; const t = f - 104 - Math.abs(x - 1700) * .022, k = C.settle(0, 14, t, .3); if (t > 0) { g.save(); g.translate(x, TY - TH / 2); g.scale(Math.max(.02, k), Math.max(.02, k)); box(g, -78, -TH / 2 + 16, 156, TH - 30, { fill: i % 2 ? "#c08648" : "#b57a3f", w: 8 }); for (const y of [-80, 0, 80]) line(g, [[-72, y], [72, y]], 5, "rgba(80,40,20,.55)"); for (const [a, b] of [[-58, -110], [58, -110], [-58, 110], [58, 110]]) dot(g, a, b, 6, "#5d3626"); g.restore(); } box(g, x - 92, TY - TH + 2, 24, TH - 4, { fill: "#8a5a34", w: 9 }); }
    box(g, X0 + 100, TY - TH - 4, Math.max(0, face - X0 - 220), 26, { fill: "#8a5a34", w: 9 });
    // luz elétrica acende em sequência
    const on = (x) => ss(0, 4, f - 142 - (x - 1200) * .014) * (f < 158 && Math.sin(f * 2.4 + x) > .7 ? .4 : 1); line(g, [[X0 + 120, TY - TH + 26], [1000, TY - TH + 44], [1700, TY - TH + 30], [2500, TY - TH + 44], [face - 150, TY - TH + 28]], 6);
    // ar-condicionado
    const ac = 2420, k = C.settle(176, 14, f, .3); if (k > 0) { g.save(); g.translate(ac, TY - TH + 92); g.scale(k, k); box(g, -128, -52, 256, 104, { fill: "#f4f7fb", w: 12, r: 14 }); box(g, -108, 12, 216, 26, { fill: "#8fa3c0", w: 7 }); for (let i = 0; i < 5; i++) line(g, [[-90 + i * 44, 15], [-90 + i * 44, 35]], 4); dot(g, 98, -26, 9, "#4fd06a"); text(g, "17°", 44, -22, 34, "#2f7f86"); g.restore(); for (let i = 0; i < 6; i++) { const t = ((f * .025 + hs(i)) % 1), x = ac - 90 + i * 30 - t * 40, y = TY - TH + 146 + t * 150; line(g, [[x, y], [x - 16, y + 24], [x - 14, y + 50], [x - 34, y + 76]], 9, `rgba(190,235,255,${.85 * Math.sin(t * Math.PI)})`); } }
    // operários
    const wk = walk(f * .028), cxx = 1330 - f * 3.0; actor(g, CAST.cavadorB, { x: cxx + 690, y: TY - 87 + wk.bob, s: .58, f: -.75, F, seed: 4, lean: -.14, fL: [-wk.fL[0], wk.fL[1]], fR: [-wk.fR[0], wk.fR[1]], hL: [-98, 20], hR: [-70, 28], ex: cavEX.esforco, look: [-.6, 0] });
    { const x = cxx + 560, y = TY; line(g, [[x + 90, y - 84], [x - 40, y - 62]], 15, "#8a5a34"); K.monteTerra(g, x - 60, y - 74, 190, 88, 2); shape(g, [[x - 160, y - 90], [x + 40, y - 90], [x, y - 30], [x - 120, y - 30]], { fill: "#d43f4b", w: 10, sharp: 1 }); dot(g, x - 100, y - 22, 26, BK); dot(g, x - 100, y - 22, 11, "#c9cede"); }
    const hit = (Math.sin(dig * 1.5) + 1) / 2, rest = ss(178, 192, f), hx = face - 170; actor(g, CAST.cavador, { x: lerp(hx, 2640, 0), y: TY - 87, s: .58, f: .7, F, seed: 6, lean: lerp(.05, .24, hit), hR: [lerp(40, 116, hit), lerp(-150, -30, hit)], hL: [lerp(10, 80, hit), lerp(-110, -10, hit)], propR: K.picareta(lerp(-.6, 1.25, hit)), ex: cavEX.esforco, look: [.7, .2] }); for (let i = 0; i < 8; i++) { const t = (dig * 1.5 / TAU + hs(i)) % 1; dot(g, face - 20 - t * 130 * hs(i + 3), TY - 180 + t * t * 170, 6 + hs(i) * 9, "#8a5434"); }
    // o que aproveita o ar gelado
    actor(g, CAST.cavadorC, { x: 2610, y: TY - 87, s: .58, f: -.45, F, seed: 8, hL: keys(f, [[178, [-92, 6]], [194, [-112, -140]]]), hR: keys(f, [[178, [92, 6]], [194, [112, -140]]]), lean: Math.sin(f * .12) * .05 * rest, look: [-.5, -.5], ex: keys(f, [[172, EX.awe], [192, ex({ lid: .08, smile: 1, browY: .6 })]]) });
    actor(g, CAST.cavadorC, { x: 1010, y: TY - 87, s: .58, f: .6, F, seed: 9, hR: [80, -40 + Math.sin(f * .4) * 26], hL: [-60, -10], propR: (g, x, y) => { line(g, [[x, y], [x + 26, y - 38]], 14, "#a8744a"); box(g, x + 4, y - 60, 50, 26, { fill: "#8b98bd", w: 7 }); }, ex: EX.happy, look: [.6, 0] });
    // antes da luz, penumbra; lâmpadas
    const dk = .5 * (1 - ss(146, 172, f)); g.fillStyle = `rgba(24,10,34,${dk})`; g.fillRect(X0 - 165, TY - TH + 6, face - X0 + 170, TH - 10);
    for (let x = X0 + 330; x < face - 200; x += 420) lampada(g, x, TY - TH + 24, on(x), F);
    // régua de metros
    const q = cl((f - 66) / 34) * (1 - ss(112, 124, f)); if (q > 0) { g.save(); g.globalAlpha = Math.min(1, q * 3); line(g, [[X0 + 130, TY + 62], [face - 60, TY + 62]], 12, "#ffce54"); for (let x = X0 + 130; x < face - 60; x += 146) line(g, [[x, TY + 42], [x, TY + 82]], 9, "#ffce54"); g.restore(); }
  });
}
// =============== S5: o piso se abre ===============
function S5(g, f, F) {
  const op = keys(f, [[74, 0], [80, .34], [92, 1]]), sh = (pulse(30, 32, 36, 42, f) * .5 + pulse(52, 54, 58, 64, f) * .8 + pulse(74, 76, 90, 108, f) * 1.6) * 8, br = C.breathe(F, 3), cam = { x: br.x + Math.sin(f * 2.3) * sh, y: br.y + 60 + Math.cos(f * 2.9) * sh, z: keys(f, [[0, 0], [72, .16], [92, .1], [124, .14]]), r: br.r };
  plane(g, cam, 1.25, (g) => K.parede(g, { cheio: 1, F }));
  plane(g, cam, 1, (g) => { K.piso(g); for (const [x, y, c, r, s] of [[-30, 1010, 2, 3, .95], [1115, 1015, 2, 3, .95]]) K.pilha(g, x, y, c, r, s, x);
    const cr = cl((f - 30) / 44); if (cr > 0 && op < .98) for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + .3, L = cr * (f > 52 ? 1 : .5), P = [[BX, BY]]; for (let k = 1; k < 5; k++) { const r = k / 4 * L; P.push([BX + Math.cos(a + (hs(i * 5 + k) - .5) * .5) * 330 * r, BY + Math.sin(a + (hs(i * 5 + k) - .5) * .5) * 120 * r]); } line(g, P, 13, BK, false); line(g, P, 5, "#ffcf6a", false); }
    K.buraco(g, op, 1); });
  // noite: escurece tudo menos o facho
  flat(g, "#26336b", 1, "multiply"); flat(g, "#0c1030", keys(f, [[0, .45], [60, .25], [90, .12]]));
  plane(g, cam, 1, (g) => { const l = cl((f - 34) / 60) * .25 + op * .75; glow(g, BX, BY + 10, 300 + 420 * op, "#ffc45e", l); if (op > 0) { beam(g, BX, BY + 60, BX + wob(F, 2) * 30, -200, 250 * op, 520 * op, "#ffd98a", .75 * op); K.buraco(g, op, 1); }
    // lajotas voando e poeira
    if (f > 74) for (let i = 0; i < 16; i++) { const t = (f - 74) / 34, a = hs(i) * TAU, v = .5 + hs(i * 3), x = BX + Math.cos(a) * (120 + 420 * v * t), y = BY + Math.sin(a) * 90 - Math.sin(cl(t) * Math.PI) * 520 * v + (t > 1 ? 0 : 0); if (t < 1) { const s = 26 + hs(i * 7) * 40; g.save(); g.translate(x, y); g.rotate(t * 7 * (hs(i) - .5) * 3); shape(g, [[-s, -s * .5], [s * .7, -s * .7], [s, s * .5], [-s * .6, s * .6]], { fill: "#a7b2cf", w: 8, sharp: 1 }); g.restore(); } }
    const up = ss(92, 114, f); if (up > .01) K.noBuraco(g, (g) => actor(g, CAST.cavador, { x: 540, y: 1360 - up * 220, s: 1.02, f: keys(f, [[96, -.4], [112, .4], [122, 0]]), F, seed: 2, hL: [-98, -66], hR: [98, -66], look: keys(f, [[96, [-.9, 0]], [114, [.9, 0]]]), ex: ex({ lid: 1.35, browY: .9, smile: .5 }) }));
    if (f > 72) puff(g, BX, BY - 30, 700 * ss(72, 100, f), 210, "#cbb79a", .5 * (1 - ss(92, 124, f))); });
  C.motes(g, F, 16, "#ffe0a0", .3 + op * .4);
}
export const shots = [{ a: 0, b: 124, draw: S1 }, { a: 124, b: 304, draw: S2 }, { a: 304, b: 460, draw: S3 }, { a: 460, b: 680, draw: S4 }, { a: 680, b: 804, draw: S5 }];
