// voo_a.js: planos A1 a A4 (quadros 0 a 480) de "O homem que pulou e sumiu".
// REUTILIZÁVEL (B3 e C4):
//   tempestade(g, F, cam, {clarao:[x,y,k]})  fundo: céu, luar, 3 camadas de nuvens correndo e chuva fina. cam.y pode crescer sem limite (as nuvens se repetem).
//   chuvaFrente(g, F, cam, {vy, a})          chuva da frente; vy = velocidade vertical da câmera (px/quadro)
//   homemVoo(g, {x,y,s,...actor}, {q,rot,F}) ele com paraquedas, saco e gravata ao vento; q 0 = em pé no vento, 1 = em queda (terno aberto)
//   planoA1(g, f, F)                         o plano inteiro; planoA1(g, 0, 0) = quadro 0 do filme. Aceita clip/escala e F negativo (não usa a tela absoluta).
//   ajeitaGravata(t)                         gesto-assinatura (t = quadros desde o início, dura 46): {hR, bR, ht, nod, sway, no}; use com HOMEM_GRAVATA (gravata legível)
import * as C from "./cine.js"; import * as K from "./voo_kit.js";
const { W, H, BK, PAL, EX, TAU, cl, lerp, ss, keys, mix, pulse, hs, wob, plane, breathe, dof, lit, glow, beam, shape, line, dot, oval, box, grad, hgrad, text, actor, hand } = C;
const HOMEM = K.CAST.homem, MOCA = K.CAST.aeromoca;
const mod = (a, n) => ((a % n) + n) % n;
const rgb = (a, b, t) => `rgb(${a.map((v, i) => Math.round(lerp(v, b[i], t))).join(",")})`;
const hex = (a, b, t) => "#" + a.map((v, i) => Math.round(lerp(v, b[i], cl(t))).toString(16).padStart(2, "0")).join("");
const cheia = (g, col, a = 1) => { if (a <= 0) return; g.save(); g.globalAlpha *= Math.min(1, a); g.fillStyle = col; g.fillRect(-1, -1, W + 2, H + 2); g.restore(); };
// ---------- nuvens com volume ----------
const TINTA = { longe: ["#5a689f", "#36417a", "#232c5e"], meio: ["#50609a", "#2c376c", "#1a2250"], perto: ["#3f4d86", "#222b5b", "#131a40"], clara: ["#ffffff", "#cfd6e6", "#aab6d4"] };
const nuvem = (k, t) => C.cached("vooN" + t + k, 1200, 600, (g) => {
  const [L, M, D] = TINTA[t]; // 4 massas sobrepostas, da mais clara (atrás, no alto) à mais escura (embaixo), cada uma com fio de luz no topo
  for (let j = 0; j < 4; j++) { const E = [], n = 7 - (j > 2 ? 1 : 0), top = 250 + j * 58, wd = [330, 430, 470, 400][j], ox = (hs(k * 13 + j) - .5) * [260, 160, 60, 120][j]; for (let i = 0; i < n; i++) { const u = (i + .5) / n * 2 - 1 + (hs(k * 41 + j * 9 + i) - .5) * .16, e = 1 - u * u, r = (58 + 66 * hs(k * 7 + j * 11 + i * 3)) * (.62 + .55 * e); E.push([600 + ox + u * wd, top - 95 * e * (1 - j * .16) * (.7 + .5 * hs(k * 5 + i + j)), r]); }
    const forma = (dy) => { g.beginPath(); for (const [x, y, r] of E) { g.moveTo(x + r * 1.12, y + dy); g.ellipse(x, y + dy, r * 1.12, r * .92, 0, 0, TAU); } const x0 = E[0][0], x1 = E[n - 1][0]; g.ellipse((x0 + x1) / 2, top + dy + 26, (x1 - x0) * .56, 118, 0, 0, TAU); g.fill(); };
    g.fillStyle = L; g.globalAlpha = [.9, .5, .38, .3][j]; forma(-5); g.globalAlpha = 1; g.fillStyle = grad(g, top - 190, top + 130, [[0, j < 1 ? L : M], [.45, M], [1, D]]); forma(3); }
  g.globalCompositeOperation = "destination-out"; g.fillStyle = grad(g, 400, 560, [[0, "rgba(0,0,0,0)"], [1, "rgba(0,0,0,1)"]]); g.fillRect(0, 400, 1200, 200); });
const poeNuvem = (g, k, t, x, y, s, a = 1) => { g.save(); g.globalAlpha *= a; g.drawImage(nuvem(k, t), x - 600 * s, y - 300 * s, 1200 * s, 600 * s); g.restore(); };
const camada = (g, F, cam, d, n, t, s, v, a, seed) => plane(g, { ...cam, y: 0 }, d, (g) => { const SX = 2900, SY = 2800; for (let i = 0; i < n; i++) { const x = mod((i + .7 * hs(seed + i)) / n * SX + F * v * (.85 + .3 * hs(seed * 3 + i)), SX) - 900, y = mod(mod(i * .618 + hs(seed), 1) * SY - (cam.y || 0) / d, SY) - 420; poeNuvem(g, i % 4, t, x, y, s * (.8 + .4 * hs(seed + i * 7)), a); } });
export function chuvaFrente(g, F, cam = {}, { vy = 0, a = .42, n = 90 } = {}) { g.save(); g.lineCap = "round"; for (let i = 0; i < n; i++) { const d = .45 + .75 * hs(i * 3 + 2), vx = 26 * d, v = 40 * d, x = mod(hs(i * 7) * 1600 + F * vx - (cam.x || 0) * d, 1600) - 260, y = mod(hs(i * 5) * 2500 + F * v - (cam.y || 0) * d, 2500) - 290, dy = v - vy * d, m = 1.5; g.strokeStyle = `rgba(206,220,250,${a * d * .75})`; g.lineWidth = 1.6 + 2.2 * d; g.beginPath(); g.moveTo(x, y); g.lineTo(x - vx * m, y - cl(dy * m, -190, 190)); g.stroke(); } g.restore(); }
export function tempestade(g, F, cam = {}, o = {}) {
  g.fillStyle = grad(g, 0, H, [[0, "#0f1430"], [.45, "#252f66"], [.8, "#33407c"], [1, "#1b2350"]]); g.fillRect(-60, -60, W + 120, H + 120);
  plane(g, { ...cam, y: 0 }, 14, (g) => { glow(g, 190, 330, 900, "#93a8ff", .5 + .05 * wob(F, 2, .5)); glow(g, 190, 330, 300, "#dfe8ff", .5); });
  camada(g, F, cam, 9, 8, "longe", 1, 2.6, .8, 11);
  if (o.clarao && o.clarao[2] > 0) { const [x, y, k] = o.clarao; glow(g, x, y, 900, "#c9d6ff", .75 * k); glow(g, x, y, 380, "#ffffff", .55 * k); }
  camada(g, F, cam, 5, 7, "meio", 1.05, 5.2, .85, 23);
  chuvaFrente(g, F * .7, cam, { n: 70, a: .2, vy: o.vy || 0 });
}
// ---------- o homem ao vento ----------
const faixa = (P, w0, w1) => { const L = [], R = []; P.forEach((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, w = lerp(w0, w1, i / (P.length - 1)), nx = -(b[1] - a[1]) / h * w, ny = (b[0] - a[0]) / h * w; L.push([p[0] + nx, p[1] + ny]); R.unshift([p[0] - nx, p[1] - ny]); }); return [...L, ...R]; };
export function homemVoo(g, P, { q = 0, rot = 0, F = P.F || 0 } = {}) {
  const c = Math.cos(P.lean || 0), s = Math.sin(P.lean || 0), T = (x, y) => [x * c - y * s, x * s + y * c], fl = (a, k = 1) => Math.sin(F * .34 + a) * k;
  const Kv = { ...HOMEM, tie: "vento", over: (g, hy, p, Fx, ny) => { HOMEM.over(g, hy, p, Fx, ny); g.save(); g.rotate(-(p.lean * .45 + p.ht)); const [tx, ty] = T(0, -138); g.translate(-tx, -ty); const o = p.f * 16;
      for (const d of [-1, 1]) line(g, [T(d * 40 + o * .6, -128), T(d * 38 + o * .7, -70), T(d * 47 + o * .4, 4)], 15, BK), line(g, [T(d * 40 + o * .6, -126), T(d * 38 + o * .7, -70), T(d * 47 + o * .4, 2)], 8, "#8a9b62");
      line(g, [T(-41 + o * .7, -72), T(41 + o * .7, -72)], 14, BK); line(g, [T(-40 + o * .7, -72), T(40 + o * .7, -72)], 7, "#8a9b62"); dot(g, ...T(o * .7, -72), 9, "#d43f4b");
      // gravata solta no vento
      const A = lerp(.42, -.62, q), tp = [T(o, -132)]; for (let i = 1; i <= 5; i++) { const a = lerp(1.35, A, cl(i / 2.2)) + Math.sin(F * .3 - i * .95) * .2 * (i / 5), [px, py] = tp[i - 1]; tp.push([px + Math.cos(a) * 25, py + Math.sin(a) * 25]); }
      shape(g, [...faixa(tp, 9, 16)], { fill: "#4a5170", w: 6, sharp: 1 }); shape(g, [T(o - 11, -141), T(o + 11, -141), T(o + 8, -122), T(o - 8, -122)], { fill: "#4a5170", w: 6, sharp: 1 });
      // saco amarrado na cintura
      line(g, [T(-56, 2), T(0, 14), T(56, 2)], 13, BK); line(g, [T(-55, 2), T(0, 14), T(55, 2)], 6, "#d8b98a"); g.save(); g.translate(...T(30 + o, 6)); g.rotate(lerp(-.16, -.75, q) + .06 * wob(F, 5, 2)); K.saco(g, 0, 88, .56); g.restore();
      g.restore(); } };
  g.save(); g.translate(P.x, P.y); g.rotate(rot); g.scale(P.s, P.s);
  for (const d of [-1, 1]) { // abas do terno: no vento correm para a direita; na queda abrem como asas
    const A = d < 0 ? [[-40, -122], [-78, -60], [-70, 30], [-20 + fl(0, 6), 66 + fl(1, 5)], [36 + fl(1, 9), 58 + fl(2, 6)], [10, 0]] : [[40, -122], [84, -56], [118 + fl(.6, 6), 0], [168 + fl(1.4, 11), 26 + fl(2, 10)], [124 + fl(2, 8), 58 + fl(3, 6)], [10, 16]], B = [[d * 34, -126], [d * 104, -150 + fl(d, 6)], [d * (184 + fl(1, 7)), -188 + fl(1 + d, 12)], [d * (190 + fl(2, 6)), -104 + fl(2 + d, 10)], [d * (112 + fl(3, 5)), -28 + fl(3, 7)], [d * 8, 16]];
    shape(g, mix(A, B, q).map(([x, y]) => T(x, y)), { fill: "#363b56", w: 11, sh: [d * -14, -12, "rgba(10,8,34,.45)"] }); }
  g.save(); g.transform(c, s, -s, c, 0, 0); K.paraquedas(g, -42, 6, 1.02); g.restore();
  actor(g, Kv, { F, noBlink: 1, ...P, x: 0, y: 0, s: 1, sway: lerp(1.5 + .35 * fl(.5), .2, q) }); g.restore();
}
export const ajeitaGravata = (t) => { const k = pulse(0, 14, 32, 46, t), m = pulse(13, 20, 25, 33, t); return { hR: [lerp(86, 9, k) + 3 * m + 26 * Math.sin(Math.PI * k) * (k < 1 ? 1 : 0), lerp(-2, -106, k) - 9 * m], bR: -1, ht: -.045 * m + .02 * k, nod: -.35 * m, sway: .9 * Math.sin(cl((t - 14) / 18) * TAU) * (1 - ss(18, 40, t)), no: 5 * k * (1 - m) }; };
// ---------- A1 + A2: o salto, contínuo (0 a 180) ----------
const JX = 325, JY = 640, JS = 1.24, HS = .88, DG = .8, [EX_, EY_] = K.escada(DG, 1), PX = JX + JS * EX_, PY = JY + JS * (EY_ - 9), S0 = JS * HS;     // pé do homem no degrau
const PULO = 52, pos = (f) => { const t = Math.max(0, f - PULO), ry = -9 * t + 1.5 * t * t, off = ry < 0 ? ry : 150 * (1 - Math.exp(-ry / 150)), sx = lerp(0, 545 - PX, ss(PULO, 92, f)), rx = 2.2 * t + .16 * t * t; return { ox: sx, oy: off - 90 * ss(72, 104, f), cx: rx - sx, cy: ry - off + 90 * ss(72, 104, f) }; };
const corrimao = (g) => { const q = (t, h) => { const [a, b] = K.escada(t, 1); return [a - 24, b - h]; }; for (const t of [.3, .55, .8, 1]) { line(g, [q(t, 0), q(t, 150)], 16); line(g, [q(t, 0), q(t, 150)], 7, "#aab4d0"); } line(g, [q(.1, 120), q(.3, 150), q(1, 150)], 22, BK, false); line(g, [q(.1, 120), q(.3, 150), q(1, 150)], 11, "#e6d3a8", false); };
const TUNEL = Array.from({ length: 22 }, (_, i) => ({ z: 13 - i * .54, a: i * 2.4, r: 560 + 260 * hs(i + 5), k: i % 4 }));
export function planoA1(g, f, F) {
  const p = pos(f), v = pos(f + .5).cy - pos(f - .5).cy, br = breathe(F, 6), q = ss(PULO + 1, PULO + 20, f), zoom = lerp(0, .05, ss(0, 54, f)), vira = ss(82, 104, f);
  const cam = { x: p.cx + br.x - lerp(18, 0, ss(0, 50, f)), y: p.cy + br.y, r: br.r + .02 * pulse(50, 66, 78, 100, f), z: zoom };
  const cl1 = pulse(16, 28, 32, 52, f), cl2 = pulse(142, 149, 151, 163, f), dA = ss(88, 150, f);
  tempestade(g, F, cam, { clarao: [900, 1330, .55 * cl1], vy: v });
  if (vira < 1) { // mar de nuvens e jato
    plane(g, cam, 2.4, (g) => { for (let i = 0; i < 6; i++) poeNuvem(g, i % 4, "meio", mod(i * 470 + F * 9, 2820) - 900, 1560 + 90 * hs(i + 3), 1.15); });
    plane(g, cam, 1.7, (g) => { for (let i = 0; i < 6; i++) poeNuvem(g, (i + 1) % 4, "perto", mod(i * 480 + 200 + F * 13, 2880) - 900, 1840 + 80 * hs(i + 8), 1.2); });
    if (p.cy < 1900) plane(g, cam, 1, (g) => { glow(g, JX + 320, JY + 250, 620, "#ffb45a", .34 + .05 * wob(F, 3)); lit(g, (g) => K.jato(g, JX, JY, JS, { ab: 1, F, frente: (g) => { corrimao(g); } }), { mul: rgb([176, 186, 236], [206, 214, 250], cl1) }); g.fillStyle = "#ffdf9a"; g.beginPath(); g.roundRect(JX - 166 * JS, JY - 258 * JS, 37 * JS, 46 * JS, 18); g.fill();
      for (let i = 1; i < 3; i++) { const x = JX + JS * (-170 - i * 108), y = JY - JS * 262; box(g, x, y, 46 * JS, 54 * JS, { fill: "#ffdf9a", w: 10, r: 22 }); glow(g, x + 28, y + 33, 130, "#ffc46a", .5); }
      glow(g, JX + 20, JY + 10, 300, "#ffc46a", .75); beam(g, JX + 30, JY, PX + 40, PY + 60, 46, 230, "#ffd48a", .5); });
  }
  // túnel de nuvens visto de cima
  const Zc = 3.1 * ss(86, 176, f), esc = Math.exp(lerp(0, Math.log(.085), dA)), zm = Zc + 1 / esc, gx = 540, gy = 830;
  if (vira > 0) { g.save(); g.globalAlpha *= vira; const R = g.createRadialGradient(gx, gy, 30, gx, gy, 1300); R.addColorStop(0, "#0c1130"); R.addColorStop(.35, "#1a2352"); R.addColorStop(1, "#33407c"); g.fillStyle = R; g.fillRect(-60, -60, W + 120, H + 120); g.restore(); }
  const nv = (n) => { const d = n.z - Zc; if (d < .35) return; const s = 1 / d, a = vira * ss(.35, 1.2, d) * cl(1.15 - d / 16), th = n.a + F * .004; g.save(); g.translate(gx + Math.cos(th) * n.r * 1.25 * s * 1.5, gy + Math.sin(th) * n.r * 1.5 * s * 1.5); poeNuvem(g, n.k, d > 7 ? "longe" : d > 3 ? "meio" : "perto", 0, 0, 2.1 * s, a); g.restore(); };
  if (vira > 0) for (const n of TUNEL) if (n.z > zm) nv(n);
  if (cl2 > 0) { glow(g, gx + 60, gy + 40, 820, "#b9c8ff", .85 * cl2); glow(g, gx + 60, gy + 40, 330, "#f4f7ff", .75 * cl2); }
  // ele
  const cr = pulse(38, 49, 50, 56, f), sai = ss(48, 55, f), vol = ss(PULO + 2, PULO + 26, f), w = F * .11, yB = -150 * S0;
  const pe = (d) => { const h = Math.atan2(EY_, EX_); return [d * 30, 150 + d * 24]; };
  const X = lerp(PX + p.ox, gx + 34 * Math.sin(f * .06) * esc, ss(88, 118, f)), Y = lerp(PY + yB + p.oy + (cr * 20 + 0) * S0, gy + 20 * Math.cos(f * .07) * esc, ss(88, 118, f));
  const olha = pulse(8, 20, 36, 44, f), Pm = { x: 0, y: 0, s: S0 * esc, F, seed: 4, f: lerp(lerp(.3, .55, olha), .2, vol), lean: .05 * wob(F, 6) * (1 - q) - .03 + .16 * ss(40, 53, f) * (1 - vol), ht: .05 * olha - .1 * vol, nod: .35 * olha + .15 * vol, ex: { ...EX.calm, smile: lerp(.12, .3, vol) }, brilho: pulse(6, 18, 24, 40, f) * .8,
    hL: mix([-96 + 4 * wob(F, 2), -10 - 6 * cr], [-150 + 5 * Math.sin(w), -186 + 8 * Math.cos(w)], ss(47, 66, f)), hR: mix([86, 6 + 3 * wob(F, 8)], [152 + 5 * Math.cos(w), -176 + 9 * Math.sin(w)], ss(49, 68, f)), bL: f < 58 ? lerp(1, .6, sai) : lerp(.6, -.5, ss(58, 70, f)), bR: lerp(-1, .5, ss(50, 68, f)),
    fL: mix([pe(-1)[0], pe(-1)[1] - 20 * cr], [-70 + 5 * Math.sin(w + 1), 112 + 6 * Math.cos(w)], vol), fR: mix([pe(1)[0], pe(1)[1] - 20 * cr], [-2 + 5 * Math.cos(w + 2), 138 + 7 * Math.sin(w)], vol), key: -.8, keyA: .3 };
  const rot = (.2 * ss(50, 64, f) - .34 * ss(64, 96, f) - 1.1 * ss(92, 150, f)) + .04 * Math.sin(f * .09) * vol, some = 1 - ss(133, 143, f);
  const am = 1 - ss(56, 84, f), desenha = (g) => homemVoo(g, Pm, { q, rot, F });
  if (some > 0 && zm < 20) plane(g, vira < 1 ? { x: br.x * (1 - vira), y: br.y * (1 - vira), z: zoom * (1 - vira), r: cam.r * (1 - vira) } : {}, 1, (g) => { if (f < 88) glow(g, X, Y - 90, 420, "#7f95ff", .22 * (1 - am)); g.save(); g.translate(X, Y); g.globalAlpha *= some; lit(g, desenha, { mul: rgb([196, 204, 246], [255, 232, 200], am * .75), rim: hex([150, 176, 255], [255, 205, 120], am), rx: -8, ry: -5 }); g.restore(); });
  if (vira > 0) for (const n of TUNEL) if (n.z <= zm) nv(n);
  // as nuvens fecham por cima dele
  const fe = ss(124, 146, f); if (fe > 0) for (let i = 0; i < 5; i++) poeNuvem(g, i % 4, "meio", gx + Math.cos(i * 1.9) * lerp(620, 120, fe) + 20 * wob(F, i), gy + 60 + Math.sin(i * 1.9) * lerp(640, 130, fe), .75 + .1 * i % .3, .8 * fe);
  if (cl2 > 0) { glow(g, gx + 40, gy + 30, 620, "#c4d1ff", .8 * cl2); glow(g, gx + 20, gy + 10, 240, "#ffffff", .7 * cl2); g.save(); g.globalAlpha *= ss(.25, .8, cl2); g.translate(gx + 8, gy + 6); g.rotate(-.22 + (f - 150) * .008); g.scale(.3, .3); silhueta(g); g.restore(); }
  chuvaFrente(g, F, cam, { vy: v * (1 - vira) + 74 * vira * .4, a: .42 });
  // passagem pela camada de nuvem, bem perto da lente
  plane(g, { ...cam, y: cam.y * .5 }, .62, (g) => dof(g, 9, (g) => { for (let i = 0; i < 4; i++) poeNuvem(g, i, "perto", mod(i * 760 + F * 22, 3040) - 900, 2080 + i % 2 * 120, 1.1, .85); }));
}
const silhueta = (g) => { const c = "#0b0f2a"; g.fillStyle = c; dot(g, 0, -228, 104, c); line(g, [[0, -120], [0, 10]], 120, c); for (const d of [-1, 1]) { line(g, [[d * 40, -110], [d * 110, -130], [d * 160, -190]], 34, c); line(g, [[d * 26, 10], [d * 70, 70], [d * 60, 130]], 30, c); shape(g, [[d * 34, -126], [d * 184, -188], [d * 190, -104], [d * 60, 0]], { fill: c, w: 4, line: c }); } };
const clareia = (g, k, F) => { if (k <= 0) return; if (k < 1) for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + .4, R = lerp(2100, 330, k ** .8); poeNuvem(g, i % 4, "clara", 540 + Math.cos(a) * R * .8, 900 + Math.sin(a) * R * 1.15, 1.5 + .5 * hs(i), cl(k * 8)); } cheia(g, "#cfd6e6", ss(.55, 1, k)); };
const planoA2 = (g, f, F) => { planoA1(g, f + 90, F); clareia(g, f >= 89 ? 1 : cl((f - 75) / 14.4), F); };
// ---------- cabine da tarde ----------
// mesmo figurino do kit, com o colarinho aberto e a gravata inteira à mostra (o gesto precisa ser lido)
export const HOMEM_GRAVATA = { ...HOMEM, tie: "vista", over: (g, hy, p, Fx, ny) => { HOMEM.over(g, hy, p, Fx, ny); const c = Math.cos(p.lean), s = Math.sin(p.lean), T = (x, y) => [x * c - y * s, x * s + y * c], o = p.f * 16, sw = (p.sway || 0) + Math.sin(p.F * .045 + p.seed) * .08, n = p.no || 0; g.save(); g.rotate(-(p.lean * .45 + p.ht)); const [tx, ty] = T(0, -138); g.translate(-tx, -ty); g.beginPath(); g.rect(-200, -131, 400, 400); g.clip();
  shape(g, [T(-30 + o, -140), T(30 + o, -140), T(23 + o, -84), T(o + 7, -40), T(o - 7, -40), T(-23 + o, -84)], { fill: "#fff8ea", w: 6, sharp: 1 }); shape(g, [T(-6 + o, -112 + n), T(6 + o, -112 + n), T(15 + o + sw * 10, -48), T(o + sw * 14, -28), T(-15 + o + sw * 10, -48)], { fill: "#1b1822", w: 5, sharp: 1, sh: [-6, 0, "rgba(120,130,190,.35)"] }); shape(g, [T(-13 + o, -131 + n), T(13 + o, -131 + n), T(8 + o, -108 + n), T(-8 + o, -108 + n)], { fill: "#2a2635", w: 5, sharp: 1 }); g.restore(); } };
const raio = (g, ...a) => { g.save(); g.globalCompositeOperation = "screen"; dof(g, 12, (q) => beam(q, ...a)); g.restore(); };
const CZ = 1.45, jan = (i, tx) => (i * 330 + 120) * CZ + tx;      // centro da janela i na tela
function fundoCabine(g, F, sol, tx, ty = -40) {
  g.save(); g.translate(tx, ty); g.scale(CZ, CZ); K.cabine(g, { ceu: "#ffb066", luz: 1 });
  for (let i = -2; i < 4; i++) { const x = i * 330 + 120; g.save(); g.beginPath(); g.roundRect(x - 64, 374, 128, 194, 58); g.clip(); g.fillStyle = grad(g, 370, 575, [[0, "#6f7fc0"], [.4, "#e79a8a"], [.72, "#ffc274"], [1, "#ffe6ae"]]); g.fillRect(x - 80, 360, 160, 230); glow(g, x - 14, 486, 150, "#fff0bf", .5 + .5 * sol); dot(g, x - 14, 486, 21, "#fffbe8"); for (let k = 0; k < 3; k++) poeNuvem(g, k, "clara", mod(k * 150 + i * 60 + F * (.35 + k * .22), 440) + x - 220, 532 + k * 22, .15 + k * .05, .8); g.restore(); box(g, x - 68, 370, 136, 202, { r: 62, w: 8 }); g.save(); g.lineWidth = 5; g.strokeStyle = "rgba(255,255,255,.55)"; g.beginPath(); g.roundRect(x - 82, 354, 164, 234, 74); g.stroke(); g.restore(); }
  g.restore();
}
function mesinha(g, x, y, s, F, sol) { // tampo recolhível com o copo à direita
  g.save(); g.translate(x, y); g.scale(s, s); shape(g, [[-150, 0], [150, 0], [172, 34], [-172, 34]], { fill: "#f3e2c2", w: 7, sharp: 1 }); box(g, -172, 34, 344, 17, { fill: "#c9ab86", w: 7, r: 4 });
  g.save(); g.translate(126, 14); g.globalAlpha *= .35; g.fillStyle = "#e08a3a"; g.beginPath(); g.ellipse(-34, 6, 44, 7, 0, 0, TAU); g.fill(); g.globalAlpha /= .35; const b = Math.sin(F * .06) * 1.6;
  shape(g, [[-24, -70], [24, -70], [19, 6], [-19, 6]], { fill: "rgba(255,250,235,.45)", w: 0, sharp: 1 }); shape(g, [[-22, -40 + b], [22, -40 - b], [18, 3], [-18, 3]], { fill: "#d9822f", w: 0, sharp: 1 }); g.fillStyle = "#ffd89a"; g.fillRect(-14, -36, 14, 13); g.fillRect(2, -30, 12, 12); glow(g, 0, -20, 60, "#ffc060", .3 + .5 * sol); shape(g, [[-24, -70], [24, -70], [19, 6], [-19, 6]], { w: 6, sharp: 1 }); line(g, [[-15, -60], [-12, -10]], 4, "rgba(255,255,255,.8)"); g.restore(); g.restore();
}
const colo = (g, x, y, s) => { g.save(); g.translate(x, y); g.scale(s, s); for (const d of [-1, 1]) { shape(g, [[d * 12, 60], [d * 56, 60], [d * 53, 206], [d * 17, 206]], { fill: "#1b1e2f", w: 10, sharp: 1 }); shape(g, [[d * 12, 200], [d * 58, 200], [d * 66, 236], [d * 60, 246], [d * 8, 246], [d * 6, 228]], { fill: BK, w: 6 }); line(g, [[d * 20, 222], [d * 34, 216], [d * 46, 220]], 5, "rgba(190,190,230,.4)"); shape(g, [[d * 3, -20], [d * 60, -20], [d * 74, 40], [d * 66, 92], [d * 34, 104], [d * 6, 90]], { fill: "#2a2d3d", w: 11, sh: [d * -8, -14, "rgba(5,5,25,.4)"] }); } g.restore(); };
const abre = (g, f, F) => { if (f < 14) clareia(g, f < 1 ? 1 : (1 - f / 14) ** 1.5, F); };
const encosto = (g, x, y, s, cor) => { box(g, x - 170 * s, y, 340 * s, 900, { fill: cor, r: 70 * s, w: 12 }); box(g, x - 110 * s, y + 14, 220 * s, 90 * s, { fill: "#d9c9a8", r: 24, w: 7 }); };
// ---------- A3 ----------
const MORNO = [255, 232, 206];
function planoA3(g, f, F) {
  const br = breathe(F, 4), t = ss(-20, 150, f), cam = { x: lerp(-46, 24, t) + br.x, y: lerp(14, -8, t) + br.y, r: br.r, z: lerp(-.03, .1, t) }, sol = .25 + .75 * pulse(6, 56, 84, 146, f), X = 625, Y = 1188, S = 2.25;
  plane(g, cam, 2.6, (g) => { fundoCabine(g, F, sol, -40); g.save(); g.globalCompositeOperation = "multiply"; g.fillStyle = rgb([206, 150, 140], [255, 214, 170], sol); g.fillRect(-1500, -1500, 4100, 5000); g.restore(); glow(g, jan(0, -40), 650, 620, "#ffb562", .35 + .45 * sol); });
  plane(g, cam, 1.7, (g) => dof(g, 5, (g) => { lit(g, (g) => { K.poltrona(g, 1010, 905, 1.5, "#4a8794", "#326373"); actor(g, C.CAST.comprador, { x: 1010, y: 905, s: 1.45, sit: 1, F, seed: 3, f: -.3, ht: .13 + .02 * Math.sin(F * .05), nod: .5, ex: { ...EX.calm, lid: 0 }, hL: [-50, 0], hR: [50, 0] }); C.sheet(g, 1048, 655 + 3 * wob(F, 9), 300, 330, { rot: .03 + .01 * wob(F, 5), fill: "#efe3cc", draw: (g) => { g.fillStyle = "#8d8190"; g.fillRect(-124, -138, 248, 34); g.fillStyle = "#b9adb0"; for (let i = 0; i < 7; i++) for (const x of [-124, 10]) g.fillRect(x, -80 + i * 32, 112, 12); } }); }, { mul: "#f0c4a0" }); }));
  // homem
  const gr = ajeitaGravata(f - 70), pa = 1 - ss(66, 74, f) + ss(116, 124, f), olha = pulse(22, 40, 54, 70, f);
  const P = { x: X, y: Y, s: S, sit: 1, F, seed: 4, noBlink: 1, f: -.16 - .16 * olha + .24 * ss(60, 74, f), ht: gr.ht - .025 * olha + .015 * wob(F, 3), nod: gr.nod + .05, sway: gr.sway, no: gr.no, lean: .012 * wob(F, 2), hL: [-74, -4 - 5 * Math.max(0, Math.sin(f * .28)) ** 6 * (1 - ss(60, 70, f))], hR: gr.hR, bL: 1, bR: gr.bR, ex: mix(EX.calm, { ...EX.calm, smile: .42, browY: .2 }, ss(92, 122, f)), brilho: pulse(26, 46, 60, 84, f), key: -.9, keyA: .26 };
  plane(g, cam, 1.12, (g) => { g.fillStyle = grad(g, 1440, 2100, [[0, rgb([120, 66, 66], [158, 82, 66], sol)], [1, "#3a2233"]]); g.fillRect(-900, 1440, 2900, 1500); line(g, [[-900, 1440], [2000, 1440]], 10); g.fillStyle = "rgba(25,10,30,.35)"; g.beginPath(); g.ellipse(X, 1500, 440, 46, 0, 0, TAU); g.fill(); lit(g, (g) => K.poltrona(g, X + 8, Y - 10, 2.3), { mul: rgb([214, 170, 170], [255, 226, 196], sol), rim: "#ffc98a", rx: -7, ry: -5 }); });
  plane(g, cam, 1, (g) => { colo(g, X, Y + 40, S); lit(g, (g) => actor(g, HOMEM_GRAVATA, P), { mul: rgb([222, 184, 186], MORNO, sol), rim: "#ffdca0", rx: -8, ry: -4 }); });
  // sol que atravessa a cabine
  const a = lerp(-90, 130, ss(0, 150, f)); raio(g, jan(0, -40) - 40, 590, 1080, 1040 + a, 80, 250, "#ffcf86", .08 + .3 * sol); glow(g, 560 + a * .6, 760, 420, "#ffc878", .16 * sol);
  plane(g, cam, .92, (g) => { lit(g, (g) => mesinha(g, X - 8, Y + 14, 1.62, F, sol), { mul: rgb([226, 190, 180], [255, 240, 214], sol) }); });
  // mãos apoiadas no tampo por cima da mesa
  plane(g, cam, 1, (g) => { g.save(); g.globalAlpha *= .3; g.fillStyle = "#5a2c30"; g.beginPath(); g.ellipse(X + P.hL[0] * S, Y + 42, 56, 10, 0, 0, TAU); g.fill(); g.restore(); hand(g, X + P.hL[0] * S, Y + P.hL[1] * S, 23 * S); });
  plane(g, cam, .55, (g) => dof(g, 9, (g) => { encosto(g, 130, 1560 + 4 * wob(F, 4), 1.3, "#27505f"); encosto(g, 890, 1600 + 4 * wob(F, 6), 1.3, "#27505f"); }));
  C.motes(g, F, 20, "#ffe9b8", .25 + .4 * sol); abre(g, f, F);
}
// ---------- A4 ----------
const papel = (g, w, h, o = {}) => { // bilhete aberto; origem no centro
  g.save(); g.fillStyle = "rgba(30,10,30,.26)"; g.fillRect(-w / 2 + w * .02, -h / 2 + w * .03, w, h); g.restore();
  shape(g, [[-w / 2, -h / 2], [0, -h / 2 + h * .012], [w / 2, -h / 2], [w / 2 - w * .006, 0], [w / 2, h / 2], [0, h / 2 - h * .012], [-w / 2, h / 2], [-w / 2 + w * .006, 0]], { fill: "#f3e6c8", w: o.w ?? 7, sharp: 1, inside: (g) => { g.fillStyle = hgrad(g, -w / 2, w / 2, [[0, "rgba(150,100,90,.2)"], [.2, "rgba(255,255,255,.22)"], [.485, "rgba(255,255,255,.08)"], [.5, "rgba(120,80,80,.3)"], [.515, "rgba(255,255,255,.2)"], [1, "rgba(150,100,90,.14)"]]); g.fillRect(-w / 2, -h / 2, w, h); g.fillStyle = grad(g, -h / 2, h / 2, [[0, "rgba(255,255,255,0)"], [.49, "rgba(140,90,90,.12)"], [.5, "rgba(120,80,80,.28)"], [.51, "rgba(255,255,255,.18)"], [1, "rgba(150,100,90,.12)"]]); g.fillRect(-w / 2, -h / 2, w, h); } });
  if (o.txt) { text(g, "TENHO UMA", 0, -h * .22, w * .122, "#2a2126"); text(g, "BOMBA.", 0, h * .06, w * .175, "#2a2126"); }
};
const saia = (g, P, w) => { g.save(); g.translate(P.x, P.y); g.scale(P.s, P.s); shape(g, [[-52, -6], [52, -6], [62 + w * 5, 92], [w * 6, 98], [-62 + w * 5, 92]], { fill: "#a83d33", w: 11, sh: [-10, -6] }); g.restore(); };
function planoA4a(g, f, F) { // o bilhete passa de mão
  const br = breathe(F, 4), t = ss(-14, 104, f), cam = { x: lerp(-30, 14, t) + br.x, y: lerp(4, -36, t) + br.y, r: br.r, z: lerp(0, .15, t) }, sol = 1 - .8 * ss(52, 96, f);
  plane(g, cam, 2.6, (g) => { fundoCabine(g, F, sol, 110, -200); g.save(); g.globalCompositeOperation = "multiply"; g.fillStyle = rgb([150, 122, 160], [255, 216, 174], sol); g.fillRect(-1500, -1500, 4100, 5000); g.restore(); for (const i of [0, 1]) glow(g, jan(i, 110), 490, 480, "#ffb562", .1 + .4 * sol); });
  plane(g, cam, 1.8, (g) => dof(g, 5, (g) => lit(g, (g) => { K.poltrona(g, 890, 940, 1.35, "#4a8794", "#326373"); actor(g, C.CAST.sucateiroB, { x: 890, y: 940, s: 1.3, sit: 1, F, seed: 3, f: .3, nod: .3, ex: { ...EX.calm, lid: .3 }, hL: [-50, 0], hR: [50, 0] }); }, { mul: rgb([140, 116, 156], [236, 196, 164], sol) })));
  raio(g, jan(0, 110) - 60, 440, 1000, 1330, 80, 260, "#ffcf86", .5 * sol);
  const X = 318, Y = 1195, S = 1.62, mx = 566, my = 1012, an = ss(-16, 28, f), ph = -.2 + 1.55 * an, w = C.walk(ph, 46), wk = 1 - ss(16, 28, f), mul = rgb([168, 146, 190], MORNO, sol);
  // ele estende e recolhe
  const est = ss(6, 24, f) * (1 - ss(34, 50, f)), Ph = { x: X, y: Y, s: S, sit: 1, F, seed: 4, noBlink: 1, f: lerp(.12, .42, ss(2, 20, f)), ht: .02 * wob(F, 3) + .02 * est, nod: -.35 * ss(6, 24, f) + .5 * pulse(84, 94, 99, 110, f), hL: [-62, -4], hR: mix([72, -14], [(mx - 14 - X) / S, (my + 6 - Y) / S], est), bL: 1, bR: -1, ex: { ...EX.calm, smile: .28 }, key: -.9, keyA: lerp(.38, .24, sol), brilho: .5 * pulse(6, 20, 40, 60, f), lean: .05 * est };
  // ela chega, pega, abre, lê
  const pega = ss(15, 27, f), traz = ss(34, 50, f), ab = ss(48, 62, f), le = ss(56, 90, f), olha = ss(84, 96, f), hx = lerp(1120, 772, an), HS2 = 1.72, HY = 1128 + w.bob * wk, cx = -4, cy = -56 - 4 * le, meia = lerp(20, 64, ab);
  const ex = keys(f, [[50, { ...EX.happy, open: 0, smile: .8, lid: .95, browT: -.1 }], [62, { ...EX.calm, smile: .5, lid: .95, browY: .3 }], [82, { ...EX.worry, lid: .95, browY: .35, browT: -.35, smile: -.12 }], [98, { ...EX.worry, lid: .95, browY: .6, browT: -.6, smile: -.32 }]]);
  const Pm = { x: hx, y: HY, s: HS2, F, seed: 9, noBlink: olha > 0, f: keys(f, [[10, -.4], [34, -.36], [52, -.06], [84, -.04], [97, -.42]]), lean: -.04 * pega * (1 - traz) - .03 * wk, ht: keys(f, [[20, -.05], [40, .03], [60, .05], [84, .03], [98, -.03]]), nod: .3 * pega * (1 - olha) + .3 * traz * (1 - olha), look: mix(mix([-.7, .35], [0, .95], ss(38, 52, f)), [-.95, .4], olha), ex,
    hL: mix(mix([-70 - 14 * w.swing * wk, -4], [(mx + 14 - 772) / HS2, (my - 4 - 1128) / HS2], pega), [cx - meia, cy], traz), hR: mix([70 - 14 * w.swing * wk, -4], [cx + meia, cy], ss(38, 52, f)), bL: 1, bR: -1, fL: mix([-20, 150], w.fL, wk), fR: mix([20, 150], w.fR, wk), sway: .7 * wk * -1 + .3 * wob(F, 4), key: -.7, keyA: lerp(.34, .16, sol) };
  plane(g, cam, 1.25, (g) => { g.fillStyle = grad(g, 1380, 2000, [[0, rgb([70, 44, 66], [146, 74, 66], sol)], [1, "#3a2233"]]); g.fillRect(-900, 1384, 2900, 1500); line(g, [[-900, 1384], [2000, 1384]], 9); lit(g, (g) => K.poltrona(g, X + 4, Y - 12, 1.72), { mul: rgb([150, 130, 172], [255, 226, 196], sol), rim: "#ffc98a", rx: -6, ry: -5 }); });
  plane(g, cam, 1, (g) => { colo(g, X, Y + 28, S * .96);
    lit(g, (g) => { actor(g, HOMEM_GRAVATA, Ph); }, { mul, rim: rgb([190, 160, 210], [255, 220, 160], sol), rx: -7, ry: -4 });
    lit(g, (g) => { saia(g, Pm, Pm.sway); actor(g, MOCA, Pm); }, { mul, rim: rgb([200, 170, 215], [255, 220, 160], sol), rx: -7, ry: -4 });
    // bilhete: na mão dele, depois na dela, depois aberto entre as duas mãos
    const A = [X + (Ph.hR[0] * Math.cos(Ph.lean) - Ph.hR[1] * Math.sin(Ph.lean)) * S + 26, Y + (Ph.hR[1] * Math.cos(Ph.lean) + Ph.hR[0] * Math.sin(Ph.lean)) * S - 30], M = [Pm.x + (Pm.hL[0] * Math.cos(Pm.lean) - Pm.hL[1] * Math.sin(Pm.lean)) * HS2, HY + (Pm.hL[1] * Math.cos(Pm.lean) + Pm.hL[0] * Math.sin(Pm.lean)) * HS2], passa = ss(27, 35, f), B = [M[0] + lerp(-16, meia * HS2, ss(38, 54, f)), M[1] + lerp(-22, -30, traz)], q = mix(A, B, passa);
    lit(g, (g) => { g.save(); g.translate(q[0], q[1]); g.rotate(lerp(-.22, .02 * wob(F, 5), traz)); papel(g, lerp(74, 206, ab), lerp(56, 156, ab), { w: 6 }); if (ab < .98 && ab > .02) { g.globalAlpha *= 1 - ab; line(g, [[-30, 0], [30, 0]], 4, "rgba(120,80,80,.5)"); } g.restore(); if (passa < .6) hand(g, A[0] - 26, A[1] + 30, 23 * S); if (passa > .2) hand(g, M[0], M[1], 23 * HS2); if (f > 48) hand(g, Pm.x + Pm.hR[0] * HS2, HY + Pm.hR[1] * HS2, 23 * HS2); }, { mul });
  });
  plane(g, cam, .9, (g) => lit(g, (g) => mesinha(g, 262, 1232, 1.12, F, sol), { mul }));
  plane(g, cam, .55, (g) => dof(g, 9, (g) => { encosto(g, 150, 1590 + 4 * wob(F, 4), 1.4, "#27505f"); }));
  C.motes(g, F, 14, "#ffe9b8", .15 + .35 * sol);
}
function planoA4b(g, f, F) { // o que ela vê: ele, e o bilhete
  const br = breathe(F, 5), t = ss(-6, 46, f), cam = { x: br.x, y: br.y, r: br.r, z: lerp(0, .05, t) }, foco = ss(9, 18, f), inc = pulse(1, 9, 13, 24, f), sol = .3, zz = f < 34 ? 1 : Math.exp(2.1 * cl((f - 34) / 11) ** 1.8);
  const fundo = (g, rim = "#ffdca0") => { plane(g, cam, 2.6, (g) => { fundoCabine(g, F, sol, -190); g.save(); g.globalCompositeOperation = "multiply"; g.fillStyle = "rgb(178,140,162)"; g.fillRect(-1500, -1500, 4100, 5000); g.restore(); glow(g, jan(0, -190) , 650, 420, "#ffb562", .3); glow(g, jan(2, -190), 650, 420, "#ffb562", .3); });
    plane(g, cam, 1.3, (g) => { lit(g, (g) => K.poltrona(g, 540, 790, 1.75), { mul: "rgb(186,158,184)", rim, rx: -6, ry: -5 }); lit(g, (g) => actor(g, HOMEM_GRAVATA, { x: 540, y: 800, s: 1.72, sit: 1, F, seed: 4, noBlink: 1, f: .06, nod: -.3 + .95 * inc, ht: .07 * inc, hL: [-62, -4], hR: [62, -4], ex: { ...EX.calm, smile: .3 }, key: -.9, keyA: .3, brilho: .7 * pulse(2, 9, 12, 20, f) }), { mul: "rgb(214,180,192)", rim, rx: -7, ry: -4 }); g.fillStyle = grad(g, 860, 1900, [[0, "#2a2036"], [.5, "#4a2c40"], [1, "#2a1a30"]]); g.fillRect(-600, 860, 2300, 1600); }); };
  fundo(g); if (foco > 0) dof(g, 9, (g) => fundo(g, null), foco);
  g.save(); g.globalAlpha *= .3 * foco; g.fillStyle = "#1b1230"; g.fillRect(-20, -20, W + 40, H + 40); g.restore();
  const ny = lerp(1130, 885, ss(3, 17, f)), w = 820, h = 580, bx = 0, by = 232, col = "#c9503f";
  g.save(); const k = ss(34, 44, f); g.translate(lerp(540, 540, k) + br.x * 1.6, lerp(ny, 960 - by * zz, k) + br.y * 1.6); g.scale(zz, zz); g.rotate((-.03 + .012 * wob(F, 5)) * (1 - k));
  for (const d of [-1, 1]) { const S = [d * 560, 1700], T = [d * (w / 2 - 4), 178]; line(g, [S, [d * 480, 560], T], 150, BK); line(g, [S, [d * 480, 560], [T[0] + d * 8, T[1] + 52]], 126, col); line(g, [[T[0] - 46 + d * 14, T[1] + 78], [T[0] + 46 + d * 14, T[1] + 70]], 30, "#fff8ea"); }
  papel(g, w, h, { txt: 1, w: 11 }); g.save(); g.beginPath(); g.rect(-w / 2, -h / 2, w, h); g.clip(); const sx = lerp(-700, 500, ss(4, 34, f)); g.globalCompositeOperation = "screen"; g.globalAlpha *= .22; g.fillStyle = hgrad(g, sx - 170, sx + 170, [[0, "rgba(255,220,160,0)"], [.5, "#ffdca0"], [1, "rgba(255,220,160,0)"]]); g.fillRect(-w / 2, -h / 2, w, h); g.restore();
  for (const d of [-1, 1]) hand(g, d * (w / 2 - 4), 178, 62); g.restore();
  cheia(g, "#f3e6c8", ss(39, 44.5, f));
}
export const planoA4 = (g, f, F) => f < 104 ? planoA4a(g, f, F) : planoA4b(g, f - 104, F);
export const shots = [{ a: 0, b: 90, draw: planoA1 }, { a: 90, b: 180, draw: planoA2 }, { a: 180, b: 330, draw: planoA3 }, { a: 330, b: 480, draw: planoA4 }];
