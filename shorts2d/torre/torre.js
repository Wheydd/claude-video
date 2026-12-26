import * as C from "./cine.js"; const { W, H, canvas } = C; const cv = canvas(), g = cv.getContext("2d"); document.body.appendChild(cv);
const SHOTS = []; for (const m of ["a", "b", "c", "d"]) try { SHOTS.push(...(await import(`./torre_${m}.js`)).shots); } catch (e) { console.log("[torre] sem cena", m, e.message); }
export const N = 1500; const vg = C.cached("vg", W, H, (g) => { const q = g.createRadialGradient(W / 2, H * .47, H * .3, W / 2, H * .5, H * .66); q.addColorStop(0, "rgba(20,8,40,0)"); q.addColorStop(1, "rgba(20,8,40,.42)"); g.fillStyle = q; g.fillRect(0, 0, W, H); });
const reset = () => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.filter = "none"; };
export function draw(F) { reset(); g.fillStyle = "#17131c"; g.fillRect(0, 0, W, H); const s = SHOTS.find((s) => F >= s.a && F < s.b); if (s) { g.save(); s.draw(g, F - s.a, F, s.b - s.a); g.restore(); } reset(); g.drawImage(vg, 0, 0); }
window.renderAt = draw; window.frameJpeg = (f) => { draw(f); return cv.toDataURL("image/jpeg", .95); };
const ff = new FontFace("Archivo Black", "url(./ArchivoBlack.ttf)"); ff.load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => window.done = true);
