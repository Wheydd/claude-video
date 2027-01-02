// a2d.js: animação 2D quadro a quadro. Cada desenho (B) refaz TODAS as linhas com outra semente: o traço "respira".
export const W = 1080, H = 1920, INK = "#24172b", TAU = Math.PI * 2;
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
export const ss = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const eo = (t) => 1 - (1 - cl(t)) ** 3, ei = (t) => cl(t) ** 3;
export const back = (t) => { t = cl(t); return 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2; };
export const hs = (n) => { n = Math.imul((n | 0) ^ 0x9e3779b9, 0x85ebca6b); n ^= n >>> 13; n = Math.imul(n, 0xc2b2ae35); n ^= n >>> 16; return (n >>> 0) / 4294967296; };
let B = 0, uid = 0;
export const boil = (b, u = 0) => { B = b | 0; uid = u; };
export const R = (i = uid++) => hs(B * 7919 + i * 10473 + 17);          // muda a cada desenho
export const J = (a) => (R() - .5) * 2 * a;
const N1 = (x, s) => { const i = Math.floor(x), f = x - i, k = f * f * (3 - 2 * f); return lerp(hs(i * 31 + s), hs(i * 31 + 31 + s), k); };
export const noise = N1;
export function spline(P, closed = true, n = 8) {
  const o = [], L = P.length, at = (i) => closed ? P[(i + L) % L] : P[cl(i, 0, L - 1)];
  for (let i = 0; i < (closed ? L : L - 1); i++) { const a = at(i - 1), b = at(i), c = at(i + 1), d = at(i + 2);
    for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t;
      o.push([.5 * (2 * b[0] + (c[0] - a[0]) * t + (2 * a[0] - 5 * b[0] + 4 * c[0] - d[0]) * t2 + (3 * b[0] - a[0] - 3 * c[0] + d[0]) * t3),
        .5 * (2 * b[1] + (c[1] - a[1]) * t + (2 * a[1] - 5 * b[1] + 4 * c[1] - d[1]) * t2 + (3 * b[1] - a[1] - 3 * c[1] + d[1]) * t3)]); } }
  if (!closed) o.push(P[L - 1]); return o;
}
const path = (g, S, closed) => { g.beginPath(); S.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); if (closed) g.closePath(); };
// linha de pincel: largura varia ao longo do traço e a cada desenho
export function ink(g, S, w = 7, col = INK, closed = false, taper = 0) {
  const s0 = Math.floor(R() * 9999), n = S.length, m = closed ? n : n - 1; g.strokeStyle = col; g.lineCap = "round"; g.lineJoin = "round";
  for (let i = 0; i < m; i += 2) { const a = S[i], b = S[Math.min(i + 1, n - 1) % n], c = closed ? S[(i + 2) % n] : S[Math.min(i + 2, n - 1)];
    let k = .72 + .55 * N1(i * .16, s0); if (taper) k *= Math.min(1, .25 + Math.min(i, m - i) / (m * taper));
    g.lineWidth = Math.max(.5, w * k); g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.lineTo(c[0], c[1]); g.stroke(); }
}
// forma cheia: preenchimento + sombra própria + contorno redesenhado
export function shape(g, P, o = {}) {
  const { fill, sh, sd = [-14, -12], w = 7, line = INK, j = 1.6, closed = true, n = 8, inside, sharp } = o;
  const Q = P.map((p) => [p[0] + J(j), p[1] + J(j)]), S = sharp ? Q : spline(Q, closed, n);
  if (fill) { path(g, S, closed); g.fillStyle = fill; g.fill();
    if (sh || inside) { g.save(); g.clip(); if (inside) inside(g);
      if (sh) { g.beginPath(); g.rect(-4000, -4000, 8000, 8000); S.forEach((p, i) => i ? g.lineTo(p[0] + sd[0], p[1] + sd[1]) : g.moveTo(p[0] + sd[0], p[1] + sd[1])); g.closePath(); g.fillStyle = sh; g.fill("evenodd"); }
      g.restore(); } }
  if (w) { if (sharp) { const D = []; const m = Q.length; for (let i = 0; i < (closed ? m : m - 1); i++) { const a = Q[i], b = Q[(i + 1) % m]; for (let k = 0; k < 6; k++) D.push([lerp(a[0], b[0], k / 6), lerp(a[1], b[1], k / 6)]); } if (!closed) D.push(Q[m - 1]); ink(g, D, w, line, closed); }
    else ink(g, S, w, line, closed); }
  return S;
}
export const line = (g, P, w = 7, col = INK, taper = .3, j = 1.4) => { const S = spline(P.map((p) => [p[0] + J(j), p[1] + J(j)]), false, 8); ink(g, S, w, col, false, taper); return S; };
export const dot = (g, x, y, r, col, ry = r) => { g.fillStyle = col; g.beginPath(); g.ellipse(x + J(.7), y + J(.7), r, ry, 0, 0, TAU); g.fill(); };
export const oval = (x, y, rx, ry, n = 10, rot = 0) => Array.from({ length: n }, (_, i) => { const a = i / n * TAU, c = Math.cos(a) * rx, s = Math.sin(a) * ry; return [x + c * Math.cos(rot) - s * Math.sin(rot), y + c * Math.sin(rot) + s * Math.cos(rot)]; });
export const canvas = (w = W, h = H) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };
export function glow(g, x, y, r, col, a = 1, mode = "screen") { g.save(); g.globalCompositeOperation = mode; const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, col); q.addColorStop(1, "rgba(0,0,0,0)"); g.globalAlpha = a; g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
export function grad(g, y0, y1, st) { const q = g.createLinearGradient(0, y0, 0, y1); st.forEach(([k, c]) => q.addColorStop(k, c)); return q; }
// camada separada com luz do ambiente (multiplica) e luz de recorte na borda
const LC = canvas(), RC = canvas();
export function lit(g, draw, { mul, rim, rx = 7, ry = -5, key } = {}) {
  const m = g.getTransform(), l = LC.getContext("2d"); l.setTransform(1, 0, 0, 1, 0, 0); l.globalCompositeOperation = "source-over"; l.globalAlpha = 1; l.clearRect(0, 0, W, H); l.setTransform(m); draw(l); l.setTransform(1, 0, 0, 1, 0, 0);
  rx *= .62; ry *= .62;
  if (rim) { const r = RC.getContext("2d"); r.globalCompositeOperation = "source-over"; r.clearRect(0, 0, W, H); r.drawImage(LC, 0, 0); r.globalCompositeOperation = "destination-out"; r.drawImage(LC, -rx, -ry); const ax = Math.abs(rx) + 1, ay = Math.abs(ry) + 1; r.fillStyle = "#000"; r.fillRect(0, 0, ax, H); r.fillRect(W - ax, 0, ax, H); r.fillRect(0, 0, W, ay); r.fillRect(0, H - ay, W, ay); r.globalCompositeOperation = "source-in"; r.fillStyle = rim; r.fillRect(0, 0, W, H); }
  l.globalCompositeOperation = "source-atop";
  if (mul) { l.globalCompositeOperation = "multiply"; const t = RC2(l, mul); l.drawImage(t, 0, 0); }
  if (key) { l.globalCompositeOperation = "source-atop"; const p = new DOMPoint(key.x, key.y).matrixTransform(m), r = key.r * m.a, q = l.createRadialGradient(p.x, p.y, 0, p.x, p.y, Math.abs(r) || key.r); q.addColorStop(0, key.col); q.addColorStop(1, "rgba(255,150,40,0)"); l.globalCompositeOperation = "source-atop"; l.globalAlpha = key.a ?? .5; l.fillStyle = q; l.fillRect(0, 0, W, H); l.globalAlpha = 1; }
  if (rim) { l.globalCompositeOperation = "source-atop"; l.drawImage(RC, 0, 0); }
  l.globalCompositeOperation = "source-over"; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(LC, 0, 0); g.restore();
}
const MC = canvas(); function RC2(l, col) { const c = MC.getContext("2d"); c.globalCompositeOperation = "source-over"; c.clearRect(0, 0, W, H); c.drawImage(LC, 0, 0); c.globalCompositeOperation = "source-in"; c.fillStyle = col; c.fillRect(0, 0, W, H); return MC; }

// ---------------- pescador (estilo do canal: cabeça branca, pontinhos, braços de linha) ----------------
// P: x,y = quadril; s; rot; lean; bend; f = -1..1 para onde olha; aL/aR = [[cotovelo],[mão]]; lL/lR = [[joelho],[pé]]; ex; pom; back
export function man(g, P) {
  const p = { x: 0, y: 0, s: 1, rot: 0, lean: 0, f: 0, sq: 1, ht: 0, ex: "calm", pom: [0, 0], aL: [[-95, -80], [-88, 0]], aR: [[95, -80], [88, 0]], lL: [[-32, 60], [-34, 118]], lR: [[32, 60], [34, 118]], lk: [0, 0], ...P };
  g.save(); g.translate(p.x, p.y); g.rotate(p.rot); g.scale(p.s * (2 - p.sq), p.s * p.sq);
  const c = Math.cos(p.lean), s = Math.sin(p.lean), T = (x, y) => { const k = cl(-y / 170, 0, 1.3), x2 = x + (p.bend || 0) * k * k * 40; return [x2 * c - y * s, x2 * s + y * c]; };
  const foot = (l) => { line(g, [[l[0][0] > 0 ? 24 : -24, 8], l[0], l[1]], 17, INK, 0, 1.2); const d = l[2] ?? (p.f || (l[1][0] > 0 ? 1 : -1)), q = l[3] || 0; g.save(); g.translate(l[1][0], l[1][1]); g.rotate(q); shape(g, [[-16, -16], [12, -18], [d * 26 + 10, -4], [d * 26 + 6, 12], [-18, 12]], { fill: "#4b3b57", w: 6 }); g.restore(); };
  const arm = (a, sx) => { const A = T(sx, -128); line(g, [A, a[0], a[1]], 15, INK, 0, 1.2); dot(g, a[1][0], a[1][1], 16, INK); if (a[2]) a[2](g, a[1]); };
  if (p.f >= 0) arm(p.aL, -46); else arm(p.aR, 46);
  foot(p.lL); foot(p.lR);
  const body = [[-56, 14], [-68, -50], [-56, -128], [0, -168], [56, -128], [68, -50], [56, 14], [0, 30]].map((q) => T(...q));
  shape(g, body, { fill: "#f6f3ec", sh: "rgba(70,60,120,.28)", sd: [-16, -8], inside: (g) => {
    for (let i = 0; i < 4; i++) line(g, [T(-90, -150 + i * 27), T(0, -140 + i * 27), T(90, -150 + i * 27)], 12, "#2f6fd0", 0);
    shape(g, [T(-90, -66), T(0, -56), T(90, -66), T(90, 60), T(-90, 60)], { fill: "#ffc72e", w: 6, sharp: 1 });
    if (!p.back) line(g, [T(-44 + p.f * 10, -150), T(-34 + p.f * 12, -62)], 15, "#ffc72e", 0); line(g, [T(40 + p.f * 10, -150), T(34 + p.f * 12, -62)], 15, "#ffc72e", 0);
    dot(g, ...T(-34 + p.f * 12, -56), 8, "#c47a12"); dot(g, ...T(34 + p.f * 12, -56), 8, "#c47a12"); } });
  // cabeça
  const N = T(0, -160); g.save(); g.translate(N[0], N[1]); g.rotate(p.lean * .5 + p.ht); const hy = -84, F = p.f * 34;
  shape(g, [[-104, hy], [-92, hy - 62], [-40, hy - 102], [40, hy - 102], [92, hy - 62], [104, hy], [84, hy + 66], [36, hy + 96], [-36, hy + 96], [-84, hy + 66]], { fill: "#fbfaf4", sh: "rgba(90,80,150,.22)", sd: [-16, -10], w: 8 });
  if (!p.back) {
    // barba
    const z = []; for (let i = 0; i <= 10; i++) { const a = lerp(.02, .98, i / 10) * Math.PI; z.push([Math.cos(a) * (106 + (i % 2) * 10), hy + 14 + Math.sin(a) * (92 + (i % 2) * 14)]); }
    shape(g, [[100, hy + 6], ...z, [-100, hy + 6], [-62 + F * .6, hy + 36], [-20 + F, hy + 34], [0 + F, hy + 40], [20 + F, hy + 34], [62 + F * .6, hy + 36]], { fill: "#ff8a2b", sh: "rgba(150,30,40,.3)", sd: [-10, -12], w: 7 });
    face(g, p, F, hy);
  } else shape(g, [[-100, hy - 40], [-60, hy - 60], [0, hy - 60], [60, hy - 60], [100, hy - 40], [80, hy + 70], [34, hy + 100], [-34, hy + 100], [-80, hy + 70]], { fill: "#ff8a2b", sh: "rgba(150,30,40,.3)", w: 7 });
  // gorro
  const [px, py] = p.pom; dot(g, px, hy - 168 + py, 1, "#fff");
  shape(g, [[-100, hy - 38], [-96, hy - 92], [-52, hy - 142 + py * .3], [px * .6, hy - 158 + py * .6], [52, hy - 142 + py * .3], [96, hy - 92], [100, hy - 38], [0, hy - 50]], { fill: "#e8313f", sh: "rgba(90,0,70,.32)", sd: [-16, -8], w: 8 });
  shape(g, oval(px, hy - 172 + py, 30, 28, 9), { fill: "#fff6e6", sh: "rgba(120,90,160,.25)", sd: [-7, -7], j: 3, w: 6 });
  shape(g, [[-108, hy - 58], [0, hy - 70], [108, hy - 62], [108, hy - 34], [0, hy - 46], [-108, hy - 34]], { fill: "#ff5a5a", sh: "rgba(90,0,70,.25)", sd: [-4, -9], w: 8 });
  for (let i = -3; i <= 3; i++) line(g, [[i * 28, hy - 64 + Math.abs(i) * 2], [i * 28 + 2, hy - 46 + Math.abs(i) * 2]], 4, "#a81a3a", 0);
  g.restore();
  if (p.f >= 0) arm(p.aR, 46); else arm(p.aL, -46);
  g.restore();
}
function face(g, p, F, hy) {
  const [lx, ly] = p.lk, E = p.ex, ey = hy + 7, my = hy + 58, sx = 36, blink = p.blink;
  const brow = (s, a, y) => line(g, [[F + s * (sx + 22), ey - 32 + y - a * 8], [F + s * (sx - 20), ey - 32 + y + a * 8]], 10, INK, .2);
  const mouth = (pts, tongue) => { shape(g, pts, { fill: "#5a1426", w: 6, inside: tongue && ((g) => dot(g, F, my + 34, 24, "#ff7a8c", 18)) }); };
  for (const s of [-1, 1]) { const x = F + s * sx * (1 - Math.abs(p.f) * .18);
    if (blink && E !== "shock") line(g, [[x - 14, ey], [x, ey + 5], [x + 14, ey]], 8);
    else if (E === "happy") line(g, [[x - 17, ey + 7], [x, ey - 11], [x + 17, ey + 7]], 9);
    else if (E === "shock") { shape(g, oval(x, ey - 6, 27, 34, 10), { fill: "#fff", w: 6 }); dot(g, x + lx * 9, ey - 4 + ly * 9, 7, INK); }
    else if (E === "tired") { dot(g, x + lx * 6, ey + 5, 12, INK, 10); line(g, [[x - 21, ey - 7 - s * 6], [x + 21, ey - 7 + s * 6]], 9); line(g, [[x - 14, ey + 22], [x + 12, ey + 24]], 4, "#a898c0"); }
    else if (E === "awe") { shape(g, oval(x, ey - 2, 21, 26, 10), { fill: INK, w: 3 }); dot(g, x - 7, ey - 11, 8, "#fff"); dot(g, x + 7, ey + 7, 4, "#fff"); }
    else { dot(g, x + lx * 8, ey + ly * 8, 13, INK, 15); dot(g, x + lx * 8 - 4, ey + ly * 8 - 6, 4, "#fff"); } }
  if (E === "happy") { brow(-1, .2, -8); brow(1, .2, -8); mouth([[F - 38, my - 10], [F, my - 2], [F + 38, my - 10], [F + 22, my + 26], [F - 22, my + 26]], 1); dot(g, F - 66, ey + 28, 14, "rgba(255,110,120,.5)", 9); dot(g, F + 66, ey + 28, 14, "rgba(255,110,120,.5)", 9); }
  else if (E === "shock") { brow(-1, -.7, -28); brow(1, -.7, -28); mouth(oval(F, my + 12, 22, 34, 9), 1); }
  else if (E === "tired") { brow(-1, -1.1, 2); brow(1, -1.1, 2); line(g, [[F - 24, my + 10], [F - 8, my + 2], [F + 8, my + 10], [F + 24, my + 3]], 7); }
  else if (E === "awe") { brow(-1, -.4, -16); brow(1, -.4, -16); mouth([[F - 28, my - 6], [F, my - 1], [F + 28, my - 6], [F + 18, my + 28], [F - 18, my + 28]], 1); }
  else if (E === "worry") { brow(-1, -1.2, -8); brow(1, -1.2, -8); line(g, [[F - 22, my + 10], [F, my + 2], [F + 22, my + 10]], 7); }
  else { brow(-1, 0, -2); brow(1, 0, -2); line(g, [[F - 24, my], [F, my + 11], [F + 24, my]], 7); }
}
// ---------------- fogo, palmeira, ondas, nuvens ----------------
export function fire(g, x, y, s = 1) {
  g.save(); g.translate(x, y); g.scale(s, s);
  shape(g, [[-90, -6], [80, 14], [86, 34], [-84, 16]], { fill: "#7a4428", sh: "rgba(40,0,40,.35)", sd: [0, -8], w: 7 }); shape(g, [[90, -8], [-78, 12], [-84, 34], [84, 14]], { fill: "#8f5431", sh: "rgba(40,0,40,.35)", sd: [0, -8], w: 7 });
  const tongue = (k, col, lw) => { const h = 210 * k * (.85 + R() * .3), w = 78 * k, a = J(26), b = J(20);
    shape(g, [[-w, -10], [-w * .95, -h * .32], [-w * .5 + b, -h * .5], [-w * .42 + a, -h * .78], [a * 1.5, -h], [w * .28 + a, -h * .66], [w * .62 + b, -h * .7], [w * .9, -h * .3], [w, -8], [0, 14]], { fill: col, w: lw, line: "#8c1f2c", j: 6 }); };
  tongue(1, "#ff6a1f", 7); tongue(.72, "#ffae2b", 0); tongue(.42, "#fff2a8", 0);
  for (let i = 0; i < 7; i++) dot(g, J(90), -120 - R() * 260, 3 + R() * 5, "#ffd35a");
  g.restore();
}
export function palm(g, x, y, h, bend, s = 1, cols = ["#2f9e5b", "#56c96b", "#1f7a55"], sw = 0) {
  g.save(); g.translate(x, y); g.scale(s, s); const tx = bend, ty = -h;
  const L = [], Rr = []; for (let i = 0; i <= 6; i++) { const k = i / 6, cx = bend * k * k, w = lerp(26, 13, k) + (i % 2) * 4; L.push([cx - w, -h * k]); Rr.unshift([cx + w, -h * k]); }
  shape(g, [...L, ...Rr], { fill: "#b0744a", sh: "rgba(70,20,70,.35)", sd: [-12, 0], w: 7, sharp: 1 });
  for (let i = 1; i < 9; i++) { const k = i / 9, cx = bend * k * k; line(g, [[cx - 18, -h * k], [cx, -h * k + 7], [cx + 18, -h * k]], 4, "#6b3a35", 0); }
  for (let i = 0; i < 8; i++) { const a = -Math.PI * (.98 - i * .137) + (hs(i * 7 + 3) - .5) * .2, len = 210 + hs(i) * 70, dx = Math.cos(a) * len + sw, dy = Math.sin(a) * len * .55 + 110 * Math.abs(Math.cos(a));
    const T = [[tx, ty], [tx + dx * .5, ty + Math.sin(a) * len * .62], [tx + dx, ty + dy]], U = []; const S = spline(T, false, 7);
    S.forEach((q, k) => { const e = k / (S.length - 1); U.push([q[0], q[1] - 20 * Math.sin(e * Math.PI)]); }); for (let k = S.length - 1; k >= 0; k--) { const e = k / (S.length - 1), q = S[k]; U.push([q[0] - (k % 2) * 6, q[1] + (k % 2 ? 40 : 12) * Math.sin(e * Math.PI)]); }
    shape(g, U, { fill: cols[i % 3], w: 6, sharp: 1, j: 2 }); line(g, S, 3, "#1c5a48", 0); }
  for (const [a, b] of [[-14, 14], [16, 18], [2, 30]]) shape(g, oval(tx + a, ty + b, 19, 19, 8), { fill: "#8a5230", w: 6 });
  g.restore();
}
export function wave(g, y, amp, len, ph, fill, o = {}) { // crista redesenhada
  const { foam = "#eafcff", x0 = -300, x1 = W + 300, bottom = 2600, lw = 6, step = len / 8, ink: ik = INK } = o, P = [], f = (x) => { const t = (x + ph) / len * TAU; return y - amp * (Math.sin(t) * .5 + .5) ** 1.6 * 1.0 - amp * .16 * Math.sin(t * 2.3 + 1); };
  for (let x = x0; x <= x1; x += step) P.push([x + J(3), f(x) + J(3.5)]);
  const S = spline(P, false, 5); path(g, [...S, [x1, bottom], [x0, bottom]], true); g.fillStyle = fill; g.fill();
  if (foam) { g.strokeStyle = foam; g.lineWidth = lw * 2.2; g.beginPath(); S.forEach((p, i) => i ? g.lineTo(p[0], p[1] + lw * 1.6) : g.moveTo(p[0], p[1] + lw * 1.6)); g.stroke(); }
  if (lw) ink(g, S, lw, ik); return f;
}
export function dashes(g, y0, y1, n, col, seed, t, w = 6, L = 90) { for (let i = 0; i < n; i++) { const k = hs(seed + i * 13), y = lerp(y0, y1, k), sc = .35 + k, x = ((hs(seed + i * 29) * 1500 + t * sc * 3) % 1500) - 200, l = L * sc * (.5 + hs(i + seed)); line(g, [[x, y], [x + l * .5, y - 5 * sc], [x + l, y]], w * sc, col, .5, 1.5); } }
const TC = canvas(1600, 900);
export function cloud(g, x, y, w, seed, [lt, md, sh], a = 1) {
  const c = TC.getContext("2d"); c.globalCompositeOperation = "source-over"; c.clearRect(0, 0, 1600, 900); const pf = [];
  for (let i = 0; i < 15; i++) { const k = i / 14, r = (70 + 130 * hs(seed + i)) * (.45 + Math.sin(k * Math.PI)); pf.push([240 + k * 1120, 620 - r * .55 - Math.sin(k * Math.PI) * 190 * hs(seed + i * 5), r]); }
  c.fillStyle = md; for (const [px, py, r] of pf) { c.beginPath(); c.arc(px, py, r, 0, TAU); c.fill(); }
  c.globalCompositeOperation = "source-atop"; c.fillStyle = lt; for (const [px, py, r] of pf) { c.beginPath(); c.arc(px - r * .16, py - r * .3, r * .82, 0, TAU); c.fill(); }
  c.fillStyle = md; for (const [px, py, r] of pf) { c.beginPath(); c.arc(px + r * .2, py + r * .3, r * .72, 0, TAU); c.fill(); }
  const q = c.createLinearGradient(0, 430, 0, 720); q.addColorStop(0, sh + "00"); q.addColorStop(1, sh); c.fillStyle = q; c.fillRect(0, 0, 1600, 900);
  c.globalCompositeOperation = "destination-out"; c.fillStyle = "#000"; c.fillRect(0, 700, 1600, 200);
  g.save(); g.globalAlpha = a; g.drawImage(TC, x - w / 2, y - w * .28, w, w * .5625); g.restore();
}
// pinceladas de guache sobre um fundo pronto (textura pintada à mão)
export function gouache(g, n, seed, a = .05, y0 = 0, y1 = H, w = W) { for (let i = 0; i < n; i++) { const x = hs(seed + i * 3) * w, y = lerp(y0, y1, hs(seed + i * 3 + 1)), l = 80 + 300 * hs(seed + i * 3 + 2); g.strokeStyle = i % 2 ? `rgba(255,255,255,${a})` : `rgba(30,10,70,${a})`; g.lineWidth = 8 + 30 * hs(seed + i * 5); g.lineCap = "round"; g.beginPath(); g.moveTo(x - l / 2, y); g.quadraticCurveTo(x, y + (hs(i) - .5) * 40, x + l / 2, y + (hs(i + 9) - .5) * 16); g.stroke(); } }
const GR = [0, 1, 2].map((k) => { const c = canvas(540, 960), x = c.getContext("2d"), d = x.createImageData(540, 960); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hs(i * 3 + k * 77771) - .5) * 60; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; });
export function paper(g, b) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "overlay"; g.globalAlpha = .2; g.drawImage(GR[b % 3], 0, 0, W, H); g.globalAlpha = 1; g.globalCompositeOperation = "multiply"; const q = g.createRadialGradient(W / 2, H * .47, H * .33, W / 2, H * .47, H * .66); q.addColorStop(0, "rgba(255,255,255,1)"); q.addColorStop(1, "rgba(150,125,185,1)"); g.fillStyle = q; g.fillRect(0, 0, W, H); g.restore(); }
