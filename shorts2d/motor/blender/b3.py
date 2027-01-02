# b3.py: cenários realistas no Blender (Cycles) para os bonecos 2D. Coordenadas iguais às do motor (x direita, y cima, z para a câmera).
# Cada "placa" sai com cor (linear), posição no mundo e máscara; o motor (metodo/placa.js) reprojeta com câmera móvel.
import bpy, numpy as np, math, os, sys, random
from mathutils import noise as mn, Vector
OUT = os.environ.get("PLACAS", os.path.expanduser("~/canal/placas")); os.makedirs(OUT, exist_ok=True)
def B(p): p = np.asarray(p, float); return np.stack([p[..., 0], -p[..., 2], p[..., 1]], -1)
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); MESH.clear()
M, MESH = {}, {}
rng = np.random.default_rng(7)
# ---------- ruído ----------
_P = np.random.default_rng(3).permutation(256); _P = np.concatenate([_P, _P, _P]); _V = np.random.default_rng(4).uniform(-1, 1, 256)
def vn(x, z):
    x, z = np.asarray(x, float), np.asarray(z, float); i, j = np.floor(x).astype(int), np.floor(z).astype(int); u, v = x-i, z-j; u = u*u*u*(u*(6*u-15)+10); v = v*v*v*(v*(6*v-15)+10); i, j = i & 255, j & 255
    h = lambda a, b: _V[_P[_P[a]+b] & 255]; return (h(i, j)*(1-u)+h(i+1, j)*u)*(1-v)+(h(i, j+1)*(1-u)+h(i+1, j+1)*u)*v
def fbm(x, z, n=5, g=.5):
    s, a, f = 0, 1, 1
    for k in range(n): s = s+a*vn(np.asarray(x)*f+k*17.3, np.asarray(z)*f+k*9.1); a *= g; f *= 2.03
    return s
# ---------- material ----------
def mat(nome, cores=((0, (.5, .5, .5)), (1, (.6, .6, .6))), esc=4, det=8, bump=.3, besc=None, rug=(.7, .9), metal=0, coord="Object", estica=(1, 1, 1), emis=None, forca=0, sub=0, trans=0, alfa=1, onda=None, rand=0, attr=None, ior=1.45, coat=0, dist=.02):
    if nome in M: return M[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    if emis: b.inputs["Emission Color"].default_value = (*emis, 1); b.inputs["Emission Strength"].default_value = forca
    if emis and nome == "ourob": m.cycles.emission_sampling = "NONE"      # malha grande acesa rouba a amostragem do sol (cena saía preta)
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = estica; L.new(tc.outputs[coord], mp.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = esc; nz.inputs["Detail"].default_value = det; nz.inputs["Roughness"].default_value = .62; L.new(mp.outputs[0], nz.inputs["Vector"]); fac = nz.outputs[0]
    if onda:
        w = N.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = onda[0]; w.inputs["Distortion"].default_value = onda[1]; w.inputs["Detail"].default_value = 4; w.bands_direction = onda[2] if len(onda) > 2 else "X"; L.new(mp.outputs[0], w.inputs["Vector"]); mx = N.new("ShaderNodeMath"); mx.operation = "MULTIPLY_ADD"; mx.inputs[1].default_value = .22; L.new(w.outputs[1], mx.inputs[0]); hf = N.new("ShaderNodeMath"); hf.operation = "MULTIPLY"; hf.inputs[1].default_value = .78; L.new(nz.outputs[0], hf.inputs[0]); L.new(hf.outputs[0], mx.inputs[2]); fac = mx.outputs[0]
    if rand:
        oi = N.new("ShaderNodeObjectInfo"); a = N.new("ShaderNodeMath"); a.operation = "MULTIPLY_ADD"; a.inputs[1].default_value = rand; a.inputs[2].default_value = -rand/2; L.new(oi.outputs["Random"], a.inputs[0]); s = N.new("ShaderNodeMath"); L.new(a.outputs[0], s.inputs[0]); L.new(fac, s.inputs[1]); fac = s.outputs[0]
    r = N.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    while len(e) < len(cores): e.new(.5)
    for k, (p, c) in enumerate(cores): e[k].position = .28+.44*p; e[k].color = (*c, 1)
    L.new(fac, r.inputs[0]); cor = r.outputs[0]
    if attr:   # (nome, cor, rug): mistura por atributo de vértice (espuma, água)
        at = N.new("ShaderNodeAttribute"); at.attribute_name = attr[0]; mc = N.new("ShaderNodeMix"); mc.data_type = "RGBA"; L.new(at.outputs["Fac"], mc.inputs[0]); L.new(cor, mc.inputs[6]); mc.inputs[7].default_value = (*attr[1], 1); cor = mc.outputs[2]
    L.new(cor, b.inputs["Base Color"])
    rr = N.new("ShaderNodeMapRange"); rr.inputs[1].default_value = .35; rr.inputs[2].default_value = .65; rr.inputs[3].default_value, rr.inputs[4].default_value = rug; L.new(nz.outputs[0], rr.inputs[0]); ro = rr.outputs[0]
    if attr:
        mr = N.new("ShaderNodeMix"); L.new(at.outputs["Fac"], mr.inputs[0]); L.new(ro, mr.inputs[2]); mr.inputs[3].default_value = attr[2]; ro = mr.outputs[0]
    L.new(ro, b.inputs["Roughness"]); b.inputs["Metallic"].default_value = metal; b.inputs["IOR"].default_value = ior; b.inputs["Coat Weight"].default_value = coat
    if sub: b.inputs["Subsurface Weight"].default_value = sub; b.inputs["Subsurface Radius"].default_value = (.1, .06, .03)
    if trans: b.inputs["Transmission Weight"].default_value = trans
    if bump:
        bn = N.new("ShaderNodeTexNoise"); bn.inputs["Scale"].default_value = besc or esc*4; bn.inputs["Detail"].default_value = 9; bn.inputs["Roughness"].default_value = .65; L.new(mp.outputs[0], bn.inputs["Vector"]); bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = dist; L.new(bn.outputs[0], bp.inputs["Height"])
        if onda: b2 = N.new("ShaderNodeBump"); b2.inputs["Strength"].default_value = bump; b2.inputs["Distance"].default_value = dist; L.new(fac, b2.inputs["Height"]); L.new(b2.outputs[0], bp.inputs["Normal"])
        L.new(bp.outputs[0], b.inputs["Normal"])
    M[nome] = m; return m
# ---------- malha ----------
def malha(nome, V, F, m, liso=True, idx=0, perto=0, attr=None, vis=True):
    me = bpy.data.meshes.new(nome); V = B(V); me.from_pydata(V.tolist(), [], [tuple(int(i) for i in f) for f in F] if not isinstance(F, np.ndarray) else F.tolist()); me.materials.append(m)
    if liso: me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    if attr is not None: a = me.attributes.new(attr[0], "FLOAT", "POINT"); a.data.foreach_set("value", np.asarray(attr[1], np.float32).ravel())
    me.update(); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); o.pass_index = idx; o["perto"] = perto; return o
def copia(o, p, s=1, ry=0, rx=0, rz=0, idx=None, perto=None):   # nova cópia com a mesma malha
    c = bpy.data.objects.new(o.name, o.data); bpy.context.scene.collection.objects.link(c); c.location = Vector(B(np.array(p, float))); s = (s, s, s) if np.isscalar(s) else s; c.scale = (s[0], s[2], s[1]); c.rotation_euler = (rx, -rz, ry); c.pass_index = o.pass_index if idx is None else idx; c["perto"] = o["perto"] if perto is None else perto; return c
def fora(o): o.location = (0, 0, -900); o.hide_render = True; return o   # molde
def grade(xs, zs, hf):
    X, Z = np.meshgrid(xs, zs); Y = hf(X, Z); n, k = X.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange((n-1)*k).reshape(n-1, k)[:, :-1].ravel(); F = np.stack([i, i+k, i+k+1, i+1], -1); return V, F
def esp(a, b, n, foco=0, p=2.4):   # espaçamento mais fino perto do foco
    u = np.linspace(-1, 1, n); s = np.sign(u)*abs(u)**p; return np.where(s < 0, foco+s*(foco-a), foco+s*(b-foco))
def junta(L):
    V, F, k = [], [], 0
    for v, f in L: V.append(np.asarray(v, float)); F += [[i+k for i in q] for q in f]; k += len(v)
    return np.concatenate(V), F
def cx(x, y, z, w, h, d, cham=.0, ry=0):   # caixa apoiada em y
    a, b = w/2, d/2; c = min(cham, w/3, h/3, d/3)
    if c <= 0: P = np.array([[sx*a, sy*h, sz*b] for sy in (0, 1) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); F = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    else:
        R = lambda i, y: [[-a+i, y, -b+i], [a-i, y, -b+i], [a-i, y, b-i], [-a+i, y, b-i]]
        P = np.array(R(c, 0)+R(0, c)+R(0, h-c)+R(c, h)); F = [[3, 2, 1, 0], [12, 13, 14, 15]]
        for k in range(3):
            for i in range(4): j = (i+1) % 4; F.append([k*4+i, k*4+j, k*4+4+j, k*4+4+i])
    c_, s_ = math.cos(ry), math.sin(ry); P = np.stack([P[:, 0]*c_+P[:, 2]*s_+x, P[:, 1]+y, -P[:, 0]*s_+P[:, 2]*c_+z], -1); return P, F
def tubo(pts, r, n=12, tampa=True):
    pts = np.asarray(pts, float); r = np.broadcast_to(r, len(pts)); T = np.gradient(pts, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; up = np.array([0, 0, 1.]) if abs(T[0][2]) < .8 else np.array([1., 0, 0]); V = []
    for p, t, q in zip(pts, T, r): a = np.cross(up, t); a /= np.linalg.norm(a)+1e-9; b = np.cross(t, a); th = np.linspace(0, 2*np.pi, n, endpoint=False)[:, None]; V.append(p+q*(np.cos(th)*a+np.sin(th)*b))
    k = len(pts); F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(k-1) for j in range(n)]
    if tampa: F += [list(range(n))[::-1], [(k-1)*n+j for j in range(n)]]
    return np.concatenate(V), F
def torno(perf, n=24, x=0, y=0, z=0, ang0=0):   # perfil [(y, raio)]
    V = [[x+r*math.cos(a+ang0), y+h, z+r*math.sin(a+ang0)] for h, r in perf for a in np.linspace(0, 2*math.pi, n, endpoint=False)]; k = len(perf); F = [[i*n+j, (i+1)*n+j, (i+1)*n+(j+1) % n, i*n+(j+1) % n] for i in range(k-1) for j in range(n)]; F += [list(range(n)), [(k-1)*n+j for j in range(n)][::-1]]; return np.array(V), F
def pedra(seed=0, sub=4, amp=.38, achata=.7):
    k = ("pedra", seed, sub, amp, achata)
    if k not in MESH:
        import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); V = np.array([v.co[:] for v in bm.verts]); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); s = Vector((seed*7.1, seed*3.3, 0)); d = np.array([mn.fractal(Vector(v)*1.1+s, .9, 2.1, 6)*amp+abs(mn.noise(Vector(v)*2.2+s))*-.22 for v in V]); V = V*(1+d[:, None]); V = np.round(V*9)/9*.35+V*.65; V[:, 1] *= achata; MESH[k] = V, F
    return MESH[k]
# ---------- plantas ----------
def agulhas(n=260, seed=0, r=(.6, .22, .6), L=.16, w=.007):   # tufo de agulhas
    g = np.random.default_rng(seed); V, F = [], []
    for i in range(n):
        d = g.normal(size=3); d /= np.linalg.norm(d); c = d*np.array(r)*g.uniform(.35, 1)**.5; c[1] = abs(c[1])*.9 if g.random() < .75 else c[1]*.5
        for _ in range(9):
            q = d*.8+g.normal(size=3)*.7+np.array([0, .55, 0]); q /= np.linalg.norm(q); s = np.cross(q, g.normal(size=3)); s /= np.linalg.norm(s); k = len(V); l = L*g.uniform(.7, 1.3); V += [c-s*w, c+s*w, c+q*l]; F.append([k, k+1, k+2])
    return np.array(V), F
def pinheiro(tr, fo, seed=0, alt=6, incl=1, idx=2, perto=0):
    g = np.random.default_rng(seed+50); L, TU = [], []; n = 14; y = np.linspace(0, 1, n); cur = np.stack([np.cumsum(g.normal(0, .13, n))*incl*alt*.16+incl*.10*alt*y**1.6, y*alt, np.cumsum(g.normal(0, .1, n))*alt*.1], -1); L.append(tubo(cur, .03*alt*(1-y*.78)+.01, 14)); H = []
    for i in range(15):
        u = .36+.62*(i/14); p = np.array([np.interp(u, y, cur[:, k]) for k in range(3)]); a = i*2.4+g.uniform(-.4, .4); R = alt*(.40*(1-u)**.75+.07)*g.uniform(.75, 1.2); d = np.array([math.cos(a), 0, math.sin(a)]); t = np.linspace(0, 1, 7)[:, None]; b = p+d*R*t+np.array([0, 1, 0])*R*(.22*t-.32*t*t+.05*np.sin(t*7+i)); L.append(tubo(b, .011*alt*(1-u*.6)*(1-t[:, 0]*.75)+.004, 7))
        for q in np.linspace(.38, 1.03, 4): H.append((p+d*R*q+np.array([g.normal()*.1*R, R*(.22*q-.32*q*q)+.05, g.normal()*.14*R]), R*g.uniform(.42, .62)))
    H.append((cur[-1], alt*.09)); V, F = junta(L); t = fora(malha("tronco", V, F, tr, idx=0, perto=perto)); return t, H
def planta_pinheiro(T, TU, p, s=1, ry=0, idx=2, perto=0):
    t, H = T; o = copia(t, p, s, ry, perto=perto); o.hide_render = False; c, q = math.cos(ry), math.sin(ry)
    for i, (h, r) in enumerate(H): f = copia(TU[i % len(TU)], [p[0]+s*(h[0]*c+h[2]*q), p[1]+s*h[1], p[2]+s*(-h[0]*q+h[2]*c)], (s*r*1.5, s*r*1.35, s*r*1.5), ry=i*1.3, idx=idx, perto=perto); f.hide_render = False
def capim(seed=0, n=46, h=.42, r=.16, w=.011):
    g = np.random.default_rng(seed); V, F = [], []
    for i in range(n):
        a, d = g.uniform(0, 6.28), r*g.random()**.5; p = np.array([math.cos(a)*d, 0, math.sin(a)*d]); q = np.array([math.cos(a), 0, math.sin(a)])*g.uniform(.1, .6)+g.normal(size=3)*np.array([.18, 0, .18]); s = np.cross(q, [0, 1, 0]); s /= np.linalg.norm(s)+1e-6; l = h*g.uniform(.5, 1.15); k = len(V)
        for t in (0, .4, .75): b = p+q*l*t*t+np.array([0, l*t*(1-.18*t), 0]); V += [b-s*w*(1-t*.7), b+s*w*(1-t*.7)]
        V.append(p+q*l+np.array([0, l*.8, 0])); F += [[k, k+1, k+3, k+2], [k+2, k+3, k+5, k+4], [k+4, k+5, k+6]]
    return np.array(V), F
# ---------- céu ----------
def ceu(tipo="sol", elev=.5, rot=.6, forca=1, nuv=.5, topo=(.18, .3, .55), base=(.75, .8, .85), sol=(1, .9, .75), fsol=4, tam=.03, nc=(1, .98, .95), escn=2.2):
    s = bpy.context.scene; w = bpy.data.worlds.new("ceu"); s.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; bg = N["Background"]; bg.inputs[1].default_value = forca; tc = N.new("ShaderNodeTexCoord"); sx = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sx.inputs[0]); r = N.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (*base, 1); e[1].position = .55; e[1].color = (*topo, 1); L.new(sx.outputs[2], r.inputs[0])
    mz = N.new("ShaderNodeMath"); mz.operation = "MAXIMUM"; mz.inputs[1].default_value = .04; L.new(sx.outputs[2], mz.inputs[0]); ad = N.new("ShaderNodeMath"); ad.inputs[1].default_value = .12; L.new(mz.outputs[0], ad.inputs[0]); dv = N.new("ShaderNodeVectorMath"); dv.operation = "DIVIDE"; cb = N.new("ShaderNodeCombineXYZ")
    for i in range(3): L.new(ad.outputs[0], cb.inputs[i])
    L.new(tc.outputs["Generated"], dv.inputs[0]); L.new(cb.outputs[0], dv.inputs[1]); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = escn*.35; nz.inputs["Detail"].default_value = 9; nz.inputs["Roughness"].default_value = .55; nz.inputs["Distortion"].default_value = .3; L.new(dv.outputs[0], nz.inputs["Vector"]); cr = N.new("ShaderNodeValToRGB"); ce = cr.color_ramp.elements; ce[0].position = .62-.3*nuv; ce[1].position = .80-.3*nuv; L.new(nz.outputs[0], cr.inputs[0]); mc = N.new("ShaderNodeMix"); mc.data_type = "RGBA"; L.new(cr.outputs[0], mc.inputs[0]); L.new(r.outputs[0], mc.inputs[6]); mc.inputs[7].default_value = (*nc, 1); L.new(mc.outputs[2], bg.inputs[0])
    l = bpy.data.lights.new("sol", "SUN"); l.energy = fsol; l.color = sol; l.angle = tam; o = bpy.data.objects.new("sol", l); s.collection.objects.link(o); d = np.array([math.cos(elev)*math.sin(rot), math.sin(elev), math.cos(elev)*math.cos(rot)]); o.rotation_euler = Vector(B(-d)).to_track_quat("-Z", "Y").to_euler(); return d
def luz(p, cor, w, r=.1, alvo=None, tam=None):
    l = bpy.data.lights.new("l", "AREA" if tam else "POINT"); l.energy = w; l.color = cor
    if tam: l.shape = "RECTANGLE"; l.size, l.size_y = tam
    else: l.shadow_soft_size = r
    o = bpy.data.objects.new("l", l); bpy.context.scene.collection.objects.link(o); o.location = Vector(B(np.array(p, float)))
    if alvo is not None: o.rotation_euler = Vector(B(np.array(alvo, float)-np.array(p, float))).to_track_quat("-Z", "Y").to_euler()
    return o
# ---------- câmera e render ----------
def placa(nome, az=0, el=.08, r=6, x=0, y=1.5, z=0, over=1.3, fstop=None, foco=None, amostras=40, larg=1440, fov=1500, camadas=(0, 1), esc=1, quais=None):
    if quais and nome not in quais: return
    esc = float(os.environ.get("ESC", esc)); s = bpy.context.scene; cd = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", cd); s.collection.objects.link(o); s.camera = o; ce, se = math.cos(el), math.sin(el); alvo = np.array([x, y, z], float); d = np.array([ce*math.sin(az), se, ce*math.cos(az)]); eye = alvo+r*d; o.location = Vector(B(eye)); o.rotation_euler = Vector(B(-d)).to_track_quat("-Z", "Y").to_euler(); cd.sensor_fit = "HORIZONTAL"; cd.sensor_width = 36; cd.lens = 36*fov/(1080*over); cd.clip_end = 5000; cd.clip_start = .02
    if fstop: cd.dof.use_dof = True; cd.dof.focus_distance = foco or r; cd.dof.aperture_fstop = fstop
    s.render.engine = "CYCLES"; c = s.cycles; c.samples = max(8, int(amostras*(1 if esc == 1 else .5))); c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_prefilter = os.environ.get('PRE', 'FAST'); c.denoising_quality = os.environ.get('QUA', 'BALANCED'); c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 3; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 60
    if os.environ.get('AM'): c.samples = int(os.environ['AM'])
    s.render.resolution_x = int(larg*over*esc); s.render.resolution_y = int(larg*16/9*over*esc); vl = s.view_layers[0]; vl.use_pass_position = True; vl.use_pass_object_index = True; s.render.image_settings.media_type = "MULTI_LAYER_IMAGE"; s.render.image_settings.color_depth = "16"; s.render.use_persistent_data = True; import time
    tem = any(q.get("perto") for q in s.objects)
    for k in camadas:
        if k and not tem: continue
        s.render.film_transparent = bool(k)
        for q in s.objects:
            if q.type in ("MESH", "FONT"): q.visible_camera = bool(q.get("perto")) == bool(k)
        t = time.time(); s.render.filepath = f"{OUT}/{nome}_{k}.exr"; bpy.ops.render.render(write_still=True); print("PLACA", nome, k, f"{time.time()-t:.0f}s", flush=True)
    open(f"{OUT}/{nome}.json", "w").write(__import__("json").dumps(dict(az=az, el=el, r=r, x=x, y=y, z=z, over=over, fov=fov, eye=list(eye), camadas=2 if tem else 1)))

# ---------- sequência: uma placa a cada `passo` quadros do filme (a câmera gira de verdade); fn(t) -> parâmetros da placa; antes(t) move objetos
def seq(nome, n, fn, passo=2, antes=None, quais=None, **kw):
    if quais and nome not in quais: return
    k, m = [int(v) for v in os.environ.get("PARTE", "0/1").split("/")]
    ordem = sorted(range(0, n, passo), key=lambda i: [(i//passo) % q != 0 for q in (16, 8, 4, 2)])   # espalhadas primeiro: dá para montar o filme antes do fim
    for w, i in enumerate(ordem):
        j = i//passo
        if w % m != k: continue
        q = f"{nome}_{j:03d}"
        if os.path.exists(f"{OUT}/{q}.json") and not os.environ.get("REFAZ"): continue
        if os.environ.get("SO") and str(j) not in os.environ["SO"].split(","): continue
        t = i+(passo-1)/2
        if antes: antes(t); bpy.context.view_layer.update()
        placa(q, **{**kw, **fn(t)}); c = bpy.context.scene.camera; bpy.data.cameras.remove(c.data)
