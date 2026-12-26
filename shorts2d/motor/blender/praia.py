# praia do duelo. python praia.py [chuva|sol] placa placa...
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from b3 import *
tempo = sys.argv[1]; quais = sys.argv[2:] or None; limpa(); molhado = tempo == "chuva"
# areia: plana na luta, sobe para o pinheiral (z<0), desce para o mar (z>6)
def H(x, z):
    r = np.hypot(x*.8, (z-.5)); plano = 1/(1+np.exp((r-6)*1.3)); base = .10*fbm(x*.25, z*.25, 4)+.03*fbm(x*1.6, z*1.6, 4); sobe = np.clip(-z-5, 0, None)**1.35*.10+np.clip(abs(x)-7, 0, None)*.10*(z < 3); desce = -np.clip(z-6.5, 0, None)*.085
    return np.minimum(sobe, 9)+desce+base*(1-plano*.86)-.004
areia = mat("areia", ((0, (.050, .038, .030)), (.45, (.105, .080, .060)), (1, (.18, .14, .105))) if molhado else ((0, (.33, .25, .165)), (.5, (.47, .37, .25)), (1, (.60, .49, .34))), esc=.9, bump=1, besc=9, rug=(.30, .62) if molhado else (.75, .95), dist=.05, attr=("poca", (.028, .030, .034), .03) if molhado else None)
xs, zs = esp(-60, 60, 760, 0, 3), esp(-70, 42, 820, 1, 3); g0 = np.random.default_rng(9); PG = [(g0.uniform(-3.5, 3.5), g0.uniform(-3.5, 6), g0.uniform(0, 3.1)) for _ in range(90)]
def Hs(x, z):   # sulcos do vento, pegadas e grumos
    y = H(x, z)+.022*fbm(x*3.2, z*3.2, 4)+.010*fbm(x*13, z*13, 3); w = np.exp(-np.hypot(x*.4, z-1)**2/70); y += w*.011*np.sin((z*1.0+x*.25+.55*fbm(x*.7, z*.7, 3))*19)*np.clip(.3+vn(x*.5+4, z*.5), 0, 1)
    for a, b, t in PG: u, v = (x-a)*math.cos(t)+(z-b)*math.sin(t), -(x-a)*math.sin(t)+(z-b)*math.cos(t); q = (u/.13)**2+(v/.065)**2; y += .020*(-np.exp(-q*1.2)+.55*np.exp(-(np.sqrt(q)-1.35)**2*6))
    return y
V, F = grade(xs, zs, Hs); NP = None; hv = V[:, 1]-H(V[:, 0], V[:, 2]); pc = np.clip((fbm(V[:, 0]*.42+2, V[:, 2]*.8+1, 3)-.10)*3.2, 0, 1)*np.clip(.55-hv*26, 0, 1); pc = np.clip(pc*1.7, 0, 1)*(V[:, 2] > -5.5) if molhado else 0*hv; V[:, 1] = np.where(pc > .5, np.minimum(V[:, 1], H(V[:, 0], V[:, 2])-.002), V[:, 1]); malha("areia", V, F, areia, attr=("poca", pc))
# mar com ondas e espuma
def onda(x, z):
    y = np.zeros_like(x); g = np.random.default_rng(1)
    for i in range(26): a = g.normal(0, .55); l = g.uniform(.5, 7); A = .012*l**.9; k = 6.28/l; q = np.sin((x*math.sin(a)+z*math.cos(a))*k+g.uniform(0, 6)); y += A*(1-abs(q))*1.4-A*.6
    return y*np.clip((z-7)/9, .12, 1)
NIV = -.30; xs, zs = esp(-150, 150, 460), np.concatenate([np.linspace(6.5, 30, 380), np.geomspace(30.2, 900, 160)]); X, Z = np.meshgrid(xs, zs); prof = NIV-H(X, Z)+onda(X, Z); esp_ = np.clip(1.15-abs(prof-.03)/.10, 0, 1)*np.clip(.55+fbm(X*1.1, Z*1.4, 5)*1.3, 0, 1)+np.clip(fbm(X*.35, Z*1.3+4, 6)-.55, 0, 1)*1.6*np.exp(-np.clip(Z-9, 0, None)/11)
agua = mat("agua", ((0, (.012, .035, .045)), (1, (.03, .07, .08))) if molhado else ((0, (.008, .085, .12)), (1, (.02, .17, .20))), esc=.5, bump=.35, besc=3.2, rug=(.05, .14), attr=("esp", (.85, .9, .92), .7), ior=1.33, dist=.05)
V, F = grade(xs, zs, lambda x, z: NIV+onda(x, z)); malha("mar", V, F, agua, idx=1, attr=("esp", np.clip(esp_, 0, 1)))
# pedras
rocha = mat("rocha", ((0, (.035, .033, .035)), (.5, (.10, .092, .088)), (1, (.21, .19, .17))), esc=2.2, bump=.9, besc=9, rug=(.25, .6) if molhado else (.7, .95), dist=.06, rand=.2); PD = [fora(malha(f"p{i}", *pedra(i), rocha)) for i in range(6)]
def pd(i, x, z, s, ry=0, a=.35, perto=0): o = copia(PD[i % 6], [x, float(H(np.array(x), np.array(z)))-s*a*.2, z], s, ry, perto=perto); o.hide_render = False
for i, (x, z, s) in enumerate([(-5.4, -3.5, .9), (-6.6, -2.6, .6), (5.8, -4.2, 1.1), (7.2, -3.2, .7), (-9, -7, 1.8), (9.5, -8, 2.1), (-12, 1, 1.5), (12, 0, 1.3), (-6.5, 9.5, 1.3), (-8.2, 11, 2.0), (7.4, 10.5, 1.1), (10, 13, 2.4), (5.9, 8.8, .5), (-13, 17, 3), (17, 24, 4.5), (-24, 40, 8), (3.1, -5.3, .35), (-3.6, -5, .3)]): pd(i, x, z, s, i*1.7)
g = np.random.default_rng(5)
for i in range(150):
    x, z = g.uniform(-14, 14), g.uniform(-9, 9)
    if np.hypot(x, z-.5) > 2.6: pd(i, x, z, g.uniform(.03, .15), g.uniform(0, 6))
# pinheiral
casca = mat("casca", ((0, (.035, .022, .016)), (1, (.17, .10, .065))), esc=5, estica=(1, 1, .25), bump=1, besc=9, rug=(.7, .95), dist=.05); folha = mat("folha", ((0, (.012, .035, .016)), (.5, (.03, .085, .028)), (1, (.075, .15, .04))), esc=3, bump=0, rug=(.45, .7), rand=.45)
TU = [fora(malha(f"tufo{i}", *agulhas(230, i), folha, idx=2)) for i in range(3)]; TR = [pinheiro(casca, folha, i, 7, (-1)**i) for i in range(4)]
for i, (x, z, s) in enumerate([(-5.2, -6.8, .95), (5.6, -7.6, 1.05), (-8.6, -9.5, 1.2), (9.2, -10, 1.25), (-3.4, -13, 1.1), (3.8, -13.5, 1.2), (-12.5, -13, 1.5), (13, -14, 1.5), (0.5, -18, 1.4), (-6.5, -19, 1.6), (7.5, -20, 1.6), (-15, -6, 1.1), (15.5, -6, 1.2), (-19, -20, 1.9), (19, -22, 1.9), (-1.5, -26, 1.8), (12, -28, 2), (-12, -29, 2)]): planta_pinheiro(TR[i % 4], TU, [x, float(H(np.array(x), np.array(z)))-.1, z], s, i*2.1)
# capim
cg = mat("capim", ((0, (.05, .075, .02)), (.5, (.13, .15, .04)), (1, (.30, .27, .09))), esc=2, bump=0, rug=(.5, .8), rand=.5); CP = [fora(malha(f"cap{i}", *capim(i), cg, idx=2)) for i in range(4)]
for i in range(1500):
    x, z = g.uniform(-24, 24), -4.6-abs(g.normal(0, 7))
    if abs(x) < 2.1 and z > -12 or vn(x*.5, z*.5) < -.15: continue
    o = copia(CP[i % 4], [x, float(H(np.array(x), np.array(z)))-.02, z], g.uniform(.7, 1.7), g.uniform(0, 6)); o.hide_render = False
# torii vermelho na entrada do pinheiral
verm = mat("verm", ((0, (.20, .016, .010)), (.55, (.42, .035, .018)), (1, (.52, .07, .035))), esc=3, estica=(1, 1, .3), bump=.35, besc=14, rug=(.22, .5) if molhado else (.45, .7), dist=.02); preto = mat("preto", ((0, (.012, .011, .013)), (1, (.045, .04, .045))), esc=4, bump=.3, rug=(.3, .55))
ZT = -6.2; yb = float(H(np.array(0.), np.array(ZT))); L = []
for s in (-1, 1): L.append(tubo([[s*2.05, yb-.3, ZT], [s*1.98, yb+2.4, ZT], [s*1.88, yb+4.9, ZT]], [.21, .195, .175], 28))
L.append(cx(0, yb+3.75, ZT, 5.2, .30, .20, .02)); L.append(cx(0, yb+4.05, ZT, .32, .75, .16, .02)); malha("torii", *junta(L), verm)
def arco(y, w, h, d, cur): u = np.linspace(-1, 1, 25); P = [np.array(cx(0, 0, 0, .01, 1, 1)[0])]; V, F = [], []; [V.extend([[a*w/2, y+cur*a*a, ZT-d/2], [a*w/2, y+cur*a*a, ZT+d/2], [a*w/2, y+h+cur*a*a*1.15, ZT+d/2], [a*w/2, y+h+cur*a*a*1.15, ZT-d/2]]) for a in u]; [F.extend([[i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j]]) for i in range(24) for j in range(4)]; F += [[0, 3, 2, 1], [96, 97, 98, 99]]; return np.array(V), F
malha("kasagi", *arco(yb+4.78, 6.2, .26, .34, .26), verm, liso=False); malha("telha", *arco(yb+5.04, 6.6, .16, .52, .30), preto, liso=False); malha("bases", *junta([torno([(-.3, .3), (.42, .29), (.46, .25)], 24, s*2.05, yb, ZT) for s in (-1, 1)]), preto)
# corda sagrada, papéis e lanternas
corda = mat("corda", ((0, (.22, .15, .06)), (1, (.55, .42, .20))), esc=20, onda=(9, 2, "DIAGONAL"), bump=.8, rug=(.8, .95)); u = np.linspace(-1, 1, 30); malha("corda", *tubo(np.stack([u*1.95, yb+3.55-.34*(1-u*u), 0*u+ZT+.12], -1), .055, 14), corda, idx=3)
papel = mat("papel", ((0, (.62, .60, .55)), (1, (.85, .83, .78))), esc=8, bump=.1, sub=.3)
for x in (-1.1, -.37, .37, 1.1):
    y = yb+3.52-.34*(1-(x/1.95)**2); P, F, dx = [], [], .05
    for k in range(4): x0 = x+(k % 2)*dx*1.3; n = len(P); P += [[x0-dx, y-k*.13, ZT+.13+.01*k], [x0+dx, y-k*.13, ZT+.13+.01*k], [x0+dx, y-k*.13-.15, ZT+.13+.01*k], [x0-dx, y-k*.13-.15, ZT+.13+.01*k]]; F.append([n, n+1, n+2, n+3])
    malha("shide", np.array(P), F, papel, liso=False, idx=3)
lan = mat("lant", ((0, (.8, .25, .06)), (1, (1, .5, .16))), esc=2, bump=0, emis=(1, .36, .07), forca=5 if molhado else 1.2)
for x in (-1.55, 1.55): y = yb+2.75; malha("lan", *torno([(-.02, .09)]+[(h, .17*math.sin(math.pi*(.18+.64*h/.42))**.6+.006*math.cos(h*90)) for h in np.linspace(0, .42, 26)]+[(.44, .09)], 28, x, y, ZT+.1), lan, idx=3); malha("lt", *junta([torno([(-.05, .08), (0, .1), (.02, .1)], 20, x, y-.01, ZT+.1), torno([(.42, .1), (.46, .08)], 20, x, y, ZT+.1), tubo([[x, y+.45, ZT+.1], [x, y+1.0, ZT+.1]], .008, 6)]), preto); luz([x, y+.2, ZT+.5], (1, .42, .13), 60 if molhado else 6, .15)
# estandartes com emblema inventado
pano = {}
def faixa(x, z, h, cor, k, ry=0, emb=(.75, .72, .65)):
    y0 = float(H(np.array(x), np.array(z))); m = mat("pano"+k, ((0, tuple(c*.7 for c in cor)), (1, cor)), esc=6, bump=.25, besc=60, rug=(.8, .95)); me = mat("emb"+k, ((0, tuple(c*.8 for c in emb)), (1, emb)), esc=6, bump=.2, besc=60); W = .72; mad = mat("bambu", ((0, (.10, .07, .03)), (1, (.30, .22, .10))), esc=5, bump=.3)
    malha("mastro", *junta([tubo([[x, y0-.3, z], [x, y0+h+.25, z]], .032, 10), tubo([[x-.04, y0+h, z], [x+W+.05, y0+h, z]], .02, 8)]), mad); f = lambda u, v: [x+.05+u*W, y0+h-v*(h-.75), z+.10*math.sin(u*3+v*7)*v+.05*math.sin(u*9+v*3)]
    P = np.array([f(i/56, j/210) for j in range(211) for i in range(57)]); Fc = [[j*57+i, j*57+i+1, j*57+i+58, j*57+i+57] for j in range(210) for i in range(56)]; o = malha("faixa", P, Fc, m, idx=3); o.data.materials.append(me)
    A = [];
    for q in Fc: c = P[q].mean(0); uu, vv = (c[0]-x-.05)/W-.5, (y0+h-c[1])/(h-.75); d = math.hypot(uu*W, (vv-.24)*(h-.75)); A.append(1 if .13 < d < .22 or d < .06 or (.40 < vv < .43 or .46 < vv < .49 or .52 < vv < .55) and abs(uu) < .3 else 0)
    o.data.polygons.foreach_set("material_index", np.array(A, np.int32)); o.data.update()
faixa(-4.3, -4.3, 3.9, (.42, .03, .025), "v"); faixa(3.35, -4.6, 4.1, (.42, .03, .025), "v"); faixa(5.4, -3.6, 3.6, (.035, .06, .16), "a"); faixa(-6.3, -4.9, 3.6, (.035, .06, .16), "a")
# degraus de pedra subindo
for i in range(12): z = ZT-1.1-i*.62; malha("deg", *cx(0, float(H(np.array(0.), np.array(z)))-.25, z, 3.4, .42+.02*i, .7, .05), rocha, liso=False)
# lanternas de pedra
for s in (-1, 1): x, z = s*2.75, -5.3; y = float(H(np.array(x), np.array(z)))-.05; malha("toro", *junta([torno([(0, .30), (.16, .30), (.2, .2)], 6, x, y, z), torno([(.2, .11), (.75, .10)], 12, x, y, z), torno([(.75, .14), (.86, .27), (.92, .27)], 6, x, y, z), torno([(1.2, .40), (1.26, .38), (1.42, .12), (1.5, .07), (1.6, .002)], 6, x, y, z)]+[cx(x+.17*a, y+.92, z+.17*b, .06, .3, .06) for a in (-1, 1) for b in (-1, 1)]), rocha, liso=False); malha("fg", *torno([(.95, .08), (1.12, .05)], 10, x, y, z), lan); luz([x, y+1.06, z], (1, .45, .15), 25 if molhado else 3, .05)
# serra ao fundo e ilhas no mar
serra = mat("serra", ((0, (.02, .04, .03)), (.6, (.05, .08, .045)), (1, (.11, .11, .085))), esc=.05, bump=1, besc=.5, dist=1.5); V, F = grade(np.linspace(-190, 190, 300), np.linspace(-190, -60, 110), lambda x, z: np.clip((-z-62)/60, 0, 1)*(26+26*fbm(x*.018+3, z*.018, 6)+7*abs(fbm(x*.07, z*.07, 5)))-2); malha("serra", V, F, serra)
for k, (x, z, w, h) in enumerate([(-95, 330, 70, 26), (120, 420, 100, 34), (25, 620, 150, 40)]): V, F = grade(np.linspace(x-w, x+w, 120), np.linspace(z-w*.5, z+w*.5, 50), lambda a, b: h*np.clip(1-((a-x)/w)**2-((b-z)/(w*.5))**2, 0, 1)**.8*(.8+.7*fbm(a*.03+k, b*.03, 6))-1.5); malha("ilha", V, F, serra)
# bainha boiando na beira (só aparece na placa dela)
lac = mat("laca", ((0, (.10, .006, .008)), (1, (.20, .012, .014))), esc=2, bump=.02, rug=(.1, .2), coat=1); our = mat("ouro", ((0, (.5, .3, .06)), (1, (.8, .55, .16))), esc=9, bump=.3, metal=1, rug=(.2, .4))
xb, zb = .1, 14.5; u = np.linspace(-1, 1, 24); YB = NIV+float(onda(xb+u*.62, zb+.16*u).mean())+.022; c = np.stack([xb+u*.62, YB+.02*u*u+.01*u, zb+.16*u], -1); malha("bainha", *tubo(c, .036, 16), lac); [malha("bo", *tubo(c[a:b], .041, 16), our) for a, b in ((0, 3), (15, 17), (22, 24))]; fio = mat("fio", ((0, (.02, .03, .10)), (1, (.05, .07, .22))), esc=30, bump=.6); t = np.linspace(0, 1, 30); malha("cordao", *tubo(np.stack([xb+.30+.25*t+.05*np.sin(t*9), YB+.03-.03*t+.01*np.sin(t*14), zb+.10+.24*t], -1), .011, 8), fio)
if molhado: ceu(elev=.62, rot=2.5, forca=.75, nuv=1.15, topo=(.16, .20, .28), base=(.42, .46, .50), nc=(.50, .53, .58), sol=(.85, .9, 1), fsol=.9, tam=.35)
else: ceu(elev=.52, rot=-.75, forca=.85, nuv=.34, topo=(.04, .14, .46), base=(.26, .45, .70), nc=(.9, .92, .95), sol=(1, .86, .66), fsol=5.5, tam=.012)
s_ = "c" if molhado else "s"
placa("largo_"+s_, az=.0, el=.07, r=8.2, x=0, y=1.75, z=0, fstop=2.2, quais=quais)
placa("perto_"+s_, az=-.32, el=.045, r=4.6, x=0, y=1.45, z=0, fstop=1.4, quais=quais)
placa("topo_"+s_, az=.12, el=.95, r=8.5, x=0, y=.4, z=0, fstop=4, quais=quais)
placa("mar_"+s_, az=math.pi+.1, el=.055, r=7.5, x=0, y=1.6, z=2, fstop=2.8, quais=quais)
placa("bainha_"+s_, az=math.pi-.35, el=.30, r=2.1, x=xb, y=YB+.03, z=zb, fstop=1.2, quais=quais)
