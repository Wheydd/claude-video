# barquinho no mar. Fundo do barco = y 0. A borda da frente é camada de cima (cobre as pernas do boneco)
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from b3 import *
limpa(); g = np.random.default_rng(2); NIV = .02
def onda(x, z):
    y = np.zeros_like(x); g = np.random.default_rng(1)
    for i in range(34): a = g.uniform(-1.2, 1.2); l = g.uniform(.4, 9); q = np.sin((x*math.sin(a)+z*math.cos(a))*6.28/l+g.uniform(0, 6)); y += .010*l**.95*(1-abs(q))*1.4-.006*l**.95
    return y*np.clip(np.hypot(x*.42, z)/3.2, .15, 1)
xs, zs = esp(-160, 160, 620, 0, 2.6), np.concatenate([-np.geomspace(900, 12, 220), np.linspace(-11.9, 9, 420)]); V, F = grade(xs, zs, lambda x, z: np.where(np.hypot(x/2.62, z/.74) < 1, -.4, NIV+onda(x, z))); d = abs(np.hypot(V[:, 0]/2.75, V[:, 2]/.80)-1.02); es = np.clip(1-d/.16, 0, 1)*np.clip(.6+fbm(V[:, 0]*3, V[:, 2]*3, 4)*1.4, 0, 1)*.9+np.clip(fbm(V[:, 0]*.5, V[:, 2]*1.6, 6)-.62, 0, 1)*1.4*(V[:, 2] > -40)
malha("mar", V, F, mat("agua", ((0, (.006, .065, .105)), (1, (.012, .14, .175))), esc=.6, bump=.35, besc=3.5, rug=(.04, .12), attr=("esp", (.85, .9, .92), .7), ior=1.33, dist=.05), idx=1, attr=("esp", np.clip(es, 0, 1)))
tab = mat("tabua", ((0, (.085, .045, .022)), (.5, (.21, .12, .058)), (1, (.36, .23, .12))), esc=3, estica=(.35, 3, 3), onda=(1.6, 5, "Z"), bump=.55, besc=16, rug=(.4, .7), dist=.02, rand=.25); esc_ = mat("escura", ((0, (.03, .018, .012)), (1, (.10, .058, .032))), esc=4, bump=.5, rug=(.35, .6))
u = np.linspace(-1, 1, 60); W = lambda u: .78*(1-abs(u)**3.2*.72); HB = lambda u: .40+.34*abs(u)**2.6
def costado(s, y0, y1, e, perto, k):   # tábua do costado
    V, F = [], []
    for a in u:
        for (f, d) in ((y0, 0), (y1, 0), (y1, -e), (y0, -e)): h = -.12+(HB(a)+.12)*f; V.append([a*2.7, h, s*(W(a)*(.80+.20*f)+.0-d*-1*1.0)])
    for i in range(59): F += [[i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j] for j in range(4)]
    F += [[3, 2, 1, 0], [236, 237, 238, 239]]; malha("cost"+k, V, F if s > 0 else [q[::-1] for q in F], tab, liso=False, perto=perto)
for s in (-1, 1):
    for j in range(3): costado(s, j/3+.006, (j+1)/3-.006, .045, int(s > 0), f"{s}{j}")
    V, F = tubo(np.stack([u*2.72, HB(u)+.015, s*(W(u)+.0)], -1), .045, 8); malha("borda", V, F, esc_, perto=int(s > 0))
for i in range(9): z = -.62+i*.155; q = np.linspace(-1, 1, 30); L = 2.55*(1-abs(z/.75)**3*.35); V, F = cx(0, -.03, z, 2*L, .03, .146, .006); malha("piso", V, F, tab, liso=False).location = Vector((0, 0, 0))
for x, w in ((-1.55, .26), (1.35, .30)): malha("banco", *cx(x, .30, 0, w, .05, 1.42, .01), tab, liso=False)
for s in (-1, 1): malha("proa", *cx(s*2.62, -.05, 0, .16, .92, .46, .03), esc_, liso=False)
# rolo de corda, cesto, remo reserva encostado, lascas
cor = mat("corda", ((0, (.22, .15, .06)), (1, (.55, .42, .20))), esc=20, onda=(9, 2, "DIAGONAL"), bump=.8, rug=(.8, .95)); t = np.linspace(0, 6.28*5, 200); malha("rolo", *tubo(np.stack([2.0+(.19-.0*t)*np.cos(t), .02+t*.0065, -.22+.19*np.sin(t)], -1), .024, 8), cor); ces = mat("cesto", ((0, (.16, .10, .04)), (1, (.46, .33, .15))), esc=12, onda=(14, 1, "Z"), bump=1, rug=(.7, .9)); malha("cesto", *torno([(0, .15), (.03, .19), (.2, .22), (.24, .235), (.24, .20), (.06, .16)], 26, -2.05, 0, -.18), ces)
malha("remo2", *junta([tubo([[-2.5, .50, -.60], [.9, .56, -.70]], .026, 12), cx(1.45, .52, -.71, 1.2, .16, .035, .012)]), tab)
cla = mat("lasca", ((0, (.45, .30, .15)), (1, (.72, .53, .30))), esc=6, bump=.2)
for i in range(70): x, z = g.normal(0, .5), g.uniform(-.5, .5); a = np.linspace(0, g.uniform(2, 6), 9); r = g.uniform(.015, .035); V = np.concatenate([np.stack([x+r*np.cos(a), .012+r+r*np.sin(a), z+a*.004+q], -1) for q in (0, .022)]); malha("lasca", V, [[j, j+1, j+10, j+9] for j in range(8)], cla)
# ilha com pinheiros e portal
serra = mat("serra", ((0, (.03, .07, .03)), (.6, (.07, .13, .05)), (1, (.16, .16, .11))), esc=.12, bump=1, besc=1.2, dist=.8); are = mat("are", ((0, (.45, .36, .25)), (1, (.6, .5, .35))), esc=1)
IL = lambda x, z: 15*np.clip(1-((x-10)/44)**2-((z+120)/20)**2, 0, 1)**.75*(.75+.8*fbm(x*.06, z*.06, 6))-1; V, F = grade(np.linspace(-40, 60, 200), np.linspace(-145, -94, 90), IL); malha("ilha", V, F, serra); V, F = grade(np.linspace(-40, 60, 90), np.linspace(-108, -92, 24), lambda x, z: 1.0*np.clip(1-((x-10)/44)**2, 0, 1)-np.clip(z+101, 0, 99)*.16-.1); malha("are", V, F, are)
casca = mat("casca", ((0, (.035, .022, .016)), (1, (.17, .10, .065))), esc=5, bump=.6); folha = mat("folha", ((0, (.012, .035, .016)), (.5, (.03, .085, .028)), (1, (.075, .15, .04))), esc=3, bump=0, rug=(.45, .7), rand=.45); TU = [fora(malha("tufo", *agulhas(110, i, w=.012), folha, idx=2))for i in range(2)]; TR = [pinheiro(casca, folha, i, 8, (-1)**i) for i in range(3)]
for i in range(34): x = -26+i*2.2+g.normal(); z = -104-g.uniform(0, 13); planta_pinheiro(TR[i % 3], TU, [x, float(IL(np.array(x), np.array(z)))-.4, z], g.uniform(.7, 1.25), i*2.)
verm = mat("verm", ((0, (.25, .02, .012)), (1, (.55, .06, .03))), esc=3, bump=.2); malha("torii", *junta([tubo([[2+s*3, -.5, -99], [2+s*2.8, 7, -99]], .38, 14) for s in (-1, 1)]+[cx(2, 5, -99, 7.4, .5, .4), cx(2, 6.9, -99, 9.4, .7, .7)]), verm)
for k, (x, z, w, h) in enumerate([(-190, -520, 130, 60), (170, -600, 170, 75)]): V, F = grade(np.linspace(x-w, x+w, 120), np.linspace(z-w*.5, z+w*.5, 50), lambda a, b: h*np.clip(1-((a-x)/w)**2-((b-z)/(w*.5))**2, 0, 1)**.8*(.8+.7*fbm(a*.02+k, b*.02, 6))-1.5); malha("ilha", V, F, serra)
ceu(elev=.72, rot=.9, forca=.85, nuv=.36, topo=(.04, .14, .46), base=(.26, .45, .70), nc=(.9, .92, .95), sol=(1, .90, .72), fsol=5, tam=.012)
placa("barco", az=.28, el=.16, r=4.3, x=0, y=1.0, z=0, fstop=2.4)
