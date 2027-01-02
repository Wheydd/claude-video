# kit.py: peças e luz assada dos cenários feitos no Blender (usado por torre.py, fachada.py, sineira.py). Cada cenário é calculado UMA vez.
# uso: <venv com bpy>/bin/python CENARIO.py [amostras=64]. Coordenadas aqui já são as do motor: x direita, y cima, z para a câmera.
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
PED = [(.66, .56, .50), (.58, .50, .48), (.70, .58, .46), (.52, .47, .50), (.62, .50, .42)]
def pedra(): return tom(PED[R0.integers(len(PED))], .12, .04)
MA = (.52, .32, .19)
def parede(eixoX, pos, a0, a1, virado, corta, nome, TOPO=6.2, y0=0.):
    y = y0; nl = 0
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
def barril(x, z, h=.86, r=.30, M=None, y=0):
    for i in range(14): a = i / 14 * 2 * math.pi; P = [(r * (.84 + .16 * math.sin(math.pi * t)), t * h) for t in np.linspace(0, 1, 7)]
    c = tom((.50, .30, .16), .1); torno("mad", (x, y, z), [(.001, .03), (r * .80, .03), (r * .84, 0)] + [(r * (.84 + .16 * math.sin(math.pi * t)), t * h) for t in np.linspace(.02, .98, 9)] + [(r * .84, h), (r * .78, h), (r * .76, h - .05), (.001, h - .05)], c, M=M, n=28)
    for t in (.14, .36, .64, .86): q = r * (.84 + .16 * math.sin(math.pi * t)) + .008; torno("ferro", (x, y + t * h - .025, z), [(q - .01, 0), (q, .004), (q, .046), (q - .01, .05)], (.24, .20, .20), M=M, n=28)
# ---------- LUZ ----------
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
bl = lambda p: np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1)
def assa(SOL, cs, PTS=(), AREAS=(), ceu=(.30, .42, .95), kceu=.9, ks=14):
    SOL = np.array(SOL, float); SOL /= np.linalg.norm(SOL)
    from mathutils import Vector
    s = limpa(); obs = []; s.render.engine = "CYCLES"; s.cycles.samples = AM; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 4; s.cycles.device = "CPU"; s.render.threads_mode = "AUTO"
    for k, (P, N, UV, C, T, _) in MAL.items():
        p, c, t = np.concatenate(P), np.concatenate(C), np.concatenate(T); me = bpy.data.meshes.new(k); me.from_pydata(bl(p), [], t); me.shade_smooth(); at = me.color_attributes.new("cor", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.concatenate([c ** 2.2, np.ones((len(c), 1))], 1).ravel().astype("f4")); me.color_attributes.new("luz", "FLOAT_COLOR", "POINT"); me.color_attributes.active_color = me.color_attributes["luz"]; me.color_attributes.render_color_index = 1
        m = bpy.data.materials.new(k); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); d = nt.nodes.new("ShaderNodeBsdfDiffuse"); a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_name = "cor"; o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(a.outputs["Color"], d.inputs["Color"]); nt.links.new(d.outputs[0], o.inputs[0]); me.materials.append(m); ob = bpy.data.objects.new(k, me); s.collection.objects.link(ob); obs.append(ob)
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
    def luz(t, pos, e, c, **k): d = bpy.data.lights.new("l", t); d.energy = e; d.color = c; [setattr(d, a, b) for a, b in k.items()]; o = bpy.data.objects.new("l", d); o.location = (pos[0], -pos[2], pos[1]); s.collection.objects.link(o); return o
    so = luz("SUN", (0, 9, 0), ks, cs, angle=.01); so.rotation_euler = Vector((SOL[0], -SOL[2], SOL[1])).to_track_quat("Z", "Y").to_euler()
    extra = [luz("POINT", p, e, c, shadow_soft_size=.09) for p, e, c in PTS]
    for p, e, c, t, ang in AREAS: a = luz("AREA", p, e, c, size=t); a.rotation_euler = [math.radians(x) for x in ang]; extra.append(a)
    R = {}
    def faz(filtros, nome):
        for o in obs:
            bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; t = time.time(); bpy.ops.object.bake(type="DIFFUSE", pass_filter=filtros, target="VERTEX_COLORS"); v = np.empty(len(o.data.vertices) * 4, "f4"); o.data.color_attributes["luz"].data.foreach_get("color", v); R[(nome, o.name)] = v.reshape(-1, 4)[:, :3].copy(); print(nome, o.name, len(v) // 4, round(time.time() - t, 1), "s", flush=True)
    bg.inputs[1].default_value = 0; [setattr(o, "hide_render", True) for o in extra]; faz({"INDIRECT"}, "sol")
    bg.inputs[0].default_value = (*ceu, 1); bg.inputs[1].default_value = kceu; so.hide_render = True; [setattr(o, "hide_render", False) for o in extra]; faz({"DIRECT", "INDIRECT"}, "ceu"); return R
def grava(R, nome):
    cab, B, pos = {}, [], 0
    for k, (P, N, UV, C, T, _) in MAL.items():
        p, n, uv, c, t = [np.concatenate(x) for x in (P, N, UV, C, T)]; l = np.sqrt(np.clip((R[("sol", k)] + R[("ceu", k)]) / 2.5, 0, 1)); q = lambda x, d, s: np.round(x * s).astype(d); z = lambda x: np.concatenate([x, np.zeros((len(x), 1), x.dtype)], 1); um = {}
        uv = uv - np.floor(uv.min(0)); D = dict(p=p.astype("<f4"), n=z(q(np.clip(n, -1, 1), "i1", 127)), u=uv.astype("<f2"), c=z(q(np.clip(c, 0, 1), "u1", 255)), l=z(q(l, "u1", 255)), i=t.astype("<u4"))
        for a, v in D.items(): b = v.tobytes(); um[a] = [pos, v.size]; B.append(b); pos += len(b); assert pos % 4 == 0
        cab[k] = um; print(k, len(p), "vértices", len(t), "triângulos", "luz média", (R[("sol", k)].mean(0)).round(3), (R[("ceu", k)].mean(0)).round(3))
    j = json.dumps(cab).encode(); j += b" " * (-len(j) % 4); open(OUT + nome + ".bin", "wb").write(len(j).to_bytes(4, "little") + j + b"".join(B)); print(nome + ".bin", round(pos / 1e6, 1), "MB")
