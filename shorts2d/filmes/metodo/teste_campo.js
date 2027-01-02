import * as C from "../natal/cine.js"; import * as D from "./gl4.js"; import * as T from "./kit.js"; import * as O from "../oriente/ori.js"; import * as Q from "./campo.js"; import * as V3 from "./viking3.js";
const { mv, mul, ry } = D; await Q.carrega(["marmore", "telhar", "pedraj", "arv0", "arv1", "cipr"]);
const cam = (c, F) => O.cam({ cy: 960, ...c }, F, 0), L = Q.DIA;
const A = [
 (g, F) => { const M = cam({ az: .3, el: .16, r: 6, y: 1, z: 0 }, F), P = []; Q.ceu(g, M, F, L); Q.chao(P); Q.tufos(P); Q.arvore(P, M, "arv0", -4, -9, 7); Q.arvore(P, M, "arv1", 5, -14, 8); Q.arvore(P, M, "cipr", 1.5, -16, 8); V3.caixao(P, mv(0, 0, 0), { tampa: mul(mv(1.2, .2, 0), D.rz(-1)) }); Q.luzes(g, M, F, P, L); },
 (g, F) => { const M = cam({ az: .5, el: .10, r: 17, y: 2.6, z: 0 }, F), P = []; Q.ceu(g, M, F, L); Q.mar(P); V3.barco(P, mul(mv(0, 0, 0), ry(.9)), F); V3.morro(P, M, mv(-20, 0, -260)); V3.cidade(P, mv(-20, 24, -260)); Q.luzes(g, M, F, P, L, { onda: .5 }); },
 (g, F) => { const M = cam({ az: .0, el: .06, r: 90, y: 24, z: 40 }, F), P = []; Q.ceu(g, M, F, L); Q.mar(P); V3.morro(P, M, mv(0, 0, 0)); V3.cidade(P, mv(0, 24, 0)); Q.luzes(g, M, F, P, L, { onda: .5, raio: 60, foco: [0, 24, 0] }); },
 (g, F) => { const M = cam({ az: .2, el: -.12, r: 9, y: 3.4, z: 1 }, F), P = []; Q.ceu(g, M, F, L); Q.chao(P); Q.tufos(P, { k: "m", z0: -4, z1: 8, livre: (x, z) => Math.abs(x) > 2 && z > -3.4 }); V3.muralha(P, { z: -4, abre: .3 }); Q.luzes(g, M, F, P, L); },
 (g, F) => { const M = cam({ az: .06, el: .08, r: 8, y: 2.4, z: 0 }, F), P = []; Q.ceu(g, M, F, L); V3.rua(P); V3.bandeiras(P, F, [[-4, 5, 4, 5.3, -3], [-4, 5.6, 4, 5.2, -8]]); Q.luzes(g, M, F, P, L, { foco: [0, 1, -6], raio: 18 }); },
 (g, F) => { const M = cam({ az: .5, el: .34, r: 8, y: 1, z: 0 }, F), P = []; Q.ceu(g, M, F, L); Q.mar(P, { y: -58 }); V3.morro(P, M, mv(0, -58, 0)); V3.cidade(P, mv(5.4, -34, -2.5)); V3.terraco(P); Q.luzes(g, M, F, P, L, { onda: .5 }); },
 (g, F) => { const M = cam({ az: .0, el: -.12, r: 9, y: 1.4, z: 0 }, F), P = []; Q.ceu(g, M, F, L); V3.sino(P, .4); Q.luzes(g, M, F, P, L); }];
T.hub(A.length * 10, A.map((f, i) => [i * 10, i * 10 + 10, (g, q, F) => f(g, F)]), [], { bloom: .2 });
