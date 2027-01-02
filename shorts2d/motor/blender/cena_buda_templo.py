# templo dourado de hoje: colunas de laca, piso de mármore, velas. hoje (arco) / partes (estátua desmontada em peças)
mm = mat("marm", ((0, (.10, .012, .010)), (.5, (.24, .035, .022)), (1, (.40, .09, .05))), esc=.8, bump=0, rug=(.05, .13), coat=.8); malha("chao", *junta([cx(i*1.2, -.1, j*1.2, 1.185, .1, 1.185, .004) for i in range(-9, 10) for j in range(-9, 10)]), mm, liso=False); malha("sub", *cx(0, -.2, 0, 30, .11, 30), T_("ouro"))
def prancha(x, z, ry, w, h, m, y=0, d=.2): malha("pr", *VF(cx(0, 0, 0, w, h, d, .02), ry, x, y, z), T_(m), liso=False)
N8 = 12; R8 = 9.6
for i in range(N8):
    a = i/N8*2*PI+PI/N8; x, z = math.sin(a)*R8, math.cos(a)*R8; w = 2*R8*math.tan(PI/N8)+.1; prancha(x, z, a, w, 9.5, "laca")
    L = [VF(q, a, math.sin(a)*(R8-.13), 0, math.cos(a)*(R8-.13)) for q in ([cx(0, .9, 0, 2.3, 5.3, .10, .03), cx(0, 6.0, 0, 1.6, .5, .12, .04)]+[cx(0, h, 0, w, .16, .14, .02) for h in (.55, 7.3, 7.8)]+[torno([(6.4+.02*0, .55*(1-k/6)), (6.4+.12*k*0+.55, .02)], 4) for k in range(1)])]; malha("mold", *junta(L), T_("ouro"), liso=False)
    P = []; r = np.random.default_rng(i)
    for u in range(9):
        for v in range(21): cxx, cy = (u-4)*.25, 1.05+v*.25; P.append(VF(cx(cxx, cy, 0, .17, .17, .03, .01) if (u+v) % 2 else torno([(cy-.0, .001), (cy+.09, .07), (cy+.18, .001)], 6, cxx), a, math.sin(a)*(R8-.20), 0, math.cos(a)*(R8-.20)))
    malha("orn", *junta(P), T_("ouro" if i % 2 else "azul"), liso=False)
    b = i/N8*2*PI; x, z = math.sin(b)*7.7, math.cos(b)*7.7; malha("col", *torno([(0, .50), (.35, .50), (.40, .38), (6.6, .33), (6.7, .44), (7.3, .56), (7.35, .3), (9.5, .3)], 32, x, 0, z), T_("laca")); malha("colo", *junta([torno([(h, .42), (h+q, .42)], 32, x, 0, z) for h, q in ((.36, .16), (1.5, .10), (5.4, .10), (6.3, .35), (7.0, .30))]+[torno([(1.7+k*.36, .352), (1.78+k*.36, .368), (1.86+k*.36, .352)], 32, x, 0, z) for k in range(10)]), T_("ouro"))
V, F = torno([(8.3, 11), (9.6, 7.5), (10.6, 4), (11.2, .02)], 72); F = F[:-2];       # sem as tampas do torno, que viravam um disco preto
malha("teto", V, F, T_("laca")); malha("tetoo", *junta([(lambda q: (q[0], q[1][:-2]))(torno([(8.25+k*.42, 10.0-k*1.35), (8.10+k*.42, 9.9-k*1.35), (8.25+k*.42, 9.7-k*1.35)], 72)) for k in range(6)]+[tubo([[math.sin(a)*q, 8.2+(10.5-q)*.27, math.cos(a)*q] for q in np.linspace(1, 10, 12)], .06, 6) for a in np.linspace(0, 2*PI, 25)[:-1]]), T_("ouro"))
lotus(.55, 1.42, 1.02); malha("base", *junta([torno([(0, 1.95), (.16, 1.95), (.16, 1.80), (.36, 1.80), (.36, 1.66), (.56, 1.66), (.56, .01)], 8)]), T_("cal"), liso=False); malha("baseo", *junta([torno([(h, q), (h+.03, q+.02), (h+.06, q)], 8) for h, q in ((.08, 1.955), (.27, 1.805), (.46, 1.665))]), T_("ouro"))
vela = mat("vela", ((0, (.85, .75, .55)), (1, (.95, .88, .72))), bump=0, rug=(.4, .6)); fogo = mat("fogo", ((0, (1, .5, .12)), (1, (1, .75, .35))), bump=0, emis=(1, .55, .16), forca=26)
for i in range(22):
    a = i/22*2*PI+.14; h = .12+.10*(i*7 % 5)/4; x, z = math.sin(a)*2.35, math.cos(a)*2.35; malha("vl", *torno([(0, .10), (.03, .11), (.035, .04), (.05, .038), (.05+h, .036), (.05+h, .001)], 16, x, 0, z), vela); malha("fg", *torno([(.06+h, .001), (.085+h, .016), (.12+h, .010), (.16+h, .001)], 10, x, 0, z), fogo)
for i in range(8):
    a = i/8*2*PI+PI/8; x, z = math.sin(a)*2.9, math.cos(a)*2.9; V, F = torno([(0, .20), (.05, .22), (.10, .12), (.42, .20), (.55, .26), (.56, .22), (.45, .05)], 28); malha("vaso", V+[x, 0, z], F, T_("ouro")); arbusto(x, z, .42, i, "flor", y=.42)
ceu(elev=.6, rot=0, forca=.10, fsol=0)
for a in np.linspace(0, 2*PI, 5)[:-1]+.5: luz([math.sin(a)*4.4, 7.6, math.cos(a)*4.4], (1, .80, .52), 330, tam=(1.6, 1.6), alvo=[0, 1.6, 0])
luz([-2.5, 5, 6], (1, .88, .68), 330, tam=(3, 3), alvo=[0, 2.0, 0]); luz([4, 2.5, -4.5], (1, .45, .18), 200, tam=(2, 2), alvo=[0, 2, 0]); luz([-4, 2.5, -4], (.35, .55, 1), 160, tam=(2, 2), alvo=[0, 2, 0])
for a in range(4): luz([math.sin(a*1.57)*5, 5.6, math.cos(a*1.57)*5], (1, .70, .36), 420, tam=(2, 2), alvo=[0, 11, 0])
if modo == "hoje": estatua(.96); arco("hoje", 47, -.60, .60, .04, 5.6, 2.15)
else:       # 47,4 a 49,9: desmonta em 9 peças (corta por planos) e volta
    r = BU.tudo(); PC = []
    def corta(V, F, planos):   # separa os triângulos por função do centro
        c = V[F].mean(1); k = planos(c)
        for q in np.unique(k): f = F[k == q]; u, inv = np.unique(f, return_inverse=True); yield int(q), V[u], inv.reshape(-1, 3)
    def pb(c):
        x, y, z = c[:, 0], c[:, 1], c[:, 2]; k = np.zeros(len(c), int); k[y > .80] = 1; k[y > 1.28] = 2; k[(x < -.56-.0*y) & (y > .46)] = 3; k[(x > .56) & (y > .62)] = 4; k[(y < .62) & (x < -.42) & (k != 3)] = 5; k[(y < .62) & (x > .42) & (k == 0)] = 6; k[(y > 1.74)] = 7; return k
    alvo = {0: (0, -.05, .0), 1: (0, .28, 0), 2: (0, .62, 0), 3: (-.62, .42, .1), 4: (.62, .42, .1), 5: (-.42, .02, .12), 6: (.42, .02, .12), 7: (0, .86, 0), 8: (0, 1.06, .0)}
    for q, V, F in [*corta(r["bV"], r["bF"], pb)]+[(8, r["cV"], r["cF"])]: o = malha("pc", tr(V, 0), F, T_("ouro")); PC.append((q, o)); md = o.modifiers.new("s", "SOLIDIFY"); md.thickness = -.05 if q != 8 else 0
    def antes(t):
        for q, o in PC: a = 3+q*2.2; f = sm(t, a, a+20)+.05*math.sin(max(0, t-a-20)*.12)*(t > a+20); d = np.array(alvo[q])*f; pose(o, rot([0, 1, 0], (.10 if q in (3, 5) else -.10 if q in (4, 6) else 0)*f), np.array([0, .96, 0])+d*1.0)
    filma("partes", 75, lambda t: al(.40-.75*t/75, .04, 6.2, 0, 2.5, 0), 2, antes)
