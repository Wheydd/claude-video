# cenários do filme da máquina de dinheiro (EUA, anos 1920). python cena_maquina.py salao|copia|dentro|rua|hotel|delegacia|cela|loja|mesa|paris [ver t1,t2]
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0]); from b3 import *
modo = sys.argv[1]; limpa(); g = np.random.default_rng(5); PI = math.pi; ver = "ver" in sys.argv; KW = dict(over=1.12, larg=1080, amostras=28)
al = lambda *v: dict(zip(("az", "el", "r", "x", "y", "z"), v)); sm = lambda t, a, b: (lambda u: u*u*(3-2*u))(min(1, max(0, (t-a)/(b-a))))
def gira(P, a, x=0, y=0, z=0, e=1): P = np.asarray(P, float)*e; return np.stack([P[:, 0]*math.cos(a)+P[:, 2]*math.sin(a)+x, P[:, 1]+y, -P[:, 0]*math.sin(a)+P[:, 2]*math.cos(a)+z], -1)
VF = lambda q, a, x=0, y=0, z=0, e=1: (gira(q[0], a, x, y, z, e), q[1]); S_ = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
def pose(o, R=np.eye(3), t=(0, 0, 0)): from mathutils import Matrix; M = np.eye(4); M[:3, :3] = S_@R@S_.T; M[:3, 3] = S_@np.asarray(t, float); o.matrix_world = Matrix(M.tolist())
def rot(e, a): e = np.asarray(e, float); e = e/np.linalg.norm(e); K = np.array([[0, -e[2], e[1]], [e[2], 0, -e[0]], [-e[1], e[0], 0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def filma(nome, n, fn, passo=2, antes=None, **k):
    if ver:
        for t in [float(q) for q in (sys.argv[3] if len(sys.argv) > 3 else "0").split(",")]:
            if antes: antes(t); bpy.context.view_layer.update()
            placa(f"v_{nome}{int(t)}", **{**dict(over=1.12, larg=400, amostras=20), **k, **fn(t)})
        return
    seq(nome, n, fn, passo=passo, antes=antes, **{**KW, **k})
def arco(nome, n, a0, a1, el, r, y, z=0, passo=1, **k): filma(nome, n, lambda t: al(a0+(a1-a0)*t/max(1, n-1), el, r, 0, y, z), passo, **k)
def uma(nome, **k): placa(("v_" if ver else "")+nome+("0" if ver else ""), over=1.18, larg=400 if ver else 1440, amostras=20 if ver else 30, **k)
def disco(p, e=1): V, F = torno(p, 48); return V[:, [0, 2, 1]]*[1, 1, 1]*e, F      # perfil de torno virado para +z
liso = lambda n, c, r=(.4, .6), **k: mat(n, ((0, tuple(v*.8 for v in c)), (1, c)), **{**dict(esc=2, bump=.05, rug=r), **k}); luzm = lambda n, c, f: mat(n, ((0, c), (1, c)), bump=0, emis=c, forca=f)
MT = dict(
 mogno=lambda: mat("mogno", ((0, (.055, .012, .006)), (.45, (.17, .040, .017)), (1, (.33, .10, .040))), esc=2.6, estica=(.5, 5, 5), bump=.10, besc=20, rug=(.10, .22), coat=1),
 nogue=lambda: mat("nogue", ((0, (.06, .030, .014)), (.5, (.17, .088, .042)), (1, (.30, .175, .09))), esc=2.4, estica=(.6, 4, 4), bump=.2, besc=20, rug=(.25, .45), coat=.4, rand=.2),
 taco=lambda: mat("taco", ((0, (.10, .045, .018)), (.5, (.24, .12, .05)), (1, (.38, .21, .10))), esc=2.2, estica=(4, 4, .4), bump=.15, besc=18, rug=(.14, .30), coat=.5, rand=.35),
 latao=lambda: mat("latao", ((0, (.62, .36, .09)), (1, (.98, .70, .27))), esc=5, bump=.05, metal=1, rug=(.14, .28)), aco=lambda: mat("aco", ((0, (.32, .34, .37)), (1, (.64, .66, .69))), esc=7, bump=.1, metal=1, rug=(.2, .36)),
 cobre=lambda: mat("cobre", ((0, (.55, .19, .09)), (1, (.92, .43, .24))), esc=5, bump=.05, metal=1, rug=(.18, .3)), preto=lambda: liso("preto", (.02, .02, .024), (.15, .3), coat=.8), branco=lambda: liso("branco", (.86, .84, .79)),
 nota=lambda: mat("nota", ((0, (.40, .60, .36)), (1, (.62, .80, .52))), esc=9, bump=.05, rug=(.6, .8)), notae=lambda: liso("notae", (.035, .17, .07), (.6, .8)), vidro=lambda: mat("vidro", ((0, (.10, .16, .20)), (1, (.18, .26, .32))), bump=0, rug=(.02, .06), coat=1),
 verde=lambda: liso("verde", (.02, .22, .20), (.75, .92), bump=.12, besc=60), verm=lambda: liso("verm", (.42, .030, .035), (.6, .85), bump=.2, besc=70), azul=lambda: liso("azul", (.03, .09, .28), (.6, .85), bump=.2, besc=70), creme=lambda: liso("creme", (.72, .60, .42), (.7, .9)), tijolo=lambda: mat("tj", ((0, (.16, .045, .030)), (.5, (.33, .11, .07)), (1, (.48, .21, .14))), esc=3, bump=.8, besc=14, rug=(.8, .95), dist=.012, rand=.35),
 pedra=lambda: mat("pd", ((0, (.20, .19, .18)), (1, (.48, .45, .41))), esc=2.2, bump=.5, besc=9, rug=(.6, .9), rand=.2), folha=lambda: mat("folha", ((0, (.02, .07, .02)), (1, (.10, .24, .05))), esc=2, bump=.1, rug=(.3, .5), rand=.35))
_c = {}; T_ = lambda n: _c.setdefault(n, MT[n]())
def J(L, m, l=False, **k): return malha("j", *junta(L), T_(m) if isinstance(m, str) else m, liso=l, **k)
# ---------- cédula de mentirinha (desenho próprio): (malha, material) com dobra b ----------
def nota(w=.30, b=0., lado=0.):
    h = w*.46; f = lambda x, z: b*w*((x/w*2)**2)+lado*w*(z/h)**2*.5
    def folha(x0, x1, z0, z1, y, n=14): X, Z = np.meshgrid(np.linspace(x0, x1, n), np.linspace(z0, z1, 5)); k = np.arange(4*n).reshape(4, n)[:, :-1].ravel(); return np.stack([X, f(X, Z)+y, Z], -1).reshape(-1, 3), np.stack([k, k+n, k+n+1, k+1], -1).tolist()
    e = w*.006; q = .022*w; A, B_ = w/2, h/2; L = []
    for s in (1, -1):
        for a, c in ((.045, q), (.10, q*.5)): i, j = A-a*w*.7, B_-a*w*.7; L += [folha(-i, i, j-c, j, s*e), folha(-i, i, -j, -j+c, s*e), folha(-i, -i+c, -j, j, s*e, 3), folha(i-c, i, -j, j, s*e, 3)]
        t = np.linspace(0, 2*PI, 31)[:-1]
        for cx0, r, r0 in ((0, .135*w, .10*w), (-.33*w, .055*w, 0), (.33*w, .055*w, 0)): X, Z = cx0+np.cos(t)*r, np.sin(t)*r*1.15; X2, Z2 = cx0+np.cos(t)*r0, np.sin(t)*r0*1.15; V = np.concatenate([np.stack([X, f(X, Z)+s*e, Z], -1), np.stack([X2, f(X2, Z2)+s*e, Z2], -1)]); L.append((V, [(i, (i+1) % 30, (i+1) % 30+30, i+30) for i in range(30)]))
        L += [folha(-.012*w, .012*w, -.075*w, .075*w, s*e, 3)]+[folha(-.045*w, .045*w, z*w-.010*w, z*w+.010*w, s*e, 4) for z in (-.045, 0, .045)]
    return [(folha(-A, A, -B_, B_, 0), "nota"), (junta(L), "notae")]
def cedula(**k): return [malha("ced", *q, T_(m)) for q, m in nota(**k)]
# ---------- a máquina: caixa de mogno com latão; base em y0, centro em (0,0) ----------
BW, BH, BD = 1.20, .74, .70
def maquina(y0, partes=1):
    W, H, D = BW/2, BH, BD/2; F_ = D+.002; J([cx(0, y0+.05, 0, BW, H-.05, BD, .025), cx(0, y0+H, 0, BW+.06, .05, BD+.06, .018), cx(0, y0+.02, 0, BW+.07, .07, BD+.07, .018)], "mogno")
    J([cx(sx*(W-.012), y0+yy, sz*(D-.012), .09, .11, .09, .012) for sx in (-1, 1) for sz in (-1, 1) for yy in (.09, H-.10)]+[torno([(y0, .05), (y0+.03, .055)], 20, sx*(W-.05), 0, sz*(D-.05)) for sx in (-1, 1) for sz in (-1, 1)], "latao")
    # fendas, mostradores, plaquinha
    for x in (-.36, .36): J([cx(x, y0+.27, F_, .42, .035, .05, .010), cx(x, y0+.335, F_, .42, .035, .05, .010), cx(x-.205, y0+.27, F_, .035, .10, .05, .010), cx(x+.205, y0+.27, F_, .035, .10, .05, .010)], "latao"); J([cx(x, y0+.30, F_-.012, .39, .04, .03)], "preto")
    J([VF(disco([(0, .125), (.03, .125), (.045, .105), (.045, .001)]), 0, 0, y0+.30, F_)], "latao", True)
    for i, x in enumerate((-.36, 0, .36)):
        J([VF(disco([(0, .092), (.035, .092), (.045, .080), (.045, .001)]), 0, x, y0+.565, F_)], "latao", True); J([VF(disco([(.046, .076), (.047, .001)]), 0, x, y0+.565, F_)], "branco"); J([tubo([[x, y0+.565, F_+.052], [x+.055*math.sin(a), y0+.565+.055*math.cos(a), F_+.052]], .006, 6) for a in [(.8, -.4, 1.2)[i]]]+[VF(cx(0, -.004, 0, .006, .014, .004), 0, x+.062*math.sin(a), y0+.565+.062*math.cos(a), F_+.049) for a in np.linspace(-2.2, 2.2, 9)], "verm")
    J([VF(torno([(0, .001), (.0, .022), (.02, .018), (.03, .001)], 16), 0, sx*.18, y0+H+.05, .1) for sx in (-1, 1)]+[tubo([[-.18, y0+H+.05, .1], [-.18, y0+H+.13, .1], [.18, y0+H+.13, .1], [.18, y0+H+.05, .1]], .016, 10)], "latao", True)
    L = [J([VF(torno([(0, .03), (.02, .04), (.05, .032), (.10, .040), (.115, .030), (.12, .001)], 24), 0, x, y0+H+.05, -.16)], mat(f"lamp{i}", ((0, c), (1, c)), bump=0, emis=c, forca=5, rug=(.05, .1)), True) for i, (x, c) in enumerate(((-.42, (1, .12, .06)), (0, (1, .62, .10)), (.42, (.12, 1, .30))))]
    # botão giratório com seta e manivela
    B1 = J([disco([(.045, .085), (.10, .080), (.115, .068), (.115, .001)])]+[(lambda q: (q[0]@rot([0, 0, 1], a).T, q[1]))(cx(.082, -.012, .075, .018, .024, .055, .004)) for a in np.linspace(0, 2*PI, 17)[:-1]], "preto"); B2 = J([cx(0, .012, .118, .016, .058, .008, .003)], "latao"); return B1, B2, np.array([0, y0+.30, F_])
def mesa(y, w=1.9, d=1.15, m="nogue"):
    J([cx(0, y-.06, 0, w, .06, d, .02), cx(0, y-.16, 0, w-.20, .10, d-.2, .01)], m); J([torno([(0, .05), (.04, .075), (.10, .04), (y*.5, .055), (y-.2, .04), (y-.15, .06)], 24, sx*(w/2-.18), 0, sz*(d/2-.18)) for sx in (-1, 1) for sz in (-1, 1)], m, True)
def lustre(x, y, z, w=120, cor=(1, .78, .48)): J([torno([(y, .42), (y+.03, .44), (y+.05, .40)], 48, x, 0, z), torno([(y+.28, .24), (y+.31, .26), (y+.33, .22)], 40, x, 0, z), tubo([[x, y+.3, z], [x, y+2.4, z]], .02, 8)], "latao", True); J([torno([(y-.10+k*.32, .001), (y-.06+k*.32, .04), (y-.0+k*.32, .02)], 12, x+math.sin(a)*(.42-.18*k), 0, z+math.cos(a)*(.42-.18*k)) for k in (0, 1) for a in np.linspace(0, 2*PI, 13 if k == 0 else 8)[:-1]], luzm("lz", (1, .74, .40), 14), True); luz([x, y-.1, z], cor, w, r=.25)
def cortina(x0, x1, y0, y1, z, m, n=9, a=.07): X, Y = np.meshgrid(np.linspace(x0, x1, n*12), np.linspace(y0, y1, 14)); Z = z+a*np.sin((X-x0)/(x1-x0)*n*2*PI)*(.7+.3*(y1-Y)/(y1-y0)); k = np.arange(13*n*12).reshape(13, n*12)[:, :-1].ravel(); malha("co", np.stack([X, Y, Z], -1).reshape(-1, 3), np.stack([k, k+1, k+n*12+1, k+n*12], -1), T_(m), idx=3)
def janela(x, y, z, w, h, vista): J([cx(x, y, z-.03, w, h, .02)], vista); J([cx(x+s*w/2, y-.06, z, .09, h+.16, .12, .01) for s in (-1, 1)]+[cx(x, y+q, z, w+.16, .09, .12, .01) for q in (-.06, h)]+[cx(x, y, z, .04, h, .07), cx(x, y+h*.55, z, w, .04, .07)]+[cx(x, y-.12, z+.06, w+.3, .06, .22, .01)], "branco")
def quadro(x, y, z, w, h, m): J([cx(x, y, z, w, h, .05, .012)], "latao"); J([cx(x, y+.06, z+.03, w-.12, h-.12, .03)], m)
def vaso(x, z, e=1, y=0, m="cobre"):
    J([torno([(0, .20), (.05, .22), (.35, .30), (.50, .26), (.52, .29), (.50, .22)], 32, 0, 0, 0)], m, True) if False else malha("vz", *(lambda q: (q[0]*e+[x, y, z], q[1]))(torno([(0, .20), (.05, .22), (.35, .30), (.50, .26), (.52, .29), (.50, .22)], 32)), T_(m)); V, F = [], []; r = np.random.default_rng(int(abs(x)*10))
    for i in range(26):
        a = i*2.4; l = r.uniform(.6, 1.1); t = np.linspace(0, 1, 9); k = len(V); w = .055*np.sin(PI*(.05+.93*t))
        for q in range(9): c = np.array([math.sin(a)*l*.55*t[q], .5+l*t[q]*1.05-.55*l*t[q]**2, math.cos(a)*l*.55*t[q]]); s = np.array([math.cos(a), 0, -math.sin(a)])*w[q]; V += [c-s, c+s]
        F += [[k+2*q, k+2*q+1, k+2*q+3, k+2*q+2] for q in range(8)]
    malha("pf", np.array(V)*e+[x, y, z], F, T_("folha"), idx=2)
def poltrona(x, z, a, m="verm"): L = [cx(0, .16, 0, .86, .26, .80, .08), cx(0, .30, -.34, .86, .72, .22, .10), cx(-.42, .22, 0, .20, .46, .80, .09), cx(.42, .22, 0, .20, .46, .80, .09), cx(0, .38, .05, .62, .14, .62, .06)]; malha("pol", *VF(junta(L), a, x, 0, z), T_(m)); malha("polp", *VF(junta([torno([(0, .03), (.16, .045)], 12, sx*.34, 0, sz*.3) for sx in (-1, 1) for sz in (-1, 1)]), a, x, 0, z), T_("latao"))
def abajur(x, y, z, w=30, e=1): J([torno([(0, .13), (.03, .14), (.05, .03), (.42, .022), (.44, .001)], 24)], "latao") if False else malha("ab", *(lambda q: (q[0]*e+[x, y, z], q[1]))(torno([(0, .13), (.03, .14), (.05, .03), (.42, .022)], 24)), T_("latao")); malha("abc", *(lambda q: (q[0]*e+[x, y, z], q[1]))(torno([(.38, .24), (.70, .13), (.70, .12), (.38, .23)], 40)), luzm("abj", (1, .62, .26), 3.2)); luz([x, y+.55*e, z], (1, .68, .36), w, r=.08)
exec(open(__file__.rsplit("/", 1)[0]+"/cena_maquina_"+dict(copia="salao", delegacia="lugares", cela="lugares", loja="lugares", hotel="lugares", mesa="lugares", rua="fora", paris="fora").get(modo, modo)+".py").read())
