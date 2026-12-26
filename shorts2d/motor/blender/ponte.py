# ponte vermelha do Japão antigo, 360 graus. python ponte.py noite|guerra|espadas [sequências...]
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from b3 import *
modo = sys.argv[1]; quais = sys.argv[2:] or None; limpa(); g = np.random.default_rng(5); noite = modo != "guerra"
KA = .012; yd = lambda x: -KA*np.asarray(x, float)**2     # arco do piso: y do tabuado em cada x (o js usa a mesma conta)
XB = 13.0; YA = -2.9                                     # margens em |x| > XB; água em YA
def H(x, z): a = np.clip((abs(x)-XB+.9*fbm(z*.12, x*0+2, 3))/2.2, 0, 1); a = a*a*(3-2*a); q = np.clip(abs(x)-34, 0, 160); return (YA-1.2)*(1-a)+a*(float(yd(XB))-.05+.10*fbm(x*.3, z*.3, 4)*np.clip(abs(z)/4, .1, 1)+q*.055*(1+.8*fbm(x*.02+4, z*.02, 3)))
gira = lambda P, a, x, y, z: np.stack([P[:, 0]*math.cos(a)+P[:, 2]*math.sin(a)+x, P[:, 1]+y, -P[:, 0]*math.sin(a)+P[:, 2]*math.cos(a)+z], -1); hh = lambda x, z: float(H(np.array(float(x)), np.array(float(z))))
# ---------- materiais ----------
verm = mat("laca", ((0, (.20, .012, .008)), (.5, (.46, .032, .016)), (1, (.60, .060, .028))), esc=2.2, estica=(.5, 2, 2), bump=.12, besc=14, rug=(.22, .48), coat=.45, rand=.12); tab = mat("tabuado", ((0, (.075, .040, .024)), (.5, (.19, .108, .062)), (1, (.32, .20, .12))), esc=3.2, estica=(3, 3, .35), bump=.6, besc=16, rug=(.38, .75), dist=.012, rand=.3); ouro = mat("ouro", ((0, (.50, .28, .06)), (1, (.86, .58, .18))), esc=5, bump=.1, metal=1, rug=(.18, .36)); ped = mat("pedra", ((0, (.09, .09, .095)), (.5, (.20, .20, .20)), (1, (.34, .33, .31))), esc=2.4, bump=.8, besc=9, rug=(.7, .95), dist=.03, rand=.2)
terra = mat("terra", ((0, (.050, .055, .028)), (.5, (.095, .110, .045)), (1, (.19, .17, .09))), esc=1.2, bump=1, besc=9, rug=(.8, .97), dist=.04); agua = mat("agua", ((0, (.004, .016, .026)), (1, (.010, .040, .055))), esc=.4, bump=.42, besc=2.6, rug=(.03, .09), dist=.06); som = mat("madeirae", ((0, (.035, .022, .016)), (1, (.11, .068, .044))), esc=3, estica=(3, 3, .4), bump=.5, besc=14, rug=(.6, .85), dist=.012); cal = mat("cal", ((0, (.40, .36, .30)), (1, (.62, .58, .50))), esc=2, bump=.2, rug=(.7, .9)); telha = mat("telha", ((0, (.025, .030, .040)), (1, (.085, .095, .115))), esc=3, bump=.3, rug=(.35, .6)); pap = mat("papel", ((0, (.85, .36, .12)), (1, (.95, .50, .20))), esc=3, bump=0, rug=(.6, .8), emis=(1, .36, .075), forca=.85 if noite else .5); jan = mat("janela", ((0, (.7, .42, .18)), (1, (.85, .58, .30))), esc=2, bump=0, rug=(.6, .8), emis=(1, .42, .12), forca=.60 if noite else .3); preto = mat("preto", ((0, (.010, .010, .012)), (1, (.03, .03, .034))), esc=4, bump=.1, rug=(.3, .5)); pal = mat("palido", ((0, (.60, .54, .42)), (1, (.80, .74, .60))), esc=6, bump=.3, rug=(.7, .9))
if modo != "espadas":
    xs, zs = esp(-260, 260, 420, 0, 3.2), esp(-260, 260, 420, 0, 3.2); V, F = grade(xs, zs, H); malha("chao", V, F, terra)
    m = 150; X_, Z_ = np.meshgrid(np.linspace(-17, 17, 60), esp(-240, 240, m, 0, 3)); P = np.stack([X_, YA+0*X_, Z_], -1).reshape(-1, 3); i = np.arange((m-1)*60).reshape(m-1, 60)[:, :-1].ravel(); malha("agua", P, np.stack([i, i+60, i+61, i+1], -1), agua, idx=1)
    # tabuado
    L = []; x = -XB-1.4
    while x < XB+1.4: w = g.uniform(.24, .30); a = math.atan(2*KA*(x+w/2)); L.append((lambda V, F: (V+[0, float(yd(x+w/2)), g.uniform(-.03, .03)], F))(*cx(x+w/2, -.07+g.uniform(-.005, .005), 0, w-.014, .07, 4.7, .008))); x += w
    V, F = junta(L); malha("tab", V, F, tab, liso=False); arco = lambda z, dy, r, a=-XB-1.2, b=XB+1.2: tubo([[q, float(yd(q))+dy, z] for q in np.linspace(a, b, 60)], r, 12)
    V, F = junta([arco(s*2.22, .30, .042) for s in (-1, 1)]+[arco(s*2.22, .58, .042) for s in (-1, 1)]+[arco(s*2.22, .87, .062) for s in (-1, 1)]+[arco(s*2.05, -.24, .17) for s in (-1, 1)]+[arco(0, -.26, .17)]); malha("cor", V, F, verm)
    P, O_, C = [], [], []
    for k in range(-13, 14, 1):
        x = float(k); y = float(yd(x))
        for s in (-1, 1):
            if k % 3 == 0:
                P.append(cx(x, y-.35, s*2.22, .17, 1.42, .17, .012)); O_.append(torno([(0, .10), (.03, .115), (.05, .085), (.075, .075), (.11, .118), (.16, .128), (.205, .105), (.24, .055), (.275, .018), (.29, .002)], 26, x, y+1.06, s*2.22)); O_.append(cx(x, y+.98, s*2.22, .19, .05, .19, .006)); O_.append(cx(x, y+.10, s*2.22, .185, .06, .185, .006))
            else: P.append(cx(x, y-.02, s*2.22, .075, .86, .075, .006))
        if k % 3 == 0:
            for z in (-1.8, 0, 1.8): C.append(tubo([[x, YA-1.3, z], [x, y-.3, z]], .15, 14))
            C.append(cx(x, y-.62, 0, .22, .24, 4.6, .015)); C.append(cx(x, y-1.5, 0, .12, .2, 4.2, .015))
    malha("post", *junta(P), verm, liso=False); malha("caps", *junta(O_), ouro); malha("pila", *junta(C), verm)
    # lanternas de papel penduradas em hastes nos postes
    Q, R_, K = [], [], []
    for x in (-12, -6, 6, 12):   # longe do meio: na volta a câmera (r 6) nunca as põe na frente do rosto
        for s in (-1, 1):
            y = float(yd(x)); z = s*2.22; K += [tubo([[x, y+1.3, z], [x, y+2.55, z], [x, y+2.68, z+s*.10], [x, y+2.66, z+s*.34]], .022, 8)]; zl = z+s*.34; pr = [(1.86+q*.62, .035+.165*math.sin(math.pi*(.12+.76*q))+.007*math.cos(q*62.8)) for q in np.linspace(0, 1, 40)]; Q.append(torno(pr, 26, x, y, zl)); K += [torno([(1.80, .02), (1.80, .085), (1.88, .09), (1.88, .02)], 20, x, y, zl), torno([(2.46, .02), (2.46, .09), (2.53, .085), (2.53, .02)], 20, x, y, zl), tubo([[x, y+2.52, zl], [x, y+2.66, zl]], .008, 5), tubo([[x, y+1.80, zl], [x, y+1.55, zl]], .018, 6)]
            luz([x, y+2.12, zl-s*.02], (1, .50, .18), 46 if noite else 5, .16)
    malha("lant", *junta(Q), pap); malha("hast", *junta(K), preto)
    # margens: muro de pedra, lanternas de pedra, casas, pagode, cerejeiras
    M_ = []
    for s in (-1, 1):
        for z in np.arange(-40, 40, .85):
            for j in range(3):
                if abs(z) < 2.6: continue
                M_.append((lambda V, F: (gira(V, g.uniform(-.1, .1), s*(XB-.1+j*.22)+g.uniform(-.06, .06), YA+.1+j*.42, z+g.uniform(-.1, .1)), F))(*cx(0, 0, 0, g.uniform(.6, .8), .44, g.uniform(.74, .9), .07)))
    malha("muro", *junta(M_), ped)
    def toro(x, z, e=1): y = hh(x, z)-.05; V, F = junta([torno([(0, .34), (.16, .34), (.18, .24), (.24, .16), (.95, .13), (1.0, .28), (1.1, .30), (1.12, .22)], 6), torno([(1.52, .52), (1.60, .50), (1.86, .12), (1.92, .13), (2.02, .02)], 6)]+[cx(a*.17, 1.12, b*.17, .07, .42, .07, .01) for a in (-1, 1) for b in (-1, 1)]); malha("toro", V*e+[x, y, z], F, ped, liso=False); V, F = cx(0, 1.14, 0, .26, .36, .26); malha("torol", V*e+[x, y, z], F, jan); luz([x, y+1.35*e, z], (1, .55, .22), 26 if noite else 2, .15)
    for x, z in ((-14.8, 3.1), (-14.8, -3.1), (14.8, 3.1), (14.8, -3.1), (-17.5, 9), (17, -10), (16.6, 12), (-17, -11)): toro(x, z)
    def telhado(w, d, y, h, cv=.35, n=26): # água curva com telhas
        T = []
        for s in (-1, 1):
            u = np.linspace(0, 1, n); q = np.linspace(-1, 1, 90); U, Q_ = np.meshgrid(u, q, indexing="ij"); Y = y+h*(1-U)**1.35+cv*(abs(Q_)**4)*U*.9+.025*np.sin(Q_*w*13); P = np.stack([Q_*(w/2)*(.86+.14*U), Y, s*U*d/2], -1).reshape(-1, 3); i = np.arange((n-1)*90).reshape(n-1, 90)[:, :-1].ravel(); T.append((P, np.stack([i, i+90, i+91, i+1], -1).tolist()))
        return T
    def casa(x, z, a, w=6, d=4.4, h=2.5):
        y = hh(x, z)-.1; A = lambda L, m, l=False: malha("casa", *(lambda V, F: (gira(V, a, x, y, z), F))(*junta(L)), m, liso=l); A([cx(0, .3, 0, w, h, d)], cal); A([cx(0, 0, 0, w+.5, .32, d+.8, .03)]+[cx(-w/2+i*w/6, .3, s*(d/2+.03), .13, h, .09) for i in range(7) for s in (-1, 1)]+[cx(0, q, s*(d/2+.04), w+.1, .12, .09) for q in (.3, 1.15, h+.15) for s in (-1, 1)]+[cx(s*(w/2+.03), .3, q, .09, h, .13) for s in (-1, 1) for q in (-d/2, 0, d/2)], som); A([cx(-w/2+(i+.5)*w/6, 1.25, s*(d/2+.02), w/6-.2, h-1.0, .03) for i in (1, 2, 3, 4) for s in (-1, 1)], jan); A([cx(-w/2+(i+.5)*w/6+u*(w/6-.2)/4, 1.25, s*(d/2+.05), .025, h-1, .02) for i in (1, 2, 3, 4) for u in (-1, 0, 1) for s in (-1, 1)]+[cx(-w/2+(i+.5)*w/6, 1.25+v*(h-1)/3, s*(d/2+.05), w/6-.2, .025, .02) for i in (1, 2, 3, 4) for v in (1, 2) for s in (-1, 1)], som); A(telhado(w+1.8, d+2.6, h+.25, 1.7), telha, True)
    for q in ((-22, -9, .9), (-21, 13, 2.1, 7), (-30, 2, 1.57, 7, 5, 3), (22, 9, -1.0), (23, -14, -2.0, 7), (31, -3, 1.57, 7, 5, 3), (-29, 24, 2.4), (30, 25, .7)): casa(*q)
    def pagode(x, z, e=1):
        y = hh(x, z)-.2; L, T, J = [], [], []
        for i in range(5): w = 6.4-i*.75; y0 = i*3.1; L.append(cx(0, y0, 0, w*.62, 2.4, w*.62)); J += [cx(0, y0+.7, s*w*.312, w*.34, 1.2, .04) for s in (-1, 1)]+[cx(s*w*.312, y0+.7, 0, .04, 1.2, w*.34) for s in (-1, 1)]; k = 22; u = np.linspace(-1, 1, k); U, Q_ = np.meshgrid(u, u, indexing="ij"); r = np.maximum(abs(U), abs(Q_)); Y = y0+2.25+1.0*(1-r)**1.4+.35*(abs(U*Q_)**3); i_ = np.arange((k-1)*k).reshape(k-1, k)[:, :-1].ravel(); T.append((np.stack([U*w*.62, Y, Q_*w*.62], -1).reshape(-1, 3), np.stack([i_, i_+1, i_+k+1, i_+k], -1).tolist()))
        for A_, m in ((L, verm), (T, telha), (J, jan)): V, F = junta(A_); malha("pag", V*e+[x, y, z], F, m, liso=m is telha)
        V, F = junta([tubo([[0, 15.4, 0], [0, 20, 0]], .10, 8)]+[torno([(16.4+i*.42, .02), (16.4+i*.42, .42-i*.035), (16.5+i*.42, .42-i*.035), (16.5+i*.42, .02)], 18) for i in range(8)]); malha("pagp", V*e+[x, y, z], F, ouro)
    pagode(-30, -36, 1.25); pagode(38, 40, 1.1)
if modo != "espadas":
    casca = mat("casca", ((0, (.030, .020, .018)), (1, (.12, .085, .070))), esc=2.4, estica=(1, 1, .3), bump=.8, besc=9, rug=(.75, .95), dist=.03); flor = mat("flor", ((0, (.62, .20, .29)), (.5, (.86, .42, .50)), (1, (1.0, .74, .77))), esc=3, bump=0, rug=(.5, .75), rand=.35) if noite else mat("flor", ((0, (.34, .030, .012)), (.5, (.66, .115, .022)), (1, (.86, .34, .06))), esc=3, bump=0, rug=(.5, .75), rand=.45)
    def copa(seed, n=1500):
        g = np.random.default_rng(seed); d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; c = d*(g.random(n)[:, None]**.4)*[1, .6, 1]; V, F = [], []
        for p in c: q = g.normal(size=3); q /= np.linalg.norm(q); s = np.cross(q, g.normal(size=3)); s /= np.linalg.norm(s); l = g.uniform(.045, .085); k = len(V); V += [p-q*l, p-s*l*.8, p+q*l, p+s*l*.8]; F += [[k, k+1, k+2, k+3]]
        return np.array(V), F
    CO = [fora(malha(f"co{i}", *copa(i), flor, idx=2)) for i in range(3)]
    def molde(seed, inc=0):
        g = np.random.default_rng(seed); L, pts = [], []
        def ramo(p, d, l, r, nv):
            q = [p]; dd = d/np.linalg.norm(d)
            for i in range(5): dd = dd+g.normal(size=3)*.20+[0, .02, 0]; dd /= np.linalg.norm(dd); q.append(q[-1]+dd*l/5)
            L.append(tubo(q, np.linspace(r, r*.55, 6), 8))
            if nv <= 1: pts.append(q[3])
            if nv == 0: pts.append(q[-1]); return
            for k in range(3): a = g.uniform(0, 6.28); e = np.array([math.cos(a)*1.0, .42, math.sin(a)*1.0]); ramo(q[-1-(k % 2)], dd*.35+e, l*.72, r*.55, nv-1)
        ramo(np.zeros(3), np.array([inc, 1, 0]), .34, .040, 3); return fora(malha("cere", *junta(L), casca)), pts, g.uniform(.10, .16, len(pts))
    ML = [molde(i, .35) for i in range(4)]
    def cere(x, z, h, i, ry=0):
        t, pts, w = ML[i % 4]; p0 = np.array([x, hh(x, z)-.2, z]); o = copia(t, p0, h, ry); o.hide_render = False; c, q = math.cos(ry), math.sin(ry)
        for j, p in enumerate(pts): o = copia(CO[j % 3], p0+h*np.array([p[0]*c+p[2]*q, p[1], -p[0]*q+p[2]*c]), h*w[j], j*1.7); o.hide_render = False
    for i, (x, z, h) in enumerate(((-15.6, 6.2, 7.5), (-15.8, -6.6, 8), (15.6, 6.8, 8), (15.4, -6.4, 7.5), (-17, 17, 8), (17, 19, 8.5), (-17, -19, 8.5), (17.5, -20, 8), (-26, 7.5, 8), (27, 3.4, 8))): cere(x, z, h, i, 0 if x < 0 else 3.14)
    casas = ((-22, -9), (-21, 13), (-30, 2), (22, 9), (23, -14), (31, -3), (-29, 24), (30, 25), (-30, -36), (38, 40)); livre = lambda x, z, d=6: all(math.hypot(x-a, z-b) > d for a, b in casas)
    fo = mat("pinho", ((0, (.008, .022, .012)), (.5, (.022, .055, .028)), (1, (.06, .11, .045))), esc=3, bump=0, rug=(.4, .7), rand=.4); TU = [fora(malha(f"tufo{i}", *agulhas(170, i), fo, idx=2)) for i in range(3)]; TR = [pinheiro(casca, fo, i, 7, (-1)**i) for i in range(3)]; g = np.random.default_rng(8); PT = []
    while len(PT) < 74:
        s_ = 1 if g.random() < .5 else -1; x = s_*(15.6+g.random()**1.5*62); z = g.uniform(-95, 95)
        if not livre(x, z) or (abs(z) < 5 and abs(x) < 38) or any(math.hypot(x-a, z-b) < 3.4 for a, b in PT) or (abs(x) < 21 and abs(z) < 23): continue
        PT.append((x, z)); perto_ = math.hypot(x, z) < 52
        if len(PT) % 3: cere(x, z, g.uniform(7, 10), len(PT), g.uniform(0, 6)) if perto_ else [setattr(copia(CO[k % 3], [x+g.normal()*1.3, hh(x, z)+2.6+g.random()*2.4, z+g.normal()*1.3], g.uniform(1.7, 2.6), k), "hide_render", False) for k in range(5)]
        else: planta_pinheiro(TR[len(PT) % 3], TU, [x, hh(x, z)-.2, z], g.uniform(1.1, 1.8), g.uniform(0, 6))
    cg = mat("capim", ((0, (.030, .055, .018)), (.5, (.085, .125, .038)), (1, (.20, .22, .08))), esc=2, bump=0, rug=(.5, .8), rand=.5); CP = [fora(malha(f"cap{i}", *capim(i, 60, .5, .3), cg, idx=2)) for i in range(4)]
    for i in range(4200):
        s_ = 1 if i % 2 else -1; x = s_*(14.0+g.random()**1.7*26); z = g.normal()*20
        if abs(z) < 2.5 or not livre(x, z, 3.6): continue
        copia(CP[i % 4], [x, hh(x, z)-.04, z], (g.uniform(.8, 1.7), g.uniform(.5, 1.3), g.uniform(.8, 1.7)), g.uniform(0, 6)).hide_render = False
    pet = fora(malha("pet", [[-.03, 0, -.02], [0, .008, -.035], [.03, 0, 0], [0, .008, .035]], [[0, 1, 2, 3]], flor))
    for i in range(520): x = g.uniform(-9, 9); z = g.uniform(-2.0, 2.0); o = copia(pet, [x, float(yd(x))+.006, z], g.uniform(.7, 1.3), g.uniform(0, 6)); o.hide_render = False
serra = mat("serra", ((0, (.030, .045, .075)), (1, (.07, .09, .13))) if noite else ((0, (.16, .07, .06)), (1, (.30, .15, .11))), esc=.03, bump=1, besc=.3, dist=2); th = np.linspace(0, 2*np.pi, 500); rr = np.linspace(260, 480, 40); TH, RR = np.meshgrid(th, rr); hm = np.clip(np.sin((RR-260)/220*np.pi), 0, 1)*(34+46*fbm(np.cos(TH)*4+9, np.sin(TH)*4+RR*.010, 5)); V = np.stack([RR*np.cos(TH), hm-4, RR*np.sin(TH)], -1).reshape(-1, 3); i = np.arange(39*500).reshape(39, 500)[:, :-1].ravel(); malha("serra", V, np.stack([i, i+500, i+501, i+1], -1), serra)
# ---------- katana fincada (colina das 999) e estandartes da guerra ----------
aco = mat("aco", ((0, (.42, .46, .54)), (1, (.72, .76, .84))), esc=5, bump=.04, metal=1, rug=(.14, .30)); CAB = [mat(f"cabo{i}", ((0, tuple(v*.6 for v in c)), (1, c)), esc=14, onda=(9, 2, "Z"), bump=.5, besc=40, rug=(.5, .8), dist=.004) for i, c in enumerate(((.30, .030, .022), (.030, .050, .15), (.035, .035, .040), (.08, .15, .06), (.34, .20, .05)))]
def espada(i):
    b = junta([(np.array([[sx*.016+.010*(q/9)**2*3, .05+q*.075, sz*.004*(1 if sx < 0 else .15)] for q in range(10) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), [[4*q+a, 4*q+(a+1) % 4, 4*q+4+(a+1) % 4, 4*q+4+a] for q in range(9) for a in range(4)])]); c = (np.array([[p[0]*1, p[1], p[2]] for p in tubo([[.03, .725, 0], [.045, .86, 0], [.065, .985, 0]], [.017, .015, .017], 10)[0]]), tubo([[.03, .725, 0], [.045, .86, 0], [.065, .985, 0]], [.017, .015, .017], 10)[1]); t = torno([(.712, .005), (.712, .042), (.722, .042), (.722, .005)], 18, .029, 0, 0); return [malha(f"l{i}", *b, aco, liso=False), malha(f"c{i}", *c, CAB[i]), malha(f"t{i}", *t, ouro)]
if modo == "espadas":
    HC = lambda x, z: 1.15*np.exp(-((x/8.5)**2+((z+7.5)/6.5)**2))+.10*fbm(x*.5, z*.5, 4)*np.clip(np.hypot(x, z)/2, .1, 1)+np.clip(np.hypot(x, z)-26, 0, None)*.03; xs, zs = esp(-240, 240, 420, 0, 3.4), esp(-240, 240, 420, -3, 3.4); V, F = grade(xs, zs, HC); malha("chao", V, F, terra); ES = [[fora(o) for o in espada(i)] for i in range(5)]; n = 0
    while n < 999:
        a, r = g.uniform(0, 6.283), 1.7+13*g.random()**.75; x, z = r*math.cos(a), r*math.sin(a)-1.6
        if math.hypot(x, z) < 1.6 or (z > 1.2 and math.hypot(x, z) < 6.4 and g.random() < .8): continue
        y = float(HC(np.array(x), np.array(z)))-.10; e = g.uniform(1.15, 1.6); ry = g.uniform(0, 6.28); ax, az_ = g.normal(0, .16, 2)
        for o in ES[int(g.integers(5))]: q = copia(o, [x, y, z], e, ry); q.hide_render = False; q.rotation_euler = (ax, az_, q.rotation_euler[2])
        n += 1
    fogo = mat("fogo", ((0, (1, .5, .1)), (1, (1, .8, .3))), esc=3, bump=0, emis=(1, .34, .05), forca=1.5)
    for x, z in ((-2.7, -1.7), (2.8, -1.5), (-5.2, -5.5), (5.4, -5.2), (-4.6, 1.4), (4.7, 1.6), (0.2, -9)): y = float(HC(np.array(x), np.array(z))); malha("toc", *junta([tubo([[x+math.cos(a)*.22, y-.05, z+math.sin(a)*.22], [x-math.cos(a)*.10, y+1.12, z-math.sin(a)*.10]], .022, 7) for a in (0, 2.1, 4.2)]+[torno([(.93, .05), (.98, .20), (1.16, .25), (1.18, .22), (1.0, .05)], 16, x, y, z)]), mat("ferro", ((0, (.02, .02, .022)), (1, (.06, .055, .05))), esc=6, bump=.4, metal=.6, rug=(.4, .7))); malha("bras", *torno([(1.08, .20), (1.17, .17), (1.24, .08), (1.26, .01)], 16, x, y, z), fogo); luz([x, y+1.62, z], (1, .42, .12), 95, .14)
if modo == "guerra":
    ban = mat("ban", ((0, (.62, .58, .50)), (1, (.80, .76, .68))), esc=8, bump=.3, besc=60, rug=(.7, .9)); bver = mat("bver", ((0, (.34, .02, .015)), (1, (.55, .05, .03))), esc=8, bump=.3, besc=60, rug=(.6, .85))
    for i in range(46):
        s = -1 if i % 2 else 1; x = s*g.uniform(12.6, 21); z = g.uniform(-9, 9)
        if abs(z) < 1.4: z += 2.4*np.sign(z+.01)
        y = hh(x, z) if abs(x) > 13.5 else float(yd(x)); h = g.uniform(3.1, 4.0); malha("mast", *tubo([[x, y, z], [x, y+h, z]], .024, 6), som); u, v = np.meshgrid(np.linspace(0, 1, 10), np.linspace(0, 1, 20)); P = np.stack([x+u*.52, y+h-.05-v*1.7, z+.06*np.sin(u*5+v*3+i)], -1).reshape(-1, 3); k = np.arange(19*10).reshape(19, 10)[:, :-1].ravel(); malha("pano", P, np.stack([k, k+10, k+11, k+1], -1), bver if i % 3 else ban, idx=3)
# ---------- céu ----------
if noite:
    LUA = (.36, 3.45); ceu(elev=LUA[0], rot=LUA[1], forca=.34, nuv=.26, topo=(.010, .030, .115), base=(.075, .125, .27), nc=(.20, .26, .44), sol=(.55, .70, 1.0), fsol=1.5, tam=.02, escn=1.7); d = np.array([math.cos(LUA[0])*math.sin(LUA[1]), math.sin(LUA[0]), math.cos(LUA[0])*math.cos(LUA[1])]); lua = mat("lua", ((0, (.02, .02, .03)), (.42, (.06, .06, .07)), (1, (.60, .56, .48))), esc=.022, bump=0, rug=(1, 1), emis=(1, .90, .68), forca=.42); th = np.linspace(-math.pi/2, math.pi/2, 60); V, F = torno([(66*math.sin(t), max(.01, 66*math.cos(t))) for t in th], 110); o = malha("lua", V+d*1150, F, lua); o.visible_shadow = False
    est = mat("est", ((0, (1, 1, 1)), (1, (1, 1, 1))), esc=1, bump=0, emis=(.85, .92, 1), forca=.9); E_ = []
    for i in range(900): a, e = g.uniform(0, 6.283), math.asin(g.uniform(.10, 1)); q = np.array([math.cos(e)*math.sin(a), math.sin(e), math.cos(e)*math.cos(a)])*1500; r = .5+1.5*g.random()**4; E_.append((q+np.array([[r, 0, 0], [-r, 0, 0], [0, r, 0], [0, -r, 0], [0, 0, r], [0, 0, -r]]), [[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]]))
    malha("est", *junta(E_), est)
else: ceu(elev=.17, rot=1.9, forca=.75, nuv=.52, topo=(.16, .10, .17), base=(.95, .36, .12), nc=(.95, .42, .22), sol=(1, .46, .18), fsol=5.0, tam=.014, escn=1.8)
al = lambda *v: dict(zip(("az", "el", "r", "x", "y", "z"), v)); ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(min(1, max(0, (x-a)/(b-a)))); kw = dict(over=1.14, larg=1080, amostras=28)
if modo == "noite": seq("ponte", 120, lambda t: al(t*2*math.pi/120, .11, 6.0, 0, 1.35, 0), passo=1, quais=quais, fstop=2.2, **kw); placa("vista", az=.62, el=.10, r=17, x=-1, y=1.2, z=0, fstop=5, over=1.3, larg=1080, quais=quais)
if modo == "guerra": seq("guerra", 60, lambda t: al(-.5+t*(3.1/60), .11, 6.0, 0, 1.35, 0), passo=1, quais=quais, fstop=2.4, **kw)
if modo == "espadas": seq("colina", 30, lambda t: al(-.72+t*(1.44/29), .09, 5.6, 0, 1.45, 0), passo=1, quais=quais, fstop=2.6, **kw)
