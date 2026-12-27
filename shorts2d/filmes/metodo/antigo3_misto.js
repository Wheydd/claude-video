// antigo3_misto.js: mesmo papel do antigo_misto.js para a geração do kit3d (Senna e túnel): céu, nuvens, mato, asfalto e terra de foto; gente e objetos desenhados.
import * as C from "../natal/cine.js"; import * as T0 from "../natal/kit3d.js"; import * as A from "./antigo_misto.js"; import * as D from "./gl4.js"; import { NT, alfaiate, atorV } from "./misto_kit.js";
await D.carrega(["asfalto"]); export const banho = A.banho; const { cl, lerp, hs } = C;
const FORA = new WeakSet(); let ULTF = 0;
// céu real; a cena passa a ser "de fora" e os chãos dela viram foto
const CLARO = (pal) => pal.map(([t, c]) => [t, c]);
export function ceu3(g, M, F, o = {}) { const { pal = T0.POR, sol = null, na = .75, chao = "#5a3f78", estrelas = 0 } = o; FORA.add(M); ULTF = F; DX = 0; const h = A.ceu(g, M, F, { pal: CLARO(pal), sol: sol === null ? undefined : sol, solAlt: 30, solR: 95, na: Math.max(na, .85), estr: estrelas }), y = T0.longe(M, M.az, 0)[1]; const L = M.hora; g.fillStyle = C.grad(g, y, y + 260, [[0, MESC(L.nev[0] === "#" ? L.nev : "#e0c0a0", chao)], [1, chao]]); g.fillRect(-300, y, 1700, 2600); return h; }
const rgb = (c) => { const m = c[0] === "#" ? (c.length === 4 ? [...c.slice(1)].map((k) => parseInt(k + k, 16)) : [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16))) : c.match(/[\d.]+/g).map(Number); return m; };
const MED = { grama: [.305, .469, .215], trilha: [.744, .61, .431], asfalto: [.215, .21, .224] };
let DX = 0; export const anda = (d) => { DX = d; }; // metros que o chão já correu (pista)
let CV; // chão de foto recortado no polígono pedido, na cor pedida
const fotoChao = (g, M, P, cor, mat, tufos) => { const L = M.hora || A.luzDe(T0.POR), Q = []; CV ||= C.canvas(1440, 2560); const h = CV.getContext("2d"); h.setTransform(1, 0, 0, 1, 0, 0); h.fillStyle = cor; h.fillRect(0, 0, 1440, 2560); h.setTransform(4 / 3, 0, 0, 4 / 3, 0, 0); const c = rgb(cor), y = P[0][1], TM = mat === "grama" ? 2.4 : 2.8, e = M.eye, f = M.b.F, a = MED[mat];
  NT.chao(Q, { k: "a3" + mat + y, a: 90, b: 90, tam: TM, y, mat, bump: mat === "grama" ? 1 : .55, mancha: DX ? 0 : mat === "asfalto" ? .1 : .22, m: DX ? [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -(((DX % TM) + TM) % TM), 0, 0, 1] : undefined, tinta: c.map((v, i) => (mat === "asfalto" ? [.66, .74, .98][i] : 1) * cl(Math.pow(v / 255, mat === "grama" ? 1.2 : 1.9) / a[i] * (mat === "asfalto" ? 1.35 : 1.1), .03, 3)) });
  NT.luzes(h, M, ULTF, Q, L, { foco: [e[0] + f[0] * 9, 0, e[2] + f[2] * 9], raio: 14, perto: .05, n0: 60, n1: 400 }); g.save(); g.beginPath(); M.b && 0; M.face({ ...FALSO(g) }, P, "#000", 0); g.clip(); g.drawImage(CV, 0, 0, 1080, 1920); g.restore(); };
// contexto falso: M.face traça o polígono (com o recorte de perto dela) e nós só aproveitamos o caminho
const FALSO = (g) => ({ beginPath: () => g.beginPath(), moveTo: (...a) => g.moveTo(...a), lineTo: (...a) => g.lineTo(...a), closePath: () => g.closePath(), fill() { }, stroke() { }, save() { }, restore() { }, bezierCurveTo: (...a) => g.bezierCurveTo(...a), quadraticCurveTo: (...a) => g.quadraticCurveTo(...a) });
export const chao3 = (g, M, P, c0, c1, w = 0) => { const deitado = P.every((p) => Math.abs(p[1] - P[0][1]) < .001), [r, v, b] = rgb(c0), verde = v > r && v > b, terra = r > v && v > b && r - b > 50;
  if (!deitado || !M.b || (!FORA.has(M) && !terra) || P[0][1] > .1) return T0.chao3(g, M, P, c0, c1, w);
  if (verde) fotoChao(g, M, P, MESC(c0, c1), "grama"); else if (terra) { const m = rgb(MESC(c0, c1)), l = (m[0] + m[1] + m[2]) / 3; fotoChao(g, M, P, "#" + m.map((q) => Math.round(lerp(q, l * 1.05, .42)).toString(16).padStart(2, "0")).join(""), "trilha"); } else { const m = rgb(MESC(c0, c1)), l = (m[0] + m[1] + m[2]) / 3; fotoChao(g, M, P, "#" + m.map((q, i) => Math.round(cl(lerp(q, l * [1.04, .97, .99][i], .72), 0, 255)).toString(16).padStart(2, "0")).join(""), "asfalto"); }
  if (w) M.face(g, P, "rgba(0,0,0,0)", w); };
const MESC = (a, b) => { const A1 = rgb(a), B = rgb(b); return "#" + A1.map((v, i) => Math.round((v + B[i]) / 2).toString(16).padStart(2, "0")).join(""); };
export const pessoa = (M, K, ...r) => T0.pessoa(M, alfaiate(K), ...r);
export const T3 = { ...T0, ceu3, chao3, pessoa }, CA = { ...C, actor: atorV(C.actor) };
// árvore real num ponto da tela (pé em x,y; altura h em pixels)
export const arv = (g, F, x, y, h, seed = 0) => { g.save(); g.translate(x, y); A.arvF(g, F, hs(seed + 4) > .5 ? "arv0" : "arv1", h, { seed, filtro: "saturate(1.05) brightness(.92)" }); g.restore(); };
