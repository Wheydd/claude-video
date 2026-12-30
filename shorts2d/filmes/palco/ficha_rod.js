import * as P from "./palco.js"; import * as A from "./ator_rod.js"; import * as B from "./gente.js";
const c = P.tela(1920, 1240), g = c.getContext("2d"); g.fillStyle = "#6f86a8"; g.fillRect(0, 0, 1920, 1240);
const L = [[{ olho: "aro", boca: "sorri", sob: [.2, 0] }, { rf: -.5, olha: [-.8, .3], ht: .06 }], [{ olho: "serio", boca: "torta", sob: [0, .7, .3] }, { rf: -.3, olha: [.7, .2], ht: .12, v: .5 }], [{ olho: "malandro", boca: "risinho", sob: [0, 0] }, { rf: -.4 }], [{ olho: "feliz", boca: "risinho", sob: [.6, 0] }, { rf: -.2, ht: -.08 }],
 [{ olho: "fecha", boca: "cerra", sob: [-.2, 1.2] }, { rf: .1, mL: [-118, 110], mR: [118, 110], maosFrente: 1 }], [{ olho: "aro", boca: "oh", sob: [.5, -.2] }, { rf: -.2, v: -1, vy: 1, amassa: -1 }], [{ olho: "pisca", boca: "mini", sob: [0, .4] }, { rf: .3 }], [{ olho: "fecha", boca: "risinho", sob: [.5, 0] }, { rf: .2, ht: .15, z: 1 }]];
L.forEach(([cara, a], i) => { g.save(); g.translate(240 + (i % 4) * 480, 260 + (i >> 2) * 620); A.ator2(g, a.z ? A.ZE : A.ANA, { cara, mL: [-60, 190], mR: [60, 190], filete: .8, ...a }); g.restore(); });
window.frameJpeg = () => c.toDataURL("image/jpeg", .93); window.done = true;
