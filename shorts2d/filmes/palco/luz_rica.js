// luz_rica.js: LUZ RICA de baixo custo (prova pedida pelo dono, 31/12/2026). Usa `L.lux` de palco.js. Regra dele: só entra o que quase não pesa no tempo do quadro.
import * as P from "./palco.js"; import { amb2 } from "./fina.js"; import { HORA } from "./estilo.js"; import { bafoT } from "./materia.js";
export const LUX = new URLSearchParams(location.search).get("lux");
// sol baixo e de lado (nunca atrás da câmera: achata tudo), ambiente azul mais fraco, metal refletindo céu e sol
export const MANHA = { ...HORA.dia, c: [1, .86, .62], i: 5.8, a: [.46, .62, 1], b: [.66, .60, .36], h: 1.25, e: .9 };
export const ceuMetal = (v) => { if (!v.envR) { v.envR = 1; amb2(v.S, [[0, "#2f6cc4"], [.55, "#8cc0ec"], [1, "#fff0d4"]], ["#9c9468", "#4c5c38"], [.62, .30], "#fff0cc"); } };
export const luxDia = (sol, o = {}) => ({ sol, reb: 1, ar: [.46, .68, 1], quente: [1, .80, .46], d0: 34, d1: 150, kar: .42, alto: 40, nuv: .55, raio: 0, ...o });
// fumaça macia no lugar das flores com contorno: troca o desenho de v.im.fumo uma vez por cena
export const fumoMacio = (v) => { if (v.macio) return; v.macio = 1; const f = v.im.fumo; v.im.fumo = (p, r, a, cr, rot = 0) => { const o = f(p, r * 1.28, a, cr, Math.sin(rot * 7) * .5), m = bafoT[o.id % 3]; if (o.material.map !== m) { o.material.map = m; o.material.needsUpdate = true; } return o; }; };
// sol com sombra em área larga (árvore e cerca ganham sombra no chão)
export const sombraLarga = (S, a = 24) => S.traverse((o) => { if (o.isDirectionalLight && o.castShadow) { const c = o.shadow.camera; Object.assign(c, { left: -a, right: a, top: a, bottom: -a }); c.updateProjectionMatrix(); } });
// coluna de fumaça da locomotiva: nasce colada na boca da chaminé, sobe, engorda e fica para trás; miolo claro, barriga lilás
export const coluna = (v, F, [x, y, z], n = 90, vx = -.27) => { for (let k = n - 1; k >= 0; k--) { const t = (F % 2) + k * 2, id = Math.floor(F / 2) - k, h = (q) => P.hs(id * 7 + q), g = 1 - Math.exp(-t * .055), b = id & 1; v.im.fumo([x + vx * t + (h(1) - .5) * .9 * g, y + 2.7 * g + t * .012 + (b ? -.35 : .30) * g * (1 + t * .01) + (h(2) - .5) * .5 * g, z + (h(3) - .5) * (.1 + t * .012)], (.44 + .9 * g + .45 * h(5) * g) * (1 - P.ss(110, 190, t)), .97, b ? ["#c4bce0", "#d0c4e0"][id >> 1 & 1] : ["#fff6e6", "#ffeeda"][id >> 1 & 1], h(4) * 6); } };
