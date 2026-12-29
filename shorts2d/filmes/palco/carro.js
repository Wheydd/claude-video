// carro.js: calhambeque conversível dos anos 1920 (frente = +x, chão = 0). Lataria curva, para-lamas, faróis e volante de verdade.
import * as P from "./palco.js"; import { lustro, ripa } from "./pecas_sol.js";
const { T, TAU, mat, poe, caixa, cil, gira } = P, PI = Math.PI;
const forma = (P0) => { const s = new T.Shape(); s.moveTo(...P0[0]); for (const q of P0.slice(1)) q.length === 2 ? s.lineTo(...q) : s.quadraticCurveTo(...q); s.closePath(); return s; };
const extr = (G, s, d, z, m, b = .03) => { const g = new T.ExtrudeGeometry(s, { depth: d, bevelEnabled: b > 0, bevelSize: b, bevelThickness: b, bevelSegments: 4, curveSegments: 18 }); return poe(G, g, m, [0, 0, z - d / 2]); };
const barra = (G, a, b, r, m) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), o = cil(G, r, r, A.distanceTo(B), m, A.clone().add(B).multiplyScalar(.5).toArray(), undefined, 12); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), B.sub(A).normalize()); return o; };
export const calhambeque = (S) => {
  const G = new T.Group(), tq = lustro("#18b8b4", "#04403c", 60), esc = lustro("#0e6c80", "#042838", 60), cr = mat("#fff0d0"), ou = lustro("#ffc848", "#5c3400", 80), pt = mat("#2c2440"), couro = mat("#b85a38"), pano = mat("#f0d8a8"), r = [];
  const lado = forma([[-1.52, .50], [-1.72, .52, -1.70, .84], [-1.66, 1.16, -1.30, 1.18], [-.98, 1.20], [-.80, 1.18, -.74, 1.02], [-.66, .93, -.40, .93], [-.10, .93, .02, 1.04], [.14, 1.16, .34, 1.16], [1.20, 1.09], [1.40, 1.06, 1.40, .90], [1.40, .50]]);
  for (const z of [-.52, .52]) extr(G, lado, .05, z, tq);
  extr(G, forma([[.20, .52], [.20, 1.14], [.26, 1.22, .40, 1.22], [1.22, 1.15], [1.38, 1.12, 1.38, .94], [1.38, .52]]), .86, 0, tq, .05); // capô
  extr(G, forma([[-1.50, .52], [-1.68, .60, -1.66, .84], [-1.62, 1.20, -1.28, 1.23], [-1.0, 1.24], [-.86, 1.20, -.86, 1.0], [-.86, .52]]), .86, 0, tq, .05); // traseira
  caixa(G, 1.3, .06, .95, pt, [-.3, .58, 0]); extr(G, forma([[-.92, .70], [-.96, 1.36], [-.90, 1.46, -.80, 1.42], [-.70, .90], [-.24, .88], [-.22, .72]]), .78, 0, couro, .04); // banco
  for (const z of [-.585, .585]) { const s = Math.sign(z); caixa(G, 2.86, .035, .02, cr, [-.12, .80, z + s * .008]); for (const x of [-.70, .06]) caixa(G, .018, .40, .012, pt, [x, .73, z + s * .01]); caixa(G, .16, .035, .04, ou, [-.58, .88, z + s * .03]); for (let i = 0; i < 5; i++) caixa(G, .022, .20, .014, esc, [.52 + i * .13, .97, z + s * .008], { r: [0, 0, -.15] }); }
  // para-lamas, estribo e rodas
  for (const s of [-1, 1]) { const z = s * .76; for (const x of [-1.12, 1.12]) { const a = new T.Shape(); a.absarc(x, .43, .58, -.05, PI + .05, false); a.absarc(x, .43, .50, PI + .05, -.05, true); extr(G, a, .30, z, esc, .025); }
    caixa(G, 1.16, .07, .30, esc, [0, .40, z]); caixa(G, 1.0, .02, .26, cr, [0, .445, z]);
    for (const x of [-1.12, 1.12]) { const w = new T.Group(); poe(w, new T.TorusGeometry(.345, .085, 16, 40), pt); for (const d of [-1, 1]) poe(w, new T.TorusGeometry(.315, .035, 10, 40), cr, [0, 0, d * .055]); for (let i = 0; i < 6; i++) caixa(w, .60, .04, .04, ou, [0, 0, 0], { r: [0, 0, i * PI / 6] }); cil(w, .095, .095, .16, ou, [0, 0, 0], [PI / 2, 0, 0], 20); cil(w, .05, .05, .19, tq, [0, 0, 0], [PI / 2, 0, 0], 16); w.position.set(x, .43, z); G.add(w); r.push(w); } }
  // grade, faróis, para-choque
  extr(G, forma([[1.42, .56], [1.42, 1.10], [1.42, 1.20, 1.47, 1.20], [1.54, 1.20, 1.54, 1.10], [1.54, .56]]), .62, 0, ou, .03); caixa(G, .03, .50, .52, pt, [1.575, .87, 0]); for (let i = 0; i < 6; i++) caixa(G, .03, .48, .025, ou, [1.595, .87, -.21 + i * .084]);
  poe(G, new T.SphereGeometry(.055, 16, 12), ou, [1.48, 1.28, 0]);
  for (const z of [-.46, .46]) { gira(G, [[0, -.20], [.08, -.18], [.15, -.06], [.17, .06], [.19, .07], [.19, .10], [.15, .10]], ou, [1.52, 1.04, z], [0, 0, -PI / 2]); cil(G, .155, .155, .02, new T.MeshBasicMaterial({ color: "#fff8c8" }), [1.615, 1.04, z], [0, 0, PI / 2], 24); barra(G, [1.48, .66, z], [1.48, .92, z], .03, ou); }
  barra(G, [1.80, .52, -.72], [1.80, .52, .72], .045, ou); for (const z of [-.3, .3]) barra(G, [1.4, .52, z], [1.8, .52, z], .03, ou);
  // para-brisa inclinado, capota dobrada, estepe
  const b = [.30, 1.18], t = [.12, 1.84]; for (const z of [-.47, .47]) barra(G, [...b, z], [...t, z], .028, ou); barra(G, [...t, -.47], [...t, .47], .028, ou); barra(G, [...b, -.47], [...b, .47], .028, ou);
  { const g = P.efeito(G, new T.PlaneGeometry(.94, .68), new T.MeshBasicMaterial({ color: "#d8f8ff", transparent: true, opacity: .32, side: T.DoubleSide, depthWrite: false }), [.21, 1.51, 0], [0, PI / 2, 0]); g.rotation.order = "ZYX"; g.rotation.set(0, PI / 2, .266); }
extr(G, forma([[-1.60, 1.12], [-1.66, 1.30, -1.48, 1.34], [-1.10, 1.46], [-.92, 1.48, -.92, 1.36], [-.96, 1.18]]), .92, 0, pano, .05); for (const q of [0, .10]) extr(G, forma([[-1.52 + q, 1.20], [-1.02, 1.32 - q], [-1.02, 1.345 - q], [-1.52 + q, 1.225]]), 1.05, 0, couro, 0); for (const z of [-.28, .28]) extr(G, forma([[-1.64, 1.14], [-1.70, 1.34, -1.48, 1.38], [-1.10, 1.50], [-.88, 1.53, -.88, 1.36], [-.94, 1.2]]), .07, z, couro, .03);
  { const e = new T.Group(); poe(e, new T.TorusGeometry(.27, .075, 14, 34), pt); poe(e, new T.TorusGeometry(.235, .03, 10, 34), cr, [0, 0, .05]); cil(e, .20, .20, .05, tq, [0, 0, 0], [PI / 2, 0, 0], 26); cil(e, .07, .07, .09, ou, [0, 0, 0], [PI / 2, 0, 0], 16); e.rotation.y = -PI / 2; e.position.set(-1.80, .92, 0); G.add(e); }
  barra(G, [-1.9, .40, .34], [-1.3, .42, .34], .035, ou);
  // volante: aro de verdade; as mãos do motorista seguram nele
  const vo = new T.Group(), aro = new T.Group(); poe(aro, new T.TorusGeometry(.20, .026, 12, 34), pt); for (let i = 0; i < 3; i++) caixa(aro, .025, .19, .02, ou, [Math.sin(i * TAU / 3) * .095, Math.cos(i * TAU / 3) * .095, 0], { r: [0, 0, -i * TAU / 3] }); cil(aro, .045, .045, .05, ou, [0, 0, 0], [PI / 2, 0, 0], 16); vo.add(aro); vo.position.set(-.05, 1.17, -.10); vo.rotation.set(-.30, .95, 0); barra(G, [-.05, 1.17, -.10], [.28, .98, -.10], .025, pt); G.add(vo);
  // cachecol ao vento
  const ca = new T.PlaneGeometry(.62, .15, 14, 1), cm = P.efeito(G, ca, new T.MeshBasicMaterial({ color: "#ff4a3c", side: T.DoubleSide }), [0, 0, 0]);
  const vento = (F, k, x, y, z) => { const p = ca.attributes.position; for (let i = 0; i < p.count; i++) { const u = (i % 15) / 14; p.setXYZ(i, -u * .62, (i < 15 ? .07 : -.07) * (1 - .15 * u) + .075 * u * Math.sin(F * .75 - u * 5) - .22 * u * (1 - k), .05 * u * Math.sin(F * .6 - u * 4)); } p.needsUpdate = true; cm.position.set(x, y, z); };
  S.add(G); return { G, r, aro, vento, vol: (a) => vo.localToWorld(new T.Vector3(Math.cos(a) * .20, Math.sin(a) * .20, 0)).toArray() };
};
