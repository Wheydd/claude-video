// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: torre2k/filme.js
// filme.js: Torre Eiffel 2K com narração. MAPA encaixa cada cena no tempo da voz: [T0, T1, cena, [[T, quadro da cena], ...]]
import * as C from "./cine_misto.js"; import { marca } from "./kit.js"; import { varre } from "./torre2k_m_a.js"; import { CENAS } from "./torre2k_m_n.js"; const { W, H, canvas, cl, ss } = C; const cv = canvas(), g = cv.getContext("2d"); document.body.appendChild(cv);
const V = []; for (const m of ["a", "b", "c", "d"]) V.push(...(await import(`./torre2k_m_${m}.js`)).shots);
export const N = 1680; const vel = (T0, T1, a, b) => [T0, T1, null, [[T0, a], [T1, b]]];
const MAPA = [vel(0, 62, 0, 96), vel(62, 107, 96, 168), [107, 264, "N2"], [264, 370, null, [[264, 168], [276, 184], [370, 300]]], vel(370, 457, 300, 390), [457, 549, "N3"], vel(549, 651, 390, 520), [651, 700, null, [[651, 540], [668, 560], [700, 640]]],
  [700, 772, "N1", [[700, 24], [772, 176]]], [772, 862, null, [[772, 640], [838, 729], [862, 760]]], [862, 957, "N4"], vel(957, 1028, 760, 850), [1028, 1078, "N5"], vel(1078, 1178, 850, 985), vel(1178, 1312, 985, 1095), vel(1312, 1391, 1095, 1170), vel(1391, 1480, 1170, 1290),
  [1480, 1611, null, [[1480, 1290], [1552, 1326], [1572, 1346], [1580, 1354], [1597, 1370], [1611, 1386]]], vel(1611, 1680, 1430, 1500)];
// emendas: cor que toma a tela dos dois lados (o som casa com elas). [T, cor, quadros antes, depois]
const EM = [[457, "#d43f4b", 0, 9], [549, "#d43f4b", 8, 0], [700, "#ffdf9a", 0, 9], [772, "#ffdf9a", 8, 0], [862, "#120d1c", 0, 9], [957, "#120d1c", 8, 0], [1028, "#8f9bb0", 0, 9], [1078, "#8f9bb0", 8, 0], [1611, "#f3e6c8", 7, 8]];
const sm = (K, T) => { let i = 0; while (i < K.length - 2 && T >= K[i + 1][0]) i++; const [a, b] = [K[i], K[i + 1]], s = (k) => (K[k + 1][1] - K[k][1]) / (K[k + 1][0] - K[k][0]), m = (k) => k <= 0 ? s(0) : k >= K.length - 1 ? s(K.length - 2) : 2 / (1 / s(k - 1) + 1 / s(k)), h = b[0] - a[0], u = (T - a[0]) / h, u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * a[1] + (u3 - 2 * u2 + u) * h * m(i) + (3 * u2 - 2 * u3) * b[1] + (u3 - u2) * h * m(i + 1); };
const vg = C.cached("vg", W, H, (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.42)"); g.fillStyle = q; g.fillRect(0, 0, W, H); });
const reset = () => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
export function draw(T) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); const m = MAPA.find((m) => T >= m[0] && T < m[1]); g.save();
  if (m[2]) CENAS[m[2]](g, m[3] ? sm(m[3], T) : T - m[0], T, m[2] === "N1" ? 210 : m[1] - m[0]); else { const F = Math.max(m[3][0][1], Math.min(m[3][m[3].length - 1][1] - .01, sm(m[3], T))), s = V.find((s) => F >= s.a && F < s.b); s.draw(g, F - s.a, F, s.b - s.a); } g.restore();
  // a página de jornal varre a tela: sai para a torre velha e volta para o café
  reset(); if (T >= 107 && T < 117) varre(g, 168 + (T - 107)); if (T >= 253 && T < 264) varre(g, 157 + (T - 253));
  for (const [t, c, a, d] of EM) { const k = T < t ? (a ? cl(1 - (t - 1 - T) / a) : 0) : (d ? cl(1 - (T - t) / d) : 0); if (k > 0 && T >= t - a && T < t + d) { reset(); g.globalAlpha = k ** 1.4; g.fillStyle = c; g.fillRect(0, 0, W, H); } }
  reset(); g.drawImage(vg, 0, 0); marca(g); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
