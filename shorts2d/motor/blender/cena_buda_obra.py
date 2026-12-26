# dia da mudança: canteiro aberto, tripé de toras, céu de fim de tarde carregado. sobe / racha / tira / estou / gira
xs, zs = esp(-110, 110, 240, 0, 2.4), esp(-110, 110, 240, 0, 2.4); V, F = grade(xs, zs, lambda x, z: .05*fbm(x*.6, z*.6, 4)*np.clip(np.hypot(x, z)/3.4, .10, 1)); malha("chao", V, F, T_("terra"))
caido = rot([0, 0, 1], .055)@rot([1, 0, 0], -.03); Y0 = .06; APX = np.array([0, 6.9, 0])
if modo == "sobe":
    for a in (.98, 2.16, 4.12, 5.30): p = np.array([math.sin(a)*3.1, 0, math.cos(a)*3.1]); d = APX-p; malha("tora", *tubo([p, p+d*.5+[0, .03, 0], p+d*1.07], [.12, .105, .085], 14), T_("bambu"))
    malha("no", *junta([tubo([[math.cos(t)*.24, 6.74+t*.018, math.sin(t)*.24] for t in np.linspace(0, 6*PI, 80)], .035, 8)]), T_("corda")); malha("rol", *torno([(6.18, .02), (6.18, .22), (6.24, .16), (6.36, .16), (6.42, .22), (6.42, .02)], 30), T_("ferro")); malha("gan", *tubo([[0, 6.7, 0], [0, 6.35, 0]], .04, 8), T_("ferro"))
# material de obra: andaimes, tijolos, carrinho, tábuas
for x, z, ry in ((-6.2, -4.6, .3), (6.6, -5.2, -.35), (0.8, -8.5, .05)):
    L = [tubo([[a*1.3, 0, b*.6], [a*1.3, 4.7, b*.6]], .05, 8) for a in (-1, 1) for b in (-1, 1)]+[tubo([[-1.6, h, b*.6], [1.6, h, b*.6]], .042, 8) for h in (1.5, 3.0, 4.4) for b in (-1, 1)]+[tubo([[-1.3, 0, b*.6], [1.3, 3.0, b*.6]], .035, 8) for b in (-1, 1)]; malha("and", *VF(junta(L), ry, x, 0, z), T_("bambu")); malha("tab", *VF(junta([cx(0, h+.04, q*.25, 2.9, .045, .23, .004) for h in (1.5, 3.0) for q in (-2, -1, 0, 1, 2)]), ry, x, 0, z), T_("mad"), liso=False)
for x, z, ry in ((-3.9, -2.2, .4), (4.3, -2.5, -.5), (3.3, -4.6, .2)): malha("tij", *VF(junta([cx((i-2)*.26+(j % 2)*.05, j*.10, (k-.5)*.30, .24, .09, .27, .006) for i in range(5) for j in range(6 if x < 4 else 4) for k in range(2)]), ry, x, 0, z), T_("tijolo"), liso=False)
malha("tbs", *VF(junta([cx(g.uniform(-.1, .1), .02+i*.055, g.uniform(-.08, .08), 3.0, .05, .30, .004) for i in range(6)]), .5, -4.6, 0, -4.2), T_("mad"), liso=False); jarro(-3.2, -3.4, 1.2); jarro(5.1, -1.6, .9)
templo(-9.5, -19, .5, 1.3); templo(13, -20, -.6, 1.2); chedi(1.5, -24, 1.7); chedi(-24, -16, 1.2); chedi(26, -12, 1.3); chedi(-3, 26, 1.6); templo(12, 24, 3.6, 1.2); templo(-16, 20, 2.5, 1.2)
PM = moldes_palma()
for i in range(30):
    a = i/30*2*PI+.1; r = 13+6*hash((i, 5)) % 7+4*(i % 3); x, z = math.sin(a)*r, math.cos(a)*r
    if min(np.hypot(x-q, z-w) for q, w in ((-9.5, -19), (13, -20), (1.5, -24), (12, 24), (-16, 20))) > 8: palma(PM, x, z, 7+i % 4, i, e=1.35)
for i in range(16): a = i/16*2*PI+.35; arbusto(math.sin(a)*8.8, math.cos(a)*8.8, .9+.5*(i % 3)/2, i, "flor" if i % 2 else "folha")
def onde(): a, r = g.uniform(0, 6.28), 3.9+abs(g.normal())*5; return r*math.sin(a), r*math.cos(a)
capins(460, onde)
ceu(elev=.36, rot=-.9, forca=.55, nuv=.62, topo=(.05, .10, .26), base=(.95, .56, .30), nc=(1.0, .62, .38), sol=(1, .66, .34), fsol=5.0, tam=.02, escn=1.7)
luz([5.5, 5.5, 4.5], (.45, .60, 1.0), 260, tam=(2.5, 2.5), alvo=[0, 1.4, 0])
def nucleo(w):      # brilho que sai de dentro
    for p in ([0, 1.05, .28], [.15, 1.55, .20], [-.35, .62, .35]): L = luz(p, (1, .66, .18), w, r=.05); L.data.use_shadow = True
CC = np.array([.05, 1.42, .28])      # onde começa a rachar (peito), em metros
if modo == "sobe":      # 15,9 s a 19,5 s do filme: 108 quadros. 0-40 sobe, 40-76 balança, 76-86 cai, depois parado
    pai = inteira(0); L = [tubo([[math.sin(t)*1.18*(1+.04*math.cos(2*t)), .20, math.cos(t)*.80+.12] for t in np.linspace(0, 2*PI, 60)], .035, 8)]; cinta = malha("cin", *junta(L+[tubo([[sx*1.02, .20, sz], [sx*.78, 1.9, sz*.5], [0, 3.55, 0]], .030, 8) for sx in (-1, 1) for sz in (-.42, .74)]+[tubo([[math.cos(t)*.09, 3.6+math.sin(t)*.09, 0] for t in np.linspace(0, 6.3, 20)], .03, 8)]), T_("corda")); CB = [None]
    def onde_est(t):
        y = Y0+1.42*sm(t, 3, 42)+.03*math.sin(t*.5)*sm(t, 5, 10)*(1-sm(t, 36, 44)); a = .13*math.sin((t-40)*.20)*sm(t, 38, 60) if t < 76 else 0
        if t >= 76: a0 = .13*math.sin(36*.20); u = (t-76)/30; y = max(Y0, Y0+1.42-.5*13.5*u*u); q = min(1, (Y0+1.42-y)/1.42); a = a0+(.055-a0)*q
        return y, a, t < 76
    def antes(t):
        y, a, preso = onde_est(t); p = np.array([0, y, 0])
        if preso: C0 = APX-[0, .7, 0]; R = rot([0, 0, 1], a); p = C0+R@(p-C0)
        else: R = rot([0, 0, 1], a)@rot([1, 0, 0], -.03*(1 if y <= Y0+.01 else 0)); q = R@np.array([0, .0, 0]); p = np.array([.10*min(1, (t-76)/10), y, 0])
        pose(pai, R, p); pose(cinta, R, p)
        if CB[0]: apaga(CB[0])
        top = p+R@np.array([0, 3.62, 0]); fim = top if preso else APX+[.25*math.sin((t-76)*.35), -1.6-.4*math.exp(-(t-76)*.2)*math.sin(t), 0]; CB[0] = malha("cabo", *tubo([[0, 6.3, 0], (np.array([0, 6.3, 0])+fim)/2, fim], .040, 8), T_("corda"))
    def cam_(t):
        if t < 40: u = t/40; return al(.42-.16*u, -.02+.02*u, 6.7-.4*u, 0, 1.75+.75*u, 0)
        if t < 72: u = (t-40)/32; return al(-.38+.14*u, -.05, 5.9-.3*u, 0, 2.7, 0)
        u = min(1, (t-72)/14); return al(.0, .03, 6.6-.6*u, 0, 2.35-.6*u, 0)
    filma("sobe", 108, cam_, 2, antes)
elif modo in ("racha", "tira", "estou"):
    LS = gesso(Y0, rot=caido, n=120); OB = estatua(Y0, rot=caido, m='ourob' if modo != 'estou' else 'ouro'); ordem = sorted(range(len(LS)), key=lambda i: np.linalg.norm((LS[i][3]*EB-CC)*[1, 1, .7])+(0 if LS[i][2][2] > .2 else .6)); k1, k2 = ordem[0], next(i for i in ordem[1:] if np.linalg.norm(LS[i][1]-LS[ordem[0]][1]) > .42 and LS[i][2][2] > .5); r = np.random.default_rng(4); W = {}
    for j, i in enumerate(ordem):
        o, c, n, m = LS[i]; dc = np.linalg.norm(m*EB-CC); W[i] = dict(dc=dc, v=n*r.uniform(1.6, 3.0)*[1, .5, 1]+[r.uniform(-.4, .4), r.uniform(1.2, 3.2), r.uniform(-.3, .5)], w=r.uniform(3, 8), e=r.normal(size=3), t0=dc*7+r.uniform(0, 2))
    def voa(i, t, v=None):     # t em quadros desde que soltou: lança, cai, quica uma vez e deita
        o, c, n, m = LS[i]; w = W[i]
        if t <= 0: return pose(o, t=c)
        s = t/30; v = w["v"] if v is None else np.array(v, float); G_ = 11.; ch = .07; tq = (v[1]+math.sqrt(v[1]**2+2*G_*max(.01, c[1]-ch)))/G_; s1 = min(s, tq); p = c+v*s1; p[1] = c[1]+v[1]*s1-.5*G_*s1*s1; ang = w["w"]*s1
        if s > tq: s2 = s-tq; vq = abs(v[1]-G_*tq)*.22; t2 = 2*vq/G_; q = min(s2, t2); p = p+v*[.35, 0, .35]*(q+.10*(1-math.exp(-max(0, s2-t2)*6))); p[1] = ch+vq*q-.5*G_*q*q; ang += w["w"]*.4*q; f = min(1, s2/max(t2, .1)); 
        R = rot(w["e"], ang)
        if s > tq: f = sm(s-tq, 0, max(t2, .12)+.1); alvo = R@n; ax = np.cross(alvo, [0, 1, 0]); sn = np.linalg.norm(ax); R = rot(ax, math.atan2(sn, alvo[1])*f)@R if sn > 1e-4 else R
        pose(o, R, p)
    if modo == "racha":     # 19,45 a 23,05: abre a partir do peito; câmera chega na fresta
        def antes(t):
            for i in W: o, c, n, m = LS[i]; f = sm(t, 1+W[i]["dc"]*9, 14+W[i]["dc"]*26); pose(o, rot(W[i]["e"], .035*f), c+n*(.016*f+.055*f*max(0, 1-W[i]["dc"]*1.1)*(1+t/90)))
        filma("racha", 108, lambda t: al(.34-.30*sm(t, 0, 100), .04+.03*sm(t, 0, 90), 5.4-3.5*sm(t, 2, 84)-.35*t/108, .05*sm(t, 0, 60), 1.75-.22*sm(t, 0, 70), .25*sm(t, 0, 80)), 3, antes)
    else:
        def fresta(i): o, c, n, m = LS[i]; d = W[i]["dc"]; pose(o, rot(W[i]["e"], .035), c+n*(.016+.085*max(0, 1-d*1.1)))
        if modo == "tira":      # 23,05 a 25,15: solta um pedaço (t=22) e mais um (t=46)
            def antes(t):
                for i in W: fresta(i)
                if t > 20: voa(k1, t-20, (-.9, 1.3, 2.2))
                if t > 45: voa(k2, t-45, (1.0, 1.5, 2.2))
            filma("tira", 63, lambda t: al(-.42+.16*t/63, .03, 4.3-.4*t/63, 0, 1.55, .2), 3, antes)
        else:       # 25,15 a 26,7: tudo voa; t continua a mesma conta
            def antes(t):
                voa(k1, 200, (-.9, 1.3, 2.2)); voa(k2, 200, (1.0, 1.5, 2.2))
                for i in W:
                    if i not in (k1, k2): (voa(i, t-W[i]["t0"]) if t > W[i]["t0"] else fresta(i))
            luz([0, 2.2, 3.6], (1, .75, .32), 120, tam=(2, 2), alvo=[0, 1.4, 0]); filma("estou", 48, lambda t: al(-.26+.62*sm(t, 0, 60), .04, 4.5+1.0*sm(t, 0, 16), 0, 1.7, 0), 2, antes)
elif modo == "dentro": uma("dentro", az=PI, el=.02, r=2.0, x=0, y=1.42, z=2.6)      # olhando de dentro da rachadura para fora
else:       # gira: ouro limpo, lascas no chão, meia volta
    estatua(Y0, rot=caido); r = np.random.default_rng(9)
    for i, (o, c, n, m) in enumerate(gesso(Y0, rot=caido, n=120)): a = math.atan2(c[0], c[2])+r.uniform(-.5, .5); d = r.uniform(1.75, 2.6); ax = np.cross(n, [0, 1, 0]); sn = np.linalg.norm(ax); pose(o, rot([0, 1, 0], r.uniform(0, 6))@(rot(ax, math.atan2(sn, n[1])) if sn > 1e-4 else np.eye(3)), [math.sin(a)*d*1.15, .07, math.cos(a)*d])
    luz([0, 2.4, 4.0], (1, .78, .36), 150, tam=(2, 2), alvo=[0, 1.4, 0]); arco("gira", 30, -.75, .75, .045, 5.7, 1.7)
