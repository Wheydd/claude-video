// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: torre2k/torre_c.js
// torre_c.js: C1 aperto de mão e propina, C2 trem noturno, C3 a vítima na chuva
import * as C from "./cine_misto.js";
const { W, H, BK, PAL, EX, CAST, ss, keys, mix, lerp, cl, hs, wob, plane, dof, lit, glow, beam, shape, line, dot, box, text, oval, grad, hgrad, actor, tower, trace } = C;
const ex = (o, b = EX.calm) => ({ ...b, ...o }), G = CAST.golpista, V = CAST.comprador;
const HD = C.HANDS, flat = (g, col, a) => { if (a <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = cl(a); g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); };
// vapor/nuvens que tomam a tela: k 0..1 = cobertura; (dx,dy) = de onde vêm quando k = 0
const puff = (g, x, y, r, col, a) => glow(g, x, y, r, col, a, "source-over");
const veil = (g, col, k, dx, dy, F, sd = 1) => { if (k <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); for (let i = 0; i < 26; i++) { const d = .7 + hs(sd + i * 3) * .9, u = 1 - k, x = (i % 4) * 340 + hs(sd + i) * 200 - 40 + dx * u * d + wob(F, i) * 14, y = Math.floor(i / 4) * 330 + hs(sd + i * 7) * 180 - 60 + dy * u * d, r = 330 + hs(sd + i * 5) * 260; for (let j = 0; j < 3; j++) puff(g, x + Math.cos(i * 2 + j * 2.1 + F * .02) * r * .34, y + Math.sin(i * 2 + j * 2.1 + F * .02) * r * .22, r * (.75 - j * .13), col, .62 * cl(k * 3)); } g.restore(); flat(g, col, cl((k - .35) / .65) ** 1.7); };
// metade do personagem na sombra (dentro da camada do lit)
const halfShade = (g, x0, x1, a, col = "26,12,58") => { g.save(); g.globalCompositeOperation = "source-atop"; const q = g.createLinearGradient(x0, 0, x1, 0); q.addColorStop(0, `rgba(${col},${a})`); q.addColorStop(.45, `rgba(${col},${a * .72})`); q.addColorStop(1, `rgba(${col},0)`); g.fillStyle = q; g.fillRect(-3000, -3000, 7000, 7000); g.restore(); };
const arm = (g, P, coat, w = 56) => { line(g, P, w, BK); line(g, P, w - 22, coat); };

// =============== C1: a mesa, por cima e por baixo ===============
const c1wall = (g) => {
  g.fillStyle = grad(g, -400, 1500, [[0, "#1d1a3c"], [.5, "#46305f"], [1, "#2b2146"]]); g.fillRect(-900, -900, 2900, 3700);
  for (let i = -8; i < 22; i++) { g.fillStyle = i % 2 ? "rgba(255,200,170,.035)" : "rgba(10,5,40,.10)"; g.fillRect(i * 92, -900, 46, 2300); }
  // estantes nas laterais
  for (const [x0, sd] of [[-330, 3], [850, 11]]) { box(g, x0, 60, 560, 1120, { fill: "#33213f", w: 9 }); for (let r = 0; r < 4; r++) { const y = 90 + r * 270; box(g, x0 + 24, y, 512, 236, { fill: "#1b1531", w: 7 }); let x = x0 + 34; for (let i = 0; i < 14; i++) { const w = 26 + hs(sd + r * 20 + i) * 20, h = 140 + hs(sd * 3 + r * 20 + i) * 70; if (x + w > x0 + 526) break; box(g, x, y + 232 - h, w, h, { fill: ["#6b3b55", "#3f4b7c", "#7a5a48", "#37625f", "#8c6a45"][Math.floor(hs(sd * 7 + r * 20 + i) * 5)], w: 5 }); g.fillStyle = "rgba(255,220,160,.45)"; g.fillRect(x + 6, y + 232 - h + 22, w - 12, 6); x += w + 2; } } }
};
const c1window = (g, F) => {
  g.save(); g.beginPath(); g.roundRect(300, 60, 480, 800, 20); g.clip(); g.fillStyle = grad(g, 60, 900, [[0, "#1b2150"], [.5, "#6a4a88"], [.8, "#cf7685"], [1, "#f0a37c"]]); g.fillRect(200, 0, 700, 950);
  C.cloud(g, 400 + F * .12, 330, .7, "#8a5d95", 4, .6); C.cloud(g, 730 + F * .08, 480, .6, "#c87a92", 8, .5);
  tower(g, { yaw: .5, dist: 22, h: 1, ty: 4.4, fov: 1270, cx: 540, cy: 560 }, { front: "#57406b", mid: "#4a375f", back: "#3b2c52", edge: null }); C.rooftops(g, 900, 260, 860, 9, { wall: "#4a3963", roof: "#33294f", h: 110 }); g.restore();
  g.lineWidth = 26; g.strokeStyle = "#2a1c36"; g.beginPath(); g.roundRect(300, 60, 480, 800, 20); g.stroke(); line(g, [[540, 60], [540, 860]], 14, "#2a1c36"); line(g, [[300, 430], [780, 430]], 14, "#2a1c36");
};
const wains = (g) => { box(g, -900, 1130, 2900, 600, { fill: "#2e1d38", w: 9 }); box(g, -900, 1116, 2900, 34, { fill: "#4a2f49", w: 7 }); for (let i = -4; i < 9; i++) box(g, i * 270 - 40, 1190, 220, 240, { fill: "#382440", w: 6, line: "#1a1126", r: 6 }); box(g, -900, 1470, 2900, 40, { fill: "#4a2f49", w: 7 }); g.fillStyle = grad(g, 1500, 2100, [[0, "#3a2436"], [1, "#1a1126"]]); g.fillRect(-900, 1510, 2900, 1500); for (let i = -14; i < 26; i++) line(g, [[540 + (i - 6) * 66, 1510], [540 + (i - 6) * 170, 2500]], 5, "rgba(15,8,28,.5)"); };
const floor1 = (g) => { shape(g, oval(540, 1690, 640, 175, 30), { fill: "#74304a", w: 9 }); g.lineWidth = 8; g.strokeStyle = "#c98a5c"; g.beginPath(); g.ellipse(540, 1690, 570, 143, 0, 0, C.TAU); g.stroke(); };
const env = (g, x, y, rot, s = 1) => { g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s);
  for (let i = 0; i < 4; i++) C.bill(g, -30 + i * 20, -58 - (i % 2) * 9, 128, -.13 + i * .08);
  shape(g, [[-98, -48], [-60, -56], [0, -60], [60, -56], [98, -48], [106, 0], [98, 58], [0, 66], [-98, 58], [-106, 0]], { fill: "#e9cd98", w: 9, sh: [-9, -13, "rgba(110,60,50,.28)"] });
  line(g, [[-94, -44], [-40, 2], [0, 16], [40, 2], [94, -44]], 6, "#8a5f45"); dot(g, 0, 16, 17, BK); dot(g, 0, 16, 12, PAL.red); dot(g, -3, 12, 4, "#ff9a9a"); g.restore(); };
function C1(g, f, F) {
  const br = C.breathe(F, 5), cam = { x: br.x + keys(f, [[0, -14], [50, 10], [84, 0], [120, -26]]), y: br.y + keys(f, [[0, -4], [46, 6], [84, 545], [120, 560]]), z: keys(f, [[0, .0], [46, .07], [84, .40], [120, .43]]), r: br.r }, dn = ss(50, 80, f), swg = Math.sin(f * .085 + .4) * .055 * (1 - .55 * ss(0, 90, f));
  // recuo a partir da lâmpada acesa
  const inn = 1 - (1 - cl(f / 24)) ** 3, zi = Math.exp(lerp(Math.log(6.5), 0, inn)), ly = 235; g.save(); if (f < 24) { g.translate(540, lerp(960, ly, inn)); g.scale(zi, zi); g.translate(-540, -ly); }
  plane(g, cam, 3.2, (g) => { c1wall(g); c1window(g, F); wains(g); });
  // luz pendente no centro
  plane(g, cam, 1.25, (g) => { const sw = swg; g.save(); g.translate(540, -700); g.rotate(sw); line(g, [[0, 0], [0, 830]], 9); shape(g, [[-34, 822], [34, 822], [150, 926], [-150, 926]], { fill: PAL.green, w: 11, sharp: 1, sh: [-16, 0] }); shape(g, oval(0, 926, 150, 15), { fill: "#ffe9ae", w: 8 }); g.restore(); const lx = 540 - Math.sin(swg) * 926; beam(g, lx, 236, lx - swg * 900, 1180, 130, 500, "#ffd894", .40); glow(g, lx, 250, 430, "#ffc46a", .6); });
  // aperto de mãos
  const shA = (f) => f > 18 ? Math.sin((f - 18) * .46) * 15 * Math.sin(cl((f - 18) / 28) * Math.PI) : 0, meet = ss(-2, 17, f), shk = shA(f), swy = shA(f - 4) / 26, px = 540, py = 972 + shk, gap = (1 - meet) * 46, S = 1.8;
  const gh = [(px - gap - 14 - 243) / S, (py - gap * .2 - 1060) / S], vh = [(px + gap + 14 - 837) / S, (py + gap * .25 - 1060) / S];
  const gEx = keys(f, [[0, EX.proud], [20, EX.calm], [44, EX.sly]]), vEx = keys(f, [[0, EX.proud], [16, ex({ smile: .75, browY: .5, lid: .8 })], [40, ex({ smile: .5, browY: .35, lid: .8 })]]);
  if (dn < 1) {
    plane(g, cam, 1, (g) => {
      lit(g, (g) => (actor(g, V, { x: 837, y: 1060, s: S, sit: 1, F, seed: 2.1, f: -.62, lean: -.045 + shk * .0012 - .02 * meet, ht: keys(f, [[0, .0], [22, -.05], [44, -.02]]), nod: shk * .012, sway: -swy, key: -1, keyA: .36 + swg * 1.4, hatSh: .34, hatDrop: 34 + swg * 260, poseR: "relax", poseL: mix(HD.open, HD.hold, meet), look: keys(f, [[0, [-.85, .1]], [26, [-.8, .0]], [38, [-.6, .85]]]), ex: vEx, hL: vh, bL: -1, hR: [70, 40] }), halfShade(g, 1090, 760 + swg * 700, .5)), { mul: "#d9b3bd", rim: "#ffd694", rx: -9, ry: -7 });
      lit(g, (g) => (actor(g, G, { x: 243, y: 1060, s: S, sit: 1, F, seed: .4, f: .62, lean: .05 + shk * .001 + .02 * meet, ht: keys(f, [[0, .02], [30, .05], [46, .02]]), nod: keys(f, [[0, -.1], [34, 0], [50, .35]]), sway: swy, key: 1, keyA: .36 - swg * 1.4, hatSh: .34, hatDrop: 34 - swg * 260 + 14 * ss(34, 50, f), poseR: mix(HD.open, HD.hold, meet), look: keys(f, [[0, [.85, 0]], [30, [.85, .05]], [41, [.75, .95]]]), ex: gEx, hR: gh, bR: 1, hL: [-70, 40] }), halfShade(g, -10, 320 + swg * 700, .5)), { mul: "#d9b3bd", rim: "#ffd694", rx: 9, ry: -7 });
      // mãos entrelaçadas
      const k = ss(12, 18, f); if (k > 0) { g.save(); g.translate(px, py); g.rotate(-.06 + shk * .003); const mk = (o) => HD.hold.map(([t, l, c]) => [t, l * o, c]); C.hand(g, 20, 5, 40, mk(k * .9), Math.PI, -1); C.hand(g, -20, 1, 42, mk(k), 0, 1); g.globalAlpha = .4 * k; for (let i = 0; i < 2; i++) line(g, [[14 + i * 4, -12 + i * 17], [33 + i * 2, -9 + i * 16]], 4, "#c9bad6"); line(g, [[-36, -20], [-20, -31], [0, -32]], 4.5, "#c9bad6"); g.restore(); }
    });
  }
  // ---- embaixo da mesa ----
  plane(g, cam, 1, (g) => {
    floor1(g);
    const under = g.createLinearGradient(0, 1150, 0, 1900); under.addColorStop(0, "rgba(14,8,32,.80)"); under.addColorStop(.6, "rgba(14,8,32,.30)"); under.addColorStop(1, "rgba(14,8,32,0)"); g.fillStyle = under; g.fillRect(-500, 1150, 2100, 900);
    lit(g, (g) => {
      g.save(); g.beginPath(); g.rect(-600, 1120, 2400, 1400); g.clip(); const tap = Math.max(0, Math.sin((f - 60) * .28)) * 9 * ss(66, 74, f);
      const leg = (x, d, k, up) => { line(g, [[x, 1100], [x + 7 * d, 1330], [x + k, 1570 - up * .3]], 40); shape(g, [[x + k - 24 * d, 1556], [x + k + 26 * d, 1556 - up], [x + k + 76 * d, 1592 - up], [x + k + 68 * d, 1610 - up * .7], [x + k - 26 * d, 1610]], { fill: BK, w: 8 }); line(g, [[x + k + 20 * d, 1572 - up], [x + k + 50 * d, 1584 - up]], 5, "rgba(255,220,190,.45)"); };
      leg(238, 1, 0, 0); leg(322, 1, 6, 0); leg(836, -1, 0, 0); leg(752, -1, -6, tap);
      // envelope: vem da direita, encontra a mão, vai para a esquerda
      const ex_ = keys(f, [[56, 800], [82, 604], [91, 596], [108, 452], [120, 470]]), drop = (1 - ss(46, 72, f)) * 460, ey = -drop + keys(f, [[56, 1360], [82, 1428], [91, 1424], [108, 1398], [120, 1400]]), rot = keys(f, [[56, .16], [82, -.02], [94, -.06], [110, -.12], [120, -.04]]), ox = (d) => [ex_ + d * 100 * Math.cos(rot), ey + d * 100 * Math.sin(rot) + 6];
      const grab = ss(76, 88, f), beck = Math.sin(cl((f - 66) / 12) * Math.PI * 2) * 7, A = ox(-1), gH = [lerp(438 + beck, A[0], grab), lerp(1452 - drop - Math.abs(beck), A[1], grab)], B = ox(1), vH = [lerp(B[0], 726, ss(91, 100, f)), lerp(B[1], 1446, ss(91, 108, f))];
      if (f >= 91) { const k = ss(91, 98, f); vH[0] = lerp(696, 742, ss(91, 112, f)); vH[1] = lerp(B[1], 1450, k * .8); }
      const gx = Math.min(0, (gH[0] - 440) * .5);
      const sleeve = (H, sx, d, coat) => { const e = [sx + d * 24, 1405 - drop], a = Math.atan2(H[1] - e[1], H[0] - e[0]), q = [H[0] - Math.cos(a) * 44, H[1] - Math.sin(a) * 44]; arm(g, [[sx, 1120], [sx + d * 2, Math.min(1250, e[1] - 20)], e, q], coat, 60); const n = [-Math.sin(a), Math.cos(a)]; line(g, [[q[0] + n[0] * 17, q[1] + n[1] * 17], [q[0] - n[0] * 17, q[1] - n[1] * 17]], 16, "#fff8ea"); };
      // dedos: ele chama (abre e fecha), agarra; o outro solta um dedo de cada vez
      const call = .5 - .5 * Math.cos(cl((f - 62) / 18) * Math.PI * 4), pG = mix(mix(HD.relax, HD.open, call * .8 + .2 * ss(60, 66, f)), HD.hold, grab), rel = [0, 1, 2, 3].map((i) => ss(88 + i * 1.6, 95 + i * 1.6, f)), pV = HD.hold.map((h, i) => mix(mix(h, HD.open[i], Math.sin(rel[i] * Math.PI) * .7), HD.relax[i], rel[i])), front = 1 + 1.25 * ss(99, 121, f) ** 1.4;
      sleeve(vH, 806, -1, V.coat); if (f >= 95) C.hand(g, vH[0], vH[1], 41, pV, Math.PI * .97, -1);
      g.save(); g.translate(ex_, ey); g.scale(front, front); g.translate(-ex_, -ey); sleeve(gH, 276 + gx, -.2, G.coat); if (grab < .5) C.hand(g, gH[0], gH[1], 41, pG, .05, 1);
      env(g, ex_, ey, rot); if (grab >= .5) C.hand(g, gH[0], gH[1], 41, pG, .02, 1); g.restore(); if (f < 95) C.hand(g, vH[0], vH[1], 41, pV, Math.PI * .97, -1); g.restore();
    }, { mul: "#c4a3cc", rim: "#ffcf8f", rx: 6, ry: -6 });
    glow(g, keys(f, [[56, 800], [82, 604], [91, 596], [108, 452], [120, 470]]), 1400, 300, "#ffb65e", .34 * ss(60, 84, f) + .16 * pls(f, 82, 92, 96, 112));
    // antes da descida, a sombra da mesa esconde o que vem
    { const a = 1 - ss(44, 70, f); if (a > 0) { g.save(); g.globalAlpha = a; g.fillStyle = grad(g, 1150, 2000, [[0, "rgba(16,9,34,.93)"], [.45, "rgba(16,9,34,.80)"], [1, "rgba(16,9,34,.35)"]]); g.fillRect(-500, 1130, 2100, 1100); g.restore(); } }
    // tampo
    if (1) { shape(g, [[60, 1066], [1020, 1066], [1190, 1128], [-110, 1128]], { fill: "#9a5c3c", w: 10, sharp: 1 }); g.save(); g.globalAlpha = .6; g.fillStyle = "#ffcf86"; g.beginPath(); g.ellipse(540, 1096, 380, 22, 0, 0, C.TAU); g.fill(); g.restore();
      shape(g, [[388, 1078], [640, 1078], [672, 1114], [364, 1114]], { fill: PAL.paper, w: 6, sharp: 1 }); for (let i = 0; i < 3; i++) line(g, [[404 - i * 6, 1086 + i * 8], [570 - i * 5, 1086 + i * 8]], 3.5, "rgba(60,45,60,.55)"); dot(g, 626, 1101, 17, PAL.red, 8);
      line(g, [[700, 1108], [772, 1080]], 9, BK); line(g, [[712, 1103], [760, 1085]], 3, PAL.gold);
      for (const x of [806]) { shape(g, [[x - 36, 1106], [x - 30, 1066], [x + 30, 1066], [x + 36, 1106]], { fill: "#2f3d72", w: 8, sharp: 1 }); dot(g, x, 1066, 30, BK, 8); }
      box(g, -120, 1128, 1320, 52, { fill: "#6d3d2b", w: 10 }); g.fillStyle = "rgba(255,205,140,.35)"; g.fillRect(-120, 1134, 1320, 7);
      for (const x of [-40, 1120]) box(g, x - 34, 1180, 68, 520, { fill: "#55302a", w: 9 }); }
  });
  C.motes(g, F, 16, "#ffe0a8", .35);
  // primeiro plano: encosto de cadeira desfocado
  dof(g, 7, (g) => plane(g, cam, .62, (g) => { shape(g, [[-330, 2300], [-300, 1610], [-150, 1500], [60, 1520], [130, 1640], [150, 2300]], { fill: "#2a1830", w: 14 }); shape(g, [[940, 2300], [960, 1660], [1040, 1540], [1240, 1510], [1400, 1620], [1420, 2300]], { fill: "#2a1830", w: 14 }); }));
  g.restore();
  if (f < 12) { glow(g, 540, 700, 1500, "#ffdf9a", 1 - ss(2, 12, f)); flat(g, "#ffdf9a", cl(1 - f / 11) ** 1.5); }
  // a sombra se fecha sobre o envelope
  if (f > 100) { const k = ss(100, 119, f), r = lerp(1500, 520, k), q = g.createRadialGradient(500, 800, r * .25, 500, 800, r); q.addColorStop(0, "rgba(18,13,28,0)"); q.addColorStop(1, "rgba(18,13,28,1)"); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = ss(100, 108, f); g.fillStyle = q; g.fillRect(0, 0, W, H); g.restore(); flat(g, "#120d1c", cl((f - 106) / 13) ** 1.8); }
}
function pls(x, a, b, c, d) { return C.pulse(a, b, c, d, x); }

// =============== C2: trem noturno ===============
function C2(g, f, F) {
  const br = C.breathe(F, 4), rail = Math.sin(F * .21) * 1.6 + Math.sin(F * .34 + 1) * .9, cam = { x: br.x + lerp(-24, 34, ss(-10, 100, f)), y: br.y + lerp(10, -6, ss(0, 90, f)), z: lerp(.0, .11, ss(-10, 100, f)), r: br.r };
  // fora da janela
  plane(g, cam, 9, (g) => { g.fillStyle = grad(g, 100, 1050, [[0, "#141a44"], [.55, "#38376f"], [.85, "#8a5684"], [1, "#d98a80"]]); g.fillRect(-600, -500, 2300, 3000); for (let i = 0; i < 40; i++) { g.globalAlpha = .35 + .4 * Math.sin(F * .06 + i) ** 2; dot(g, hs(i) * 1080, 180 + hs(i + 50) * 420, 1.6 + hs(i + 9) * 2.2, "#fff3d0"); } g.globalAlpha = 1; dot(g, 856, 350, 38, "#fff0c8"); glow(g, 856, 350, 210, "#ffe2a0", .5);
    C.cloud(g, 640 - f * .7, 470, .9, "#4b4482", 3, .75); C.cloud(g, 1080 - f * .8, 600, .8, "#6b4d86", 6, .7);
    const tx = 812 - f * .55; glow(g, tx, 760, 330, "#ffb45e", .4); tower(g, { yaw: .4 + f * .0012, dist: 24 + f * .03, h: 1, ty: 4.4, fov: 1080, cx: tx, cy: 745 }, { front: "#b98052", mid: "#85503f", back: "#5d3a44", edge: "#2a1c3c", ew: 1.3, lights: .9, F }); });
  g.save(); plane(g, cam, 6, (g) => { g.translate(-f * 1.5, 0); C.rooftops(g, 1050, -100, 1500, 5, { wall: "#3a3468", roof: "#2a2650", h: 120, lit: .35 }); });
  plane(g, cam, 3.6, (g) => { g.translate(-f * 5.2, 0); C.rooftops(g, 1190, -100, 1900, 17, { wall: "#2a2550", roof: "#1b1838", h: 185, lit: .42, win: "#ffcf7a" }); }); g.restore();
  // postes passando (borrados pelo movimento)
  const P = 30, ph = ((f + 9) % P) / P, lx = lerp(1700, -700, ph);
  g.save(); g.globalCompositeOperation = "source-over"; const pole = hgrad(g, lx - 46, lx + 46, [[0, "rgba(16,12,36,0)"], [.5, "rgba(16,12,36,.75)"], [1, "rgba(16,12,36,0)"]]); g.fillStyle = pole; g.fillRect(lx - 46, 420, 92, 900); g.restore(); g.save(); g.translate(lx, 470); g.scale(1.9, .8); glow(g, 0, 0, 190, "#ffc36a", .8); g.restore();
  if (f > 58) veil(g, "#8f9bb0", ss(58, 88, f) * .8, 1500, 0, F, 21);
  // parede do vagão com a janela recortada
  plane(g, cam, 1.7, (g) => {
    const wx = 70, wy = 270, ww = 940, wh = 720; g.beginPath(); g.rect(-700, -600, 2500, 3300); g.roundRect(wx, wy, ww, wh, 46); g.fillStyle = grad(g, -300, 1500, [[0, "#3a1f2e"], [.35, "#7a4436"], [1, "#4a2632"]]); g.fill("evenodd");
    // vidro: reflexo diagonal suave
    g.save(); g.beginPath(); g.roundRect(wx, wy, ww, wh, 46); g.clip(); g.globalAlpha = .07; for (const [x, w] of [[620, 90], [760, 34]]) { trace(g, [[x + 260, wy], [x + 260 + w, wy], [x - 120 + w, wy + wh], [x - 120, wy + wh]]); g.fillStyle = "#fff"; g.fill(); } g.restore();
    g.lineWidth = 34; g.strokeStyle = BK; g.beginPath(); g.roundRect(wx, wy, ww, wh, 46); g.stroke(); g.lineWidth = 18; g.strokeStyle = "#b98046"; g.stroke(); line(g, [[wx, wy + 150], [wx + ww, wy + 150]], 22); line(g, [[wx, wy + 150], [wx + ww, wy + 150]], 9, "#b98046");
    box(g, -700, 1010, 2500, 26, { fill: "#a8683f", w: 9 }); for (let i = -3; i < 6; i++) box(g, i * 300 - 70, 1070, 260, 520, { fill: "#6a3a34", w: 7, r: 14 });
    // bagageiro
    line(g, [[-700, 170], [1800, 170]], 24); line(g, [[-700, 170], [1800, 170]], 11, PAL.gold); for (let i = -4; i < 26; i++) line(g, [[i * 60, 170], [i * 60 + 34, 226]], 5, "rgba(23,19,28,.8)"); box(g, 660, 22, 270, 136, { fill: "#4f6a6e", r: 14, w: 10 }); line(g, [[660, 78], [930, 78]], 7); box(g, 130, 60, 190, 98, { fill: "#8d4a55", r: 48, w: 10 });
    // cortinas
    for (const d of [0, 1]) { const x = d ? 1040 : 40, q = d ? -1 : 1, sw = wob(F, d * 3, 2) * 7; shape(g, [[x - q * 90, 250], [x + q * 120, 250], [x + q * (96 + sw), 520], [x + q * (52 + sw), 760], [x + q * (92 + sw), 1010], [x - q * 90, 1010]], { fill: "#a8364a", w: 11, sh: [q * -22, 0, "rgba(40,5,40,.3)"] }); for (const u of [10, 48]) line(g, [[x + q * u, 270], [x + q * (u * .8 + sw * .6), 520], [x + q * (u * .55 + sw), 750]], 6, "rgba(50,8,34,.55)"); box(g, x - 74, 744, 148, 30, { fill: PAL.gold, w: 8, r: 10 }); }
  });
  // banco
  plane(g, cam, 1.25, (g) => { shape(g, [[-300, 1700], [-300, 820], [-120, 742], [250, 742], [330, 830], [350, 1700]], { fill: "#8b2f45", w: 13, sh: [-22, 12, "rgba(40,5,40,.3)"] }); for (let r = 0; r < 4; r++) for (let i = 0; i < 4; i++) dot(g, -60 + i * 105 + (r % 2) * 50, 850 + r * 100, 8, "#4d1430"); });
  plane(g, cam, 1, (g) => { box(g, -400, 1552, 2400, 900, { fill: "#2a1526", w: 9 }); g.fillStyle = "rgba(255,190,120,.10)"; g.fillRect(-400, 1557, 2400, 10); box(g, -400, 1222, 1200, 236, { fill: "#9c3a4e", w: 13, r: 54 }); box(g, -400, 1380, 1192, 72, { fill: "#7a2742", w: 0, r: 34 }); line(g, [[-300, 1262], [720, 1262]], 8, "rgba(255,190,170,.28)"); box(g, -400, 1462, 1160, 90, { fill: "#5a2c2c", w: 11 }); });
  // o golpista e a mala
  const S = 2, X = 410, Y = 1106 + rail, pat = Math.sin(cl((f - 47) / 9) * Math.PI) * 6, low = ss(33, 44, f), lid = 1 - ss(41, 49, f);
  // folheando: cada nota sobe na ponta dos dedos e vai para trás do maço
  const u0 = (f - 5) / 7.5, nf = Math.floor(u0), u = u0 >= 0 && u0 < 4 ? u0 - nf : 0, lift = Math.sin(u * Math.PI) ** 1.15, wx = -4, wy = lerp(-50, 12, low) + wob(F, 3) * .8, tip = u < .5 ? lift : ss(1, .5, u) * .9, an = -.40 * tip, wr = .02 * (1 - low), wh = lerp(-50, -22, low), px_ = wx + 104 * Math.cos(an + wr), py_ = wh + 104 * Math.sin(an + wr);
  const shut = ss(38, 47, f), drum = ss(60, 65, f) * (1 - ss(78, 84, f)), dr = (i) => Math.max(0, Math.sin(f * .55 - i * .9)) * drum;
  const hR = mix([px_ + 12, py_ + 4], [84, lerp(-34, -19, ss(40, 49, f)) - pat], shut), hL = mix([wx - 10, wh + 9], [10, -19 - pat * .6], ss(39, 47, f)), pR = mix(HD.pinch, HD.relax, shut).map((h, i) => [h[0], h[1] + dr(i) * .28, h[2] * (1 - dr(i) * .7)]);
  const glance = ss(46, 54, f) * (1 - ss(56, 64, f));
  const st = { x: X, y: Y, s: S, sit: 1, front: 1, F, seed: 5.6, f: keys(f, [[0, .34], [38, .36], [54, .6], [70, .12], [90, .1]]), lean: keys(f, [[0, .05], [34, .06], [52, .0], [74, -.035]]) + rail * .003, ht: keys(f, [[0, .07], [34, .08], [54, .01], [74, -.05]]) + lift * .008, nod: keys(f, [[0, .7], [36, .75], [54, -.2], [70, 0]]), look: keys(f, [[0, [.55, .95]], [38, [.55, .95]], [47, [.95, -.1]], [54, [.95, -.15]], [62, [.08, .05]], [90, [.05, 0]]]), ex: keys(f, [[0, ex({ lid: .7, smile: .35, browY: .25 })], [30, ex({ lid: .66, smile: .5, browY: .35, side: .2 })], [52, ex({ lid: .75, smile: .4, browY: .3 })], [70, EX.sly]]), hL, hR, bL: 1, bR: lerp(-.40, -.72, shut), // cotovelo em escorço: braço baixo e solto
    poseL: mix(HD.hold, HD.relax, ss(39, 47, f)), poseR: pR, thR: -1, sway: Math.sin(F * .21 - .8) * .12 + .3 * glance, key: cl((lx - 410) / 620, -1, 1), keyA: .30, hatSh: .34, hatDrop: keys(f, [[0, 48], [36, 50], [54, 16], [74, 26]]),
    propL: (g) => { // tampa aberta por trás, maço de notas, frente da mala
      box(g, -21, -19 - 34 * lid, 130, 50, { fill: "#8a4c30", w: 7, r: 9 }); if (lid > .05) box(g, -13, -12 - 34 * lid, 114, 40, { fill: "#4a2030", w: 0, r: 6 });
      for (const [bx, by, r] of [[70, -10, .05], [40, -12, -.04]]) if (lid > .1) C.bill(g, bx, by + (1 - lid) * 26, 74, r);
      const note = (a, dx = 0, dy = 0) => { g.save(); g.translate(wx + dx, wy + dy); g.rotate(wr + a); C.bill(g, 54, 0, 108, 0); g.restore(); };
      if (low < 1) { if (u > .5) note(an * 1, 3, -7); for (let i = 2; i >= 0; i--) note(-.035 * i, i * 1.5, -i * 4); if (u > 0 && u <= .5) note(an, 0, 2); }
      C.suitcase(g, 44, 40, .64); } };
  plane(g, cam, 1, (g) => { line(g, [[X - 40, Y], [X + 60, Y + 110], [X + 76, 1532]], 42); line(g, [[X + 50, Y], [X + 210, Y + 110], [X + 226, 1532]], 42); for (const x of [X + 76, X + 226]) shape(g, [[x - 26, 1508], [x + 28, 1508], [x + 84, 1546], [x + 76, 1566], [x - 28, 1566]], { fill: BK, w: 8 });
    const rl = { rim: "#ffd59a", rx: 8, ry: -6 }; lit(g, (g) => actor(g, G, st), { mul: "#b3a2ce", ...rl });
    // luz do poste varrendo o rosto: segunda passada clara recortada por uma faixa suave
    const a = Math.sin(ph * Math.PI); if (a > .02) lit(g, (g) => { actor(g, G, st); g.globalCompositeOperation = "destination-in"; const c = lx * .9 + 60, q = g.createLinearGradient(c - 380, 0, c + 380, 140); q.addColorStop(0, "rgba(0,0,0,0)"); q.addColorStop(.5, `rgba(0,0,0,${a})`); q.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = q; g.fillRect(-1600, -1400, 4400, 4600); g.globalCompositeOperation = "source-atop"; g.fillStyle = "rgba(255,196,96,.07)"; g.fillRect(-1600, -1400, 4400, 4600); g.globalCompositeOperation = "source-over"; }, rl); });
  glow(g, lx, 700, 560, "#ffb760", .10 * Math.sin(ph * Math.PI));
  dof(g, 8, (g) => plane(g, cam, .55, (g) => { shape(g, [[620, 2500], [640, 1640], [760, 1545], [1180, 1540], [1400, 1640], [1400, 2500]], { fill: "#4a1a34", w: 16 }); line(g, [[660, 1650], [780, 1575], [1200, 1572]], 12, "#c98a4a"); }));
  // saída do túnel: a luz entra varrendo da direita
  if (f < 15) { const e = lerp(1560, -60, 1 - (1 - cl(f / 14)) ** 1.7), q = hgrad(g, e - 460, e, [[0, "#120d1c"], [1, "rgba(18,13,28,0)"]]); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1 - ss(9, 15, f); g.fillStyle = q; g.fillRect(0, 0, W, H); g.restore(); }
  if (f > 68) veil(g, "#8f9bb0", cl((f - 68) / 21) ** 1.5, 1700, 0, F, 5);
}

// =============== C3: a vítima diante da torre ===============
const FL = 1500, LY = C.canvas(), LYb = C.canvas();
const contract = (g, w, h, wet, fold, grip = 0) => { // centro em 0,0; fold 0..1 dobra a metade direita sobre a esquerda
  const R = lerp(w / 2, -w / 2 + 3, fold), dr = wet * 5; g.save();
  shape(g, [[-w / 2, -h / 2], [0, -h / 2 + 2], [Math.max(R, 0), -h / 2 + 1 - Math.sin(fold * Math.PI) * 8], [Math.max(R, 0), h / 2 - 2 - Math.sin(fold * Math.PI) * 6], [w * .2 * (1 - fold), h / 2 + dr], [0, h / 2], [-w * .25, h / 2 + dr * .8], [-w / 2, h / 2]], { fill: "#dfe0dc", w: 6.5, sharp: 1, sh: [-6, -8, "rgba(60,70,110,.22)"] });
  if (grip > .15 && fold < .5) for (const d of [-1, 1]) for (let i = 0; i < 4; i++) { const a = -.75 + i * .42, l = (14 + hs(i + d + 3) * 13) * grip; line(g, [[d * w * .37, 15 + a * 14], [d * (w * .37 - l * Math.cos(a)), 15 + a * 14 + l * Math.sin(a)]], 2.2, `rgba(70,76,120,${.6 * grip * (1 - fold * 2)})`); }
  if (fold < .5) { const k = 1 - fold * 2; g.save(); g.scale(lerp(.6, 1, k), 1); g.globalAlpha *= ss(0, .5, k); text(g, "CONTRATO", 0, -h * .32, w * .145, "#2b2540"); for (let i = 0; i < 6; i++) { const x = -w * .36 + i * w * .145, l = wet * (5 + hs(i * 3) * 14); g.globalAlpha = .5 * k; line(g, [[x, -h * .27], [x + .6, -h * .27 + l]], 1.8, "#3b355c"); } g.globalAlpha = k * .8; for (let i = 0; i < 4; i++) line(g, [[-w * .38, -h * .1 + i * h * .12], [w * (.36 - (i === 3 ? .4 : hs(i) * .1)), -h * .1 + i * h * .12 + wet * 1.2 * Math.sin(i)]], 2.6, "rgba(50,45,80,.55)"); dot(g, w * .27, h * .3, 9, "#b8404e"); line(g, [[w * .27, h * .3 + 6], [w * .27 + .5, h * .3 + 8 + wet * 9]], 3, "rgba(184,64,78,.6)"); g.restore(); }
  else { const k = fold * 2 - 1; shape(g, [[0, -h / 2 + 2], [R, -h / 2 + 5 * k], [R, h / 2 - 3], [0, h / 2]], { fill: "#c9ccd0", w: 6.5, sharp: 1 }); } g.restore(); };
const umbrella = (g, x, y, s, F, sd) => { const w = C.walk(F * .017 + sd, 40); g.save(); g.translate(x, y); g.scale(s, s); const c = "#2f3a55"; for (const dx of [-60, 58]) { const q = C.walk(F * .017 + sd + (dx > 0 ? .23 : 0), 40); g.save(); g.translate(dx, q.bob * .6); line(g, [[0, 0], [q.fL[0] * .5, 74], [q.fL[0], q.fL[1]]], 19, c); line(g, [[0, 0], [q.fR[0] * .5, 74], [q.fR[0], q.fR[1]]], 19, c); shape(g, dx < 0 ? [[-50, 16], [-46, -120], [0, -146], [46, -120], [50, 16]] : [[-66, 60], [-38, -120], [0, -142], [38, -120], [66, 60]], { fill: c, w: 0 }); dot(g, 0, -215, 78, "#4a5873"); g.restore(); }
  g.translate(-4, w.bob * .5); line(g, [[0, -60], [0, -420]], 9, c); shape(g, [[-215, -300], [-160, -400], [0, -452], [160, -400], [215, -300], [108, -322], [0, -304], [-108, -322]], { fill: "#5d4560", w: 0 }); g.restore(); };
function C3(g, f, F, n) {
  const br = C.breathe(F, 3.5), k = ss(46, 126, f), camZ = keys(f, [[0, -760], [42, -835]]) - 2230 * k, hor = lerp(985, 1096, k) + br.y * .5, camY = lerp(215, 214, k), camX = lerp(76, 0, k) + br.x * .4;
  const pj = (X, Z) => { const s = FL / (Z - camZ); return [540 + (X - camX) * s, hor + camY * s, s]; }, up = ss(92, 118, f), bolt = ss(22, 28, f) * (1 - ss(29, 58, f)), rise = ss(114, 138, f);
  // ---- céu ----
  g.save(); g.translate(0, 2100 * rise); g.translate(540, 960); g.rotate(br.r); g.scale(1.02, 1.02); g.translate(-540, -960);
  g.fillStyle = grad(g, -100, hor, [[0, "#1c2440"], [.45, "#39486a"], [.8, "#6d7c96"], [1, "#a3a9b4"]]); g.fillRect(-100, -2400, 1300, 4500); if (rise > 0) { g.fillStyle = grad(g, -1700, 100, [[0, "#b9c6d6"], [.5, "#7d8ba6"], [1, "rgba(40,50,80,0)"]]); g.fillRect(-100, -2400, 1300, 2600); for (let i = 0; i < 22; i++) puff(g, hs(i * 3) * 1200 - 60 + F * .3, -1600 + i * 75, 300 + hs(i) * 260, i % 3 ? "#8494ae" : "#b9c6d6", .5); }
  for (let i = 0; i < 9; i++) C.cloud(g, ((hs(i * 4) * 1700 + F * (.5 + hs(i) * .5)) % 1700) - 300, 60 + hs(i * 9) * 520 - k * 20, 1.5 + hs(i * 2) * 1.1, i % 2 ? "#2c3654" : "#4d5c7c", i * 3 + 1, .30);
  glow(g, 560, hor - 70, 720, "#ffcf9a", .20 + .30 * up);
  // clarão distante, uma onda lenta de luz atrás da torre
  if (bolt > 0) { const bx = lerp(742, 552, k) + 30; g.save(); g.translate(bx, 430); g.scale(.85, 1.25); glow(g, 0, 0, 760, "#cfe0ff", .78 * bolt); g.restore(); glow(g, bx + 40, 250, 420, "#ffffff", .35 * bolt); for (let i = 0; i < 4; i++) C.cloud(g, bx - 260 + i * 190, 170 + hs(i + 3) * 330, 1.1 + hs(i) * .6, "#e4edff", i * 3 + 40, .16 * bolt); }
  // ---- casario e árvores na névoa ----
  g.save(); g.translate(-camX * .15, hor + 4); g.globalAlpha = 1; g.beginPath(); g.rect(-400, -600, 1900, 604); g.clip(); C.rooftops(g, 0, -120, 1250, 23, { wall: "#6a7793", roof: "#5b6886", win: "#ffd9a0", h: 105, lit: .3 }); g.restore();
  // ---- torre: horizonte da projeção casado com o do chão ----
  const dist = lerp(7.6, 8.5, k), eye = .16, a = lerp(.40, .435, k), fov = lerp(1130, 1125, k), VT = { yaw: lerp(.52, .10, ss(-10, 135, f)), dist, h: eye, ty: eye + Math.tan(a) * dist, fov, cx: lerp(742, 552, k) + br.x, cy: hor - Math.tan(a) * fov };
  const t = LY.getContext("2d"); t.setTransform(1, 0, 0, 1, 0, 0); t.globalAlpha = 1; t.clearRect(0, 0, W, H); tower(t, VT, { front: "#5c5468", mid: "#474560", back: "#3a3c58", edge: "#1b1d33", ew: 1.45 }); g.drawImage(LY, 0, 0);
  if (bolt > 0) { g.save(); const u = LYb.getContext("2d"); u.setTransform(1, 0, 0, 1, 0, 0); u.globalAlpha = 1; u.clearRect(0, 0, W, H); u.drawImage(LY, 0, 0); u.globalCompositeOperation = "destination-out"; u.drawImage(LY, -4, 3); u.globalCompositeOperation = "source-in"; u.fillStyle = "#e6f0ff"; u.fillRect(0, 0, W, H); u.globalCompositeOperation = "source-over"; g.globalAlpha = .85 * bolt; g.drawImage(LYb, 0, 0); g.restore(); }
  if (up > 0) { const u = LYb.getContext("2d"); u.setTransform(1, 0, 0, 1, 0, 0); u.globalAlpha = 1; u.clearRect(0, 0, W, H); tower(u, VT, { front: "#c08a5c", mid: "#8a5a50", back: "#5f4657", edge: "#2a1d33", ew: 1.45, lights: 1, F }); g.save(); g.globalAlpha = up; g.drawImage(LYb, 0, 0); g.restore(); glow(g, VT.cx, hor - 420, 620, "#ffb45e", .20 * up); }
  // névoa baixa
  for (let i = 0; i < 5; i++) { const x = ((hs(i * 6) * 1700 + F * (.7 + hs(i))) % 1700) - 300; C.cloud(g, x, hor - 14 - hs(i) * 26, 1.7, "#b4bac6", i * 5 + 2, .16); }
  // ---- chão molhado ----
  g.save(); g.beginPath(); g.rect(-100, hor, 1300, 2200); g.clip();
  g.fillStyle = grad(g, hor, 1920, [[0, "#97a0b0"], [.12, "#66728c"], [.45, "#3c4765"], [1, "#1d2440"]]); g.fillRect(-100, hor, 1300, 1200); if (bolt > 0) { g.save(); g.scale(1, .5); glow(g, 760, hor * 2, 620, "#cfe0ff", .5 * bolt); g.restore(); }
  // reflexo da torre
  g.save(); g.globalAlpha = .34; dof(g, 5, (q) => { q.translate(0, 2 * hor); q.scale(1, -1); q.drawImage(LY, 0, 0); if (up > 0) { q.globalAlpha = up; q.drawImage(LYb, 0, 0); q.globalAlpha = 1; } }, .34); g.restore();
  // paralelepípedos em perspectiva
  for (let r = 0; r < 44; r++) { const Z0 = Math.floor((camZ + 420) / 150) * 150 + r * 150, y0 = pj(0, Z0)[1]; if (y0 > 2000 || Z0 < camZ + 300) continue; const s0 = FL / (Z0 - camZ), fade = cl((s0 - .16) / .5); if (fade <= 0) continue; line(g, [[-60, y0], [1140, y0]], Math.max(1, 5 * s0), `rgba(18,22,48,${.34 * fade})`); const s1 = FL / (Z0 + 150 - camZ), y1 = pj(0, Z0 + 150)[1], row = Math.round(Z0 / 150), sp = 210; const i0 = Math.floor((camX - 640 / s1) / sp), i1 = Math.ceil((camX + 640 / s1) / sp); for (let i = i0; i <= i1; i++) { const X = (i + (row & 1 ? .5 : 0)) * sp; line(g, [[540 + (X - camX) * s0, y0], [540 + (X - camX) * s1, y1]], Math.max(1, 4.5 * s0), `rgba(18,22,48,${.30 * fade})`); if (hs(i * 13 + row * 7) < .16) { g.globalAlpha = .13 * fade; trace(g, [[540 + (X - camX) * s0, y0], [540 + (X + sp - camX) * s0, y0], [540 + (X + sp - camX) * s1, y1], [540 + (X - camX) * s1, y1]]); g.fillStyle = "#c3d2ee"; g.fill(); g.globalAlpha = 1; } } }
  // poças
  for (const [X, Z, r] of [[420, -300, 170], [-520, 260, 330], [640, 900, 420], [-260, -900, 200], [-1100, 1500, 520]]) { if (Z < camZ + 250) continue; const [x, y, s] = pj(X, Z), pr = camY * FL / (Z - camZ) ** 2; g.globalAlpha = .30; const q = grad(g, y - r * pr * .5, y + r * pr * .5, [[0, "#aab6cc"], [1, up > .5 ? "#66708f" : "#56627f"]]); dot(g, x, y, r * s, q, r * pr * .55); g.globalAlpha = 1; }
  // reflexo quente das luzes
  g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = .30 * up; const wq = grad(g, hor, hor + 520, [[0, "#ffc27a"], [1, "#000000"]]); trace(g, [[430, hor], [680, hor], [840, hor + 520], [270, hor + 520]]); g.fillStyle = wq; g.filter = "blur(30px)"; g.fill(); g.restore();
  // respingos (anéis)
  for (let i = 0; i < 60; i++) { const per = 16 + Math.floor(hs(i) * 12), q = (F + Math.floor(hs(i + 7) * 50)), cyc = Math.floor(q / per), u = (q % per) / per, Z = camZ + 480 + hs(i * 11 + cyc * 3) ** 1.5 * 3600, X = camX + (hs(i * 5 + cyc * 17) - .5) * 1100 * (Z - camZ) / FL, [x, y, s] = pj(X, Z), pr = camY * FL / (Z - camZ) ** 2, rr = 8 + u * 46; g.strokeStyle = `rgba(214,226,246,${.5 * (1 - u)})`; g.lineWidth = Math.max(1, 3.2 * s); g.beginPath(); g.ellipse(x, y, rr * s, Math.max(.6, rr * pr), 0, 0, C.TAU); g.stroke(); if (u < .35) line(g, [[x, y], [x, y - 26 * s * Math.sin(u / .35 * Math.PI)]], Math.max(1, 3 * s), "rgba(224,234,250,.5)"); }
  g.restore();
  // ---- postes em perspectiva + casal indiferente ----
  const items = []; for (let i = 0; i < 4; i++) for (const d of [-1, 1]) items.push([d * 1165, 500 + i * 1700, "l"]); items.push([-1500 + f * 3.4, 3300, "u"]); items.sort((p, q) => q[1] - p[1]);
  for (const [X, Z, w] of items) { const [x, y, s] = pj(X, Z), hz = cl((Z - 300) / 6500); g.save(); if (w === "l") { C.lamp(g, x, y, s * 2.2, 1); g.globalCompositeOperation = "screen"; g.globalAlpha = .28 * (1 - hz * .5); const q = grad(g, y, y + 420 * s, [[0, "#ffc67a"], [1, "#000000"]]); g.fillStyle = q; g.fillRect(x - 26 * s, y, 52 * s, 420 * s); } else { g.globalAlpha = .92; umbrella(g, x, y - 150 * s, s, F, .2); } g.restore(); }
  C.rain(g, F * .6, 90, .28, .13);
  // ---- o comprador ----
  const [fx, fy, s] = pj(0, 0), head = ss(58, 84, f), fold = ss(66, 82, f), hide = ss(83, 100, f), wet = ss(-30, 90, f);
  const sob = Math.sin(cl((f - 30) / 16) * Math.PI) * .6; // respiração funda quando entende
  const grip = keys(f, [[0, .1], [30, .15], [46, 1], [60, .85], [70, .2]]), pw = 126 - 7 * grip, pc = keys(f, [[0, [32, -44]], [12, [31, -40]], [40, [30, -35]], [58, [30, -40]], [66, [30, -44]], [84, [48, -62]], [100, [-34, -78]]]), prot = keys(f, [[0, -.03], [40, .02], [66, 0], [84, -.10], [100, -.34]]);
  const ed = (X) => { const c = Math.cos(prot), q = Math.sin(prot); return [pc[0] + X * c - 16 * q, pc[1] + X * q + 16 * c]; }; // ponto na borda do papel
  const eR = Math.max(lerp(pw / 2, -pw / 2 + 3, fold), 0) + fold * 22, hR = mix(ed(eR), [pc[0] + 6, pc[1] + 8], hide), hL = mix(ed(-pw / 2 + fold * 26), [-58, -70], ss(80, 92, f));
  const face = keys(f, [[0, ex({ lid: .86, browY: .2, browT: -.35, smile: -.12 })], [20, ex({ lid: .95, browY: .35, browT: -.6, smile: -.15, open: 0 })], [38, ex({ lid: .95, browY: .3, browT: -1.05, smile: -.45, open: 0 })], [56, ex({ lid: .94, browY: .4, browT: -1.05, smile: -.5 })], [80, EX.shame], [106, ex({ lid: .24, browY: 0, browT: -1, smile: -.62 })]]);
  const P = { x: 0, y: 0, s: 1, F, seed: 1.5, thR: -1, front: 1, f: keys(f, [[0, .30], [10, .32], [28, .58], [48, .58], [64, .34], [90, .22]]), lean: keys(f, [[0, .02], [28, -.045], [48, -.035], [82, .055], [134, .075]]), ht: keys(f, [[0, .05], [10, .05], [30, -.11], [48, -.09], [84, .17], [134, .2]]), nod: keys(f, [[0, .45], [8, .42], [28, -.55], [48, -.45], [84, 1.15], [134, 1.25]]) - sob * .12, look: keys(f, [[0, [.15, .95]], [5, [.2, .9]], [15, [.8, -.95]], [46, [.8, -.9]], [57, [.15, .95]], [90, [-.1, 1]]]), ex: face, hL, hR, bL: 1, bR: keys(f, [[80, -1], [100, -1]]), fL: [-34, 150], fR: [38, 150], poseL: mix(mix(HD.hold, HD.fist, grip * .75), HD.pinch, ss(80, 92, f)), poseR: mix(mix(HD.hold, HD.fist, grip * .75), HD.relax, hide),
    sway: keys(f, [[0, .05], [18, .05], [38, -.42], [58, -.08], [70, .1], [96, .55], [116, .28], [134, .32]]), key: keys(f, [[0, .55], [24, .9], [58, .5], [100, -.3], [120, 0]]), keyA: keys(f, [[0, .26], [28, .34], [60, .26], [96, .36]]), hatSh: .33, hatDrop: keys(f, [[0, 36], [10, 34], [28, 6], [48, 8], [84, 46], [134, 48]]) };
  const paper = (g) => { g.save(); g.translate(pc[0] - pw * .0, pc[1]); g.rotate(prot); g.translate(fold * 26, 0); contract(g, pw, 104, wet, fold, grip); g.restore(); };
  const hx = fx, hy = fy - 150 * s;
  // reflexo dele no chão
  dof(g, 8, (q) => { q.translate(fx, fy + 12 * s); q.scale(s, -s * .8); q.translate(0, -150); actor(q, V, { ...P, propL: hide < 1 ? paper : undefined }); }, .15);
  g.save(); g.globalAlpha = .5; dot(g, fx + 4 * s, fy + 12 * s, 96 * s, "#141a34", 15 * s); g.restore();
  // luz difusa atrás dele: recorta a silhueta quando fica pequeno
  glow(g, fx, fy - 300 * s, 460 * s + 90, "#ffd2a0", .12 + .30 * up);
  g.save(); g.translate(hx, hy); g.scale(s, s);
  lit(g, (g) => { actor(g, V, { ...P, propL: hide < 1 ? paper : undefined });
    if (hide > 0) { const c = Math.cos(P.lean), q = Math.sin(P.lean), o = P.f * 16, T = (x, y) => [x * c - y * q, x * q + y * c]; g.save(); trace(g, [T(-95, -165), T(-26 + o, -152), T(-4 + o, -60), T(-14 + o, -40), T(-14 + o, 40), T(-95, 40)]); g.clip(); actor(g, V, { ...P, hR: [96, 4] }); g.restore(); }
    // paletó encharcado: barra mais escura
    g.save(); g.globalCompositeOperation = "source-atop"; g.fillStyle = grad(g, -40, 50, [[0, "rgba(16,18,48,0)"], [1, "rgba(16,18,48,.42)"]]); g.fillRect(-140, -40, 280, 95); g.restore();
  }, { mul: mix2(mix2("#a4aed2", "#c2cdec", bolt), "#8d97be", k), rim: up > .02 ? mix2("#c4d6f2", "#ffd9a6", up) : mix2("#b4c6e6", "#ffffff", bolt), rx: Math.max(1.6, 4.6 * s), ry: -Math.max(1.4, 3.6 * s) });
  // água na aba do chapéu: respingos e gotas
  { const c = Math.cos(P.lean), q = Math.sin(P.lean), A = P.lean * 1.45 + P.ht, cA = Math.cos(A), sA = Math.sin(A), bx = 138 * q, by = -138 * c, at = (x, y) => [bx + x * cA - y * sA, by + x * sA + y * cA];
    for (let i = 0; i < 5; i++) { const per = 26 + i * 5, u = ((F + i * 11) % per) / per, p0 = at(-96 + i * 48 + P.f * 8, -142 + 6 - Math.abs(i - 2) * 6), gr = cl(u / .45), fl = cl((u - .45) / .55); g.globalAlpha = .85 * (1 - fl * .8); if (i > 0 && i < 4) continue; dot(g, p0[0], p0[1] + 5 + gr * 5 + fl * fl * 300, 3.4 * gr, "#dce9fb", 5.2 * gr + fl * 5); }
    // uma gota escorre pelo rosto como lágrima (chuva ou choro, o público decide)
    const td = cl((f - 60) / 30), ta = ss(56, 64, f) * (1 - ss(86, 92, f)); if (ta > 0) { const p1 = at(P.f * 38 - 44 - 5 * td, -90 + 40 + P.nod * 16 + td * td * 34); g.globalAlpha = ta; shape(g, [[p1[0], p1[1] - 11], [p1[0] + 5.5, p1[1]], [p1[0], p1[1] + 6], [p1[0] - 5.5, p1[1]]], { fill: "#cfe4ff", w: 2.4, line: "#6d86b4" }); g.globalAlpha = 1; }
    for (let i = 0; i < 9; i++) { const per = 9 + (i % 4), Q = F + i * 5, cy = Math.floor(Q / per), u = (Q % per) / per, x = (hs(i * 7 + cy * 5) - .5) * 210, y = -166 - (Math.abs(x) < 74 ? Math.sqrt(1 - (x / 80) ** 2) * 96 : 12), p0 = at(x + P.f * 8, y); g.globalAlpha = .7 * (1 - u); for (const d of [-1, 1]) dot(g, p0[0] + d * (4 + u * 13), p0[1] - Math.sin(u * Math.PI) * 13, 2.4, "#e4eefc"); } }
  // gotas pesadas pingando das abas do paletó
  for (let i = 0; i < 4; i++) { const per = 21 + i * 4, u = ((F + i * 13) % per) / per, gr = cl(u / .5), fl = cl((u - .5) / .5), x = [-58, -30, 32, 60][i] * 1.05 + P.sway * 30; g.globalAlpha = .85 * (1 - fl); dot(g, x, 48 + gr * 4 + fl * fl * 98, 3.2 * gr, "#cfe0f8", 4.8 * gr + fl * 4); } g.globalAlpha = 1;
  // gota que cai do contrato
  if (f < 80) { const u = ((f + 6) % 28) / 28; g.globalAlpha = .8 * (1 - u); dot(g, pc[0] + 6, pc[1] + 64 + u * u * 190, 3, "#7f86b0", 5 + u * 4); }
  g.restore(); g.globalAlpha = 1;
  // ---- primeiro plano ----
  const fp = ss(46, 128, f);
  dof(g, 8, (g) => { shape(g, [[-160, 2100], [-160, lerp(1780, 1640, fp)], [120, lerp(1850, 1660, fp)], [330, lerp(1960, 1770, fp)], [420, 2100]], { fill: "#1a2340", w: 0 }); for (let i = 0; i < 9; i++) dot(g, -60 + i * 52, lerp(1850, 1660, fp) + hs(i) * 50 + i * i * 2.4, 52 + hs(i * 3) * 22, "#1a2340"); });
  g.restore(); C.rain(g, F, 95, .55 * (1 - rise), .15);
  if (f < 21) veil(g, "#8f9bb0", cl(1 - f / 21) ** 1.5, -1700, -120, F, 5);
  if (f > 113) veil(g, "#b9c6d6", cl((f - 113) / 21) ** 1.7, 0, -2300, F, 33);
}
function mix2(a, b, t) { const p = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)), A = p(a), B = p(b); return "#" + A.map((v, i) => Math.round(lerp(v, B[i], t)).toString(16).padStart(2, "0")).join(""); }

export const shots = [{ a: 640, b: 760, draw: C1 }, { a: 760, b: 850, draw: C2 }, { a: 850, b: 985, draw: C3 }];
