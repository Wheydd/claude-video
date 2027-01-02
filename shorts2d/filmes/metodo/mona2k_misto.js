// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: mona2k/filme.js
// filme.js: "O roubo que criou a Mona Lisa" em 2K com narração. Mesmas cenas de mona_a/b/c, com o tempo de cada uma encaixado na voz (como na Torre 2K).
// cine.js daqui é o da Torre 2K: a escala 2K mora dentro da canvas, então as cenas antigas (com setTransform) funcionam sem mudança.
import { marca } from "./kit.js"; import * as C from "./cine_misto.js"; const { W, H, canvas, cl } = C; const cv = canvas(), g = cv.getContext("2d"); document.body.appendChild(cv);
const V = []; for (const m of ["a", "b", "c"]) V.push(...(await import(`./mona2k_m_${m}.js`)).shots);
export const N = 1478;
// [T0, T1, [[quadro novo, quadro da cena antiga], ...]]
const MAPA = [[0, 209, [[0, 0], [105, 75], [140, 105], [180, 146], [209, 180]]], [209, 401, [[209, 180], [401, 330]]], [401, 560, [[401, 345], [415, 376], [455, 425], [515, 444], [545, 466], [560, 480]]],
  [560, 650, [[560, 480.2], [574, 495], [606, 532], [650, 625]]], [650, 784, [[650, 662], [690, 695], [725, 722], [744, 741], [768, 764], [784, 780]]], [784, 868, [[784, 780], [868, 896]]],
  [868, 1131, [[868, 902], [930, 985], [962, 1010], [985, 1040], [1010, 1056], [1040, 1076], [1072, 1135], [1131, 1200]]], [1131, 1237, [[1131, 1201], [1172, 1258], [1208, 1286], [1237, 1320]]],
  [1237, 1478, [[1237, 1320], [1340, 1400], [1395, 1418], [1415, 1432], [1440, 1462], [1478, 1500]]]];
// emendas de cor onde o filme antigo tinha corte seco: [T, cor, quadros antes, depois]
const EM = [[401, "#141a3c", 8, 9], [650, "#12142a", 7, 8], [868, "#f0d49a", 7, 9]];
const sm = (K, T) => { let i = 0; while (i < K.length - 2 && T >= K[i + 1][0]) i++; const [a, b] = [K[i], K[i + 1]], s = (k) => (K[k + 1][1] - K[k][1]) / (K[k + 1][0] - K[k][0]), m = (k) => k <= 0 ? s(0) : k >= K.length - 1 ? s(K.length - 2) : 2 / (1 / s(k - 1) + 1 / s(k)), h = b[0] - a[0], u = (T - a[0]) / h, u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * a[1] + (u3 - 2 * u2 + u) * h * m(i) + (3 * u2 - 2 * u3) * b[1] + (u3 - u2) * h * m(i + 1); };
const vg = C.cached("vg", W, H, (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.42)"); g.fillStyle = q; g.fillRect(0, 0, W, H); });
const reset = () => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
export const quadro = (T) => { const m = MAPA.find((m) => T >= m[0] && T < m[1]), K = m[2]; return Math.max(K[0][1], Math.min(K[K.length - 1][1] - .01, sm(K, T))); };
export function draw(T) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); const F = T === N - 1 ? 1499 : quadro(T), s = V.find((s) => F >= s.a && F < s.b); g.save(); s.draw(g, F - s.a, F, s.b - s.a); g.restore();
  for (const [t, c, a, d] of EM) if (T >= t - a && T < t + d) { const k = T < t ? cl(1 - (t - 1 - T) / a) : cl(1 - (T - t) / d); reset(); g.globalAlpha = k ** 1.4; g.fillStyle = c; g.fillRect(0, 0, W, H); }
  reset(); g.drawImage(vg, 0, 0); marca(g); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
