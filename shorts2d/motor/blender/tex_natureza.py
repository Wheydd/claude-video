# tex_natureza.py: gera uma vez as texturas realistas de natureza (chão de folhas, ramos de bambu, samambaia, casca) usadas pelo gl4 (peças "foto:").
# uso: /root/bl/bin/python motor/blender/tex_natureza.py chao|ramo0|ramo1|ramo2|mato0|mato1|casca
import bpy, numpy as np, math, os, sys
from mathutils import Matrix, Vector
OUT = os.path.expanduser("~/canal/work/tex/"); Q = sys.argv[1]; rng = np.random.default_rng(sum(map(ord, Q)))
def pnoise(n, cut, seed, p=1.6):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n)*n; k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1; s = np.fft.fft2(r.normal(size=(n, n)))*k**-p*(k > cut); a = np.real(np.fft.ifft2(s)); return (a-a.mean())/a.std()
if Q == "casca":
    from PIL import Image
    n = 1024; H = 1024; y = np.linspace(0, 1, H)[:, None]*np.ones((1, n)); a = pnoise(1024, 1, 3); b = pnoise(1024, 20, 5, .8)
    fib = np.random.default_rng(2).normal(size=n); fib = np.convolve(np.r_[fib, fib, fib], np.ones(3)/3, "same")[n:2*n][None]*np.ones((H, 1)); f2 = np.real(np.fft.ifft(np.fft.fft(np.random.default_rng(4).normal(size=(H, n)), axis=0)*np.exp(-(np.fft.fftfreq(H)*H/14)**2)[:, None], axis=0)); f2 /= f2.std()
    base = np.array([[70, 104, 38]])*np.ones((H, n, 1)); g = lambda c, w: np.exp(-((y-c)/w)**2)
    a = pnoise(1024, 2, 3, 1.4)*.45; v = 1+.05*fib+.07*f2+.10*a; col = np.stack([v*84+8*a, v*118+2*a, v*44-3*a], -1)
    yel = np.clip(.35+.35*a, 0, 1)[..., None]; col = col*(1-yel*.35)+np.array([150, 142, 60])*yel*.35
    po = (g(.085, .055)*(1+.3*b))[..., None]; col = col*(1-.55*np.clip(po, 0, 1))+np.array([196, 204, 176])*.55*np.clip(po, 0, 1)   # pó branco abaixo do nó
    col *= (1-.75*g(.030, .006)-.55*g(.0, .008)-.55*g(1, .008))[..., None]; an = (g(.015, .009))[..., None]; col = col*(1-.8*an)+np.array([150, 128, 78])*.8*an
    man = np.clip((pnoise(1024, 6, 9, 1.1)-1.7)*1.6, 0, 1)[..., None]; col = col*(1-.7*man)+np.array([52, 44, 30])*.7*man; mus = np.clip((pnoise(1024, 3, 11, 1.3)-1.2), 0, 1)[..., None]; col = col*(1-.5*mus)+np.array([88, 110, 60])*.5*mus
    Image.fromarray(np.clip(col, 0, 255).astype("uint8")).save(OUT+"casca.jpg", quality=93)
    h = .5*fib+.6*f2-8*g(.030, .006)+7*g(.015, .010)-2*man[..., 0]; dx = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*.10; dy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*.10; l = 1/np.sqrt(dx**2+dy**2+1)
    Image.fromarray(np.clip(np.stack([127.5-dx*l*127, 127.5-dy*l*127, 127.5+l*127], -1), 0, 255).astype("uint8")).save(OUT+"casca_n.jpg", quality=95); sys.exit()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(nome, var=.12, trans=.0, rough=.55):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; N.clear(); o = N.new("ShaderNodeOutputMaterial"); p = N.new("ShaderNodeBsdfPrincipled"); p.inputs["Roughness"].default_value = rough
    at = N.new("ShaderNodeVertexColor"); at.layer_name = "cor"; no = N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 60; no.inputs["Detail"].default_value = 6; mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "OVERLAY"; mx.inputs[0].default_value = .55; L.new(at.outputs["Color"], mx.inputs[1]); L.new(no.outputs["Fac"], mx.inputs[2]); L.new(mx.outputs[0], p.inputs["Base Color"])
    if trans: t = N.new("ShaderNodeBsdfTranslucent"); L.new(mx.outputs[0], t.inputs["Color"]); a = N.new("ShaderNodeMixShader"); a.inputs[0].default_value = trans; L.new(p.outputs[0], a.inputs[1]); L.new(t.outputs[0], a.inputs[2]); L.new(a.outputs[0], o.inputs["Surface"])
    else: L.new(p.outputs[0], o.inputs["Surface"])
    return m
VV, FF, CC = [], [], []
def poe(V, F, C):
    b = sum(len(v) for v in VV); VV.append(np.asarray(V, float)); FF.extend([[i+b for i in f] for f in F]); CC.append(np.asarray(C, float))
def malha(nome, m):
    me = bpy.data.meshes.new(nome); me.from_pydata(np.concatenate(VV).tolist(), [], FF); me.update(); a = me.color_attributes.new("cor", "FLOAT_COLOR", "POINT"); C = np.concatenate(CC); a.data.foreach_set("color", np.c_[C, np.ones(len(C))].astype("f").ravel()); ob = bpy.data.objects.new(nome, me); sc.collection.objects.link(ob); me.materials.append(m); [setattr(p, "use_smooth", True) for p in me.polygons]; VV.clear(); FF.clear(); CC.clear(); return ob
# folha de bambu: lança comprida com nervura e curva; eixo +x
def folha(L, w, curva=.2, tor=.0, dobra=.25, n=12):
    V, F = [], []
    for i in range(n+1):
        u = i/n; la = w*(math.sin(math.pi*min(1, u*1.0)**.62))*(1-u**6)*(1 if u > .02 else .15); z = -curva*L*u*u
        for k in (-1, 0, 1): c, s = math.cos(tor*u), math.sin(tor*u); y, zz = k*la, abs(k)*la*dobra; V.append((u*L, y*c-zz*s, z+y*s+zz*c))
    for i in range(n):
        for k in (0, 1): a = i*3+k; F.append([a, a+1, a+4, a+3])
    return np.array(V), F
def cor_folha(V, base, L):
    r = rng.uniform(.75, 1.25); u = V[:, 0]/L; k = np.abs(np.arange(len(V)) % 3-1); c = np.array(base)*r*(1+.0*u)[:, None]; c = c*np.where(k == 0, 1.35, 1)[:, None]; pont = np.clip((u-.8)*4, 0, 1)[:, None]*rng.uniform(0, .8); return c*(1-pont)+np.array([.32, .22, .08])*pont
def rot(a, b, c): return np.array((Matrix.Rotation(a, 3, "Z")@Matrix.Rotation(b, 3, "Y")@Matrix.Rotation(c, 3, "X")))
def luz(f): w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = f
def cam(esc, x=0, y=0): c = bpy.data.cameras.new("c"); c.type = "ORTHO"; c.ortho_scale = esc; o = bpy.data.objects.new("c", c); o.location = (x, y, 20); c.clip_end = 60; sc.collection.objects.link(o); sc.camera = o
sc.render.engine = "CYCLES"; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.render.threads_mode = "FIXED"; sc.render.threads = 2; sc.view_settings.view_transform = "Standard"
TAM = 1024
if Q == "chao":
    TAM = 1536; S = 2.4; n = 400; hh = pnoise(n, 0, 1, 1.9)*.030+pnoise(n, 8, 2, 1.2)*.009; mu = pnoise(n, 1, 6, 1.7); g = np.linspace(-S/2, S/2, n, endpoint=False); X, Y = np.meshgrid(g, g); X2 = np.r_[g-S, g, g+S]; k = (X2 > -S*.62) & (X2 < S*.62); idx = np.tile(np.arange(n), 3)[k]; xs = X2[k]; m = len(xs); XX, YY = np.meshgrid(xs, xs); Z = hh[np.ix_(idx, idx)]; MU = np.clip(mu[np.ix_(idx, idx)]-.5, 0, 1); f = [[j*m+i, j*m+i+1, j*m+m+i+1, j*m+m+i] for j in range(m-1) for i in range(m-1)]
    d = rng.uniform(.7, 1.25, (n, n))[np.ix_(idx, idx)]; C = np.array([.060, .040, .026])*d[..., None]*(1+.3*np.tanh(Z/.03))[..., None]; C = C*(1-MU[..., None])+np.array([.075, .115, .028])*d[..., None]*MU[..., None]; poe(np.stack([XX, YY, Z], -1).reshape(-1, 3), f, C.reshape(-1, 3)); malha("terra", mat("t", rough=.8))
    def alt(x, y): return hh[int((y/S+.5)*n) % n, int((x/S+.5)*n) % n]
    CO = [(.36, .24, .10), (.28, .17, .07), (.44, .33, .16), (.20, .11, .05), (.40, .30, .10), (.16, .22, .06), (.24, .12, .05)]
    for i in range(3600):
        x, y = rng.uniform(-S/2, S/2, 2); L = rng.uniform(.07, .17); V, F = folha(L, L*rng.uniform(.055, .10), rng.uniform(-.3, .35), rng.uniform(-1.6, 1.6), .35, 8); V = V-[L/2, 0, 0]; c = cor_folha(V, CO[rng.choice(7, p=[.2, .2, .17, .16, .1, .07, .10])], L); V = V@rot(rng.uniform(0, 6.3), rng.normal(0, .22), rng.normal(0, .5)).T+[x, y, alt(x, y)+.006+i/3600*.022]
        for dx in (-S, 0, S):
            for dy in (-S, 0, S):
                if abs(x+dx) < S*.62 and abs(y+dy) < S*.62: poe(V+[dx, dy, 0], F, c)
    malha("folhas", mat("f", trans=.15, rough=.45))
    for i in range(170):  # gravetos e pedrinhas
        x, y = rng.uniform(-S/2, S/2, 2); q = i % 3 == 0; L, r = (rng.uniform(.012, .035),)*2 if q else (rng.uniform(.05, .22), rng.uniform(.002, .005)); a = rng.uniform(0, 6.3); V = []; F = []; ns = 8
        if q:
            for j in range(7):
                for k in range(ns): t = math.pi*j/6; p = 2*math.pi*k/ns; V.append((math.sin(t)*math.cos(p)*L*1.3, math.sin(t)*math.sin(p)*L, math.cos(t)*L*.6))
            F = [[j*ns+k, j*ns+(k+1) % ns, (j+1)*ns+(k+1) % ns, (j+1)*ns+k] for j in range(6) for k in range(ns)]; cc = np.array([.17, .17, .16])*rng.uniform(.6, 1.4)
        else:
            for j in range(7):
                for k in range(ns): p = 2*math.pi*k/ns; V.append((L*(j/6-.5), math.cos(p)*r+.03*L*math.sin(j*1.3+i), math.sin(p)*r))
            F = [[j*ns+k, j*ns+(k+1) % ns, (j+1)*ns+(k+1) % ns, (j+1)*ns+k] for j in range(6) for k in range(ns)]; cc = np.array([.14, .09, .055])*rng.uniform(.6, 1.6)
        V = np.array(V)@rot(a, 0, 0).T+[x, y, alt(x, y)+.022]
        for dx in (-S, 0, S):
            for dy in (-S, 0, S):
                if abs(x+dx) < S*.62 and abs(y+dy) < S*.62: poe(V+[dx, dy, 0], F, np.tile(cc, (len(V), 1)))
    malha("gravetos", mat("g", rough=.7)); luz(1.5); cam(S)
elif Q.startswith("ramo"):
    s = int(Q[4:]); GR = [(.115, .23, .030), (.15, .28, .035), (.085, .18, .030), (.22, .30, .05)]
    for r in range(5):
        a0 = math.radians(rng.uniform(-62, 30)); P = [np.array([-.48, .30, 0.])]; nseg = 22; LL = rng.uniform(.75, 1.0)
        for i in range(nseg): u = i/nseg; an = a0-u*rng.uniform(.5, .9); P.append(P[-1]+np.array([math.cos(an), math.sin(an), .05*math.sin(i+r)])*LL/nseg)
        P = np.array(P); V = []; ns = 6
        for i, p in enumerate(P): w = .0045*(1-i/len(P)*.8); V += [p+[0, math.cos(2*math.pi*k/ns)*w, math.sin(2*math.pi*k/ns)*w] for k in range(ns)]
        poe(V, [[j*ns+k, j*ns+(k+1) % ns, (j+1)*ns+(k+1) % ns, (j+1)*ns+k] for j in range(len(P)-1) for k in range(ns)], np.tile([.13, .17, .05], (len(V), 1)))
        for i in range(3, len(P)):
            for q in range(3 if i < len(P)-1 else 5):
                t = math.atan2(*(P[i]-P[i-1])[[1, 0]]); L = rng.uniform(.12, .23)*(1.1-.3*i/len(P)); V, F = folha(L, L*rng.uniform(.060, .085), rng.uniform(.05, .5), rng.uniform(-.6, .6), .3); c = cor_folha(V, GR[rng.choice(4, p=[.38, .3, .24, .08])], L); poe(V@rot(t+rng.choice([-1, 1])*rng.uniform(.15, .9)-.35, rng.uniform(-.3, .7), rng.uniform(-1, 1)).T+P[i], F, c)
    malha("ramo", mat("r", trans=.35, rough=.4)); luz(1.6); cam(1.12); sc.render.film_transparent = True
else:
    s = int(Q[4:])
    if s == 0:  # samambaia
        for r in range(9):
            a0 = math.radians(90+(r-4)*19+rng.uniform(-6, 6)); L = rng.uniform(.6, .9)*(1-.05*abs(r-4)); p = np.array([rng.uniform(-.03, .03), -.48, r*.01]); n = 34
            for i in range(n):
                u = i/n; an = a0+(1 if a0 < math.pi/2 else -1)*-u*u*1.0; p = p+np.array([math.cos(an), math.sin(an), 0])*L/n
                for d in (-1, 1): l = .17*math.sin(math.pi*min(1, u*.92+.08))**.8*(1-u*.35); V, F = folha(max(.012, l), max(.004, l*.12), .2, 0, .2, 6); poe(V@rot(an+d*1.15, .1, 0).T+p, F, cor_folha(V, (.09, .19, .03) if r % 3 else (.14, .24, .04), l))
    else:  # moita de folhas largas de sasa
        for r in range(70): a = math.radians(90+rng.normal(0, 38)); L = rng.uniform(.28, .62); V, F = folha(L, L*rng.uniform(.045, .085), rng.uniform(0, .2), rng.uniform(-.5, .5), .3, 14); q = V@rot(a, 0, rng.uniform(-.8, .8)).T; q[:, 1] -= .22*(V[:, 0]/L)**2*L*abs(math.cos(a)); poe(q+[rng.normal(0, .10), -.49, r*.004], F, cor_folha(V, [(.10, .21, .03), (.14, .25, .045), (.07, .15, .025), (.26, .28, .07)][rng.choice(4, p=[.4, .3, .22, .08])], L))
    malha("mato", mat("m", trans=.3, rough=.4)); luz(1.6); cam(1.62 if s == 0 else 1.36, 0, .30 if s == 0 else .18); sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = TAM; vl = sc.view_layers[0]; vl.use_pass_normal = True
sc.render.image_settings.media_type = "MULTI_LAYER_IMAGE"; sc.render.image_settings.file_format = "OPEN_EXR_MULTILAYER"; sc.render.filepath = OUT+Q+".exr"; bpy.ops.render.render(write_still=True); print("ok", Q)
