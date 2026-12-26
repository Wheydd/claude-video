# cenários do filme do buda de ouro (Tailândia). python cena_buda.py patio|obra|racha|estouro|ouro|pronto|antigo|partes|campo|porco|chave|sotao [ver]
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from b3 import *; import buda3 as BU
modo = sys.argv[1]; limpa(); g = np.random.default_rng(11); PI = math.pi; EB = .85      # escala da estátua (2,9 m)
def gira(P, a, x=0, y=0, z=0, e=1): P = np.asarray(P, float)*e; return np.stack([P[:, 0]*math.cos(a)+P[:, 2]*math.sin(a)+x, P[:, 1]+y, -P[:, 0]*math.sin(a)+P[:, 2]*math.cos(a)+z], -1)
VF = lambda q, a, x=0, y=0, z=0, e=1: (gira(q[0], a, x, y, z, e), q[1])
MT = dict(
 ouro=lambda: mat("ouro", ((0, (.74, .40, .085)), (.6, (.92, .56, .16)), (1, (1.0, .70, .26))), esc=2.4, bump=.05, besc=34, metal=1, rug=(.13, .27)),
 ourob=lambda: mat("ourob", ((0, (.74, .40, .085)), (1, (1.0, .70, .26))), esc=2.4, bump=.05, metal=1, rug=(.2, .3), emis=(1, .50, .09), forca=5.5 if modo == "racha" else 2.2),
 gesso=lambda: mat("gesso", ((0, (.17, .145, .115)), (.35, (.36, .32, .26)), (.7, (.50, .46, .39)), (1, (.62, .58, .50))), esc=1.7, bump=.7, besc=12, rug=(.8, .96), dist=.018),
 mad=lambda: mat("mad", ((0, (.05, .028, .016)), (.5, (.16, .092, .05)), (1, (.30, .19, .11))), esc=3, estica=(3, .5, 3), bump=.6, besc=16, rug=(.5, .8), dist=.01, rand=.3),
 teca=lambda: mat("teca", ((0, (.10, .042, .018)), (.5, (.22, .10, .045)), (1, (.36, .18, .085))), esc=2.2, estica=(4, 4, .35), bump=.25, besc=18, rug=(.16, .38), dist=.006, coat=.3, rand=.25),
 zinco=lambda: mat("zinco", ((0, (.20, .075, .032)), (.38, (.33, .17, .10)), (.55, (.36, .37, .38)), (1, (.60, .62, .64))), esc=1.5, bump=.25, besc=18, metal=.55, rug=(.35, .75)),
 tijolo=lambda: mat("tijolo", ((0, (.17, .055, .032)), (.5, (.36, .13, .075)), (1, (.52, .25, .16))), esc=3, bump=.8, besc=14, rug=(.8, .95), dist=.015, rand=.35),
 cal=lambda: mat("cal", ((0, (.50, .45, .37)), (.4, (.74, .70, .62)), (1, (.86, .83, .76))), esc=1.4, bump=.3, besc=14, rug=(.7, .9)),
 telha=lambda: mat("telhal", ((0, (.38, .085, .022)), (.5, (.66, .19, .045)), (1, (.86, .34, .09))), esc=5, bump=.4, besc=30, rug=(.25, .5), coat=.4),
 verde=lambda: mat("telhav", ((0, (.012, .10, .055)), (1, (.04, .25, .12))), esc=5, bump=.4, besc=30, rug=(.2, .42), coat=.5),
 azul=lambda: mat("azulm", ((0, (.015, .07, .16)), (1, (.04, .19, .34))), esc=4, bump=.2, rug=(.2, .4), coat=.5),
 laca=lambda: mat("laca", ((0, (.17, .010, .008)), (.5, (.36, .024, .014)), (1, (.50, .05, .024))), esc=1.6, bump=.08, besc=18, rug=(.14, .30), coat=.5),
 terra=lambda: mat("terra", ((0, (.13, .070, .036)), (.5, (.27, .155, .085)), (1, (.42, .27, .16))), esc=.9, bump=1, besc=9, rug=(.85, .97), dist=.03),
 grama=lambda: mat("grama", ((0, (.035, .075, .014)), (.5, (.09, .17, .03)), (1, (.20, .28, .06))), esc=1.2, bump=1, besc=12, rug=(.6, .9), dist=.05),
 folha=lambda: mat("folha", ((0, (.018, .060, .010)), (.5, (.06, .16, .022)), (1, (.17, .32, .05))), esc=2, bump=.1, rug=(.28, .5), rand=.35),
 pedra=lambda: mat("pedra", ((0, (.16, .13, .11)), (.5, (.30, .26, .22)), (1, (.46, .41, .35))), esc=2.2, bump=.8, besc=9, rug=(.7, .95), dist=.02, rand=.2),
 corda=lambda: mat("corda", ((0, (.30, .20, .10)), (1, (.60, .45, .26))), esc=9, estica=(1, 1, 1), bump=.9, besc=60, rug=(.8, .95), dist=.008),
 bambu=lambda: mat("bambu", ((0, (.30, .22, .07)), (.5, (.52, .40, .15)), (1, (.68, .56, .25))), esc=2, bump=.2, besc=20, rug=(.3, .55), rand=.3),
 ferro=lambda: mat("ferro", ((0, (.02, .02, .022)), (1, (.09, .08, .075))), esc=6, bump=.4, metal=.7, rug=(.35, .65)),
 flor=lambda: mat("flor", ((0, (.62, .02, .17)), (1, (.95, .14, .40))), esc=3, bump=0, rug=(.5, .7), rand=.4))
T_ = lambda n: MT[n]()
# ---------- a estátua ----------
def tr(P, y0=0, rot=None, x=0, z=0):
    P = np.asarray(P, float)*EB
    if rot is not None: P = P@np.asarray(rot).T
    return P+[x, y0, z]
def estatua(y0, x=0, z=0, rot=None, perto=0, m='ouro'): r = BU.tudo(); return [malha("est", tr(r["bV"], y0, rot, x, z), r["bF"], T_(m), perto=perto), malha("esc", tr(r["cV"], y0, rot, x, z), r["cF"], T_(m), perto=perto)]
def gesso(y0, x=0, z=0, rot=None, perto=0, folga=0., n=90):     # cada lasca é um objeto com origem no próprio centro
    O = []
    for V, F, m, nn in BU.lascas(n): c = tr(m[None], y0, rot, x, z)[0]; q = nn if rot is None else np.asarray(rot)@nn; o = malha("lasca", tr(V, y0, rot, x, z)-c, F, T_("gesso"), liso=False, perto=perto); o.location = Vector(B(c+q*folga)); O.append((o, c, q, m))
    return O
def lotus(y, a=1.30, b=.92, m="ouro", n=26, h=.42):    # pedestal de pétalas, elíptico
    L = [];
    for hh, r in (((0, .10), 1.16), ((.10, .06), 1.08), ((h-.05, .06), 1.06)): V, F = torno([(0, .001), (0, 1), (hh[1], 1), (hh[1], .001)], 90); L.append((V*[a*r, 1, b*r]+[0, y+hh[0], 0], F))
    V, F = torno([(0, .92), (h*.5, .80), (h, .94)], 90); L.append((V*[a, 1, b]+[0, y, 0], F))
    for s, y1 in ((1, y+.16), (-1, y+h-.05)):
        for i in range(n):
            t = i/n*2*PI+(0 if s > 0 else PI/n); u, v = np.meshgrid(np.linspace(-1, 1, 11), np.linspace(0, 1, 11)); w = .165*np.sin(PI*np.clip(v*.80+.20, 0, 1))**.7*(1-.15*v); P = np.stack([u*w, v*.21, .05*np.sin(v*2.2)+.050*(1-u*u)*np.sin(PI*np.clip(v*.85+.12, 0, 1))], -1).reshape(-1, 3); P[:, 1] *= s; i_ = np.arange(10*11).reshape(10, 11)[:, :-1].ravel(); L.append((gira(P*[a, 1, 1], t, math.sin(t)*a*.93, y1, math.cos(t)*b*.93), np.stack([i_, i_+1, i_+12, i_+11], -1).tolist()))
    V, F = junta(L); return malha("lotus", V, F, T_(m))
# ---------- arquitetura e plantas ----------
def telhado_tai(w, d, h, y0, m1, m2, nivel=3):     # telhado tailandês em camadas: cumeeira ao longo de z, frontão em +z
    A = dict(t=[], b=[], o=[])
    for k in range(nivel):
        e = 1-.20*k; W, D, y = w*e, d*(1.0-.16*k), y0+k*h*.20; u = np.linspace(0, 1, 26)
        for s in (-1, 1):
            q = np.linspace(-1, 1, 120); U, Q = np.meshgrid(u, q, indexing="ij"); X = s*U*W/2; Y = y+h*(1-U)**1.45+.012*abs(np.sin(U*60)); P = np.stack([X, Y+.010*np.sin(Q*D*22), Q*D/2], -1).reshape(-1, 3); i = np.arange(25*120).reshape(25, 120)[:, :-1].ravel(); f = np.stack([i, i+120, i+121, i+1], -1); bd = (U.reshape(-1)[i] > .80) | (abs(Q.reshape(-1)[i]) > .94) | (U.reshape(-1)[i] < .06); A["t"].append((P, f[~bd].tolist())); A["b"].append((P, f[bd].tolist()))
            for z in (D/2, -D/2): A["o"].append(tubo([[s*t*W/2, y+h*(1-t)**1.45+.05+.05*abs(math.sin(t*16)), z] for t in np.linspace(0, 1, 34)]+[[s*(W/2+.16), y+.12, z], [s*(W/2+.22), y+.38, z]], .055, 8))
        for z, q in ((D/2, 1), (-D/2, -1)): A["o"].append(tubo([[0, y+h, z], [0, y+h+.25, z+q*.16], [0, y+h+.62, z+q*.12], [0, y+h+1.0, z+q*.34]], [.09, .075, .05, .012], 8))
        F_ = []; V_ = [[0, y+h-.05, D/2-.06]]+[[t*W/2*.97, y+h*(1-abs(t))**1.45-.05, D/2-.06] for t in np.linspace(-1, 1, 41)]; A["o" if k == nivel-1 else "g"] = A.get("o" if k == nivel-1 else "g", [])+[(np.array(V_), [[0, i+1, i+2] for i in range(40)])]
    return A
def templo(x, z, a, e=1, y=0):
    w, d, h = 6.4, 10, 3.6; J = lambda L, m, l=False: malha("tp", *VF(junta(L), a, x, y, z, e), T_(m), liso=l); J([cx(0, .7, 0, w, h, d)], "cal"); J([cx(0, 0, 0, w+2.2, .35, d+2.6, .05), cx(0, .35, 0, w+1.5, .35, d+1.8, .05)]+[cx(0, i*.175, d/2+1.9-i*.3, 2.2, .175, .34) for i in range(4)], "pedra"); J([cx(s*(w/2+.45), .7, -d/2+i*d/6, .36, h, .36, .03) for s in (-1, 1) for i in range(7)]+[cx(-w/2+i*w/3, .7, d/2+.75, .36, h, .36, .03) for i in range(4)], "cal")
    J([cx(s*(w/2+.45), .7+q, -d/2+i*d/6, .46, .16, .46, .02) for s in (-1, 1) for i in range(7) for q in (0, h-.16)]+[cx(-w/2+i*w/3, .7+q, d/2+.75, .46, .16, .46, .02) for i in range(4) for q in (0, h-.16)]+[cx(q, .7, d/2+.02, 1.5 if q == 0 else 1.0, 2.7 if q == 0 else 2.1, .08, .02) for q in (-2, 0, 2)]+[cx(s*(w/2+.02), 1.3, -d/2+(i+.5)*d/6, .08, 1.8, .9, .02) for s in (-1, 1) for i in range(6)], "ouro"); J([cx(q, .8, d/2+.05, 1.2 if q == 0 else .74, 2.4 if q == 0 else 1.8, .08) for q in (-2, 0, 2)]+[cx(s*(w/2+.05), 1.42, -d/2+(i+.5)*d/6, .08, 1.55, .66) for s in (-1, 1) for i in range(6)], "laca")
    A = telhado_tai(w+2.4, d+3.4, 3.4, .7+h, "telha", "verde"); J(A["t"], "telha", True); J(A["b"], "verde", True); J(A["o"], "ouro", True); J(A["g"], "azul")
def chedi(x, z, e=1, m="ouro", y=0): p = [(0, 2.4), (.4, 2.4), (.4, 2.15), (.8, 2.15), (.8, 1.9), (1.2, 1.9), (1.2, 1.62), (1.5, 1.66), (1.6, 1.5), (1.75, 1.55), (1.85, 1.42), (2.5, 1.34), (3.1, 1.14), (3.5, .82), (3.7, .56), (3.72, .74), (4.1, .74), (4.12, .42)]+[(4.15+i*.13+j*.065, (.44-.027*i)*(1 if j == 0 else .84)) for i in range(14) for j in (0, 1)]+[(6.1, .06), (7.6, .012)]; V, F = torno(p, 48); malha("chedi", V*e+[x, y, z], F, T_(m))
def moldes_palma():
    def fronde(seed, L=2.6):
        r = np.random.default_rng(seed); V, F = [], []; t = np.linspace(0, 1, 34); C_ = np.stack([t*L*.92, .55*t*L*.55-1.05*t**2*L*.55, 0*t], -1); a = tubo(C_, .028*(1-t*.85)+.004, 5); V += a[0].tolist(); F += a[1]
        for i in range(3, 34):
            for s in (-1, 1): p = C_[i]; l = .62*math.sin(PI*(.12+.84*t[i]))+.05; dd = np.array([.55, -.42-.25*r.random(), s*1.0]); dd /= np.linalg.norm(dd); n = np.array([.9, .1, -s*.4])*.036; k = len(V); q = p+dd*l*.5+[0, .05, 0]; V += [p-n*.6, p+n*.6, q+n, q-n, p+dd*l+[0, -.06, 0]]; F += [[k, k+1, k+2, k+3], [k+3, k+2, k+4]]
        return np.array(V), F
    return [fora(malha(f"fr{i}", *fronde(i), T_("folha"), idx=2)) for i in range(3)]
def palma(M_, x, z, h, seed=0, y=0, e=1):
    r = np.random.default_rng(seed); a, k = r.uniform(0, 6.28), h*r.uniform(.05, .20); t = np.linspace(0, 1, 40); P = np.stack([x+math.cos(a)*k*t**2, y+t*h, z+math.sin(a)*k*t**2], -1); malha("pt", *tubo(P, .16*e*(1-.42*t)+.10*np.exp(-t*14)+.012*np.sin(t*h*16), 10), T_("pedra")); p = P[-1]
    for i in range(17): o = copia(M_[i % 3], p, e*r.uniform(.85, 1.15), i*2.4+r.uniform(-.2, .2), rz=.62-1.15*(i/17)**1.1); o.hide_render = False
def bananeira(x, z, h=2.4, seed=0, y=0):
    r = np.random.default_rng(seed); L = []
    for i in range(8):
        a = i*2.4+r.uniform(-.3, .3); l = h*r.uniform(.62, .85); t = np.linspace(0, 1, 16); u = np.linspace(-1, 1, 9); T, U = np.meshgrid(t, u, indexing="ij"); w = .27*np.sin(PI*np.clip(.06+.92*T, 0, 1))**.6; X = T*l*.80; Y = h*.42+T*l*.85-(T**2)*l*(.72+.35*r.random()); P = np.stack([X, Y-abs(U)*.10*(1+.3*np.sin(T*40)), U*w], -1).reshape(-1, 3); k = np.arange(15*9).reshape(15, 9)[:, :-1].ravel(); L.append((gira(P, a), np.stack([k, k+1, k+10, k+9], -1).tolist()))
    V, F = junta(L); malha("ban", V+[x, y, z], F, T_("folha"), idx=2); malha("bant", *tubo([[x, y, z], [x, y+h*.45, z]], [.12, .07], 10), T_("bambu"))
def arbusto(x, z, e, seed, m="flor", y=0):
    r = np.random.default_rng(seed)
    for mm, n, s in (("folha", 900, .055), (m, 520, .045)):
        d = r.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; c = d*(r.random(n)[:, None]**.33)*[1, .8, 1]*(1.06 if mm != "folha" else 1); V, F = [], []
        for p in c: q = r.normal(size=3); q /= np.linalg.norm(q); t = np.cross(q, r.normal(size=3)); t /= np.linalg.norm(t); k = len(V); V += [p-q*s, p-t*s*.8, p+q*s, p+t*s*.8]; F.append([k, k+1, k+2, k+3])
        malha("arb", np.array(V)*e+[x, y+.72*e, z], F, T_(mm), idx=2)
def capins(n, f, ex=1):
    CP = [fora(malha(f"cap{i}", *capim(i, 46, .30, .22, .008), T_("folha"), idx=2)) for i in range(4)]; k = 0
    while k < n:
        x, z = f()
        if x is None: continue
        copia(CP[k % 4], [x, -.02, z], g.uniform(.5, 1.3)*ex, g.uniform(0, 6)).hide_render = False; k += 1
def jarro(x, z, e=1, m="tijolo", y=0): V, F = torno([(0, .16), (.03, .20), (.22, .30), (.42, .29), (.56, .19), (.60, .20), (.64, .235), (.66, .22), (.60, .16), (.4, .22)], 40); malha("jar", V*e+[x, y, z], F, T_(m))
def caixote(x, z, s, ry, y=0):
    L = []
    for k in range(4): L += [cx(0, s*(.02+k*.245), q*s/2, s, s*.21, .022, .003) for q in (-1, 1)]+[cx(q*s/2, s*(.02+k*.245), 0, .022, s*.21, s, .003) for q in (-1, 1)]
    L += [cx(a*s/2, 0, b*s/2, .05, s, .05, .004) for a in (-1, 1) for b in (-1, 1)]; malha("cxt", *VF(junta(L), ry, x, y, z), T_("mad"), liso=False)
al = lambda *v: dict(zip(("az", "el", "r", "x", "y", "z"), v)); ver = "ver" in sys.argv; KW = dict(over=1.14, larg=1080, amostras=28)
def filma(nome, n, fn, passo=2, antes=None, **k):     # sequência com objetos que se mexem; "ver t1,t2" = prova pequena
    if ver:
        for t in [float(q) for q in (sys.argv[3] if len(sys.argv) > 3 else "0").split(",")]:
            if antes: antes(t); bpy.context.view_layer.update()
            placa(f"v_{nome}{int(t)}", **{**dict(over=1.14, larg=400, amostras=20), **k, **fn(t)})
        return
    seq(nome, n, fn, passo=passo, antes=antes, **{**KW, **k})
def arco(nome, n, a0, a1, el, r, y, passo=1, **k): filma(nome, n, lambda t: al(a0+(a1-a0)*t/max(1, n-1), el, r, 0, y, 0), passo, **k)
def uma(nome, **k): placa(("v_" if ver else "")+nome, over=1.18, larg=520 if ver else 1440, amostras=30, **k)
def inteira(y0, x=0, z=0, rot=None, perto=0): r = BU.tudo(); return malha("ges", tr(r["gV"], y0, rot, x, z), r["gF"], T_("gesso"), perto=perto)      # gesso velho sem rachadura
def apaga(o): bpy.data.objects.remove(o, do_unlink=True)
S_ = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
def pose(o, R=np.eye(3), t=(0, 0, 0)): from mathutils import Matrix; M = np.eye(4); M[:3, :3] = S_@R@S_.T; M[:3, 3] = S_@np.asarray(t, float); o.matrix_world = Matrix(M.tolist())
def rot(e, a): e = np.asarray(e, float); e = e/np.linalg.norm(e); K = np.array([[0, -e[2], e[1]], [e[2], 0, -e[0]], [-e[1], e[0], 0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
sm = lambda t, a, b: (lambda u: u*u*(3-2*u))(min(1, max(0, (t-a)/(b-a))))
exec(open(__file__.rsplit("/", 1)[0]+"/cena_buda_"+("obra" if modo in ("sobe", "racha", "tira", "estou", "gira", "dentro") else "templo" if modo in ("hoje", "partes") else modo)+".py").read())
