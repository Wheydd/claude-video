// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: voo2k/filme.js
// filme.js: "O homem que pulou e sumiu" em 2K com narração. Mesmas cenas de voo_a/b/c, com o tempo de cada uma encaixado na voz (como na Torre 2K).
// cine.js daqui é o da Torre 2K: a escala 2K mora dentro da canvas, então as cenas antigas (com setTransform) funcionam sem mudança.
import * as C from "./cine_misto.js"; const { W, H, canvas, cl } = C; const cv = canvas(), g = cv.getContext("2d"); document.body.appendChild(cv);
const V = []; for (const m of ["a", "b", "c"]) V.push(...(await import(`./voo2k_m_${m}.js`)).shots);
import { POUSO } from "./voo2k_m_n.js"; import { marca } from "./kit.js"; const P0 = 643, P1 = 753; // pouso em 3D: a câmera entra no avião
export const N = 1470;
// [T0, T1, [[quadro novo, quadro da cena antiga], ...]]
const MAPA = [[0, 163, [[0, 0], [90, 98], [163, 180]]], [163, 360, [[163, 180], [360, 330]]], [360, 524, [[360, 330], [396, 363], [449, 391], [482, 420], [496, 436], [524, 480]]], [524, 645, [[524, 481], [578, 570], [618, 596], [645, 630]]],
  [645, 803, [[645, 630], [690, 662], [744, 697], [753, 713], [803, 780]]], [803, 1000, [[803, 780], [845, 806], [905, 878], [958, 917], [1000, 990]]], [1000, 1116, [[1000, 990], [1116, 1110]]],
  [1116, 1293, [[1116, 1110], [1208, 1185], [1240, 1222], [1293, 1290]]], [1293, 1358, [[1293, 1301], [1323, 1338], [1337, 1354], [1358, 1376]]], [1358, 1470, [[1358, 1411], [1412, 1455], [1470, 1500]]]];
// emendas de luz onde o filme antigo tinha corte seco: [T, cor, quadros antes, depois]
const EM = [[360, "#ffd9a0", 7, 9], [1293, "#ffe3a0", 8, 9], [1358, "#17131c", 8, 9]];
const sm = (K, T) => { let i = 0; while (i < K.length - 2 && T >= K[i + 1][0]) i++; const [a, b] = [K[i], K[i + 1]], s = (k) => (K[k + 1][1] - K[k][1]) / (K[k + 1][0] - K[k][0]), m = (k) => k <= 0 ? s(0) : k >= K.length - 1 ? s(K.length - 2) : 2 / (1 / s(k - 1) + 1 / s(k)), h = b[0] - a[0], u = (T - a[0]) / h, u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * a[1] + (u3 - 2 * u2 + u) * h * m(i) + (3 * u2 - 2 * u3) * b[1] + (u3 - u2) * h * m(i + 1); };
const vg = C.cached("vg", W, H, (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.42)"); g.fillStyle = q; g.fillRect(0, 0, W, H); });
const reset = () => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
export const quadro = (T) => { const m = MAPA.find((m) => T >= m[0] && T < m[1]), K = m[2]; return Math.max(K[0][1], Math.min(K[K.length - 1][1] - .01, sm(K, T))); };
export function draw(T) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); if (T >= P0 && T < P1) { g.save(); POUSO(g, T - 645, T); g.restore(); reset(); const k = Math.max(cl(1 - (T - P0) / 6), cl(1 - (P1 - 1 - T) / 7)); if (k) { g.globalAlpha = k; g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); } reset(); g.drawImage(vg, 0, 0); marca(g); return; }
  const F = T === N - 1 ? 1499 : quadro(T), s = V.find((s) => F >= s.a && F < s.b); g.save(); s.draw(g, F - s.a, F, s.b - s.a); g.restore();
  for (const [t, c, a, d] of EM) if (T >= t - a && T < t + d) { const k = T < t ? cl(1 - (t - 1 - T) / a) : cl(1 - (T - t) / d); reset(); g.globalAlpha = k ** 1.4; g.fillStyle = c; g.fillRect(0, 0, W, H); }
  reset(); g.drawImage(vg, 0, 0); marca(g); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
