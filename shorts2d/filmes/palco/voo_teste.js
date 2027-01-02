import { filme } from "./base.js"; import { S1, CAM } from "./voo.js";
filme({ N: 600, SEG: [], VOZ: null, TOM: [[0, S1], [300, (f, F) => S1(f, F, { prim: 1, limpo: 1, frente: () => false, cam: (f, V) => { const L = CAM(f, V); return { ...L, olho: [.6, 1.9, 7], mira: [0, .6, -8], fov: 62 }; } })]] });
