// mundo.js: perspectiva real para cenas 2.5D. Tudo tem lugar (x,y,z) em metros; a câmera gira em volta e os objetos mostram outra face.
// uso: const M = mundo(C, { az, el, r, alvo:[x,y,z], fov }); M.add(prof, fn) ordena por distância; M.flush(g) pinta de trás para a frente.
export function mundo(C, { az = 0, el = .1, r = 4, alvo = [0, 1, 0], fov = 1500, cx = 540, cy = 860, rol = 0 }) {
  const { trace, BK } = C, ce = Math.cos(el), se = Math.sin(el), ca = Math.cos(az), sa = Math.sin(az), eye = [alvo[0] + r * ce * sa, alvo[1] + r * se, alvo[2] + r * ce * ca];
  const R = [ca, 0, -sa], F = [-ce * sa, -se, -ce * ca], U = [-se * sa, ce, -se * ca], dt = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cam3 = (p) => { const q = [p[0] - eye[0], p[1] - eye[1], p[2] - eye[2]]; return [dt(q, R), dt(q, U), dt(q, F)]; }, tela = (q) => { const k = fov / q[2], x = q[0] * k, y = -q[1] * k, c = Math.cos(rol), s = Math.sin(rol); return [cx + x * c - y * s, cy + x * s + y * c, q[2], k]; };
  const P = (p) => { const q = cam3(p); q[2] = Math.max(.05, q[2]); return tela(q); };
  const poli = (pts) => { const Q = pts.map(cam3), o = [], n = .08; Q.forEach((a, i) => { const b = Q[(i + 1) % Q.length]; if (a[2] >= n) o.push(a); if ((a[2] >= n) !== (b[2] >= n)) { const t = (n - a[2]) / (b[2] - a[2]); o.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, n]); } }); return o.map(tela); };
  const L = [], M = { eye, P, az, fov, b: { R, U, F, cx, cy, rol }, limpa: () => { L.length = 0; }, add: (p, fn) => L.push([typeof p === "number" ? p : cam3(p)[2], fn]), flush: (g) => { L.sort((a, b) => b[0] - a[0]); for (const [d, fn] of L) fn(g, d); } };
  M.face = (g, pts, fill, w = 7, col = BK) => { const Q = poli(pts); if (Q.length < 3) return Q; trace(g, Q); if (fill) { g.fillStyle = fill; g.fill(); } if (w) { g.lineJoin = "round"; g.lineWidth = w; g.strokeStyle = col; g.stroke(); } return Q; };
  M.traco = (g, a, b, w, col) => { const Q = poli([a, b, b]); if (Q.length < 2) return; g.lineCap = "round"; g.lineWidth = w; g.strokeStyle = col; g.beginPath(); g.moveTo(Q[0][0], Q[0][1]); g.lineTo(Q[1][0], Q[1][1]); g.stroke(); };
  // caixa sólida: c = [topo, frente(+z), trás(-z), direita(+x), esquerda(-x)]
  M.caixa = (g, x, y, z, a, h, p, c, w = 8) => { const x0 = x - a / 2, x1 = x + a / 2, z0 = z - p / 2, z1 = z + p / 2, y1 = y + h; if (eye[2] > z1) M.face(g, [[x0, y, z1], [x1, y, z1], [x1, y1, z1], [x0, y1, z1]], c[1], w); if (eye[2] < z0) M.face(g, [[x0, y, z0], [x1, y, z0], [x1, y1, z0], [x0, y1, z0]], c[2], w); if (eye[0] > x1) M.face(g, [[x1, y, z0], [x1, y, z1], [x1, y1, z1], [x1, y1, z0]], c[3], w); if (eye[0] < x0) M.face(g, [[x0, y, z0], [x0, y, z1], [x0, y1, z1], [x0, y1, z0]], c[4], w); if (eye[1] > y1) M.face(g, [[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], c[0], w); };
  // desenha dentro de um plano do mundo: O = origem, ux/uy = vetores de 1 unidade (px de desenho = esc metros). Boa para papel, placa e quadro.
  M.plano = (g, O, ux, uy, esc, fn) => { const o = P(O), a = P(O.map((v, i) => v + ux[i] * .01)), b = P(O.map((v, i) => v + uy[i] * .01)), k = esc / .01; g.save(); g.transform((a[0] - o[0]) * k, (a[1] - o[1]) * k, (b[0] - o[0]) * k, (b[1] - o[1]) * k, o[0], o[1]); fn(g); g.restore(); };
  // personagem em pé: olha = direção do corpo (rad, 0 = +z). Devolve { x, y, s, f, costas } para o actor
  M.gente = (x, z, olha, alt = 1.7) => { const p = P([x, 0, z]), s = p[3] * alt / 482, d = Math.atan2(eye[0] - x, eye[2] - z), v = olha - d; return { x: p[0], y: p[1] - 150 * s, s, f: Math.max(-1, Math.min(1, Math.sin(v) * 1.15)), costas: Math.cos(v) < -.2 }; };
  // torre em miniatura com base em O e altura alt (m)
  M.torre = (O, alt) => { const u = alt / 10, q = P([O[0], O[1] + 4 * u, O[2]]), dx = eye[0] - O[0], dz = eye[2] - O[2]; return { yaw: -Math.atan2(dx, dz), dist: Math.hypot(dx, dz) / u, h: (eye[1] - O[1]) / u, ty: 4, fov, cx: q[0], cy: q[1] }; };
  return M; }
