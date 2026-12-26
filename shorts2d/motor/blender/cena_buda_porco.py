# cofrinho de porco quebrado com um banco (cofre redondo e pilhas de moeda) lá dentro. t: 0..60, abre no 14
W2 = mat("par", ((0, (.10, .30, .38)), (1, (.16, .40, .48))), esc=1, bump=.05, rug=(.7, .9)); malha("pw", *junta([cx(0, 0, -4.2, 16, 8, .2)]), W2); malha("lst", *junta([cx(i*.62, 0, -4.08, .22, 8, .04) for i in range(-12, 13)]), mat("par2", ((0, (.14, .38, .46)), (1, (.20, .48, .56))), esc=1, bump=.05, rug=(.7, .9)), liso=False)
malha("ass", *junta([cx(0, -.08, -4+i*.42, 16, .08, .41, .006) for i in range(24)]), T_("teca"), liso=False); malha("rod", *cx(0, 0, -4.03, 16, .30, .10, .02), T_("cal")); malha("tap", *torno([(0, 2.7), (.02, 2.72), (.035, 2.6), (.035, .01)], 80), mat("tap", ((0, (.45, .05, .10)), (1, (.66, .14, .18))), esc=20, bump=.6, besc=70, rug=(.9, 1)))
rosa = mat("rosa", ((0, (.80, .17, .30)), (1, (.98, .36, .50))), esc=2, bump=0, rug=(.10, .2), coat=1); u, v = np.meshgrid(np.linspace(0, 2*PI, 91), np.linspace(0, PI, 46)); 
def el(c, r): P = np.stack([c[0]+r[0]*np.sin(v)*np.cos(u), c[1]+r[1]*np.cos(v), c[2]+r[2]*np.sin(v)*np.sin(u)], -1).reshape(-1, 3); k = np.arange(45*91).reshape(45, 91)[:, :-1].ravel(); return P, np.stack([k, k+1, k+92, k+91], -1).tolist()
C0 = np.array([0, 1.28, 0]); R0 = np.array([1.12, .98, 1.0]); PAR = {-1: [], 1: []}; P, F = el(C0, R0); F = np.array(F); c = P[F].mean(1); corte = .10*np.sin(c[:, 1]*9)+.06*np.sin(c[:, 1]*21+c[:, 2]*8)
for s in (-1, 1): f = F[(c[:, 0]-corte)*s > 0]; o = malha("pc", P-C0, f, rosa); md = o.modifiers.new("s", "SOLIDIFY"); md.thickness = .07; md.offset = 0; PAR[s].append((o, C0))
def peca(s, V, F, m=rosa, c=C0): V = np.asarray(V, float); PAR[s].append((malha("pp", V-c, F, m), c))
for s in (-1, 1): [peca(s, *torno([(0, .15), (.04, .19), (.42, .23), (.55, .20)], 24, s*.56, 0, z)) for z in (.42, -.42)]; peca(s, *el([s*.60, 2.18, .28], [.16, .26, .07])); peca(s, *el([s*.38, 1.62, .90], [.075, .10, .05]), T_("ferro"))
peca(-1, *VF(junta([el([0, 0, 0], [.30, .25, .20])]), 0, 0, 1.28, 1.02)); [peca(-1, *el([q, 1.28, 1.215], [.045, .08, .02]), T_("ferro")) for q in (-.10, .10)]; peca(1, *cx(0.05, 2.235, -.1, .10, .04, .46, .01), T_("ferro"))
# banco: cofre redondo e barras
aco = mat("aco", ((0, (.35, .37, .40)), (1, (.62, .64, .66))), esc=8, bump=.1, metal=1, rug=(.18, .32)); banco = []; A = lambda m, *L: banco.append(malha("bk", *junta(list(L)), T_(m) if isinstance(m, str) else m, liso=False))
A("cal", cx(0, 0, 0, 1.36, .10, .84, .01), cx(0, .10, 0, 1.24, .06, .76, .01), cx(0, 1.02, 0, 1.30, .12, .80, .01), cx(0, .16, -.10, 1.06, .88, .50, .01), *[torno([(.16, .062), (.20, .062), (.21, .048), (.96, .042), (.97, .06), (1.02, .064)], 16, x, 0, .30) for x in (-.48, -.29, .29, .48)]); V = np.array([[-.68, 1.14, .40], [.68, 1.14, .40], [0, 1.50, .40], [-.68, 1.14, -.4], [.68, 1.14, -.4], [0, 1.50, -.4]]); banco.append(malha("ft", V, [[0, 1, 2], [5, 4, 3], [0, 2, 5, 3], [1, 4, 5, 2], [0, 3, 4, 1]], T_("ouro"), liso=False)); A(aco, VF((lambda q: (q[0][:, [0, 2, 1]], q[1]))(torno([(0, .26), (.05, .26), (.06, .22), (.08, .20), (.08, .001)], 40)), 0, 0, .52, .20)); A("ouro", *[tubo([[0, .52, .30], [.15*math.cos(a), .52+.15*math.sin(a), .30]], .012, 6) for a in np.linspace(0, 2*PI, 7)[:-1]], VF((lambda q: (q[0][:, [0, 2, 1]], q[1]))(torno([(0, .06), (.03, .05), (.04, .001)], 20)), 0, 0, .52, .29))
mo = []; r = np.random.default_rng(3)
for i in range(520): a, d = r.uniform(0, 6.28), abs(r.normal())*.85+.25; x, z = math.sin(a)*d*1.3, math.cos(a)*d+.15; h = max(0, .55-d*.42)*r.random(); V, F = torno([(0, .001), (0, .075), (.016, .075), (.016, .001)], 18); e = r.normal(size=3); mo.append((V@rot(e, r.uniform(0, .7)).T+[x, h+.012, z], F))
moe = malha("moe", *junta(mo), T_("ouro"), liso=False); luzb = luz([0, 1.3, .8], (1, .72, .30), 0, r=.12)
def antes(t):
    f = sm(t, 13, 24)
    for s in (-1, 1):
        q = max(0, (t-13)/30); x = s*(.86*(1-math.exp(-q*5))) if t > 13 else 0; tomba = -s*1.05*sm(t, 13, 26); tr_ = .05*math.sin(t*2.6)*(t < 13)*sm(t, 2, 12)
        for o, c in PAR[s]: Q = rot([0, 0, 1], tomba+tr_); pv = np.array([s*.55, .05, 0]); pose(o, Q, pv+Q@(c-pv)+[x, .0, 0])
    b = .02+.98*f*(1+.16*math.sin(min(1, max(0, (t-22)/12))*PI)*(t > 22))
    for o in banco: o.scale = (b*1.18,)*3; o.hide_render = t < 13
    moe.scale = (max(.02, f),)*3; moe.hide_render = t < 13; luzb.data.energy = 90*f if hasattr(luzb, "data") else 0
luz([-4, 5.5, 5], (1, .86, .66), 620, tam=(2.6, 2.6), alvo=[0, 1, 0]); luz([4.5, 4, 4], (.55, .7, 1), 260, tam=(2.5, 2.5), alvo=[0, 1, 0]); ceu(elev=.7, rot=.4, forca=.35, fsol=0)
filma("porco", 90, lambda t: al(-.16+.30*t/90, .10, 5.4-.6*t/90, 0, 1.45, 0), 3, antes)
