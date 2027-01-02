// amostra: cenas aprovadas da Torre em 2K + a cena nova da esposa
import * as C from "./cine.js"; const { W, H, canvas } = C; const cv = canvas(), g = cv.getContext("2d"); document.body.appendChild(cv);
const L = async (m) => (await import(`./torre_${m}.js`)).shots, V = [...await L("a"), ...await L("b"), ...await L("c")], NV = await L("n");
const MAPA = [[0, 168, 0, V], [168, 288, 520, V], [288, 408, 640, V], [408, 618, 0, NV]];
const vg = C.cached("vg", W, H, (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.42)"); g.fillStyle = q; g.fillRect(0, 0, W, H); });
const reset = () => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
export function draw(T) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); const m = MAPA.find((m) => T >= m[0] && T < m[1]); if (m) { const F = T - m[0] + m[2], s = m[3].find((s) => F >= s.a && F < s.b); if (s) { g.save(); s.draw(g, F - s.a, F, s.b - s.a); g.restore(); } } reset(); g.drawImage(vg, 0, 0); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
