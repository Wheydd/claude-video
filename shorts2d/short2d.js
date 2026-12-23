import * as A from "./a2d.js";
const { W, H, INK, TAU, cl, lerp, ss, eo, ei, back, hs, boil, J, R, noise, shape, line, dot, oval, canvas, glow, grad, lit, man, fire, palm, wave, dashes, cloud, gouache, paper, spline, ink } = A;
export const CUT = [0, 80, 182, 222, 268, 350, 412, 490, 575, 800, 900];
const C = canvas(), G = C.getContext("2d"); document.body.appendChild(C);
const BG = {}; const bg = (k, fn, w = W * 1.5, h = H * 1.3) => { if (!BG[k]) { const c = canvas(w, h); fn(c.getContext("2d"), w, h); BG[k] = c; } return BG[k]; };
// câmera 2D com paralaxe: d = profundidade (0 = infinito, 1 = plano da ação)
const cam = (c, d, fn) => { G.save(); const z = 1 + (c.z - 1) * d; G.translate(W / 2 + (c.sx || 0) * d, H / 2 + (c.sy || 0) * d); G.rotate((c.r || 0) * (.3 + .7 * d)); G.scale(z, z); G.translate(-W / 2 - (c.x || 0) * d, -H / 2 - (c.y || 0) * d); fn(G); G.restore(); };
const put = (k, fn, ox = -W * .25, oy = -H * .15) => G.drawImage(bg(k, (g, w, h) => { g.translate(-ox, -oy); fn(g, w, h); }), ox, oy);
const quake = (f, a) => ({ sx: Math.sin(f * 2.1) * a * .6 + Math.sin(f * 4.7) * a * .4, sy: Math.sin(f * 2.9 + 1) * a, r: Math.sin(f * 1.7) * a * .0006 });
const stars = (g, n, s, y1 = 1000) => { for (let i = 0; i < n; i++) { const x = hs(s + i * 3) * W * 1.5 - W * .25, y = hs(s + i * 3 + 1) * y1 - 250, r = 1.5 + hs(i) ** 3 * 5; g.fillStyle = i % 5 ? "#fff" : "#ffe9a8"; g.globalAlpha = .4 + hs(i + 5) * .6; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); } g.globalAlpha = 1; };
const full = (g, st, y0 = -300, y1 = 1300) => { g.fillStyle = grad(g, y0, y1, st); g.fillRect(-400, -400, 2000, 2900); };
const NIGHT = [[0, "#1c1a5e"], [.45, "#3a3aa0"], [.75, "#7a5ac8"], [1, "#c98ad8"]];
const nightSky = (g) => { full(g, NIGHT); gouache(g, 90, 5, .035, -200, 1200, 1400); stars(g, 150, 40); glow(g, 830, 330, 420, "rgba(255,240,200,.75)"); g.fillStyle = "#fff4d2"; g.beginPath(); g.arc(830, 330, 118, 0, TAU); g.fill(); g.fillStyle = "rgba(230,200,190,.55)"; for (const [x, y, r] of [[800, 300, 26], [865, 355, 34], [850, 280, 14], [790, 375, 16]]) { g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); }
  cloud(g, 180, 620, 900, 3, ["#8f7fe0", "#6a5cc4", "#4b3fa0"], .8); cloud(g, 980, 760, 760, 9, ["#b08ae0", "#7f66cc", "#5a48ac"], .75); };
const sand = (g, y, cols, seed, amp = 22) => { const P = [[-400, 2700]]; for (let i = 0; i <= 14; i++) P.push([-400 + i * 140, y + Math.sin(i * .9 + seed) * amp + J(2)]); P.push([1560, 2700]);
  const S = shape(g, P, { fill: cols[0], w: 7, sharp: 1, j: 1 }); for (let i = 0; i < 60; i++) dot(g, hs(i * 3 + seed) * 1500 - 200, y + 50 + hs(i * 3 + 1 + seed) * 900, 2 + hs(i) * 5, cols[1 + i % 2], 2 + hs(i) * 3); for (let i = 0; i < 9; i++) { const x = hs(i * 11 + seed) * 1300 - 100, yy = y + 70 + i * 60; line(g, [[x, yy], [x + 90, yy - 12], [x + 190, yy + 2]], 6, cols[1], .5); } return S; };
const nightSea = (g, F, y0 = 1010, y1 = 1250) => { g.fillStyle = grad(g, y0, y1, [[0, "#6f63cf"], [1, "#2c3a9a"]]); g.fillRect(-400, y0, 2000, 500); line(g, [[-400, y0], [540, y0 - 2], [1500, y0]], 5, "#2a2470", 0); dashes(g, y0 + 14, y1, 24, "rgba(200,190,255,.65)", 7, F, 7, 120); for (let i = 0; i < 9; i++) { const y = y0 + 12 + i * 26, w = 40 + i * 13 + J(20); line(g, [[830 - w + J(16), y], [830, y - 4], [830 + w + J(16), y]], 8, "rgba(255,244,205,.85)", .5); } };

// ---------- olho gigante (0 fechado .. 1 aberto) ----------
function eye(g, x, y, rx, ry, op, lx = 0, ly = 0, pup = 1, near = 0) {
  const lid = (k, s) => { const o = []; for (let i = 0; i <= 10; i++) { const a = i / 10, xx = lerp(-1, 1, a) * rx, e = Math.sqrt(1 - (lerp(-1, 1, a)) ** 2); o.push([x + xx, y + s * ry * e * k + (1 - k) * ry * .32 * e]); } return o; };
  const up = lid(lerp(-.32, 1, op), -1), lo = lid(lerp(.32, .82, op), 1), Z = [...up, ...lo.reverse()];
  if (op > .02) { g.save(); const S = spline(Z, true, 6); g.beginPath(); S.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.closePath(); g.fillStyle = "#fff3cf"; g.fill(); g.clip();
    const ix = x + lx * rx * .3, iy = y + ly * ry * .3, r = ry * .98; const q = g.createRadialGradient(ix, iy + r * .2, r * .1, ix, iy, r); q.addColorStop(0, "#fff27a"); q.addColorStop(.45, "#ffb52b"); q.addColorStop(.8, "#ee5f2a"); q.addColorStop(1, "#8c2444"); g.fillStyle = q; g.beginPath(); g.arc(ix, iy, r, 0, TAU); g.fill();
    const n = near ? 72 : 22; for (let i = 0; i < n; i++) { const a = i / n * TAU + J(.03), a1 = r * (.44 + R() * .12), a2 = r * (.72 + R() * .22); line(g, [[ix + Math.cos(a) * a1, iy + Math.sin(a) * a1], [ix + Math.cos(a + .03) * a2, iy + Math.sin(a + .03) * a2]], near ? 9 : 3, i % 3 ? "rgba(255,246,150,.75)" : "rgba(150,36,40,.6)", .5); }
    ink(g, spline(oval(ix, iy, r, r, 14), true, 6), near ? 16 : 6, "#5a1a3a", true);
    const pr = r * .42 * pup; dot(g, ix, iy, pr, "#160a20"); if (near) near(g, ix, iy, pr);
    dot(g, ix - r * .34, iy - r * .4, r * .2, "#fffdf0", r * .15); dot(g, ix + r * .34, iy + r * .34, r * .08, "#fffdf0");
    g.globalCompositeOperation = "multiply"; g.fillStyle = grad(g, y - ry, y, [[0, "rgba(90,40,120,.85)"], [1, "rgba(255,255,255,0)"]]); g.fillRect(x - rx, y - ry, rx * 2, ry); g.restore(); }
  line(g, up, near ? 24 : 11, INK, .25); line(g, lo, near ? 15 : 7, INK, .25);
}
function skin(g, cx, cy, cols, key, far = 1) { // escamas pintadas em anéis em volta do olho
  g.fillStyle = cols[0]; g.fillRect(-500, -500, 2200, 3200); const px = [];
  for (let r = 0; r < 9; r++) { const n = 14 + r * 4; for (let i = 0; i < n; i++) { const a = (i + (r % 2) * .5) / n * TAU, rr = 430 + r * 150; px.push([cx + Math.cos(a) * rr * 1.12, cy + Math.sin(a) * rr * .92, (rr * TAU / n) * .54, a, r * 40 + i]); } }
  for (const [x, y, s, a, k] of px) { if (x < -350 || x > 1430 || y < -400 || y > 2300) continue; const P = []; for (let i = 0; i < 6; i++) { const b = a + i / 6 * TAU, q = s * (.86 + hs(k * 7 + i) * .2); P.push([x + Math.cos(b) * q, y + Math.sin(b) * q]); }
    shape(g, P, { fill: cols[1 + Math.floor(hs(k) * 3)], sh: "rgba(20,10,70,.3)", sd: [-12, -16], w: 9, line: cols[4], n: 5, j: 3 }); line(g, [[x - s * .45, y - s * .35], [x - s * .1, y - s * .52], [x + s * .2, y - s * .48]], 9, "rgba(255,255,230,.4)", .5); }
}
const SK = ["#1c6a72", "#2c9a8c", "#38ad8f", "#258478", "#123f58"];
const rr = (F, k, base, a) => base + Math.sin(F * k) * a;

// ---------- barco ----------
function boat(g, x, y, s, rot, who) { g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); who?.(g, 0);
  shape(g, [[-250, -62], [-215, 34], [-130, 78], [130, 78], [215, 34], [262, -80], [200, -44], [0, -30], [-200, -40]], { fill: "#d9652f", sh: "rgba(80,0,90,.4)", sd: [-6, -34], w: 9, n: 5, inside: (g) => { line(g, [[-260, 4], [0, 24], [260, -6]], 6, "#8a2f2a", 0); line(g, [[-240, 42], [0, 56], [240, 34]], 6, "#8a2f2a", 0); shape(g, [[-270, -70], [0, -36], [280, -88], [280, -58], [0, -8], [-270, -40]], { fill: "#fff0d0", w: 5 }); } }); who?.(g, 1); g.restore(); }
function bird(g, x, y, s, k, col = INK) { const w = Math.sin(k * TAU) * 26; line(g, [[x - 46 * s, y - w * s], [x - 20 * s, y - (12 + w * .4) * s], [x, y], [x + 20 * s, y - (12 + w * .4) * s], [x + 46 * s, y - w * s]], 8 * s, col, .4); }

// ================== PLANOS ==================
function s1(f, F) { // gancho: ele feliz, o olho abrindo atrás
  const z = 1.02 + .16 * ss(0, 80, f), op = ss(30, 50, f) * (1 - (f > 62 && f < 66 ? .9 : 0)), c = { z, x: 0, y: 30 * ss(0, 80, f) };
  cam(c, .15, () => put("n1", nightSky)); cam(c, .4, (g) => nightSea(g, F));
  cam(c, .7, (g) => { lit(g, (g) => { // cabeça gigante no escuro
      shape(g, [[-420, 1420], [-330, 900], [-150, 610], [160, 480], [470, 500], [720, 640], [830, 860], [820, 1040], [700, 1180], [600, 1420]], { fill: "#2f7f86", sh: "rgba(20,10,80,.45)", sd: [-60, -40], w: 11, j: 2.5, inside: (g) => { for (let i = 0; i < 46; i++) { const x = hs(i * 5) * 1150 - 350, y = 520 + hs(i * 5 + 1) * 800; if (Math.hypot(x - 420, (y - 810) * 1.2) < 235) continue; const s = 34 + hs(i) * 34; shape(g, oval(x, y, s, s * .8, 6), { fill: i % 2 ? "#378f90" : "#276f7c", w: 5, line: "#1b4a68" }); } } });
      line(g, [[830, 1010], [680, 1060], [520, 1040], [380, 1090]], 10, INK, .3); dot(g, 770, 830, 11, INK, 16);
      for (const k of [0, 1]) line(g, [[230 - k * 26, 700 - k * 44], [420, 600 - k * 40], [620 + k * 26, 720 - k * 40]], 8, "#184660", .4); eye(g, 420, 815, 175, 135, op, .15 + .55 * ss(50, 60, f), .5 * ss(50, 60, f)); },
      { mul: "#8a86d8", rim: "#cfc4ff", rx: -8, ry: 8, key: { x: 330, y: 1330, r: 760, col: "#ff9a4a", a: .55 } });
    if (op > .2) glow(g, 420, 815, 330, "rgba(255,180,60,.55)", op); });
  cam(c, 1, (g) => { lit(g, (g) => sand(g, 1290, ["#e8bd86", "#c08a70", "#f8dca8"], 2), { mul: "#a292dc", key: { x: 330, y: 1420, r: 720, col: "#ffb45a", a: .8 } });
    glow(g, 330, 1330, 620, "rgba(255,140,50,.55)", .8 + J(.12)); fire(g, 330, 1450, 1.12);
    const b = Math.sin(f * .16) * 5; lit(g, (g) => man(g, { x: 760, y: 1440 + b * .3, s: 1.02, f: -.55, lean: -.05 + b * .003, ex: f < 72 ? "happy" : "calm", pom: [b, 0], ht: b * .008, lL: [[-95, -28], [-120, 62], -1], lR: [[-28, 10], [-50, 78], -1], aL: [[-120, -90], [-165, -128 + b], (g, [x, y]) => { line(g, [[x + 40, y + 34], [x - 110, y - 40], [x - 215, y - 92]], 9, "#6b3a26", 0); shape(g, [[x - 290, y - 128], [x - 230, y - 150], [x - 170, y - 105], [x - 128, y - 106], [x - 146, y - 78], [x - 134, y - 44], [x - 172, y - 66], [x - 235, y - 76]], { fill: "#ffa65a", sh: "rgba(120,20,40,.35)", sd: [0, -12], w: 6 }); dot(g, x - 262, y - 122, 6, INK); }], aR: [[86, -70], [10, -40]] }), { mul: "#b6a4e6", rim: "#d6ccff", rx: -6, ry: 7, key: { x: -400, y: -40, r: 900, col: "#ff9a40", a: .55 } });
  });
}
function s2(f, F) { // tempestade
  const fl = [44, 48, 88].some((k) => f >= k && f < k + 3) ? 1 : 0, c = { z: 1.12 - .1 * ss(0, 100, f), r: Math.sin(f * .045) * .05, y: 0 };
  cam(c, .15, (g) => { put("st", (g) => { full(g, [[0, "#23275f"], [.6, "#41619a"], [1, "#8fc0c8"]]); gouache(g, 80, 60, .05, -200, 1300, 1400); for (let i = 0; i < 9; i++) cloud(g, hs(i * 7) * 1300 - 100, 40 + i * 72, 900 + hs(i) * 500, 100 + i, ["#6d7dbb", "#4a5896", "#2e3672"], .92); });
    if (fl) { g.fillStyle = "rgba(230,235,255,.6)"; g.fillRect(-400, -400, 2000, 3000); const P = [[740, 40]]; for (let i = 1; i < 9; i++) P.push([740 - i * 22 + J(60), 40 + i * 105]); shape(g, [...P, ...P.map((p, i) => [p[0] + 46 * (1 - i / 9), p[1] + 16]).reverse()], { fill: "#fffbe0", w: 9, line: "#ffe15a", sharp: 1 }); } });
  const t = f * 9; const cols = ["#5f9fb8", "#3f7fae", "#2f649f", "#22508c", "#1a3d78"];
  cam(c, .35, (g) => wave(g, 1010, 110, 620, t * .4, cols[0], { lw: 4, foam: "#cfeef2" })); cam(c, .6, (g) => wave(g, 1130, 170, 760, 300 - t * .6, cols[1], { lw: 5 }));
  cam(c, .9, (g) => { let fn; const y0 = 1270, amp = 230, len = 980; const q = (x) => { const a = (x + t * .9) / len * TAU; return y0 - amp * (Math.sin(a) * .5 + .5) ** 1.6 - amp * .16 * Math.sin(a * 2.3 + 1); };
    const x = 540, y = q(x), sl = Math.atan2(q(x + 90) - q(x - 90), 180) * .85, r = Math.sin(f * .3), row = f * .3;
    lit(g, (g) => boat(g, x, y - 18, 1.02, sl, (g, near) => { const hx = Math.cos(row) * 55, hy = Math.sin(row) * 30; if (!near) man(g, { x: -10, y: -52, s: .92, f: .5, lean: .05 + r * .16, ex: "tired", blink: f % 34 < 4, pom: [-r * 16, r * 5], lL: [[20, 20], [60, 50]], lR: [[40, 20], [80, 50]], aL: [[40, -70], [60 + hx, -70 + hy]], aR: [[90, -80], [120 + hx, -66 + hy]] });
        else { const ox = 100 + hx, oy = -120 + hy; line(g, [[ox - 40, oy - 24], [ox + 10, oy + 30], [ox + 60 - hx * 2.2, 130 - hy]], 15, "#6b3a26", 0); shape(g, oval(ox + 72 - hx * 2.4, 160 - hy, 24, 60, 8, .2 + hx * .004), { fill: "#e8b070", w: 7 }); } }), { mul: fl ? "#ffffff" : "#b9c4ee", rim: "#eaf6ff", rx: 6, ry: 6 });
    wave(g, y0 + 34, amp, len, t * .9, cols[2], { lw: 8 }); dashes(g, 1330, 1800, 20, "rgba(170,225,240,.55)", 3, -t * .4, 11, 170);
    for (let i = 0; i < 12; i++) { const a = -.3 - R() * 2.4, d = 120 + R() * 170; dot(g, x + 230 + Math.cos(a) * d * .7, y + 40 + Math.sin(a) * d, 5 + R() * 10, "#f2fdff"); } });
  cam(c, 1.3, (g) => { wave(g, 1640, 200, 1150, 500 - t * 1.4, cols[3], { lw: 10 }); wave(g, 1840, 160, 900, t * 1.7, cols[4], { lw: 11 }); });
  for (let i = 0; i < 70; i++) { const x = R() * 1300 - 60, y = R() * H, l = 60 + R() * 90; G.strokeStyle = `rgba(225,240,255,${.25 + R() * .4})`; G.lineWidth = 2 + R() * 4; G.beginPath(); G.moveTo(x, y); G.lineTo(x - l * .3, y + l); G.stroke(); }
}
const DAY = [[0, "#2f8fe8"], [.55, "#7fd0f6"], [1, "#fff0c8"]], CD = ["#ffffff", "#dfeaff", "#b7b9ee"];
const daySky = (g) => { full(g, DAY); gouache(g, 80, 9, .05, -200, 1200, 1400); cloud(g, 160, 430, 900, 21, CD); cloud(g, 960, 640, 820, 33, CD); cloud(g, 420, 860, 1000, 45, CD, .9); };
function s3a(f, F) { // rosto: cansado -> TERRA!
  const k = f - 16, pop = back(k / 8), c = { z: 1.05 + .02 * f / 40 + (k > 0 ? .28 * eo(k / 7) : 0), y: 40, ...(k > 0 && k < 9 ? quake(f, 12) : {}) };
  cam(c, .1, (g) => { put("d1", daySky); }); if (k > 0) { G.save(); G.translate(W / 2, 860); for (let i = 0; i < 34; i++) { const a = i / 34 * TAU + J(.06), r0 = 560 + R() * 160; G.fillStyle = i % 2 ? "rgba(255,255,255,.75)" : "rgba(255,226,90,.8)"; G.beginPath(); G.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); G.lineTo(Math.cos(a - .035) * 1500, Math.sin(a - .035) * 1500); G.lineTo(Math.cos(a + .035) * 1500, Math.sin(a + .035) * 1500); G.fill(); } G.restore(); }
  cam(c, .4, (g) => { wave(g, 1330, 60, 520, F * 5, "#39a8dc", { lw: 6 }); wave(g, 1480, 70, 640, -F * 6, "#2388cc", { lw: 7 }); });
  cam(c, 1, (g) => { const sw = Math.sin(f * .13) * 14; lit(g, (g) => man(g, { x: 540 + sw, y: 1640, s: 2.05, sq: k > 0 ? 1 + .16 * (1 - pop) + .05 * Math.sin(k * .9) * Math.exp(-k * .12) : .97 + Math.sin(f * .15) * .01, f: k > 0 ? .25 : -.12, ex: k > 0 ? (k < 13 ? "shock" : "awe") : "tired", lk: [k > 0 ? .6 : 0, 0], ht: k > 0 ? .04 : -.09 + sw * .002, pom: k > 0 ? [-10 * Math.exp(-k * .1), -34 * Math.exp(-k * .2)] : [sw * .6, 5],
      aR: k > 0 ? [[150, -210], [118, -308]] : [[100, -60], [96, 20]], aL: k > 0 ? [[-150, -120], [-190, -230 - 8 * Math.sin(k)]] : [[-100, -60], [-96, 20]] }), { mul: k > 0 ? "#ffffff" : "#dcdcf4", rim: "#fff2b8", rx: -9, ry: 9 }); boat(g, 540 + sw, 1850, 2.3, sw * .0015); wave(g, 1905, 40, 700, F * 9, "#1b78c4", { lw: 9 }); });
}
function island(g, x, y, s) { g.save(); g.translate(x, y); g.scale(s, s); // ilha com silhueta de tartaruga (pista)
  shape(g, [[-520, 10], [-440, -90], [-300, -200], [-120, -290], [20, -400], [120, -330], [260, -230], [400, -130], [500, -40], [540, 10]], { fill: "#4fbf6c", sh: "rgba(20,50,130,.35)", sd: [-34, -26], w: 9 });
  shape(g, [[-60, -300], [20, -400], [110, -320], [60, -290], [10, -320], [-20, -286]], { fill: "#e9dcff", w: 6 }); line(g, [[40, -300], [30, -200], [46, -110], [36, -20]], 15, "#dff8ff", .2); line(g, [[56, -290], [48, -190], [60, -100], [54, -20]], 6, "#8fd6f4", .2);
  for (let i = 0; i < 40; i++) { const k = hs(i * 3), xx = lerp(-440, 440, k), top = -300 * (1 - Math.abs(xx / 540) ** 1.5), yy = top * (.75 - hs(i * 3 + 1) * .72) - 20; if (Math.abs(xx - 46) < 50) continue; shape(g, oval(xx, yy, 40 + hs(i) * 26, 34 + hs(i) * 20, 8), { fill: ["#2f9e5b", "#56c96b", "#8fdc62", "#23805a"][i % 4], sh: "rgba(20,30,110,.3)", sd: [-8, -8], w: 5 }); }
  shape(g, [[-640, 30], [-520, -24], [-200, -34], [200, -36], [540, -26], [650, 30]], { fill: "#ffe2a0", sh: "rgba(190,90,60,.3)", sd: [0, -14], w: 8 }); for (const [px, h, b, q] of [[-430, 200, -70, .72], [-330, 260, 50, .7], [420, 230, 80, .72], [330, 180, -40, .62]]) palm(g, px, -20, h, b, q);
  shape(g, [[600, 34], [640, -60], [730, -110], [820, -80], [850, 0], [800, 36]], { fill: "#5a9a8c", sh: "rgba(20,30,110,.35)", sd: [-14, -14], w: 8 }); line(g, [[715, -46], [745, -34], [775, -48]], 7, INK, .3); g.restore(); }
function s3b(f, F) { // vista da ilha
  const c = { z: 1.42 - .4 * eo(f / 40), y: -20 };
  cam(c, .1, () => put("d1", daySky)); cam(c, .1, (g) => { G.save(); G.globalCompositeOperation = "screen"; G.translate(560, 690); for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + F * .006; G.fillStyle = "rgba(255,240,170,.22)"; G.beginPath(); G.moveTo(0, 0); G.lineTo(Math.cos(a - .09) * 1500, Math.sin(a - .09) * 1500); G.lineTo(Math.cos(a + .09) * 1500, Math.sin(a + .09) * 1500); G.fill(); } G.restore(); glow(g, 560, 690, 700, "rgba(255,240,180,.8)"); });
  cam(c, .3, (g) => { g.fillStyle = grad(g, 1000, 1900, [[0, "#6fe0e0"], [.35, "#2fb0dc"], [1, "#1a6fc4"]]); g.fillRect(-400, 1000, 2000, 1700); line(g, [[-400, 1000], [540, 998], [1500, 1000]], 5, "#2a7ab0", 0); });
  cam(c, .5, (g) => { island(g, 500, 1022, .86); g.fillStyle = "rgba(255,255,255,.35)"; dashes(g, 1050, 1300, 26, "rgba(255,255,255,.85)", 3, F, 9, 150); });
  cam(c, .6, (g) => { for (let i = 0; i < 6; i++) bird(g, 180 + i * 130 + f * (2 + i * .3), 520 + hs(i) * 260 - f, .5 + hs(i + 3) * .5, F / 14 + hs(i)); });
  cam(c, 1.1, (g) => { const b = Math.sin(f * .16); wave(g, 1440, 40, 560, F * 4, "#38b4e4", { lw: 7 }); lit(g, (g) => boat(g, 540, 1500 + b * 10, 1.1, b * .04, (g, n) => !n && man(g, { x: 0, y: -70, s: .98, back: 1, ex: "awe", sq: 1 + .05 * Math.sin(f * .6), pom: [0, -6 * Math.sin(f * .6)], aL: [[-120, -190], [-150 + J(4), -330 + 24 * Math.sin(f * .6)]], aR: [[120, -190], [150 + J(4), -330 - 24 * Math.sin(f * .6)]] })), { mul: "#dfe2fa", rim: "#fff2b0", rx: 0, ry: 9 });
    wave(g, 1580, 40, 640, -F * 6, "#2394d8", { lw: 8 }); wave(g, 1740, 50, 720, F * 8, "#1b78c4", { lw: 9 }); });
}
function s4(f, F) { // corrida + mergulho na areia
  const run = 50, dv = f - run, land = 62, sp = f < run ? f * 30 : run * 30 + (dv < 12 ? dv * 26 : 312 + 60 * eo((dv - 12) / 8)); const c = { z: 1.02 + (f > land ? .3 * eo((f - land) / 14) : 0), y: f > land ? 170 * eo((f - land) / 14) : 0, x: f > land ? 190 * eo((f - land) / 10) : 0, ...(f >= land && f < land + 9 ? quake(f, 22 * (1 - (f - land) / 9)) : {}) };
  const scr = (d, w, fn, n = 3) => { for (let i = 0; i < n; i++) { const x = ((i * w - sp * d) % (w * n) + w * n) % (w * n) - w * .7; fn(x, i); } };
  cam(c, .1, () => put("d1", daySky)); cam(c, .3, (g) => { g.fillStyle = grad(g, 980, 1300, [[0, "#6fe0e0"], [1, "#25a4dc"]]); g.fillRect(-400, 980, 2000, 500); line(g, [[-400, 980], [500, 979], [1500, 980]], 5, "#2a7ab0", 0); dashes(g, 1000, 1250, 22, "rgba(255,255,255,.85)", 8, -sp * .2, 9, 130); });
  cam(c, .7, (g) => { wave(g, 1262, 26, 420, sp * .4 + F * 3, "#8feaea", { lw: 5 }); sand(g, 1300, ["#ffe09a", "#f0b878", "#fff2c8"], 5); scr(.55, 620, (x, i) => palm(g, x, 1320, 520 + i * 60, 90 - i * 60, 1.05, undefined, J(3))); });
  cam(c, 1, (g) => { scr(1, 520, (x, i) => { shape(g, [[x, 1690], [x + 30, 1630], [x + 90, 1615], [x + 140, 1650], [x + 150, 1690]], { fill: ["#ff8fa3", "#b9a6f0", "#8fe0c8", "#ffd35a"][i % 4], sh: "rgba(90,20,90,.3)", sd: [-8, -10], w: 7 }); }, 4);
    const d = Math.floor(f / 2), ph = d / 6 * TAU; let P;
    if (f < run) { const L = (a) => { const x = Math.cos(a) * 112, y = 112 - Math.max(0, Math.sin(a)) * 92; return [[x * .5 + 42, y * .5 + 6], [x, y], 1, Math.sin(a) > 0 ? .7 : -.1]; }, bob = -Math.abs(Math.sin(ph)) * 34, arm = (a) => [[Math.cos(a) * 70 - 10, -96], [Math.cos(a) * 118 + 40, -140 + Math.sin(a) * 50]];
      P = { x: 520 + 20 * Math.sin(f * .1), y: 1430 + bob, s: 1.25, f: .8, lean: .2, ex: "happy", sq: 1 + .05 * Math.sin(ph * 2), pom: [-46, Math.sin(ph * 2) * 16], lL: L(ph + Math.PI), lR: L(ph), aL: arm(ph), aR: arm(ph + Math.PI) };
      for (let i = 0; i < 7; i++) { const a = R(); dot(g, 420 - a * 260, 1575 - R() * 120 * (1 - a), 8 + R() * 18 * (1 - a), i % 2 ? "#fff2c8" : "#f0c080"); } for (let i = 0; i < 6; i++) { const y = 1080 + R() * 420; line(g, [[60 + J(60), y], [200, y - 2], [330 + J(40), y]], 6, "rgba(255,255,255,.8)", .5); } }
    else if (f < land) { const k = dv / 12; P = { x: 530 + k * 40, y: 1400 - Math.sin(k * Math.PI) * 330 + k * 120, rot: lerp(.2, 1.35, k), s: 1.25, f: .8, sq: 1.12, ex: "happy", pom: [-20, 30], aL: [[-60, -240], [-40, -330]], aR: [[70, -240], [60, -340]], lL: [[-30, 60], [-60, 124]], lR: [[40, 50], [30, 120]] }; }
    else { const k = f - land, w = Math.exp(-k * .25); P = { x: 470, y: 1545, rot: 1.45, s: 1.25, f: .75, sq: 1 - .28 * w * Math.cos(k * .8), ex: "happy", ht: -.35 + Math.sin(k * .7) * .07, pom: [14 * Math.sin(k * .7), 0], aL: [[-120, -210], [40, -330 + 8 * Math.sin(k)]], aR: [[140, -150], [110, -300]], lL: [[-40, 70], [-70 - 30 * Math.sin(k * .6), 120]], lR: [[20, 70], [-20 - 30 * Math.sin(k * .6 + 2), 128]] }; }
    glowShadow(g, P.x + (f >= run ? 60 : 0), 1590, 190); lit(g, (g) => man(g, P), { mul: "#fff6ee", rim: "#fffbd0", rx: -8, ry: 8 });
    if (f >= land) { const k = f - land; for (let i = 0; i < 26; i++) { const a = -Math.PI * hs(i * 3), v = 10 + hs(i * 3 + 1) * 26; const x = 640 + Math.cos(a) * v * k, y = 1590 + Math.sin(a) * v * k * 1.3 + k * k * 1.6; if (y < 1660) dot(g, x, y, 8 + hs(i) * 14, i % 2 ? "#fff2c8" : "#eab56e"); }
      for (let i = 0; i < 4; i++) { const t = k - 4 - i * 3; if (t < 0) continue; const x = 420 + i * 75 - 60 * Math.sin(t * .2 + i), y = 1400 - t * 13, s = back(t / 6) * (1.1 + hs(i) * .8); shape(g, [[x, y + 34 * s], [x - 38 * s, y - 6 * s], [x - 30 * s, y - 32 * s], [x - 8 * s, y - 32 * s], [x, y - 16 * s], [x + 8 * s, y - 32 * s], [x + 30 * s, y - 32 * s], [x + 38 * s, y - 6 * s]], { fill: "#ff4d6d", sh: "rgba(120,0,60,.3)", sd: [-6, -6], w: 6, n: 5 }); } } });
}
const glowShadow = (g, x, y, r) => { g.fillStyle = "rgba(90,40,110,.32)"; g.beginPath(); g.ellipse(x + J(2), y, r, r * .16, 0, 0, TAU); g.fill(); };
function s5(f, F) { // acende: faísca -> clarão; o dia vira noite
  const b0 = 24, k = f - b0, on = k > 0 ? back(k / 9) : 0, c = { z: 1.06 + .1 * ss(0, 62, f), y: 60, ...(k >= 0 && k < 6 ? quake(f, 8) : {}) }, nt = ss(-6, 22, f);
  cam(c, .15, (g) => { put("sun5", (g) => { full(g, [[0, "#4a4fc0"], [.5, "#d978b8"], [.8, "#ff9e6a"], [1, "#ffe08a"]]); gouache(g, 90, 8, .05, -200, 1200, 1400); cloud(g, 200, 640, 900, 61, ["#ffc6a0", "#e88ab0", "#9a62c0"]); cloud(g, 940, 820, 800, 67, ["#ffd0a0", "#ee8fa8", "#a566bc"]); }); g.globalAlpha = nt; put("n1", nightSky); g.globalAlpha = 1; });
  cam(c, .4, (g) => nightSea(g, F)); cam(c, .7, (g) => lit(g, (g) => { palm(g, 90, 1330, 640, 110, 1.15, undefined, J(4)); palm(g, 1010, 1340, 560, -100, 1.15, undefined, J(4)); }, { mul: "#8d84d4", rim: "#d6c8ff", rx: 6, ry: 7, key: { x: 540, y: 1300, r: 800, col: "#ff9a4a", a: .4 * on } }));
  cam(c, 1, (g) => { lit(g, (g) => sand(g, 1330, ["#f0c890", "#c08a70", "#ffe6b4"], 9), { mul: "#9f90dc", key: { x: 360, y: 1500, r: 900, col: "#ffb45a", a: .85 * on } });
    if (on) glow(g, 360, 1380, 900 * on, "rgba(255,150,50,.75)", .8 + J(.1));
    const st = f < b0 ? Math.sin(f * 1.25) : 0; glowShadow(g, 770, 1580, 190);
    lit(g, (g) => man(g, { x: 770, y: 1470, s: 1.42, f: -.7, lean: k > 0 ? .1 * Math.exp(-k * .1) - .06 : -.24, ex: k > 0 ? (k < 9 ? "awe" : "happy") : "calm", lk: [-.5, .5], pom: k > 0 ? [26 * Math.exp(-k * .15), -14 * Math.exp(-k * .2)] : [-12 + st * 5, 6], lL: [[-90, 10], [-70, 88], -1], lR: [[-30, 70], [50, 88], -1], aL: k > 0 ? [[-130, -120], [-150, -230 + 14 * Math.sin(k * .6)]] : [[-120, -60], [-158 + st * 10, 4 + st * 10]], aR: k > 0 ? [[80, -170], [60, -262 - 14 * Math.sin(k * .6)]] : [[-40, -50], [-148 - st * 12, 28 - st * 8]] }), { mul: "#b4a2e6", rim: "#dccfff", rx: -7, ry: 8, key: { x: -300, y: -20, r: 620, col: "#ff9a40", a: .25 + .5 * on } });
    if (on) { fire(g, 360, 1560, 1.55 * on); } else { shape(g, [[270, 1540], [450, 1566], [456, 1590], [272, 1566]], { fill: "#7a4428", w: 7 }); shape(g, [[450, 1538], [276, 1562], [270, 1590], [456, 1566]], { fill: "#8f5431", w: 7 }); if (st > .6) for (let i = 0; i < 9; i++) { const a = R() * TAU, r = 30 + R() * 90; line(g, [[480 + Math.cos(a) * 18, 1510 + Math.sin(a) * 18], [480 + Math.cos(a) * r, 1510 + Math.sin(a) * r]], 7, i % 2 ? "#fff" : "#ffd35a", .4); } } });
  if (k >= 0 && k < 5) { G.fillStyle = `rgba(255,225,150,${.75 * (1 - k / 5)})`; G.fillRect(0, 0, W, H); }
}
function s6(f, F) { // tremor
  const t0 = 24, k = f - t0, a = k < 0 ? 0 : 20 * (.45 + .55 * Math.exp(-((k % 26)) * .12)), c = { z: 1.04 + .05 * ss(0, 78, f), ...(k >= 0 ? quake(f, a) : {}) }, sw = k > 0 ? Math.sin(f * .9) * 62 : 6 * Math.sin(f * .1);
  cam(c, .15, () => put("n1", nightSky)); cam(c, .4, (g) => { nightSea(g, F); if (k > 0) wave(g, 1250, 60, 400, F * 14, "#4650b8", { lw: 6, foam: "#e2dcff" }); });
  cam(c, .7, (g) => lit(g, (g) => { palm(g, 110, 1350, 700, 120 + sw, 1.2, undefined, sw * .8); palm(g, 985, 1350, 620, -110 + sw, 1.2, undefined, sw * .8); }, { mul: "#8d84d4", rim: "#d6c8ff", rx: 6, ry: 7, key: { x: 540, y: 1300, r: 800, col: "#ff9a4a", a: .4 } }));
  cam(c, 1, (g) => { const up = k > 0 ? 60 * ss(0, 40, k) : 0; lit(g, (g) => { sand(g, 1340 - up * .4, ["#f0c890", "#c08a70", "#ffe6b4"], 9, 22 + up * .3);
      if (k > 4) { const n = cl(k / 24); const P = [[560, 1420], [500, 1490], [590, 1560], [520, 1650], [600, 1740], [540, 1860], [600, 1960]].slice(0, 2 + Math.ceil(n * 5)); const S = spline(P, false, 6); ink(g, S, 34, INK, false, .3); for (const [q, d] of [[1, -1], [2, 1], [4, 1]]) if (P[q + 1]) line(g, [P[q], [P[q][0] + d * 90, P[q][1] + 30], [P[q][0] + d * 160, P[q][1] + 90]], 16, INK, .5); } }, { mul: "#9f90dc", key: { x: 300, y: 1500, r: 950, col: "#ffb45a", a: .8 } });
    glow(g, 270, 1400, 640, "rgba(255,150,50,.6)", .8 + J(.12)); fire(g, 270, 1570, 1.2);
    let P; if (k < 0) P = { x: 790, y: 1530, s: 1.3, f: -.4, ex: f > 14 ? "calm" : "happy", lean: Math.sin(f * .12) * .02, pom: [Math.sin(f * .12) * 5, 0], lL: [[-90, -20], [-120, 66], -1], lR: [[-20, 20], [-50, 80], -1], aL: [[-100, -90], [-70, -10]], aR: [[90, -70], [40, 0]] };
    else { const j = Math.min(1, k / 9), h = k < 18 ? Math.sin(cl(k / 18) * Math.PI) * 330 : 0, w = Math.sin(f * .75); P = { x: 770 + (k > 18 ? w * 16 : 0), y: 1490 - h, s: 1.3, f: k < 26 ? 0 : Math.sin(k * .22) * .8, ex: "shock", lk: [Math.sin(k * .5), .3], sq: k < 18 ? 1.1 : 1 + .05 * w, lean: k > 18 ? w * .13 : -.1, ht: w * .05, pom: [w * 22, k < 18 ? (k < 9 ? 14 : -46) : w * 8], lL: k < 18 ? [[-70, 30], [-110, 90]] : [[-60 - w * 10, 60], [-78, 118]], lR: k < 18 ? [[70, 20], [104, 80]] : [[60 - w * 10, 60], [78, 118]], aL: [[-130, -170 + w * 30], [-190, -250 + w * 50]], aR: [[130, -170 - w * 30], [190, -250 - w * 50]] }; }
    glowShadow(g, P.x, 1615, k > 0 && k < 18 ? 120 : 180); lit(g, (g) => man(g, P), { mul: "#b4a2e6", rim: "#dccfff", rx: -7, ry: 8, key: { x: -300, y: -20, r: 620, col: "#ff9a40", a: .6 } });
    if (k > 0) { for (const [i, x] of [[0, 170], [6, 905], [15, 330], [24, 700], [33, 1000]]) { const t = k - i; if (t < 0) continue; const T = 15, y = t < T ? 560 + (t / T) ** 2 * 1010 : 1570 - Math.abs(Math.sin((t - T) * .28)) * 150 * Math.exp(-(t - T) * .12); shape(g, oval(x + (t > T ? (t - T) * 5 : 0), y, 40, 40, 9), { fill: "#8a5230", sh: "rgba(30,0,60,.4)", sd: [-9, -9], w: 8 }); }
      for (let i = 0; i < 16; i++) dot(g, R() * W, 1330 + R() * 330, 6 + R() * 14, "rgba(255,226,170,.85)"); } });
}
function s7(f, F) { // O OLHO, e o mergulho na pupila
  const op = f < 12 ? .03 * ss(0, 12, f) : f < 17 ? lerp(.03, .3, (f - 12) / 5) : f < 23 ? .3 : lerp(.3, 1, back((f - 23) / 11)), zk = ei((f - 58) / 27), z = (1 + .06 * f / 58) * Math.pow(15, zk), cx = 540, cy = 790, a = f > 22 && f < 38 ? 16 * (1 - (f - 22) / 16) : f < 12 ? 6 : 0;
  const c = { z, x: 0, y: (cy - H / 2) * ss(1, 3, z) * (1 - 1 / z) * 1.0, ...quake(f, a) }; c.x = 0; const D = (d, fn) => cam({ ...c, y: c.y }, d, fn);
  D(1, (g) => { g.translate(0, 0); put("skin" + (Math.floor(F / 4) % 3), (g) => { skin(g, cx, cy, SK); g.globalCompositeOperation = "multiply"; const q = g.createRadialGradient(cx, cy, 300, cx, cy, 1300); q.addColorStop(0, "#fff"); q.addColorStop(1, "#4a3f9a"); g.fillStyle = q; g.fillRect(-500, -500, 2200, 3200); });
    for (let i = 0; i < 4; i++) { const r = 1 + i * .13; line(g, [[cx - 505 * r, cy + 20 - i * 20], [cx - 300, cy - (340 + 40 * op) * r], [cx, cy - (420 + 40 * op) * r], [cx + 300, cy - (340 + 40 * op) * r], [cx + 505 * r, cy + 20 - i * 20]], 20 - i * 3, "#123f58", .3); line(g, [[cx - 440 * r, cy + 200 + i * 30], [cx, cy + (400) * r], [cx + 440 * r, cy + 200 + i * 30]], 16 - i * 3, "#123f58", .4); }
    if (op > .3) glow(g, cx, cy, 900, "rgba(255,170,60,.5)", op); shape(g, oval(cx, cy, 500, 385, 16), { fill: "#1f6f74", w: 14, sh: "rgba(20,10,70,.4)", sd: [0, -30] });
    eye(g, cx, cy, 480, 350, op, .02 * Math.sin(f * .1), f > 40 ? .1 * (1 - zk) : 0, f > 34 ? lerp(1, .62, eo((f - 34) / 10)) + .5 * zk : 1.15, (g, x, y, r) => { if (zk < .5 && r > 30) { g.save(); g.beginPath(); g.arc(x, y, r * .96, 0, TAU); g.clip(); glow(g, x - 26, y + r * .5, 80, "rgba(255,150,50,.9)"); g.globalAlpha = .9; man(g, { x: x + 30, y: y + r * .42, s: .17, ex: "shock", aL: [[-120, -170], [-170, -260]], aR: [[120, -170], [170, -260]] }); g.globalAlpha = 1; g.restore(); } });
 });
  const dn = 900 * eo(zk * 1.6); if (dn < 700) cam({ z: 1 + .1 * f / 58, ...quake(f, a) }, 1, (g) => { g.translate(0, dn); lit(g, (g) => sand(g, 1590, ["#c89a86", "#8a5a78", "#f0c898"], 12), { mul: "#8478c8", key: { x: 260, y: 1660, r: 700, col: "#ffb45a", a: .8 } }); glow(g, 230, 1600, 420, "rgba(255,150,50,.6)"); fire(g, 230, 1700, .8);
      const w = Math.sin(f * .9), bk = f > 23 ? 60 * eo((f - 23) / 12) : 0; glowShadow(g, 560 + bk, 1752, 110); lit(g, (g) => man(g, { x: 560 + bk, y: 1660, s: .78, back: 1, lean: f > 23 ? .12 : 0, sq: f > 23 && f < 30 ? 1.12 : 1 + .015 * w, pom: [w * 5, f > 23 && f < 34 ? -40 : 0], aL: f > 23 ? [[-120, -160], [-178, -220 + w * 14]] : [[-90, -80], [-86, 0]], aR: f > 23 ? [[120, -160], [178, -220 - w * 14]] : [[90, -80], [86, 0]] }), { mul: "#7a70c0", rim: "#ffc85a", rx: 0, ry: 11 }); });
  if (zk > .72) { G.fillStyle = `rgba(44,36,60,${ss(.72, .98, zk)})`; G.fillRect(0, 0, W, H); }
}
function turtle(g, F, s = 1) { // tartaruga-ilha de perfil, nadando
  const fl = Math.sin(F * .09), sk = "#46b59a", ln = INK;
  shape(g, [[-500, 40], [-640, 70], [-700, 40], [-620, 0], [-500, -20]], { fill: sk, sh: "rgba(20,20,110,.35)", w: 8 });
  shape(g, [[340, -40], [470, -120], [560, -250], [640, -330], [760, -360], [870, -310], [910, -210], [880, -130], [780, -90], [680, -60], [600, 40], [420, 90]], { fill: sk, sh: "rgba(20,20,110,.35)", sd: [-20, -30], w: 10, inside: (g) => { for (let i = 0; i < 26; i++) { const x = 380 + hs(i * 3) * 330, y = -330 + hs(i * 3 + 1) * 420; shape(g, oval(x, y, 26 + hs(i) * 16, 20 + hs(i) * 10, 6), { fill: i % 2 ? "#5cc8a4" : "#38a08e", w: 4, line: "#1f6a72" }); } } });
  eye(g, 775, -250, 46, 42, F % 70 < 5 ? .1 : 1, .5, -.3, 1.3); line(g, [[905, -190], [840, -160], [760, -160], [715, -190]], 9, INK, .3); dot(g, 884, -248, 6, INK, 9); dot(g, 715, -178, 30, "rgba(255,110,120,.45)", 18);
  shape(g, [[-560, 60], [-520, -90], [-400, -230], [-200, -320], [40, -340], [260, -270], [400, -130], [440, 30], [300, 90], [-300, 90]], { fill: "#a8653a", sh: "rgba(50,0,90,.42)", sd: [-24, -44], w: 11, inside: (g) => { for (let i = 0; i < 9; i++) { const x = -540 + i * 118; shape(g, [[x, 90], [x + 12, -30], [x + 58, -96], [x + 106, -30], [x + 118, 90]], { fill: i % 2 ? "#d08a4a" : "#c07840", sh: "rgba(70,0,80,.3)", sd: [-12, -14], w: 8, n: 5 }); } } });
  // ilha em cima
  shape(g, [[-450, -170], [-330, -290], [-180, -360], [-60, -470], [20, -500], [110, -430], [230, -330], [350, -190], [230, -170], [100, -215], [-60, -190], [-240, -220], [-360, -180]], { fill: "#5cc86a", sh: "rgba(30,30,130,.35)", sd: [-30, -30], w: 9 });
  for (let i = 0; i < 26; i++) { const k = hs(i * 3), x = lerp(-370, 290, k), y = -250 - 190 * (1 - Math.abs((x + 20) / 360) ** 1.6) * hs(i * 3 + 1); shape(g, oval(x, y, 36 + hs(i) * 22, 32 + hs(i) * 16, 8), { fill: ["#2f9e5b", "#7fd45c", "#ffb84a", "#23805a"][i % 4], sh: "rgba(30,20,110,.32)", sd: [-8, -8], w: 6 }); }
  palm(g, -330, -260, 190, -50, .72); palm(g, 250, -280, 210, 50, .7);
  g.save(); g.translate(120, -250); g.rotate(-.5); for (const r of [0, 1.57]) { g.save(); g.rotate(r); shape(g, [[-74, -20], [74, -20], [74, 20], [-74, 20]], { fill: "#ffd9b0", w: 6 }); g.restore(); } dot(g, 0, 0, 9, "#e0a070"); g.restore(); // curativo onde foi a fogueira
  g.save(); g.translate(250, 50); g.rotate(.35 + fl * .35); shape(g, [[-60, -40], [60, -40], [40, 120], [-60, 290], [-150, 330], [-130, 180]], { fill: sk, sh: "rgba(20,20,110,.35)", sd: [-16, -20], w: 10 }); g.restore();
}
function s9(f, F) { // final: rumo à vila, pôr do sol
  const c = { z: 1.16 - .14 * ss(0, 100, f), x: -30 + 30 * ss(0, 100, f), y: 10 };
  cam(c, .1, (g) => { put("sun9", (g) => { full(g, [[0, "#3f49c4"], [.4, "#b765c8"], [.68, "#ff7f7a"], [.86, "#ffb45e"], [1, "#fff0a0"]], -300, 1120); gouache(g, 110, 80, .05, -200, 1100, 1400); stars(g, 40, 90, 400); cloud(g, 120, 520, 1000, 71, ["#ffc3a0", "#e27ab0", "#8a55c4"]); cloud(g, 1000, 660, 900, 77, ["#ffd2a0", "#f08aa4", "#9a5cc0"]); cloud(g, 460, 830, 1100, 83, ["#ffe0a8", "#ff9c94", "#c06cb4"], .9); });
    glow(g, 420, 1010, 760, "rgba(255,220,120,.9)"); dot(g, 420, 1000, 165, "#fff6c4"); });
  cam(c, .25, (g) => { // vila com farol
    shape(g, [[620, 1130], [700, 1030], [820, 985], [960, 1000], [1120, 960], [1400, 1130]], { fill: "#7a56a8", w: 7 }); for (let i = 0; i < 6; i++) { const x = 720 + i * 70, y = 1010 - (i % 2) * 20; shape(g, [[x, y + 44], [x, y], [x + 26, y - 28], [x + 52, y], [x + 52, y + 44]], { fill: ["#ffd9a0", "#ff9a8a", "#fff0d0"][i % 3], w: 5, sharp: 1 }); dot(g, x + 26, y + 16, 8, "#fff27a"); }
    shape(g, [[990, 980], [1002, 800], [1040, 800], [1052, 980]], { fill: "#fff0e0", w: 6, sharp: 1 }); shape(g, [[998, 800], [998, 760], [1044, 760], [1044, 800]], { fill: "#ffe45a", w: 6, sharp: 1 }); glow(g, 1021, 780, 230, "rgba(255,240,140,.9)", .8 + .2 * Math.sin(F * .2)); });
  cam(c, .3, (g) => { g.fillStyle = grad(g, 1080, 1900, [[0, "#ffb877"], [.25, "#e2709a"], [1, "#45389c"]]); g.fillRect(-400, 1090, 2000, 1600); dashes(g, 1100, 1300, 26, "rgba(255,240,180,.9)", 5, F, 9, 170); });
  cam(c, .6, (g) => { for (let i = 0; i < 7; i++) bird(g, 960 - i * 120 - f * (1.2 + hs(i)), 380 + hs(i * 3) * 330, .6 + hs(i + 3) * .5, F / 14 + hs(i)); });
  cam(c, 1, (g) => { const b = Math.sin(F * .07) * 14, w = Math.sin(F * .32); wave(g, 1400, 34, 520, F * 5, "#c25a9c", { lw: 7, foam: "#ffd9b0" });
    lit(g, (g) => { g.save(); g.translate(385, 1500 + b); g.rotate(Math.sin(F * .05) * .02); g.scale(.62, .62); turtle(g, F); man(g, { x: 775, y: -470, s: .92, f: .5, ex: "happy", lean: .03 * w, pom: [-20 + w * 5, 0], lL: [[-32, 60], [-34, 112]], lR: [[32, 60], [34, 112]], aL: [[-118, -170], [-160, -260 - w * 18]], aR: [[118, -190], [140 + w * 34, -300]] }); g.restore(); }, { mul: "#f4d2e4", rim: "#ffe9a0", rx: -9, ry: 6 });
    wave(g, 1540, 44, 620, -F * 7, "#8a4aa8", { lw: 9, foam: "#ffd2c0" }); for (let i = 0; i < 12; i++) dot(g, 800 + J(80) - i * 12, 1535 - R() * 90, 5 + R() * 12, "#fff0e0"); });
  cam(c, 1.3, (g) => { wave(g, 1720, 60, 800, F * 10, "#5f3d9e", { lw: 10, foam: "#f0b8d8" }); const t = (f - 22) / 44; if (t > 0 && t < 1) for (let i = 0; i < 2; i++) { const u = cl(t * 1.15 - i * .15); if (u <= 0 || u >= 1) continue; const x = 160 + u * 620 + i * 60, y = 1760 - Math.sin(u * Math.PI) * 330; g.save(); g.translate(x, y); g.rotate(-1 + u * 2); shape(g, [[-86, 0], [-20, -34], [60, -18], [92, 4], [40, 22], [-30, 20], [-84, 2], [-124, 26], [-112, -2], [-126, -30]], { fill: "#8fd8f4", sh: "rgba(60,20,130,.35)", sd: [-6, -12], w: 7 }); dot(g, 58, -4, 5, INK); shape(g, [[0, -28], [-14, -62], [26, -30]], { fill: "#6cc0e8", w: 6 }); g.restore(); } });
}
const SH = [s1, s2, s3a, s3b, s4, s5, s6, s7, null, s9];
export function draw(F) { let i = CUT.findIndex((c, k) => F >= c && F < CUT[k + 1]); if (i < 0) i = 9; const f = F - CUT[i]; boil(Math.floor(F / 2), 1); G.setTransform(1, 0, 0, 1, 0, 0); G.globalAlpha = 1; G.clearRect(0, 0, W, H);
  if (SH[i]) SH[i](f, F); G.setTransform(1, 0, 0, 1, 0, 0); paper(G, Math.floor(F / 2)); }
if (!window.NO2D) { window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return C.toDataURL("image/jpeg", .94); }; window.done = true; }
