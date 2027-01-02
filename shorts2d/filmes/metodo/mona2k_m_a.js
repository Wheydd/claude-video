// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: mona2k/mona_a.js
// mona_a.js: A1 multidão diante do NADA, A2 o tempo volta, A3 a galeria de madrugada, A4 o furto (quadros 0 a 480)
// Exporta para o fim do filme: PAR, sala, multidao, enquadraA1, quadroA1 (ver comentários).
import * as C from "./cine_misto.js"; import * as K from "./mona2k_m_kit.js";
const { W, H, BK, PAL, EX, TAU, cl, lerp, ss, keys, mix, pulse, hs, wob, plane, breathe, dof, lit, glow, beam, shape, line, dot, oval, box, grad, hgrad, actor, trace } = C;
const NOITE = "#1b1f45", AVENTAL = "#efeaf3";
const flood = (g, col, a) => { if (a <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = cl(a); g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); };
const tinta = (g, st, a = 1, mode = "multiply") => { if (a <= 0) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = mode; g.globalAlpha = cl(a); g.fillStyle = typeof st === "string" ? st : grad(g, 0, H, st); g.fillRect(0, 0, W, H); g.restore(); };
const mixc = (a, b, t) => `rgb(${a.map((v, i) => Math.round(lerp(v, b[i], t))).join(",")})`;
// mancha de luz de janela na parede (caixilhos macios), centro (x,y)
const janela = (g, x, y, s, col, a, sk = -.22) => { if (a <= 0) return; const c = C.cached("jan" + col, 620, 860, (q) => { q.filter = "blur(9px)"; q.fillStyle = col; for (let i = 0; i < 2; i++) for (let j = 0; j < 3; j++) q.fillRect(60 + i * 256, 50 + j * 256, 236, 236); }); g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha *= a; g.translate(x, y); g.transform(1, sk, 0, 1, 0, 0); g.scale(s, s); g.drawImage(c, -310, -430); g.restore(); };

// =============== SALA E MULTIDÃO (reutilizáveis) ===============
export const PAR = { cx: 540, cy: 560, h: 520, d: 3 };          // lugar do quadro e distância do plano da parede
// câmera de A1/A2. t em quadros (0 = capa). Em t<=0 fica parada no enquadramento da capa (+ respiro).
export const enquadraA1 = (t, F = t) => { const b = breathe(F, 4), k = ss(58, 174, t), u = Math.max(0, t), ini = 1 - Math.exp(-u / 60); return { x: b.x + 26 * Math.sin(u * .02) * (1 - k), y: b.y - 60 * ini - 780 * k, z: .20 * ini + 1.28 * k, r: b.r }; };
// sala(g, cam, F, {sol 0..1 (réstia de sol no espaço), naParede(g): desenha no plano da parede, por cima dos ganchos (coordenadas do PAR)})
export function sala(g, cam, F, o = {}) {
  const { sol = .3 } = o;
  plane(g, cam, PAR.d, (g) => {
    K.parede(g, { y1: 1180 });
    box(g, -1500, 96, 4100, 26, { fill: K.COR.ouro, w: 7 }); g.fillStyle = "rgba(40,8,40,.24)"; g.fillRect(-1500, 126, 4100, 20); g.fillStyle = "rgba(60,12,40,.34)"; g.fillRect(-1500, -900, 4100, 992);
    g.fillStyle = K.COR.piso; g.fillRect(-1500, 1370, 4100, 1500);
    for (const [x, y, w, h, t] of [[60, 560, 250, 350, 0], [1020, 560, 250, 350, 1], [-330, 520, 330, 430, 2], [1410, 520, 330, 430, 0]]) { for (const d of [-1, 1]) line(g, [[x, 122], [x + d * w * .3, y - h / 2 - 24]], 5, "rgba(35,12,30,.75)"); K.quadro(g, x, y, w, h, t); }
    K.vazio(g, PAR.cx, PAR.cy, PAR.h);
    o.semSol || janela(g, 540 + 10 * wob(F, 2), 560, 1.02, "#ffd99a", .10 + .34 * sol, -.10);
    o.naParede?.(g);
  });
}
const cabeloNuca = (cor) => (g, hy, p) => { if (!p.back) return; shape(g, [[-102, hy - 34], [-98, hy - 4], [-78, hy + 4], [-54, hy + 14], [-28, hy + 9], [0, hy + 18], [28, hy + 9], [54, hy + 14], [78, hy + 4], [98, hy - 4], [102, hy - 34], [60, hy - 60], [-60, hy - 60]], { fill: cor, w: 7 }); };
// chapéu de senhora, aba larga com plumas; coque visto de costas
const chapelao = (cor, pluma, cab) => (g, hy, p) => {
  const f = p.f * 10; if (p.back) { shape(g, [[-102, hy - 34], [-97, hy + 2], [-66, hy + 22], [0, hy + 30], [66, hy + 22], [97, hy + 2], [102, hy - 34], [60, hy - 60], [-60, hy - 60]], { fill: cab, w: 7 }); shape(g, oval(0, hy + 14, 38, 32), { fill: cab, w: 7 }); line(g, [[-20, hy + 6], [2, hy + 20], [20, hy + 8]], 5, "rgba(20,8,20,.35)"); } else shape(g, [[-104, hy + 10], [-100, hy - 60], [0, hy - 108], [100, hy - 60], [104, hy + 10], [82, hy - 26], [0, hy - 60], [-82, hy - 26]], { fill: cab, w: 8 });
  g.save(); g.translate(f, hy - 66); g.rotate(-.05); for (const [a, l] of [[-.5, 96], [-.15, 112], [.2, 92]]) { const s = Math.sin(p.F * .05 + p.seed + a * 3) * .05; g.save(); g.translate(44, -42); g.rotate(a + .35 + s); shape(g, [[0, 10], [-20, -l * .5], [6, -l], [30, -l * .92], [22, -l * .4]], { fill: pluma, w: 7 }); line(g, [[4, 0], [6, -l * .8]], 4, "rgba(30,10,30,.35)"); g.restore(); }
  shape(g, [[-74, 4], [-66, -54], [0, -72], [66, -54], [74, 4]], { fill: cor, w: 11, sh: [-12, -5, "rgba(10,5,40,.28)"] }); shape(g, oval(0, 6, 150, 27), { fill: cor, w: 11, sh: [0, -9, "rgba(10,5,40,.25)"] }); shape(g, [[-74, -6], [0, 6], [74, -6], [72, -26], [0, -14], [-72, -26]], { fill: pluma, w: 6 }); g.restore(); };
const P_ = (coat, coatD, hat, hatC, band, cab, o = {}) => ({ coat, coatD, vest: "#d8b36a", shirt: "#fff8ea", tie: "tie", tieC: "#2f7f86", hat, hatC, band, stache: 0, under: null, over: cab ? cabeloNuca(cab) : null, ...o });
const dama = (coat, coatD, cor, pluma, cab) => ({ coat, coatD, vest: coat, shirt: "#fff8ea", tie: "bow", tieC: pluma, hat: "none", stache: 0, over: chapelao(cor, pluma, cab) });
const GENTE = {
  azul: P_("#2f4a7d", "#22375f", "bowler", "#26345c", "#d9a441", "#4a2b26"), marrom: P_("#7a4b36", "#59342a", "homburg", "#6b4030", "#2b1b1e", "#2e2024"), verde: P_("#3f6b5c", "#2c4f45", "top", "#2f3142", "#8c3a4a", "#6b4630"), cinza: P_("#6a6f8c", "#4e5270", "bowler", "#454964", "#1f2238", "#8b8794", { stache: 3 }),
  vinho: P_("#6b3152", "#4e2140", "homburg", "#3f2338", "#d9a441", "#2e2024", { stache: 1 }), ocre: P_("#b7863f", "#8c632c", "bowler", "#8a5a2e", "#3a2226", "#4a2b26", { stache: 2 }), noite: P_("#2b2f55", "#1f2242", "top", "#23253f", "#b98a4e", "#4a2b26"),
  dRosa: dama("#c9788a", "#a35a70", "#e8d3b8", "#d95a6a", "#6b3b2a"), dAzul: dama("#5f8fa3", "#47707f", "#34566b", "#f0dcb0", "#3a2320"), dCreme: dama("#e0c79a", "#b99c70", "#8c3a4a", "#f3e6c8", "#a8622f"),
};
// uma pessoa: cabeça em (x, y) na escala s
const pes = (g, F, k, x, y, s, sd, o = {}) => { const a = wob(F, sd, 1.1), up = o.up || 0; actor(g, GENTE[k], { x: x + a * 5 * s, y: y + 228 * s - up + Math.abs(wob(F, sd + 2, .9)) * -4 * s, s, F, seed: sd, back: 1, lean: a * .018 + (o.lean || 0), ht: wob(F, sd + 5) * .04 + (o.ht || 0), key: .8, keyA: .2, hatSh: .2, noBlink: F < 0 ? 1 : 0, ...o, }); };
// multidao(g, cam, F, {t: tempo da ação (padrão F; <=0 = pose da capa), mul, rim, a: opacidade, frente: false tira o 1º plano desfocado})
// Para emendar com o quadro 0 no fim do filme: multidao(g, enquadraA1(0, F - 1500), F - 1500) => em F=1500 é idêntico ao quadro 0.
export function multidao(g, cam, F, o = {}) {
  const t = Math.max(0, o.t ?? F), { mul = "#e6cdd2", rim = "#ffe2ae", a = 1 } = o; if (a <= 0) return;
  if (a < 1) { const c = C.cached("mult", W, H, () => 0), q = c.getContext("2d"); q.setTransform(1, 0, 0, 1, 0, 0); q.globalAlpha = 1; q.clearRect(0, 0, W, H); multidao(q, cam, F, { ...o, a: 1 }); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.drawImage(c, 0, 0); g.restore(); return; } // some em bloco, sem raio-x
  g.save();
  const nk = .5 - .5 * Math.cos(t * .075), L = (mu) => ({ mul: mu, rim, rx: 0, ry: -6 });
  const z = cam.z || 0, vis = (d) => 1 - ss(d * .52, d * .80, z);
  const fila = (d, mu, fn) => { const v = vis(d); if (v <= 0) return; g.save(); g.globalAlpha *= v; plane(g, cam, d, (g) => lit(g, fn, L(mu))); g.restore(); };
  // 1ª fileira (junto da parede)
  fila(2.2, "#c9a6b6", (g) => { const y = 1000, s = .84; pes(g, F, "noite", 20, y + 6, s, 1); pes(g, F, "dAzul", 208, y + 4, s, 2); pes(g, F, "ocre", 392, y + 22, s, 3); pes(g, F, "cinza", 706, y + 22, s, 5); pes(g, F, "dCreme", 884, y + 2, s, 6); pes(g, F, "verde", 1070, y + 10, s, 7);
    // o que estica o pescoço no meio
    pes(g, F, "azul", 548 + 26 * Math.sin(t * .045), y + 62, s, 4, { up: 14 + 58 * nk, ht: .10 * Math.sin(t * .045 + .6), lean: .05 * Math.sin(t * .045) }); });
  // 2ª fileira: dois se viram um para o outro, sem entender (rostos à mostra entre os ombros da frente)
  fila(1.6, "#e2c6cd", (g) => { const y = 1078, s = 1.08, v = ss(6, 26, t) * (1 - ss(58, 80, t)); pes(g, F, "verde", 40, y + 10, s, 11); pes(g, F, "noite", 1050, y + 6, s, 16); pes(g, F, "cinza", 548, y + 34, s, 13);
    pes(g, F, "vinho", 302, y, s, 12, { back: 0, f: .72, look: [lerp(.8, .95, v), lerp(-.8, .0, v)], ex: mix({ ...EX.think, lid: .92, browY: .7 }, { ...EX.think, browT: -.3, lid: .85 }, v), nod: -.6 * (1 - v), ht: .05 * v, keyA: .1 });
    pes(g, F, "ocre", 794, y + 6, s, 15, { back: 0, f: -.72, look: [lerp(-.8, -.95, v), lerp(-.8, .05, v)], ex: mix({ ...EX.think, lid: .92, browY: .8 }, { ...EX.worry, smile: -.15, lid: .9 }, v), nod: -.6 * (1 - v), ht: -.05 * v, keyA: .1 }); });
  // 3ª fileira: grandes, um ajeita a cartola
  fila(1.12, "#efd8da", (g) => { const y = 1196, s = 1.4, c = ss(16, 36, t) * (1 - ss(66, 84, t)), sc = Math.sin(t * .3) * 5 * c; pes(g, F, "azul", 66, y, s, 22); pes(g, F, "dRosa", 548, y + 104, s, 23);
    pes(g, F, "verde", 1016, y + 4, s, 24, { ht: -.05 * c, f: -.01, hL: [lerp(-94, -100, c) - 40 * Math.sin(c * Math.PI), lerp(0, -302 + sc, c)], bL: lerp(1, -1, ss(0, .5, c)) }); });
  g.restore();
  if (o.frente !== false && vis(.74) > 0) { g.save(); g.globalAlpha *= vis(.74); dof(g, 8, (g) => plane(g, cam, .74, (g) => { pes(g, F, "noite", 70, 1700, 2.2, 31); pes(g, F, "marrom", 1030, 1730, 2.2, 32); pes(g, F, "azul", 560, 1830, 2.1, 33); g.save(); g.globalCompositeOperation = "source-atop"; g.fillStyle = "rgba(32,12,42,.68)"; g.fillRect(-900, -900, 3000, 5000); g.restore(); }), vis(.74)); g.restore(); }
}
// quadro completo de A1 no tempo t (t=0 é a capa)
export function quadroA1(g, t, F = t, o = {}) {
  const cam = o.cam || enquadraA1(t, F), sol = o.sol ?? lerp(.35, 1, ss(8, 70, t)); sala(g, cam, F, { ...o, sol });
  beam(g, 1010, -260, lerp(600, 540, sol), 900, 120, 330, "#ffdf9e", .16 + .26 * sol); multidao(g, cam, F, o); C.motes(g, F + 4000, 16, "#ffe6b0", .35);
}
const A1 = (g, f, F) => quadroA1(g, f, F);

// =============== A2: o tempo volta e ela reaparece ===============
const TMP = C.canvas();
const revela = (g, k, fn) => { if (k <= 0) return; if (k >= 1) return fn(g); const q = TMP.getContext("2d"), m = g.getTransform(); q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = "source-over"; q.clearRect(0, 0, W, H); q.setTransform(m); fn(q); const { cx, cy } = PAR, u = lerp(-.35, 1, k), x0 = cx + 330, y0 = cy - 330, x1 = cx - 330, y1 = cy + 330, d = q.createLinearGradient(x0, y0, x1, y1); d.addColorStop(cl(u), "#000"); d.addColorStop(cl(u + .35), "rgba(0,0,0,0)"); q.globalCompositeOperation = "destination-in"; q.fillStyle = d; q.fillRect(-3000, -3000, 7000, 7000); q.globalCompositeOperation = "source-over"; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(TMP, 0, 0); g.restore(); };
function A2(g, f, F) {
  const t = 90 + f, cam = enquadraA1(t, F), noite = ss(14, 46, f), rev = ss(28, 60, f), por = pulse(4, 20, 26, 44, f);
  const abre = ss(54, 64, f), pisca = 1 - pulse(70, 73, 73, 77, f) * .0;
  const sun = 1 - ss(12, 36, f), sx = lerp(540, 170, ss(0, 36, f)), mx = lerp(1010, 560, ss(22, 66, f));
  sala(g, cam, F, { semSol: 1, naParede: (g) => {
    janela(g, sx + 10 * wob(F, 2) * sun, 560 + 60 * (1 - sun), 1.02, "#ffd99a", .44 * sun, lerp(-.10, -.34, ss(0, 36, f)));
    revela(g, rev, (g) => K.mona(g, PAR.cx, PAR.cy, PAR.h, { F, lid: lerp(.0, .8, abre) * pisca, look: keys(f, [[58, [.75, .35]], [70, [0, .05]]]), smile: keys(f, [[66, .25], [82, .75]]), brow: keys(f, [[56, 0], [64, .5], [80, .1]]) }));
    // a noite cai só na parede; o luar chega depois
    g.save(); g.globalCompositeOperation = "multiply"; g.globalAlpha = .72 * noite; g.fillStyle = "#5f6bb8"; g.fillRect(-1600, -1300, 4400, 4600); g.restore();
    glow(g, PAR.cx, PAR.cy - 20, 420, "#c8d4ff", .16 * ss(34, 66, f)); janela(g, mx, 545, 1.08, "#a9bcff", .25 * ss(22, 50, f), .10);
  } });
  tinta(g, "#ff9a5c", .34 * por); beam(g, 1010, -260, 540, 900, 120, 330, "#ffdf9e", .42 * sun); beam(g, 1080, -200, 520, 1300, 90, 420, "#a9bcff", .20 * ss(26, 56, f));
  multidao(g, cam, F, { t, a: 1 - ss(4, 26, f), mul: "#e6cdd2" });
  // fio dourado de luz percorre a borda da revelação
  { const a = pulse(28, 38, 50, 62, f), u = lerp(-.1, 1.1, rev); if (a > 0) plane(g, cam, PAR.d, (g) => { for (let i = 0; i < 26; i++) { const v = hs(i * 3) - .5, x = lerp(PAR.cx + 230, PAR.cx - 230, u) + v * 420, y = lerp(PAR.cy - 310, PAR.cy + 310, u) + v * 560; if (Math.abs(x - PAR.cx) < 235 && Math.abs(y - PAR.cy) < 315) glow(g, x + wob(F, i, 3) * 12, y - (f - 28) * .6, 10 + 22 * hs(i), "#ffe2a0", a * (.4 + .6 * hs(i + 40))); } }); }
  C.motes(g, F + 4000, 16, noite > .5 ? "#cfdcff" : "#ffe6b0", .4); flood(g, NOITE, ss(81, 88, f));
}

// =============== A3: a galeria de madrugada ===============
const balde = (g, x, y, s = 1, rot = 0) => { g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); line(g, [[-36, 48], [-26, 8], [0, 0], [26, 8], [36, 48]], 6); shape(g, [[-42, 46], [42, 46], [32, 124], [-32, 124]], { fill: "#8fa0b8", w: 9, sharp: 1, sh: [-12, 0] }); shape(g, oval(0, 46, 42, 11), { fill: "#5a7fa0", w: 7 }); shape(g, [[8, 38], [36, 40], [50, 50], [46, 82], [34, 92], [26, 74], [12, 60]], { fill: "#f3e6c8", w: 6 }); line(g, [[-38, 70], [38, 70]], 5, "rgba(23,19,28,.5)"); g.restore(); };
const esfregao = (g, x, y, rot, s = 1) => { g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); line(g, [[0, 120], [0, -190]], 15); line(g, [[0, 118], [0, -188]], 6, "#c98f56"); shape(g, [[-22, -186], [22, -186], [34, -230], [40, -286], [22, -300], [8, -288], [-6, -304], [-22, -290], [-40, -292], [-34, -230]], { fill: "#efe2c6", w: 8 }); for (const d of [-16, 0, 16]) line(g, [[d * .7, -200], [d * 1.3, -276]], 5, "rgba(90,60,70,.45)"); box(g, -24, -200, 48, 20, { fill: "#a8683f", w: 7 }); g.restore(); };
const quad = (g, P, fill, w = 0, col = BK) => { trace(g, P); if (fill) { g.fillStyle = fill; g.fill(); } if (w) { g.lineWidth = w; g.lineJoin = "round"; g.strokeStyle = col; g.stroke(); } };
function A3(g, f, F) {
  const br = breathe(F, 5), u = f / 150, cz = lerp(-60, 205, u * .55 + .45 * ss(0, 150, f)), cx = lerp(120, 6, ss(0, 150, f)), hy = 850 + br.y + lerp(-30, 6, ss(0, 150, f)), hx = 540 + br.x, FF = 900, near = cz + 150;
  const P = (x, y, z) => { const k = FF / (Math.max(z, near) - cz); return [hx + (x - cx) * k, hy + y * k, k]; };
  const Y0 = 300, YC = -560, XW = 600, XC = 420, BAY = 420, Z0 = 150, N = 8;
  g.fillStyle = "#151a3c"; g.fillRect(-50, -50, W + 100, H + 100);
  // o ladrão: caminho e luz
  const z = lerp(1270, 535, u), x = lerp(-455, 14, 1 - (1 - u) ** 1.9), ZB = [[2900, 0], [2250, 40], [1560, 60], [950, -130], [520, 20]], nuvem = .82 + .18 * wob(F, 3, .8);
  const luz = cl(ss(135, 50, Math.abs(z - 950)) + ss(150, 45, z - 520)), kz = P(x, 0, z)[2];
  // parede do fundo com arco e luar
  { const a = P(-XW, YC - 420, 3400), b = P(XW, Y0, 3400); g.fillStyle = "#39407a"; g.fillRect(a[0], a[1], b[0] - a[0], b[1] - a[1]); const d = P(0, Y0, 3390), k = d[2]; g.beginPath(); g.moveTo(d[0] - 190 * k, d[1]); g.lineTo(d[0] - 190 * k, d[1] - 520 * k); g.arc(d[0], d[1] - 520 * k, 190 * k, Math.PI, 0); g.lineTo(d[0] + 190 * k, d[1]); g.closePath(); g.fillStyle = "#c3d2ff"; g.fill(); g.lineWidth = 6; g.strokeStyle = "#20264f"; g.stroke(); glow(g, d[0], d[1] - 300 * k, 260, "#b9caff", .8); shape(g, [[-40, 0], [-34, -90], [-60, -190], [-40, -300], [-14, -330], [-26, -370], [0, -400], [26, -370], [14, -330], [44, -300], [70, -380], [84, -370], [60, -240], [36, -90], [42, 0]].map(([a, b]) => [d[0] + a * k, d[1] + b * k]), { fill: "#2a3164", w: 0 }); }
  const drawThief = (g) => {
    const [px, , k] = P(x, 0, z), s = k * .72, py = P(x, Y0, z)[1] - 166 * s, w = C.walk(f / 33 + .1), fr = lerp(.8, .16, ss(20, 125, f)), st = lerp(.72, .42, u), q = (t, dx) => [t[0] * st + dx, 150 + (t[1] - 150) * .8 + t[0] * .09 * (1 - fr)];
    const ol = keys(f, [[0, [.6, 0]], [84, [.3, .1]], [112, [.1, 0]], [126, [.9, -.1]], [150, [.95, -.1]]]);
    // sombra no chão
    dot(g, px + 26 * s, py + 164 * s, 120 * s, "rgba(8,8,34,.5)", 18 * s);
    lit(g, (g) => actor(g, K.CAST.ladrao, { x: px, y: py + w.bob * s, s, F, seed: 3, f: fr + .22 * ss(128, 146, f), lean: .02 + .012 * w.swing, ht: -.012 * w.swing + .02 * ss(124, 140, f), nod: .06, look: ol, ex: keys(f, [[0, EX.calm], [104, EX.calm], [136, { ...EX.sly, smile: .55, lid: .62 }]]), fL: q(w.fL, -24), fR: q(w.fR, 24), sway: -.3 * w.swing, key: .8, keyA: lerp(.26, .16, luz),
      hR: [100 + 7 * w.swing, 4 - w.bob * .5], bR: -1, propR: (g, a, b) => balde(g, a, b + 6, .8, .09 * Math.sin(f / 33 * TAU - .5)), hL: [-74 - 5 * w.swing, -52], bL: 1, propL: (g, a, b) => esfregao(g, a, b, -.34 + .018 * w.swing, .78) }),
      { mul: mixc([118, 126, 192], [240, 242, 255], luz), rim: "#d5e2ff", rx: 2 + 4 * s, ry: -3 - 3 * s });
  };
  const feixe = (g, zb, sx, i) => { const t1 = P(-110, -838, zb + 40), t2 = P(110, -838, zb + 40), b1 = P(sx - 130, Y0, zb), b2 = P(sx + 190, Y0, zb), a = (i === 4 ? .22 : .40) * nuvem; g.save(); g.globalCompositeOperation = "screen"; g.fillStyle = grad(g, t1[1], b1[1], [[0, `rgba(170,192,255,${a * 1.5})`], [.6, `rgba(150,176,255,${a})`], [1, `rgba(150,176,255,${a * .35})`]]); g.filter = `blur(${Math.round(2 + 5 * b1[2])}px)`; quad(g, [t1, t2, b2, b1], g.fillStyle); g.restore(); };
  const mancha = (g, zb, sx) => { g.save(); g.globalCompositeOperation = "screen"; g.filter = "blur(4px)"; for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { const a = sx - 130 + i * 110, z0 = zb - 105 + j * 110; if (z0 < near) continue; quad(g, [P(a + 14, Y0, z0), P(a + 104, Y0, z0), P(a + 104, Y0, z0 + 96), P(a + 14, Y0, z0 + 96)], `rgba(176,198,255,${.62 * nuvem})`); } g.restore(); };
  let posto = false;
  for (let i = N - 1; i >= -1; i--) { const z1 = Z0 + BAY * (i + 1), z0 = Math.max(near, Z0 + BAY * i); if (z1 <= near) continue;
    // piso de mármore em xadrez
    for (let r = 0; r < 3; r++) { const za = Z0 + BAY * i + r * 140, zb = za + 140; if (zb <= near) continue; for (let c = 0; c < 10; c++) { const xa = -XW + c * 120; quad(g, [P(xa, Y0, za), P(xa + 121, Y0, za), P(xa + 121, Y0, zb + 1), P(xa, Y0, zb + 1)], ((c + r + i * 3) & 1) ? "#3f4480" : "#7277b2"); } }
    for (const d of [-1, 1]) { // paredes
      quad(g, [P(d * XW, YC - 40, z0), P(d * XW, YC - 40, z1), P(d * XW, Y0, z1), P(d * XW, Y0, z0)], d < 0 ? "#7d3a5c" : "#5c2b50"); quad(g, [P(d * XW, 190, z0), P(d * XW, 190, z1), P(d * XW, Y0, z1), P(d * XW, Y0, z0)], "#3f2a4c"); quad(g, [P(d * XW, 176, z0), P(d * XW, 176, z1), P(d * XW, 196, z1), P(d * XW, 196, z0)], "#b98a5a");
      const a = Z0 + BAY * i + 90, b = a + 240, q = (y0, y1, m) => [P(d * (XW - 6), y0, a + m), P(d * (XW - 6), y0, b - m), P(d * (XW - 6), y1, b - m), P(d * (XW - 6), y1, a + m)]; if (a > near) { const kk = P(0, 0, a)[2]; quad(g, q(-330, 90, 0), "#c9973f", 5 * kk + 1); quad(g, q(-300, 60, 22), "#7a4f2a", 2 * kk + 1); quad(g, q(-290, 50, 30), ["#7fa0b4", "#b98f6a", "#6f8f78", "#8a7098"][(i + (d > 0 ? 2 : 0) + 8) % 4]); quad(g, [q(-290, 50, 30)[3], q(-60, 50, 30)[0], q(-110, 50, 30)[1], q(-290, 50, 30)[2]], "rgba(30,34,70,.5)"); } }
    // abóbada com claraboia
    const arc = (n, zz) => { const a = Math.PI * (1 - n / 14); return P(Math.cos(a) * (XC + 180), YC - Math.sin(a) * 300, zz); };
    for (let n = 0; n < 14; n++) { const glass = n >= 5 && n <= 8, A = [arc(n, z0), arc(n + 1, z0), arc(n + 1, z1), arc(n, z1)]; quad(g, A, glass ? "#8ea6ee" : n < 5 ? "#5d5a92" : "#484680", glass ? 0 : 1, "#484680"); if (glass) for (let m = 0; m <= 3; m++) { const zz = lerp(Z0 + BAY * i, z1, m / 3); if (zz > near) line(g, [arc(n, zz), arc(n + 1, zz)], 2 + 5 * arc(n, zz)[2], "#2a2f60"); } if (n >= 5 && n <= 9) line(g, [arc(n, z0), arc(n, z1)], 2 + 6 * arc(n, z1)[2], "#2a2f60"); }
    // cornija
    for (const d of [-1, 1]) quad(g, [P(d * (XC + 180), YC - 34, z0), P(d * (XC + 180), YC - 34, z1), P(d * (XC + 180), YC + 20, z1), P(d * (XC + 180), YC + 20, z0)], "#8d86b4");
    ZB.forEach(([zb, sx], j) => { if (zb >= Z0 + BAY * i && zb < z1) mancha(g, zb, sx); });
    ZB.forEach(([zb, sx], j) => { if (zb >= Z0 + BAY * i && zb < z1 && zb > z) feixe(g, zb, sx, j); });
    if (!posto && z >= Z0 + BAY * i) { posto = true; drawThief(g); }
    ZB.forEach(([zb, sx], j) => { if (zb >= Z0 + BAY * i && zb < z1 && zb <= z) feixe(g, zb, sx, j); });
    // arco transversal e colunas na boca do vão
    const zc = Z0 + BAY * i; if (zc > near + 40) { const k = P(0, 0, zc)[2], pts = [], pin = []; for (let n = 0; n <= 20; n++) { const a = Math.PI * (1 - n / 20); pts.push(P(Math.cos(a) * (XC + 60), YC - Math.sin(a) * 290, zc)); pin.push(P(Math.cos(a) * (XC - 10), YC - Math.sin(a) * 228, zc)); } quad(g, [...pts, ...pin.reverse()], "#8f8abc", 5 * k + 1);
      for (const d of [-1, 1]) { const c = P(d * (XC + 22), 0, zc), X = c[0], yy = (y) => hy + y * k, hw = 46 * k; dot(g, X + 40 * k, yy(Y0) + 4 * k, 110 * k, "rgba(10,10,40,.35)", 16 * k); g.beginPath(); g.moveTo(X - hw, yy(YC + 70)); g.quadraticCurveTo(X - hw * 1.12, yy(0), X - hw * 1.06, yy(Y0 - 60)); g.lineTo(X + hw * 1.06, yy(Y0 - 60)); g.quadraticCurveTo(X + hw * 1.12, yy(0), X + hw, yy(YC + 70)); g.closePath(); g.fillStyle = hgrad(g, X - hw, X + hw, d < 0 ? [[0, "#4b4680"], [.55, "#8f8cc0"], [.86, "#d9defa"], [1, "#a9aede"]] : [[0, "#c4cbf2"], [.2, "#9a98cc"], [.6, "#5b5690"], [1, "#38346a"]]); g.fill(); g.lineWidth = 6 * k + 1; g.strokeStyle = BK; g.stroke(); for (const e of [-.5, 0, .5]) line(g, [[X + e * hw, yy(YC + 80)], [X + e * hw * 1.1, yy(Y0 - 64)]], 3 * k, "rgba(30,24,80,.28)");
        box(g, X - hw * 1.25, yy(YC + 48), hw * 2.5, 26 * k, { fill: "#d2b06a", w: 5 * k + 1 }); box(g, X - hw * 1.6, yy(YC), hw * 3.2, 48 * k, { fill: "#a6a3d2", w: 6 * k + 1, r: 5 * k }); box(g, X - hw * 1.4, yy(Y0 - 60), hw * 2.8, 30 * k, { fill: "#a6a3d2", w: 5 * k + 1, r: 8 * k }); box(g, X - hw * 1.65, yy(Y0 - 32), hw * 3.3, 36 * k, { fill: "#77749f", w: 6 * k + 1 }); } }
    if (i > 0) flood(g, "#28347c", .10); // névoa azul que acumula com a distância
  }
  C.motes(g, F, 26, "#d5e2ff", .5);
  // primeiro plano: cordão de veludo desfocado que sai de quadro
  dof(g, 8, (g) => plane(g, { x: lerp(-40, 200, ss(0, 150, f)), z: lerp(0, .22, u), y: 0 }, .6, (g) => { for (const x of [-30, 1130]) { line(g, [[x, 2100], [x, 1530]], 40, "#17143a"); dot(g, x, 1500, 44, "#5a4a5c"); } line(g, [[-30, 1560], [250, 1730], [550, 1790], [850, 1730], [1130, 1560]], 46, "#3a1534"); }));
  tinta(g, [[0, "rgba(16,18,60,.42)"], [.24, "rgba(16,18,60,0)"], [.72, "rgba(16,18,60,0)"], [1, "rgba(16,18,60,.5)"]], 1, "source-over");
  flood(g, NOITE, 1 - ss(1, 9, f));
}

// =============== A4: o furto ===============
const ik2 = (S, T, a, b, bend) => { const dx = T[0] - S[0], dy = T[1] - S[1], d = Math.hypot(dx, dy) || 1, r = Math.min(d, (a + b) * .998), k = (a * a - b * b + r * r) / (2 * r), h = Math.sqrt(Math.max(0, a * a - k * k)) * bend; return [S[0] + dx / d * k - dy / d * h, S[1] + dy / d * k + dx / d * h]; };
// moldura vazia (mesmo desenho do K.mona, com o miolo vazado)
const moldura = (g, x, y, h, rot = 0) => { const k = h / 600, w = 408, X = -204, Y = -300; g.save(); g.translate(x, y); g.rotate(rot); g.scale(k, k); g.save(); g.beginPath(); g.rect(-600, -700, 1200, 1400); g.rect(X, Y, w, 600); g.clip("evenodd"); box(g, X - 58, Y - 58, w + 116, 716, { fill: "#d9a441", w: 13, r: 10 }); box(g, X - 40, Y - 40, w + 80, 680, { fill: "#f3cd72", w: 5, line: "#8a5a22", r: 6 }); box(g, X - 18, Y - 18, w + 36, 636, { fill: "#a86f2a", w: 6, line: "#6d4418" }); for (const a of [-1, 1]) for (const b of [-1, 1]) { shape(g, oval(a * (w / 2 + 42), b * 342, 30, 30, 10), { fill: "#f8dc8e", w: 8 }); dot(g, a * (w / 2 + 42), b * 342, 9, "#a86f2a"); } for (let i = -2; i <= 2; i++) for (const a of [-1, 1]) dot(g, a * (w / 2 + 40), i * 110, 8, "#c98a34"); g.restore(); box(g, X, Y, w, 600, { w: 11 }); g.restore(); };
function A4(g, f, F) {
  const br = breathe(F, 4), s = 1.8, PH = 330, wx = 782, wy = 590, Y = 1010;
  const gr = ss(34, 48, f), up = ss(52, 60, f), mv = ss(58, 84, f), sep = ss(90, 110, f), solta = ss(110, 116, f), pano = ss(114, 132, f), fim = ss(136, 149, f);
  const X = 392 + 30 * pulse(32, 48, 58, 84, f) + 8 * mv, cam = { x: br.x + keys(f, [[0, 40], [34, 50], [84, -90], [108, -40], [134, -66]]), y: br.y + keys(f, [[0, -130], [40, -120], [90, -60], [134, -70]]), z: keys(f, [[0, .07], [44, .11], [86, .17], [108, .13], [138, .19]]), r: br.r };
  const lua = keys(f, [[0, 760], [34, 740], [96, 470], [150, 400]]), la = .8 + .2 * wob(F, 6, .8);
  const zo = Math.exp(1.75 * fim ** 1.4); g.save(); if (fim > 0) { const e = ss(0, 1, fim); g.translate(lerp(404, 540, e), lerp(920, 960, e)); g.scale(zo, zo); g.translate(-404, -920); }
  // parede e piso
  plane(g, cam, 1.3, (g) => { K.parede(g, { y1: 1040 }); box(g, -1500, 96, 4100, 24, { fill: K.COR.ouro, w: 7 }); g.fillStyle = grad(g, 1230, 1900, [[0, "#a8764a"], [1, "#6d4636"]]); g.fillRect(-1500, 1228, 4100, 1700); line(g, [[-1500, 1230], [2600, 1230]], 9); for (let r = 0; r < 6; r++) { const y = 1262 + r * 30 + r * r * 14; line(g, [[-1500, y], [2600, y]], 4, "rgba(50,20,40,.35)"); for (let c = 0; c < 16; c++) { const xx = -900 + c * 210 + (r % 2) * 105; line(g, [[xx, y], [xx - (540 - xx) * .05, y + 44 + r * 28]], 4, "rgba(50,20,40,.3)"); } }
    for (const [x, y, w, h, t] of [[-10, 470, 200, 280, 1], [1130, 500, 240, 330, 2]]) { for (const d of [-1, 1]) line(g, [[x, 118], [x + d * w * .3, y - h / 2 - 24]], 5, "rgba(35,12,30,.75)"); K.quadro(g, x, y, w, h, t); }
    K.vazio(g, wx, wy, PH); });
  tinta(g, "#5a64ac", .86); plane(g, cam, 1.3, (g) => { janela(g, lua, 560, .98, "#a9bcff", .52 * la, .12); g.save(); g.translate(lua - 60, 1330); g.scale(1, .22); glow(g, 0, 0, 420, "#a9bcff", .5 * la); g.restore(); });
  beam(g, 1150, -200, lua, 1100, 80, 330, "#a9bcff", .26 * la);
  // posições do quadro (mundo) e da moldura
  const cx = lerp(wx, X, mv), cy = lerp(wy - 16 * up, Y - 55 * s, mv) + 84 * Math.sin(mv * Math.PI) + 3 * wob(F, 8) * mv, rot = -.05 * Math.sin(mv * Math.PI) + .012 * wob(F, 5) * mv;
  const mx = lerp(cx, 748, sep), my = lerp(cy, 1092, sep) - 50 * Math.sin(sep * Math.PI) * .6, mr = lerp(rot, .055, sep), hk = PH / 600, L = (x, y) => [(x - X) / s, (y - Y) / s];
  const resp = Math.sin(F * .07 + 3) * .5;
  // mãos (alvos no mundo)
  const rest = [-92, 6], pega = L(cx - (sep < 1 ? lerp(144, 112, ss(.1, .6, sep)) : 112), cy + lerp(150, 66, mv)), hL0 = mix(rest, pega, gr), hL = mix(hL0, [-82, 34], ss(116, 124, f));
  const pr0 = L(lerp(cx + 30, cx + 144, ss(.15, .8, mv)), cy + lerp(197, 66, ss(.15, .8, mv))), tk = ss(.3, .9, sep), topo = L(mx + lerp(144, -30, tk), my + lerp(66, -192, tk)), xe = lerp(lerp(66, 48, ss(109, 116, f)), -73, pano), edge = [xe + 4, -44 - 20 * Math.sin(pano * Math.PI)];
  const tap = Math.sin(cl((f - 133) / 9) * TAU - Math.PI / 2) * .5 + .5, hR = f < 90 ? mix([92, 6], pr0, ss(36, 50, f)) : f < 110 ? mix(pr0, topo, ss(90, 97, f)) : f < 131 ? mix(mix(topo, [60, -44], solta), edge, ss(112, 117, f)) : mix(edge, [6, -30 + 5 * tap], ss(131, 138, f));
  const olha = keys(f, [[0, [.95, 0]], [6, [.95, 0]], [11, [-.95, 0]], [19, [-.95, 0]], [24, [.2, .05]], [29, [.95, 0]], [62, [.95, .1]], [84, [.05, .95]], [92, [.2, .9]], [104, [.8, .85]], [113, [.1, .95]], [128, [0, .9]], [133, [-.9, 0]], [139, [-.9, 0]], [144, [.5, 0]]]);
  const ff = keys(f, [[0, .55], [8, .55], [17, .02], [23, .1], [32, .62], [62, .6], [84, .14], [108, .3], [118, .12], [132, .02], [150, .1]]);
  const ela = { look: keys(f, [[0, [-.8, .05]], [8, [-.95, .05]], [14, [-.95, .05]], [34, [-.95, -.05]], [62, [-.9, -.3]], [84, [-.1, -.95]], [112, [-.1, -.9]], [118, [.95, 0]]]), lid: keys(f, [[0, .7], [38, .72], [48, .95], [66, .85], [110, .85], [118, 1]]), brow: keys(f, [[36, 0], [48, .7], [70, .35], [112, .4], [119, 1.1]]), smile: keys(f, [[0, .45], [36, .5], [50, .15], [84, .4], [112, .3], [119, -.1]]), F };
  // moldura já no chão fica atrás dele
  const naMao = f < 112;
  plane(g, cam, 1, (g) => {
    dot(g, X + 20, 1284, 190, "rgba(10,8,36,.5)", 22); if (f >= 90) { g.save(); g.globalAlpha = sep; dot(g, 766, 1288, 170, "rgba(10,8,36,.5)", 16); g.restore(); }
    lit(g, (g) => { g.save(); esfregao(g, 118, 1130, -.13, 1.15); balde(g, 176, 1130, 1.22); g.restore(); if (!naMao) moldura(g, mx, my, PH, mr);
      actor(g, K.CAST.ladrao, { x: X, y: Y, s, F, seed: 2.49, front: 1, f: ff, lean: keys(f, [[30, 0], [48, .075], [60, .06], [84, -.02], [98, .035], [116, 0]]), ht: keys(f, [[0, .03], [15, -.03], [34, .04], [84, .0], [104, .05], [120, .02], [134, -.02]]), nod: keys(f, [[60, 0], [84, .6], [126, .5], [134, -.05]]), look: olha, noBlink: f > 60 && f < 130 ? 1 : 0, key: .8, keyA: .2, sway: .2 * wob(F, 2),
        ex: keys(f, [[0, EX.calm], [12, { ...EX.serious, lid: .8, browT: .2 }], [30, { ...EX.calm, smile: .3 }], [60, { ...EX.calm, lid: .85, browY: .3 }], [84, { ...EX.calm, smile: .45, lid: .8, browY: .2 }], [116, { ...EX.think, lid: .75 }], [134, { ...EX.sly, lid: .66 }]]),
        hL, hR, bL: lerp(1, .8, gr), bR: f < 131 ? lerp(-1, -.7, gr) : -.8,
        propL: (g) => { g.save(); g.scale(1 / s, 1 / s); g.translate(-X, -Y); if (pano < 1) K.mona(g, cx, cy, PH, { ...ela, moldura: false, rot }); if (naMao) moldura(g, mx, my, PH, mr); g.restore(); },
        propR: (g, a, b) => { if (f < 109) return; const o = Math.sin(pano * Math.PI) * 13, r = resp;
          shape(g, [[66, -139], [xe * .35 + 22, -124], [xe, -134], [xe - 4 + o, -90], [xe - 2 - o * .6, -44], [xe - 3 + o, 4], [xe, 42], [xe * .4 + 22, 47 + r], [70, 42], [74, -20], [73, -90]], { fill: K.CAST.ladrao.coat, w: lerp(2, 11, ss(109, 116, f)), sh: [-11, -8, "rgba(60,50,120,.24)"], inside: (g) => { for (const v of [.3, .62]) line(g, [[lerp(xe, 70, v), -126], [lerp(xe, 70, v) + o * .7, -50], [lerp(xe, 70, v), 44]], 5, `rgba(90,80,140,${.45 * Math.sin(pano * Math.PI)})`); const m = ss(.75, 1, pano); if (m > 0) { g.globalAlpha *= m; line(g, [[-60, -116], [-60, 28], [60, 28], [60, -112]], 5, "rgba(90,80,140,.42)", false); for (const [q, w, e, t] of [[-60, 28, -72, 40], [60, 28, 72, 40], [-60, -112, -72, -128]]) line(g, [[q, w], [e, t]], 5, "rgba(90,80,140,.42)"); for (const y of [-92, -50, -8]) dot(g, -58 + 116 * .1, y, 5.5, "#6d6688"); } } });
          const S = [50, -112], e = ik2(S, [a, b], 74, 74, f < 131 ? -.7 : -.8), an = Math.atan2(b - e[1], a - e[0]); line(g, [S, e, [a, b]], 31, BK); line(g, [S, e, [a - Math.cos(an) * 24, b - Math.sin(an) * 24]], 19, K.CAST.ladrao.coat); } });
    }, { mul: mixc([178, 186, 236], [236, 238, 255], ss(60, 130, f)), rim: "#cfdcff", rx: 5, ry: -5 });
    glow(g, cx, cy, 300, "#c8d4ff", .22 * (1 - pano));
  });
  C.motes(g, F, 16, "#cfdcff", .4);
  dof(g, 8, (g) => plane(g, cam, .6, (g) => { line(g, [[930, 2200], [930, 1420]], 44, "#17143a"); dot(g, 930, 1390, 46, "#5d4a5c"); line(g, [[930, 1440], [660, 1600], [350, 1650], [40, 1600], [-360, 1420]], 48, "#4a1a3a"); line(g, [[930, 1440], [1200, 1590], [1500, 1640]], 48, "#4a1a3a"); }));
  tinta(g, [[0, "rgba(16,18,60,.5)"], [.22, "rgba(16,18,60,0)"], [.75, "rgba(16,18,60,0)"], [1, "rgba(16,18,60,.45)"]], 1 - fim, "source-over"); g.restore();
  flood(g, AVENTAL, ss(141.5, 148, f));
}
export const shots = [{ a: 0, b: 90, draw: A1 }, { a: 90, b: 180, draw: A2 }, { a: 180, b: 330, draw: A3 }, { a: 330, b: 480, draw: A4 }];
