# fazenda de trigo na Austrália, 360 graus. python fazenda.py placa...
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from b3 import *
quais = sys.argv[1:] or None; limpa(); g = np.random.default_rng(11); tem = lambda *n: not quais or any(q in quais for q in n)
# estrada: faixa ao longo de x em z = -11 (o caminhão corre nela)
ZE = -11.0
def H(x, z): r = np.hypot(x, z); return .05*fbm(x*.5, z*.5, 4)*np.clip(r/7, .15, 1)+np.clip(r-45, 0, None)*.02*(1+fbm(x*.02+5, z*.02, 4)) - .05*np.exp(-((z-ZE)/1.9)**2)
limpo = lambda x, z: np.maximum(np.clip(1.25-np.hypot(x, z*1.0)/5.6+.16*fbm(x*.6, z*.6, 3), 0, 1)*3, np.clip(1.5-(lambda q: np.where(q > 0, q/4.2, -q/1.6))(z-ZE+.4*fbm(x*.15, z*0+2, 2)), 0, 1)*2).clip(0, 1)
terra = mat("terra", ((0, (.18, .075, .032)), (.5, (.30, .135, .058)), (1, (.42, .22, .105))), esc=1.3, bump=1, besc=8, rug=(.8, .97), dist=.05, attr=("palha", (.46, .30, .095), .9))
def Hs(x, z): return H(x, z)+.02*fbm(x*3, z*3, 4)+.012*fbm(x*11, z*11, 3)-.035*(np.exp(-((z-ZE-.85)/.16)**2)+np.exp(-((z-ZE+.85)/.16)**2))
xs, zs = esp(-420, 420, 700, 0, 4.2), esp(-420, 420, 700, -3, 4.2); V, F = grade(xs, zs, Hs); malha("chao", V, F, terra, attr=("palha", 1-limpo(V[:, 0], V[:, 2])))
# trigo
def trigo(seed, n=34, r=.34, h=.92, w=.006):
    g = np.random.default_rng(seed); V, F = [], []
    def fita(P, W):
        k = len(V)
        for p, w_, s in zip(P, W, [np.array([math.cos(a0), 0, math.sin(a0)])]*len(P)): V.extend([p-s*w_, p+s*w_])
        for i in range(len(P)-1): F.append([k+2*i, k+2*i+1, k+2*i+3, k+2*i+2])
    for i in range(n):
        a, d = g.uniform(0, 6.28), r*g.random()**.5; p = np.array([math.cos(a)*d, 0, math.sin(a)*d]); q = g.normal(size=3)*np.array([.16, 0, .16]); l = h*g.uniform(.78, 1.12); a0 = g.uniform(0, 3.14); tt = np.linspace(0, 1, 5); P = [p+q*t*t+np.array([0, l*t, 0]) for t in tt]; fita(P, [w]*5)
        top = P[-1]; dr = q*1.6+np.array([0, .8, 0]); dr /= np.linalg.norm(dr); fita([top, top+dr*.03, top+dr*.08, top+dr*.125], [.005, .017, .015, .003]); a0 += 1.57; fita([top, top+dr*.03, top+dr*.08, top+dr*.125], [.005, .017, .015, .003])
        for _ in range(5): b = top+dr*g.uniform(.03, .11); e = b+(dr+g.normal(size=3)*.28)*.10; k = len(V); s = np.array([.0016, 0, .0016]); V.extend([b-s, b+s, e]); F.append([k, k+1, k+2])
        if g.random() < .6: a0 = g.uniform(0, 3.14); b = P[2]; o = np.array([math.cos(a0+1.5), 0, math.sin(a0+1.5)]); fita([b, b+o*.10+[0, .07, 0], b+o*.22+[0, -.02, 0]], [.006, .007, .001])
    return np.array(V), F
tr = mat("trigo", ((0, (.26, .145, .035)), (.5, (.54, .345, .092)), (1, (.76, .55, .20))), esc=1.5, bump=0, rug=(.5, .75), rand=.5, sub=0); TG = [fora(malha(f"tg{i}", *trigo(i), tr, idx=2)) for i in range(5)]
# manchas de longe: vários pés numa malha só
def mancha(seed, L=3.0, n=52):
    g = np.random.default_rng(seed+90); Q = []
    for i in range(n): v, f = trigo(seed*7+i % 6, 13, .30, .92, .010); a = g.uniform(0, 6); c, s = math.cos(a), math.sin(a); Q.append((np.stack([v[:, 0]*c+v[:, 2]*s+g.uniform(-L/2, L/2), v[:, 1]*g.uniform(.85, 1.1), -v[:, 0]*s+v[:, 2]*c+g.uniform(-L/2, L/2)], -1), f))
    return junta(Q)
MC = [fora(malha(f"mc{i}", *mancha(i), tr, idx=2)) for i in range(3)]
n = 0
for i in range(26000):
    a, r = g.uniform(0, 6.283), 3.6+(26-3.6)*g.random()**.62; x, z = r*math.cos(a), r*math.sin(a)
    if g.random() < limpo(np.array(x), np.array(z))*1.4: continue
    if r > 13 and g.random() < .55: continue
    o = copia(TG[i % 5], [x, float(H(np.array(x), np.array(z)))-.03, z], g.uniform(.82, 1.12), g.uniform(0, 6)); o.hide_render = False; n += 1
for x in np.arange(-93, 94, 2.9):
    for z in np.arange(-93, 94, 2.9):
        r = math.hypot(x, z)
        if r < 12.5 or r > 92 or abs(z-ZE) < 3.4: continue
        o = copia(MC[int(g.integers(3))], [x+g.uniform(-.4, .4), float(H(np.array(x), np.array(z)))-.02, z+g.uniform(-.4, .4)], (1.05, g.uniform(.9, 1.1), 1.05), int(g.integers(4))*1.5708); o.hide_render = False
print("trigo", n)
# eucaliptos
casca = mat("casca", ((0, (.20, .15, .115)), (.5, (.42, .36, .30)), (1, (.62, .56, .48))), esc=2.2, estica=(1, 1, .3), bump=.6, besc=8, rug=(.7, .9), dist=.03); folha = mat("folha", ((0, (.030, .052, .022)), (.5, (.075, .115, .045)), (1, (.17, .20, .085))), esc=3, bump=0, rug=(.4, .65), rand=.45)
def copa(seed, n=900, R=1):
    g = np.random.default_rng(seed); d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; c = d*(g.random(n)[:, None]**.33)*[R, R*.62, R]; V, F = [], []
    for p in c: q = g.normal(size=3)*[.5, .3, .5]+[0, -.8, 0]; q /= np.linalg.norm(q); s = np.cross(q, g.normal(size=3)); s /= np.linalg.norm(s); l = g.uniform(.10, .19); k = len(V); V += [p, p+q*l*.5-s*.017, p+q*l*.5+s*.017, p+q*l]; F += [[k, k+1, k+3, k+2]]
    return np.array(V), F
CO = [fora(malha(f"co{i}", *copa(i), folha, idx=2)) for i in range(3)]
def euc(x, z, h, seed):
    g = np.random.default_rng(seed); y0 = float(H(np.array(x), np.array(z)))-.2; L = []; pts = []; P = np.array([0., 0, 0]); D = np.array([g.uniform(-.2, .2), 1, g.uniform(-.2, .2)])
    def ramo(p, d, l, r, nv):
        q = [p]; dd = d/np.linalg.norm(d)
        for i in range(5): dd = dd+g.normal(size=3)*.13+[0, .05, 0]; dd /= np.linalg.norm(dd); q.append(q[-1]+dd*l/5)
        L.append(tubo(q, np.linspace(r, r*.6, 6), 9))
        if nv == 0: pts.append((q[-1], l)); pts.append((q[3], l*.8)); return
        for k in range(3 if nv == 2 else 2): a = g.uniform(0, 6.28); e = np.array([math.cos(a)*.75, .75, math.sin(a)*.75]); ramo(q[-1] if k else q[-2], dd*.45+e, l*.62, r*.55, nv-1)
    ramo(P, D, h*.45, h*.032, 2); V, F = junta(L); malha("euc", V+[x, y0, z], F, casca)
    for i, (p, l) in enumerate(pts): o = copia(CO[i % 3], p+[x, y0, z], h*g.uniform(.13, .19), i*1.7); o.hide_render = False
for i, (x, z, h) in enumerate([(-9.5, -17, 9), (17, -19, 10), (23, 4, 9), (-20, 9, 10), (8, 21, 9), (-7, 26, 11), (34, 22, 12), (-36, -12, 12), (-30, 32, 12), (30, -34, 13), (-24, -40, 14), (4, -46, 13), (52, -8, 13), (-55, 14, 14), (12, 55, 14), (48, 48, 15), (-50, -48, 15)]): euc(x, z, h, i)
# celeiro vermelho com telhado de zinco
tab = mat("tabua", ((0, (.10, .018, .012)), (.5, (.25, .040, .024)), (1, (.38, .095, .055))), esc=2.5, estica=(3, 3, .35), bump=.6, besc=12, rug=(.7, .92), dist=.02, rand=.2); zin = mat("zinco", ((0, (.20, .12, .085)), (.4, (.36, .33, .31)), (1, (.60, .60, .58))), esc=1.1, bump=.2, metal=.65, rug=(.30, .55)); esc_ = mat("escuro", ((0, (.012, .010, .010)), (1, (.03, .025, .022))), esc=3, bump=.2); bra = mat("branca", ((0, (.55, .50, .42)), (1, (.78, .74, .66))), esc=3, bump=.3, besc=16, rug=(.6, .85)); mad = mat("mad", ((0, (.11, .070, .042)), (.5, (.24, .165, .105)), (1, (.38, .28, .19))), esc=3, estica=(3, 3, .4), bump=.6, besc=14, rug=(.75, .92), dist=.02)
def gira(P, a, x, y, z): c, s = math.cos(a), math.sin(a); return np.stack([P[:, 0]*c+P[:, 2]*s+x, P[:, 1]+y, -P[:, 0]*s+P[:, 2]*c+z], -1)
def celeiro(x, z, a, W=8, D=11, h=4.2, h2=7.0, cor=tab):
    y = float(H(np.array(x), np.array(z)))-.1; n = int(W/.25); L = []
    for s in (-1, 1):
        for i in range(n): u = -W/2+(i+.5)*W/n; L.append(cx(u, 0, s*D/2, W/n-.015, h+(h2-h)*(1-abs(u)/(W/2))-.05, .06))
        for i in range(int(D/.25)): L.append(cx(s*W/2, 0, -D/2+(i+.5)*.25, .06, h, .235))
    V, F = junta(L); malha("cel", gira(V, a, x, y, z), F, cor, liso=False); T = []
    for s in (-1, 1): u = np.linspace(0, 1, 2); m = 150; zz = np.linspace(-D/2-.5, D/2+.5, m); P = np.array([[s*(q*(W/2+.55)), h2+.12-(h2-h)*q*(W/2+.55)/(W/2)+.035*math.sin(k*2.1), zz[k]] for q in (0, 1) for k in range(m)]); T.append((P, [[k, k+1, m+k+1, m+k] for k in range(m-1)]))
    V, F = junta(T); malha("tel", gira(V, a, x, y, z), F, zin)
    V, F = junta([cx(0, 0, D/2+.05, 3.0, 3.3, .05), cx(0, 4.5, D/2+.05, 1.1, 1.1, .05)]); malha("porta", gira(V, a, x, y, z), F, esc_, liso=False); K = [cx(-1.55, 0, D/2+.1, .14, 3.4, .07), cx(1.55, 0, D/2+.1, .14, 3.4, .07), cx(0, 3.3, D/2+.1, 3.24, .14, .07), cx(0, 4.4, D/2+.1, 1.4, .1, .07), cx(0, 5.6, D/2+.1, 1.4, .1, .07)]+[cx(s*W/2, 0, t*D/2, .2, h, .2) for s in (-1, 1) for t in (-1, 1)]; V, F = junta(K); malha("mold", gira(V, a, x, y, z), F, bra, liso=False)
celeiro(-19, -25, .5); celeiro(24, 26, 3.6, 5, 7, 3, 4.6, mad)
# casa com varanda
def casa(x, z, a):
    y = float(H(np.array(x), np.array(z)))-.1; V, F = junta([cx(0, .4+i*.2, 0, 8, .19, 5.2) for i in range(14)]); malha("casa", gira(V, a, x, y, z), F, bra, liso=False); T = []
    for (y0, d0, y1, d1) in ((3.2, 4.0, 5.2, .0), (2.55, 5.2, 3.15, 2.9)):
        for s in (-1, 1): m = 120; X_ = np.linspace(-4.7, 4.7, m); P = np.array([[X_[k], yy+.03*math.sin(k*2.1), s*dd] for yy, dd in ((y1, d1), (y0, d0)) for k in range(m)]); T.append((P, [[k, k+1, m+k+1, m+k] for k in range(m-1)]))
    V, F = junta(T); malha("tcasa", gira(V, a, x, y, z), F, zin); V, F = junta([cx(-4.4+i*1.76, .3, s*4.9, .1, 2.4, .1) for i in range(6) for s in (-1, 1)]+[cx(0, .2, 0, 9, .15, 10)]+[cx(-4.4+i*.2, .3, 4.9, .04, .8, .03) for i in range(45) if not 18 < i < 27]+[cx(-1.6+s*2.45, 1.08, 4.9, 3.6 if s < 0 else 2.5, .06, .06) for s in (-.4, 1.8)]); malha("var", gira(V, a, x, y, z), F, mad, liso=False); V, F = junta([cx(-2.4, 1.3, 2.62, 1, 1.2, .05), cx(2.4, 1.3, 2.62, 1, 1.2, .05), cx(0, .4, 2.62, 1, 2.1, .05)]); malha("jan", gira(V, a, x, y, z), F, esc_, liso=False)
casa(-27, 17, 2.1)
# cata-vento de fazenda e caixa d'água
def catavento(x, z, h=9.5):
    y = float(H(np.array(x), np.array(z)))-.1; L = []; q = lambda t: .95*(1-t)+.12*t
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): L.append(tubo([[a*q(0), 0, b*q(0)], [a*q(1), h, b*q(1)]], .045, 6))
    C = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for i in range(7):
        t, u = i/7, (i+1)/7
        for k in range(4): a, b = C[k], C[(k+1) % 4]; L += [tubo([[a[0]*q(t), h*t, a[1]*q(t)], [b[0]*q(t), h*t, b[1]*q(t)]], .022, 5), tubo([[a[0]*q(t), h*t, a[1]*q(t)], [b[0]*q(u), h*u, b[1]*q(u)]], .014, 5)]
    V, F = junta(L); malha("torre", V+[x, y, z], F, zin); L = []
    for i in range(18): a = i*6.2832/18; c, s = math.cos(a), math.sin(a); P = []; [P.append([c*r-s*w, s*r+c*w, .10*w/.2+dz]) for r, ww in ((.45, .10), (1.55, .235)) for w in (-ww, ww) for dz in (0, .012)]; L.append((np.array(P), [[0, 2, 6, 4], [1, 5, 7, 3], [0, 4, 5, 1], [2, 3, 7, 6], [4, 6, 7, 5]]))
    th = np.linspace(0, 6.2832, 40); L += [tubo(np.stack([r*np.cos(th), r*np.sin(th), 0*th+.03], -1), .02, 5, False) for r in (.55, 1.25)]; V, F = junta(L); pa = malha("pas", gira(V, .35, 0, 0, 0)*1.0, F, zin, liso=False); pa.location = Vector(B(np.array([x+.12, y+h+.35, z+.4]))); L = [tubo([[0, .35, .4], [0, .35, -1.9]], .04, 8), cx(0, .02, -2.1, .03, .75, 1.0)]; V, F = junta(L); malha("rabo", gira(V, .35, x, y+h, z), F, zin, liso=False)
catavento(10.5, -21); catavento(-13, 40, 11)
x, z = 14.2, -22.5; y = float(H(np.array(x), np.array(z))); malha("tq", *torno([(1.6, 1.3), (1.62, 1.35)]+[(1.62+i*.05, 1.35+.03*math.sin(i*2.1)) for i in range(36)]+[(3.42, 1.4), (3.9, .05)], 40, x, y, z), zin); malha("tqp", *junta([tubo([[x+a, y-.1, z+b], [x+a*.95, y+1.62, z+b*.95]], .09, 8) for a in (-1, 1) for b in (-1, 1)]), mad)
# cerca
L = []; W_ = []
for (x0, z0, x1, z1) in ((-60, -14.2, 60, -14.2),):
    m = int(math.hypot(x1-x0, z1-z0)/2.6); Q = []
    for i in range(m+1): x, z = x0+(x1-x0)*i/m, z0+(z1-z0)*i/m; y = float(H(np.array(x), np.array(z))); L.append(tubo([[x+g.normal(0, .03), y-.2, z], [x+g.normal(0, .05), y+1.25, z+g.normal(0, .04)]], g.uniform(.05, .07), 7)); Q.append([x, y, z])
    for h in (.4, .75, 1.1): W_.append(tubo(np.array(Q)+[0, h, .06], .007, 4))
malha("cerca", *junta(L), mad); malha("arame", *junta(W_), zin)
# rolos de feno
feno = mat("feno", ((0, (.30, .19, .06)), (1, (.66, .47, .18))), esc=9, onda=(5, 6, "Y"), bump=1, besc=40, rug=(.8, .95), dist=.03)
for i, (x, z, a) in enumerate([(7.2, 7.5, .4), (9, 9.4, 1.2), (-9.5, 3.8, 2.), (-6.8, 10.5, .2), (12.5, -3.2, 1.), (15, 13, .3), (-15, -4, .7), (2, 14, 1.9)]): y = float(H(np.array(x), np.array(z))); V, F = torno([(-.62, .0), (-.62, .70), (-.55, .78), (.55, .78), (.62, .70), (.62, 0)], 40); V = V[:, [1, 0, 2]]; malha("feno", gira(V, a, x, y+.74, z), F, feno)
# serra ao longe em toda a volta
serra = mat("serra", ((0, (.10, .065, .045)), (.6, (.20, .12, .075)), (1, (.30, .20, .12))), esc=.03, bump=1, besc=.3, dist=2); th = np.linspace(0, 2*np.pi, 500); rr = np.linspace(330, 520, 40); TH, RR = np.meshgrid(th, rr); hh = np.clip(np.sin((RR-330)/190*np.pi), 0, 1)*(12+16*fbm(np.cos(TH)*5+9, np.sin(TH)*5+RR*.012, 5)); V = np.stack([RR*np.cos(TH), hh-1, RR*np.sin(TH)], -1).reshape(-1, 3); i = np.arange(39*500).reshape(39, 500)[:, :-1].ravel(); malha("serra", V, np.stack([i, i+500, i+501, i+1], -1), serra)
for i in range(260):
    a, r = g.uniform(0, 6.28), g.uniform(1, 6)*g.random()**.4+1.2
    x, z = r*math.cos(a), r*math.sin(a); o = copia(TG[i % 5], [x, float(H(np.array(x), np.array(z)))-.04, z], (.9, g.uniform(.10, .22), .9), g.uniform(0, 6)) if i % 2 else None
    if o: o.hide_render = False
# ---------- metralhadora antiga, caixotes, sacos de areia (só na placa "arma" e "mira")
aco = mat("aco", ((0, (.030, .032, .036)), (1, (.11, .115, .125))), esc=6, bump=.12, besc=50, metal=.9, rug=(.25, .45)); nog = mat("nogueira", ((0, (.07, .028, .012)), (.5, (.17, .072, .030)), (1, (.27, .13, .06))), esc=3, estica=(1, 4, 4), onda=(2, 5, "Z"), bump=.15, rug=(.25, .45), coat=.3); lona = mat("lona", ((0, (.20, .155, .09)), (1, (.40, .32, .20))), esc=4, bump=.8, besc=120, rug=(.85, .97), dist=.008, rand=.25); lat = mat("latao", ((0, (.45, .26, .07)), (1, (.78, .52, .18))), esc=7, bump=.1, metal=1, rug=(.18, .32)); cxm = mat("caixote", ((0, (.10, .095, .045)), (.5, (.17, .165, .08)), (1, (.27, .25, .14))), esc=3, estica=(.5, 3, 3), bump=.5, besc=16, rug=(.6, .85), dist=.012, rand=.2); tin = mat("tinta", ((0, (.62, .55, .38)), (1, (.80, .73, .55))), esc=14, bump=.1)
def arma(x, y, z, a, e=1, inc=0):   # cano aponta para +x local
    R = lambda V: gira(np.stack([V[:, 0]*math.cos(inc)-V[:, 1]*math.sin(inc), V[:, 0]*math.sin(inc)+V[:, 1]*math.cos(inc), V[:, 2]], -1)*e, a, x, y, z); eixo = lambda p, n=28: (lambda V, F: (V[:, [1, 0, 2]]*[1, 1, 1], F))(*torno(p, n))
    V, F = junta([eixo([(.10, .035), (.10, .052), (.14, .052)]+[(.14+i*.0125, .052 if i % 4 else .047) for i in range(48)]+[(.74, .052), (.78, .040), (.92, .036), (.92, .030)]), eixo([(.92, .016), (1.02, .016), (1.03, .024), (1.07, .024), (1.07, .012)]), cx(-.08, -.045, 0, .42, .085, .06, .008), cx(-.02, .04, 0, .30, .022, .05, .005), cx(.62, .05, 0, .02, .05, .008), cx(-.20, .06, 0, .012, .09, .03), tubo([[-.02, -.05, 0], [-.05, -.10, 0], [-.10, -.11, 0], [-.13, -.05, 0]], .006, 8), cx(.02, .03, .036, .12, .02, .012)]+[tubo([[.60, -.04, 0], [.66, -.30, s*.17]], .010, 8) for s in (-1, 1)]+[cx(.66, -.315, s*.17, .06, .014, .03, .004) for s in (-1, 1)]); malha("aco", R(V), F, aco)
    V, F = torno([(.066, .02), (.066, .165), (.072, .172), (.098, .172), (.104, .165), (.108, .06), (.125, .05), (.128, .0)], 48, -.0, 0, 0); malha("disco", R(V), F, aco); V, F = junta([cx(.155*math.cos(k*6.2832/26), .1045, .155*math.sin(k*6.2832/26)*.88, .022, .008, .02, .003) for k in range(26)]); malha("disco2", R(V), F, aco)
    V, F = junta([(lambda P, Q: (P, Q))(*tubo([[-.26, -.01, 0], [-.36, -.025, 0], [-.50, -.05, 0], [-.66, -.075, 0]], [.030, .036, .050, .058], 16)), tubo([[-.17, -.03, 0], [-.205, -.15, 0]], [.024, .028], 12)]); V[:, 2] *= .62; malha("cor", R(V), F, nog)
def saco(x, y, z, a, s=1): X_, Z_ = np.meshgrid(np.linspace(-1, 1, 26), np.linspace(-1, 1, 18)); k = (np.clip(1-abs(X_)**4, 0, 1)*np.clip(1-abs(Z_)**3, 0, 1))**.45; q = .02*fbm(X_*2+x*3, Z_*2+z*3, 3); P = [np.stack([X_*.33*s, sg*k*.095*s+q*k, Z_*.19*s], -1).reshape(-1, 3) for sg in (1, -1)]; i = np.arange(17*26).reshape(17, 26)[:, :-1].ravel(); f = np.stack([i, i+26, i+27, i+1], -1); V, F = junta([(P[0], f), (P[1], f[:, ::-1])]); malha("saco", gira(V, a, x, y+.09*s, z), F, lona)
def caixote(x, y, z, a, w=.62, h=.34, d=.36, aberto=False):
    P = [cx(0, i*h/3+.004, s*d/2, w, h/3-.008, .022, .003) for i in range(3) for s in (-1, 1)]+[cx(s*w/2, i*h/3+.004, 0, .022, h/3-.008, d-.02, .003) for i in range(3) for s in (-1, 1)]+[cx(s*w*.40, 0, t*(d/2+.016), .05, h, .016, .003) for s in (-1, 1) for t in (-1, 1)]+[cx(0, .0, 0, w-.02, .02, d-.02)]+([] if aberto else [cx(0, h, -d/3+i*d/3, w+.03, .022, d/3-.006, .003) for i in range(3)]); V, F = junta(P); malha("cxt", gira(V, a, x, y, z), F, cxm, liso=False)
    if aberto: V, F = junta([(lambda v, f: (v, f))(*torno([(0, .0), (0, .0125), (.055, .0125), (.062, .008)], 10, -w/2+.05+i*.038, h*.80, -d/2+.05+j*.038)) for i in range(int((w-.08)/.038)) for j in range(int((d-.08)/.038))]); malha("balas", gira(V, a, x, y, z), F, lat)
    c = bpy.data.curves.new("t", "FONT"); c.body = "10.000"; c.size = .13; c.align_x = "CENTER"; c.extrude = .0008; c.materials.append(tin); o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o); q = gira(np.array([[0, h*.36, d/2+.013]]), a, x, y, z)[0]; o.location = Vector(B(q)); o.rotation_euler = (math.pi/2, 0, a); o["perto"] = 0
if tem("arma"):
    XA = 0
    for i in range(5): saco(-.62+i*.36, .0, .0, g.uniform(-.1, .1)); saco(-.62+i*.36, 0, .34, g.uniform(-.1, .1))
    for i in range(4): saco(-.44+i*.36, .17, .17, g.uniform(-.1, .1))
    arma(-.08, .66, .17, .0, 1.0); caixote(1.12, 0, .45, -.45, aberto=True); caixote(-1.12, 0, .40, .5); caixote(-1.10, .37, .38, .32); caixote(.98, 0, -.50, .7)
    for i in range(46): a, r = g.uniform(0, 6.28), g.uniform(.5, 1.7); x, z = r*math.cos(a), .3+r*math.sin(a)*.8; V, F = torno([(0, .0), (0, .0125), (.055, .0125), (.055, .010)], 10); q = g.uniform(0, 6.28); V = np.stack([V[:, 1]*math.cos(q)-V[:, 0]*math.sin(q), V[:, 2]+.014, V[:, 1]*math.sin(q)+V[:, 0]*math.cos(q)], -1); malha("caps", V+[x, float(H(np.array(x), np.array(z)))+.012, z], F, lat)
if tem("mira"):
    for i in range(6): saco(-.9+i*.36, 0, 1.0, g.uniform(-.1, .1))
    for i in range(5): saco(-.72+i*.36, .17, 1.0, g.uniform(-.1, .1))
    arma(0, .66, 1.05, 1.5708, 1.0); caixote(1.45, 0, 1.45, -.3, aberto=True); caixote(-1.5, 0, 1.3, .3)
# ---------- caminhão 1930: comprimento em x (anda para +x), chão y=0
ver = mat("lataria", ((0, (.060, .085, .040)), (1, (.105, .140, .070))), esc=1.5, bump=.06, besc=60, rug=(.22, .42), coat=.5); pneu = mat("pneu", ((0, (.012, .012, .013)), (1, (.035, .032, .030))), esc=9, bump=.4, rug=(.7, .9)); vid = mat("vidro", ((0, (.75, .85, .85)), (1, (.85, .92, .92))), esc=1, bump=0, rug=(.02, .05), trans=.95); farol = mat("farol", ((0, (.8, .75, .6)), (1, (1, .95, .8))), esc=1, bump=0, rug=(.05, .1), emis=(1, .85, .55), forca=1.5); cour = mat("couro", ((0, (.05, .022, .012)), (1, (.12, .06, .035))), esc=5, bump=.3, rug=(.4, .6)); CAM, RODAS = [], []
def caminhao(z0=ZE):
    Q = []; ad = lambda P, m, l=False: Q.append(malha("cam", *junta(P), m, liso=l))
    ad([cx(-.3, .62, 0, 4.9, .14, .75, .02), cx(1.55, .76, 0, 1.25, .62, .92, .06), cx(1.5, 1.36, 0, 1.20, .07, .70, .03), cx(.70, .78, 0, .55, .72, 1.5, .04), cx(-.02, .78, -.76, .9, .55, .05, .02), cx(-.02, .78, .76, .9, .55, .05, .02), cx(-.42, .78, 0, .08, 1.15, 1.55, .03)], ver)
    for s in (-1, 1):
        for xc, L0, L1 in ((1.75, -1.15, .72), (-1.75, -.85, .85)):
            t = np.linspace(2.9, .12, 22) if xc > 0 else np.linspace(3.0, .14, 22); P = np.array([[xc+.56*math.cos(a), .46+.56*math.sin(a), s*(.72)+dz] for dz in (-.17, .17) for a in t]); n = len(t); Q.append(malha("cam", np.concatenate([P, P*[1, 1, 1]+[0, .02, 0]]), [[i, i+1, n+i+1, n+i] for i in range(n-1)]+[[2*n+i, 3*n+i, 3*n+i+1, 2*n+i+1] for i in range(n-1)], ver))
    ad([cx(0, .52, s*.80, 2.35, .04, .26, .01) for s in (-1, 1)], aco); ad([cx(2.19, .74, 0, .07, .70, .80, .03)], lat); ad([cx(2.235, .82, -.33+i*.055, .012, .54, .018) for i in range(13)], aco); ad([cx(2.45, .50, 0, .07, .10, 1.55, .02)]+[tubo([[2.2, .55, s*.35], [2.45, .55, s*.35]], .03, 8) for s in (-1, 1)], aco)
    for s in (-1, 1): V, F = torno([(-.12, .02), (-.08, .08), (0, .125), (.03, .13)], 28); V = V[:, [1, 0, 2]]; Q.append(malha("cam", V+[2.22, 1.17, s*.52], F, lat)); V, F = torno([(.0, .12), (.03, .115), (.045, .06), (.05, .001)], 28); V = V[:, [1, 0, 2]]; Q.append(malha("cam", V+[2.22, 1.17, s*.52], F, farol))
    ad([tubo([[.97, 1.45, s*.70], [.80, 2.02, s*.70]], .025, 8) for s in (-1, 1)]+[tubo([[.80, 2.02, -.70], [.80, 2.02, .70]], .025, 8), tubo([[.97, 1.46, -.70], [.97, 1.46, .70]], .025, 8)]+[tubo([[.72, 1.30, .36], [.42, 1.46, .36]], .02, 8), tubo([[.42+.06*math.cos(a)*.5, 1.46+.19*math.sin(a)*.9, .36+.19*math.cos(a)] for a in np.linspace(0, 6.283, 28)], .013, 6)], aco, True); Q.append(malha("cam", [[.965, 1.47, -.68], [.965, 1.47, .68], [.81, 2.0, .68], [.81, 2.0, -.68]], [[0, 1, 2, 3]], vid, liso=False)); ad([cx(.05, 1.05, 0, .5, .16, 1.35, .04), cx(-.26, 1.15, 0, .14, .55, 1.35, .05)], cour)
    ad([cx(-1.72, .78, -.80+i*.2, 2.55, .06, .19, .004) for i in range(9)]+[cx(-1.72, .92+j*.2, s*.93, 2.6, .15, .035, .005) for j in range(3) for s in (-1, 1)]+[cx(-1.72+k*.84, .70, s*.965, .08, .84, .04, .005) for k in (-1.45, -.5, .5, 1.45) for s in (-1, 1)]+[cx(e, .92+j*.2, 0, .035, .15, 1.85, .005) for j in range(3) for e in (-3.02, -.44)], mad)
    for (xc, s) in ((1.75, 1), (1.75, -1), (-1.75, 1), (-1.75, -1)):
        th = np.linspace(0, 6.2832, 49); V, F = tubo(np.stack([.375*np.cos(th), .375*np.sin(th), 0*th], -1), .085, 14, False); w = malha("roda", V, F, pneu); P = [tubo(np.stack([.29*np.cos(th), .29*np.sin(th), 0*th], -1), .028, 8, False)]+[tubo([[0, 0, 0], [.29*math.cos(k*.5236), .29*math.sin(k*.5236), 0]], .020, 6) for k in range(12)]+[(lambda V, F: (V[:, [0, 2, 1]], F))(*torno([(-.08, .02), (-.08, .07), (.08, .07), (.08, .02)], 16))]; w2 = malha("raio", *junta(P), lat); [(RODAS.append((q, xc, s*.72)), q.__setitem__("perto", 0)) for q in (w, w2)]
    CAM.extend(Q)
XC = lambda t: -13+t*.26   # posição do caminhão no quadro t
bate = lambda t: .035*math.sin(t*1.35)+.022*math.sin(t*2.3+1)   # solavanco
def move(t):
    x = XC(t); y = -.085+bate(t); r = .012*math.sin(t*1.1)
    for q in CAM: q.location = Vector(B(np.array([x, y, ZE]))); q.rotation_euler = (0, -r, 0)
    for q, xc, z in RODAS: q.location = Vector(B(np.array([x+xc, .40, ZE+z]))); q.rotation_euler = (0, t*.26/.46, 0)
if tem("carro", "chega", "parte"): caminhao(); move(0)
SOL = (.36, 2.45)
ceu(elev=SOL[0], rot=SOL[1], forca=.62, nuv=.30, topo=(.035, .13, .42), base=(.62, .46, .36), nc=(1.0, .78, .60), sol=(1, .72, .44), fsol=5.2, tam=.012, escn=2.0)
al = lambda *v: dict(zip(("az", "el", "r", "x", "y", "z"), v)); ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(min(1, max(0, (x-a)/(b-a))))
kw = dict(over=1.14, larg=1080, amostras=28)
NV = 120   # volta completa: uma placa a cada 3 graus; qualquer cena do terreiro usa a placa mais perto da câmera
seq("volta", NV, lambda t: al(t*2*math.pi/NV, .10, 5.6, 0, 1.3, 0), passo=1, quais=quais, fstop=2.2, **kw)
seq("arma", 84, lambda t: al(-.95+t*.0235, .20+.10*math.cos(t*.032), 2.9-.35*ss(0, 84, t), 0, .52, .2), quais=quais, fstop=2.6, **kw)
seq("carro", 100, lambda t: al(1.05-1.75*ss(-14, 114, t), .15+.03*math.sin(t*.04), 7.8, XC(t)-.1, 1.35, ZE), passo=1, antes=move, quais=quais, fstop=3.0, **kw)
placa("campo", az=-.30, el=.30, r=10.5, x=0, y=1.0, z=-9, fstop=4, over=1.3, larg=1080, quais=quais)
placa("mira", az=0, el=.17, r=4.4, x=0, y=1.25, z=.4, fstop=2.6, over=1.3, larg=1080, quais=quais)
