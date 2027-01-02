import * as C from "./cine.js"; const { W, H, SC, PW, PH, canvas } = C; const cv = canvas(PW, PH), g = cv.getContext("2d"); document.body.appendChild(cv);
const SHOTS = []; for (const m of ["a", "b"]) try { SHOTS.push(...(await import(`./senna_${m}.js`)).shots); } catch (e) { console.log("[senna] ERR cena", m, e.message, e.stack); }
export const N = 1620;
const reset = () => { g.setTransform(SC, 0, 0, SC, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
const vin = (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.36)"); g.fillStyle = q; g.fillRect(0, 0, W, H); };
export function draw(F) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); const s = SHOTS.find((s) => F >= s.a && F < s.b); if (s) { g.save(); s.draw(g, F - s.a, F, s.b - s.a); g.restore(); } reset(); vin(g); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
