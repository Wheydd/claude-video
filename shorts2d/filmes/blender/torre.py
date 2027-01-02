# torre.py: CENÁRIO MODELADO E ILUMINADO NO BLENDER, uma vez só. Saída: ../palco/torre.bin (malhas + luz assada por vértice) e torre_fis.bin (física, um lote por quadro).
# uso: <venv com bpy>/bin/python torre.py [amostras=64]. Coordenadas aqui já são as do motor: x direita, y cima, z para a câmera.
import bpy, sys, json, math, time, numpy as np
R0 = np.random.default_rng(7); AM = int(sys.argv[1]) if len(sys.argv) > 1 else 64; OUT = __file__.rsplit("/", 2)[0] + "/palco/"
MAL = {}  # material -> listas
def poe(k, p, n, uv, cor, tri):
    m = MAL.setdefault(k, [[], [], [], [], [], 0]); m[0].append(p); m[1].append(n); m[2].append(uv); m[3].append(np.broadcast_to(cor, p.shape).copy() if np.ndim(cor) == 1 else cor); m[4].append(tri + m[5]); m[5] += len(p)
def rot(rx=0, ry=0, rz=0):
    a, b, c = np.cos([rx, ry, rz]); d, e, f = np.sin([rx, ry, rz]); return np.array([[c, -f, 0], [f, c, 0], [0, 0, 1]]) @ np.array([[b, 0, e], [0, 1, 0], [-e, 0, b]]) @ np.array([[1, 0, 0], [0, a, -d], [0, d, a]])
def onda(p, s, f=1.0):  # ruído barato e contínuo
    q = p * f; return (np.sin(q[:, 0] * 5.1 + s) * np.sin(q[:, 1] * 6.3 + s * 1.7) + np.sin(q[:, 1] * 11.7 + q[:, 2] * 7.9 + s * 2.3) * .5 + np.sin(q[:, 0] * 17.3 + q[:, 2] * 13.1 + s * 3.1) * np.sin(q[:, 1] * 15.1 + s) * .4) / 1.9
# caixa de quina gasta: malha por face, cantos arredondados, superfície irregular
def caixa(k, c, d, cor, r=.02, M=None, irr=0., passo=.16, faces="xXyYzZ", uve=1., veio=None):
    h = np.array(d) / 2; r = min(r, h.min() * .8); s = R0.random() * 50
    def eixo(a): n = max(1, int(round((2 * h[a] - 2 * r) / passo))); return np.concatenate([[-h[a], -h[a] + r * .4], np.linspace(-h[a] + r, h[a] - r, n + 1), [h[a] - r * .4, h[a]]])
    for f in faces:
        a = "xyz".index(f.lower()); sg = -1 if f.islower() else 1; u, v = [(1, 2), (2, 0), (0, 1)][a]; U, V = np.meshgrid(eixo(u), eixo(v), indexing="ij"); p = np.zeros((U.size, 3)); p[:, u] = U.ravel(); p[:, v] = V.ravel(); p[:, a] = sg * h[a]
        q = np.clip(p, -h + r, h - r); n = p - q; n /= np.linalg.norm(n, axis=1)[:, None]; w = q + n * r
        if irr: w = w + n * (onda(w + s, s) * irr)[:, None]
        e = veio if veio is not None else int(np.argmax(d)); o = [x for x in range(3) if x != a]; lo = e if e in o else o[0]; cu = [x for x in o if x != lo][0]; uv = np.stack([w[:, cu] * uve + s, w[:, lo] * uve + s * .37], 1)
        nu, nv = U.shape; i = np.arange(nu * nv).reshape(nu, nv); A, B, C, D = i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel(); t = np.concatenate([np.stack([A, B, C], 1), np.stack([A, C, D], 1)]); t = t if sg > 0 else t[:, ::-1]
        if M is not None: w, n = w @ M.T, n @ M.T
        poe(k, w + np.array(c), n, uv, np.array(cor), t)
def torno(k, c, P, cor, M=None, n=20, uve=1.):  # perfil (raio, altura) girado no eixo y
    P = np.array(P, float); a = np.linspace(0, 2 * math.pi, n + 1); T = np.gradient(P, axis=0); N = np.stack([T[:, 1], -T[:, 0]], 1); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    A, J = np.meshgrid(a, np.arange(len(P)), indexing="ij"); A, J = A.ravel(), J.ravel(); p = np.stack([P[J, 0] * np.cos(A), P[J, 1], P[J, 0] * np.sin(A)], 1); m = np.stack([N[J, 0] * np.cos(A), N[J, 1], N[J, 0] * np.sin(A)], 1); uv = np.stack([A * .3, L[J] * uve], 1)
    i = np.arange(len(p)).reshape(n + 1, len(P)); q = [i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel()]; t = np.concatenate([np.stack([q[0], q[2], q[1]], 1), np.stack([q[0], q[3], q[2]], 1)])
    if M is not None: p, m = p @ M.T, m @ M.T
    poe(k, p + np.array(c), m, uv, np.array(cor), t)
def rosca(k, c, R, r, cor, n=64, m=10, ach=1.):  # aro no plano xy
    A, B = np.meshgrid(np.linspace(0, 2 * math.pi, n + 1), np.linspace(0, 2 * math.pi, m + 1), indexing="ij"); A, B = A.ravel(), B.ravel(); nn = np.stack([np.cos(B) * np.cos(A), np.cos(B) * np.sin(A), np.sin(B)], 1); p = np.stack([(R + r * np.cos(B)) * np.cos(A), (R + r * np.cos(B)) * np.sin(A), r * ach * np.sin(B)], 1)
    i = np.arange(len(p)).reshape(n + 1, m + 1); q = [i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel()]; poe(k, p + np.array(c), nn, np.stack([A * R, B * r], 1), np.array(cor), np.concatenate([np.stack([q[0], q[1], q[2]], 1), np.stack([q[0], q[2], q[3]], 1)]))
def tom(c, k=.14, v=.03): c = np.array(c) * (1 + (R0.random() - .5) * 2 * k); return np.clip(c + (R0.random(3) - .5) * v, 0, 1)
g = lambda s: R0.normal(0, s)
# ---------- arquitetura ----------
CX, CY, CR = 0., 3.05, 1.72; ZB = -4.; XP, TOPO = 7.4, 6.2; JAN = [-4.6, 4.6]
PED = [(.66, .56, .50), (.58, .50, .48), (.70, .58, .46), (.52, .47, .50), (.62, .50, .42)]
def pedra(): return tom(PED[R0.integers(len(PED))], .12, .04)
def parede(eixoX, pos, a0, a1, virado, corta, nome):
    y = 0.; nl = 0
    while y < TOPO:
        nl += 1; h = R0.choice([.30, .36, .42]); x = a0 - (.3 if nl % 2 else 0) - R0.random() * .1
        while x < a1:
            w0 = w = R0.uniform(.42, .86); cy = y + h / 2; T = [(x, x + w)]
            for a, b in corta(cy): T = [q for i, j in T for q in ((i, min(j, a)), (max(i, b), j)) if q[1] - q[0] > .07]
            for i, j in T:
                cx = (i + j) / 2; w = j - i
                fundo = pos + g(.018); d = (w - .022, h - .022, .5) if eixoX else (.5, h - .022, w - .022); c = (cx, cy, fundo - .25 * virado) if eixoX else (fundo - .25 * virado, cy, cx)
                caixa(nome(cx), c, d, pedra(), r=.035, M=rot(g(.006), g(.006), g(.008)), irr=.012, passo=.19, faces=("Z" if virado > 0 else "z") + "xXyY" if eixoX else ("X" if virado > 0 else "x") + "yYzZ")
            x += w0
        y += h
def jan(cy):
    L = [(q - .70, q + .70) for q in JAN if 1.45 < cy < 4.2]; d = (CR + .42) ** 2 - (cy - CY) ** 2
    if d > 0: L.append((CX - d ** .5, CX + d ** .5))
    return L
parede(True, ZB, -XP, XP, 1, jan, lambda x: "pedra_f" + str(int((x + 8) // 5.4)))
for s in (-1, 1): parede(False, s * XP, ZB, 5.5, -s, lambda y: [], lambda z: "pedra_" + "ed"[s > 0])
caixa("pedra", (-XP - .3, 3, 0), (.1, 7, 12), (.2, .17, .16)); caixa("pedra", (XP + .3, 3, 0), (.1, 7, 12), (.2, .17, .16))
# arco de pedra do relógio
n = 26
for i in range(n): a = (i + .5) / n * 2 * math.pi; caixa("pedra", (CX + math.cos(a) * (CR + .27), CY + math.sin(a) * (CR + .27), ZB - .18 + g(.01)), (.56, 2 * math.pi * (CR + .27) / n - .015, .62), pedra() * 1.08, r=.03, M=rot(0, 0, a + g(.01)), irr=.008, passo=.19)
for q in JAN:
    for y0, y1 in [(1.5 + i * .44, 1.5 + (i + 1) * .44) for i in range(6)]:
        for s in (-1, 1): caixa("pedra", (q + s * .60, (y0 + y1) / 2, ZB - .18), (.30, .42, .62), pedra() * 1.06, r=.03, irr=.008, passo=.19)
    caixa("pedra", (q, 1.40, ZB - .1), (1.6, .22, .80), pedra() * 1.1, r=.03, irr=.008); caixa("mad", (q, 4.24, ZB - .12), (1.75, .26, .70), (.40, .24, .14), r=.03, irr=.008)
    for x in (-.2, .2): caixa("ferro", (q + x, 2.8, ZB - .25), (.035, 2.7, .035), (.12, .10, .11), r=.008)
    for y in (2.1, 2.8, 3.5): caixa("ferro", (q, y, ZB - .25), (.95, .035, .035), (.12, .10, .11), r=.008)
# mostrador vazado: aros, raios, marcas das horas
FE = (.13, .11, .12); Z = ZB - .16
rosca("ferro", (CX, CY, Z), CR - .02, .075, FE, 72); rosca("ferro", (CX, CY, Z), CR * .70, .04, FE, 64); rosca("ferro", (CX, CY, Z), CR * .22, .05, FE, 40)
for i in range(12):
    a = i * math.pi / 6; M = rot(0, 0, a); rr = CR * .85; L = .36 if i % 3 else .44; caixa("ferro", (CX + math.cos(a) * rr, CY + math.sin(a) * rr, Z), (L, .15 if i % 3 == 0 else .085, .06), FE, r=.012, M=M); rr = CR * .46; caixa("ferro", (CX + math.cos(a) * rr, CY + math.sin(a) * rr, Z), (CR * .5, .032, .04), FE, r=.008, M=M)
for i in range(60): a = i * math.pi / 30; rr = CR * .965; caixa("ferro", (CX + math.cos(a) * rr, CY + math.sin(a) * rr, Z), (.09, .018, .04), FE, r=.004, M=rot(0, 0, a), passo=1)
# piso: tábuas largas, emendadas, com folga e prego
x = -XP
while x < XP:
    w = R0.uniform(.24, .34); kp = "mad_p" + str(int((x + 8) // 4)); z = ZB - .2 - R0.random() * 1.5
    while z < 5.6:
        L = R0.uniform(1.6, 3.0); c = tom((.66, .43, .26), .22, .03); caixa(kp, (x + w / 2, -.05 + g(.005), z + L / 2), (w - .014, .10, L - .012), c, r=.012, M=rot(g(.002), 0, g(.008)), irr=.003, passo=.24, faces="YxXzZ", veio=2)
        for zz in (z + .07, z + L - .07):
            for dx in (-.28, .28): torno("ferro", (x + w / 2 + dx * w, .002, zz), [(.0001, .006), (.008, .005), (.012, 0)], (.16, .13, .13), n=8)
        z += L
    x += w
caixa("pedra", (0, -.4, 1), (16, .1, 12), (.03, .02, .03), faces="Y")
# vigas, mãos-francesas e forro
MA = (.52, .32, .19)
for z in (-3.5, -1.2, 1.3, 3.8):
    caixa("mad", (0, 5.35, z), (15, .38, .32), tom(MA, .1), r=.03, irr=.012, passo=.2)
    for s in (-1, 1): caixa("mad", (s * 6.95, 2.7, z), (.34, 5.4, .34), tom(MA, .12), r=.03, irr=.012, passo=.2); caixa("mad", (s * 6.25, 4.65, z), (.22, 1.75, .22), tom(MA, .12), r=.02, M=rot(0, 0, -s * .8), irr=.008); caixa("pedra", (s * 6.95, .12, z), (.52, .26, .52), pedra(), r=.04, irr=.01)
for x in np.arange(-6.6, 7, 1.32): caixa("mad", (x, 5.66, .8), (.17, .22, 10), tom(MA, .14), r=.02, irr=.008, passo=.25)
for x in np.arange(-7.4, 7.5, .36): caixa("mad", (x, 5.84, .8), (.35, .05, 10), tom((.30, .18, .11), .2), r=.008, passo=.4, faces="yxX")
# chapa atrás da parede e do forro: tapa as frestas entre pedras e tábuas
def chapa():
    q = .1; xs = np.arange(-7.6, 7.6, q); ys = np.arange(-.4, 6.4, q); p, t = [], []
    for x in xs:
        for y in ys:
            a, b = x + q / 2, y + q / 2
            if math.hypot(a - CX, b - CY) < CR + .16 or any(abs(a - j) < .50 and 1.45 < b < 4.16 for j in JAN): continue
            k = len(p); p += [(x, y, ZB - .22), (x + q, y, ZB - .22), (x + q, y + q, ZB - .22), (x, y + q, ZB - .22)]; t += [(k, k + 1, k + 2), (k, k + 2, k + 3)]
    k = len(p); p += [(-9, 5.9, -6), (9, 5.9, -6), (9, 5.9, 7), (-9, 5.9, 7)]; t += [(k, k + 1, k + 2), (k, k + 2, k + 3)]
    p = np.array(p, float); n = np.tile([0, 0, 1.], (len(p), 1)); n[-4:] = (0, -1, 0); poe("pedra_chapa", p, n, p[:, :2], np.array((.10, .08, .09)), np.array(t))
chapa()
# trem de engrenagens: eixos e mancais presos à parede da esquerda (as rodas giram no motor)
BR = (.72, .48, .18)
for x, y, z0, z1 in [(-5.2, 2.35, -3.9, .62), (-3.38, 3.62, -3.9, -.55), (-6.35, 4.05, -3.9, -.2), (3.2, 4.35, -3.9, -1.0), (2.35, 3.55, -3.9, -1.9)]:
    torno("ferro", (x, y, (z0 + z1) / 2), [(.001, -(z1 - z0) / 2), (.07, -(z1 - z0) / 2), (.07, (z1 - z0) / 2), (.001, (z1 - z0) / 2)], (.22, .20, .22), M=rot(math.pi / 2), n=18)
for x, y, z in [(-5.2, 2.35, -1.2)]:
    caixa("mad", (x, 1.15, z), (.30, 2.3, .30), tom(MA), r=.03, irr=.01); caixa("ferro", (x, 2.35, z), (.42, .30, .36), (.20, .18, .2), r=.04)
# bancada com ferramentas, baldes, potes, livros: canto esquerdo e fundo
def banca(x, z, w=1.7):
    for i in range(3): caixa("mad", (x, .86, z - .24 + i * .24), (w, .07, .23), tom((.56, .36, .20), .12), r=.012, irr=.004)
    for a in (-1, 1):
        for b in (-1, 1): caixa("mad", (x + a * (w / 2 - .1), .42, z + b * .26), (.11, .84, .11), tom(MA), r=.012)
    caixa("mad", (x, .25, z), (w - .2, .05, .5), tom(MA), r=.01)
banca(-2.95, -3.35); banca(3.0, -3.35, 1.9)
CP = [(.70, .20, .16), (.18, .42, .46), (.82, .58, .22), (.30, .40, .24), (.46, .24, .42)]
for bx in (-2.95, 3.0):
    for i in range(7):
        x = bx - .68 + i * .225; h = R0.uniform(.14, .34); r = R0.uniform(.045, .085); torno("liso", (x, .895, -3.35 + g(.1)), [(.001, 0), (r, 0), (r * 1.1, h * .5), (r * .8, h * .85), (r * .5, h * .9), (r * .55, h), (.001, h)], tom(CP[R0.integers(5)]), n=16)
    for i in range(5): caixa("liso", (bx - .3 + g(.02), .30 + i * .06, -3.35), (.42, .055, .30), tom(CP[i]), r=.008, M=rot(0, g(.2), 0))
# prateleiras na parede com engrenagens penduradas e rolos
for x0, y in [(-2.9, 1.9), (2.95, 1.75)]:
    caixa("mad", (x0, y, ZB + .2), (1.5, .06, .36), tom(MA), r=.01)
    for i in range(6): h = R0.uniform(.15, .30); caixa("liso", (x0 - .6 + i * .11, y + .03 + h / 2, ZB + .18), (.07, h, .22), tom(CP[R0.integers(5)]), r=.008, M=rot(0, 0, g(.03)))
    torno("liso", (x0 + .45, y + .03, ZB + .2), [(.001, 0), (.11, 0), (.15, .12), (.09, .24), (.10, .28), (.001, .28)], tom(CP[2]), n=18)
# barris encostados
def barril(x, z, h=.86, r=.30, M=None, y=0):
    for i in range(14): a = i / 14 * 2 * math.pi; P = [(r * (.84 + .16 * math.sin(math.pi * t)), t * h) for t in np.linspace(0, 1, 7)]
    c = tom((.50, .30, .16), .1); torno("mad", (x, y, z), [(.001, .03), (r * .80, .03), (r * .84, 0)] + [(r * (.84 + .16 * math.sin(math.pi * t)), t * h) for t in np.linspace(.02, .98, 9)] + [(r * .84, h), (r * .78, h), (r * .76, h - .05), (.001, h - .05)], c, M=M, n=28)
    for t in (.14, .36, .64, .86): q = r * (.84 + .16 * math.sin(math.pi * t)) + .008; torno("ferro", (x, y + t * h - .025, z), [(q - .01, 0), (q, .004), (q, .046), (q - .01, .05)], (.24, .20, .20), M=M, n=28)
for x, z in [(-6.5, -2.6), (-5.85, -3.3), (5.9, -3.25), (6.55, -2.7), (1.9, -3.5), (-6.5, 2.4), (6.5, 2.9)]: barril(x, z, R0.uniform(.8, .95), R0.uniform(.27, .33))
# entulho de chão: aparas, parafusos, pedrinhas
for i in range(260):
    x, z = R0.uniform(-7, 7), R0.uniform(-3.8, 4.5); s = R0.uniform(.012, .04)
    if i % 3: caixa("mad", (x, .004 + s * .2, z), (s * 3.2, s * .35, s), tom((.74, .50, .28), .2), r=.003, M=rot(0, R0.random() * 6, 0), passo=9)
    else: caixa("pedra", (x, s * .5, z), (s * 1.4, s, s * 1.2), pedra(), r=s * .3, M=rot(0, R0.random() * 6, 0), passo=9)
# telhados e torres lá fora (silhueta da cidade)
# ---------- LUZ ----------
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
SOL = np.array([-.30, .56, -1.]); SOL /= np.linalg.norm(SOL)
bl = lambda p: np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1)
def assa():
    from mathutils import Vector
    s = limpa(); obs = []; s.render.engine = "CYCLES"; s.cycles.samples = AM; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 4; s.cycles.device = "CPU"; s.render.threads_mode = "AUTO"
    for k, (P, N, UV, C, T, _) in MAL.items():
        p, c, t = np.concatenate(P), np.concatenate(C), np.concatenate(T); me = bpy.data.meshes.new(k); me.from_pydata(bl(p), [], t); me.shade_smooth(); at = me.color_attributes.new("cor", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.concatenate([c ** 2.2, np.ones((len(c), 1))], 1).ravel().astype("f4")); me.color_attributes.new("luz", "FLOAT_COLOR", "POINT"); me.color_attributes.active_color = me.color_attributes["luz"]; me.color_attributes.render_color_index = 1
        m = bpy.data.materials.new(k); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); d = nt.nodes.new("ShaderNodeBsdfDiffuse"); a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_name = "cor"; o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(a.outputs["Color"], d.inputs["Color"]); nt.links.new(d.outputs[0], o.inputs[0]); me.materials.append(m); ob = bpy.data.objects.new(k, me); s.collection.objects.link(ob); obs.append(ob)
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
    def luz(t, pos, e, c, **k): d = bpy.data.lights.new("l", t); d.energy = e; d.color = c; [setattr(d, a, b) for a, b in k.items()]; o = bpy.data.objects.new("l", d); o.location = (pos[0], -pos[2], pos[1]); s.collection.objects.link(o); return o
    so = luz("SUN", (0, 9, 0), 14, (1, .66, .34), angle=.01); so.rotation_euler = Vector((SOL[0], -SOL[2], SOL[1])).to_track_quat("Z", "Y").to_euler()
    extra = [luz("POINT", (-2.35, 1.35, -3.1), 60, (1, .55, .22), shadow_soft_size=.08), luz("POINT", (3.6, 1.35, -3.1), 60, (1, .55, .22), shadow_soft_size=.08), luz("POINT", (-6.6, 2.5, 1.35), 80, (1, .55, .22), shadow_soft_size=.1), luz("POINT", (6.55, 2.5, 1.35), 80, (1, .55, .22), shadow_soft_size=.1)]
    a = luz("AREA", (0, 4.6, 7.5), 620, (.50, .62, 1), size=7.); a.rotation_euler = (math.radians(65), 0, 0); extra.append(a)
    R = {}
    def faz(filtros, nome):
        for o in obs:
            bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; t = time.time(); bpy.ops.object.bake(type="DIFFUSE", pass_filter=filtros, target="VERTEX_COLORS"); v = np.empty(len(o.data.vertices) * 4, "f4"); o.data.color_attributes["luz"].data.foreach_get("color", v); R[(nome, o.name)] = v.reshape(-1, 4)[:, :3].copy(); print(nome, o.name, len(v) // 4, round(time.time() - t, 1), "s", flush=True)
    bg.inputs[1].default_value = 0; [setattr(o, "hide_render", True) for o in extra]; faz({"INDIRECT"}, "sol")
    bg.inputs[0].default_value = (.30, .42, .95, 1); bg.inputs[1].default_value = .9; so.hide_render = True; [setattr(o, "hide_render", False) for o in extra]; faz({"DIRECT", "INDIRECT"}, "ceu"); return R
def grava(R):
    cab, B, pos = {}, [], 0
    for k, (P, N, UV, C, T, _) in MAL.items():
        p, n, uv, c, t = [np.concatenate(x) for x in (P, N, UV, C, T)]; l = np.sqrt(np.clip((R[("sol", k)] + R[("ceu", k)]) / 2.5, 0, 1)); q = lambda x, d, s: np.round(x * s).astype(d); z = lambda x: np.concatenate([x, np.zeros((len(x), 1), x.dtype)], 1); um = {}
        uv = uv - np.floor(uv.min(0)); D = dict(p=p.astype("<f4"), n=z(q(np.clip(n, -1, 1), "i1", 127)), u=uv.astype("<f2"), c=z(q(np.clip(c, 0, 1), "u1", 255)), l=z(q(l, "u1", 255)), i=t.astype("<u4"))
        for a, v in D.items(): b = v.tobytes(); um[a] = [pos, v.size]; B.append(b); pos += len(b); assert pos % 4 == 0
        cab[k] = um; print(k, len(p), "vértices", len(t), "triângulos", "luz média", (R[("sol", k)].mean(0)).round(3), (R[("ceu", k)].mean(0)).round(3))
    j = json.dumps(cab).encode(); j += b" " * (-len(j) % 4); open(OUT + "torre.bin", "wb").write(len(j).to_bytes(4, "little") + j + b"".join(B)); print("torre.bin", round(pos / 1e6, 1), "MB")
if __name__ == "__main__":
    t = time.time(); print({k: v[5] for k, v in MAL.items()}, flush=True); grava(assa()); print("total", round(time.time() - t), "s")
