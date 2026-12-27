// GERADO por motor/aux/antigo3_misto.py (não editar à mão). Original: tunel3.js
import { marca } from "./kit.js"; import { CA as C } from "./antigo3_misto.js"; const { W, H, SC, PW, PH, canvas } = C; const cv = canvas(PW, PH), g = cv.getContext("2d"); document.body.appendChild(cv);
import { emendas } from "../natal/kit3d.js"; const EM = [[124, "#ffd9a0", 6, 8], [304, "#f6c2a0", 5, 7], [388, "#ffb8a0", 4, 5], [408, "#ffd9a0", 4, 5], [564, "#2a1420", 5, 7], [1008, "#ffcf8a", 5, 7], [1310, "#2a1c50", 5, 7], [460, "#4a2622", 6, 8], [680, "#120d2c", 7, 9], [804, "#120d2c", 6, 8], [908, "#ffcf8a", 6, 8], [1120, "#120d2c", 6, 8], [1240, "#d43f4b", 5, 7], [1428, "#ffd9a0", 6, 8]];
const SHOTS = []; for (const m of ["a", "b"]) try { SHOTS.push(...(await import(`./tunel3_m_${m}.js`)).shots); } catch (e) { console.log("[tunel3] ERR cena", m, e.message, e.stack); }
export const N = 1560;
const reset = () => { g.setTransform(SC, 0, 0, SC, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
const vin = (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.42)"); g.fillStyle = q; g.fillRect(0, 0, W, H); };
export function draw(F) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); const s = SHOTS.find((s) => F >= s.a && F < s.b); if (s) { g.save(); s.draw(g, F - s.a, F, s.b - s.a); g.restore(); } reset(); emendas(g, F, EM); reset(); vin(g); marca(g); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
