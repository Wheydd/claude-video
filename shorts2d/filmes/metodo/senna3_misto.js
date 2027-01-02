// GERADO por motor/aux/antigo3_misto.py (não editar à mão). Original: senna3.js
import { marca } from "./kit.js"; import { CA as C } from "./antigo3_misto.js"; const { W, H, SC, PW, PH, canvas } = C; const cv = canvas(PW, PH), g = cv.getContext("2d"); document.body.appendChild(cv);
import { emendas } from "../natal/kit3d.js"; const EM = [[112, "#ffd9a0", 6, 8], [192, "#141a3c", 5, 7], [306, "#7a1c24", 5, 6], [414, "#ffcf9a", 5, 7], [470, "#1c1838", 5, 7], [682, "#3aa060", 7, 9], [846, "#fff0dc", 4, 6], [895, "#2c2440", 4, 5], [946, "#5a4a78", 4, 5], [1002, "#46507a", 5, 6], [1083, "#c9d6f2", 5, 7], [1235, "#46507a", 6, 8], [1319, "#ffcf9a", 6, 8], [1380, "#ffcf9a", 6, 8]];
const SHOTS = []; for (const m of ["a", "b"]) try { SHOTS.push(...(await import(`./senna3_m_${m}.js`)).shots); } catch (e) { console.log("[senna3] ERR cena", m, e.message, e.stack); }
export const N = 1620;
const reset = () => { g.setTransform(SC, 0, 0, SC, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
const vin = (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.36)"); g.fillStyle = q; g.fillRect(0, 0, W, H); };
export function draw(F) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); const s = SHOTS.find((s) => F >= s.a && F < s.b); if (s) { g.save(); s.draw(g, F - s.a, F, s.b - s.a); g.restore(); } reset(); emendas(g, F, EM); reset(); vin(g); marca(g); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
