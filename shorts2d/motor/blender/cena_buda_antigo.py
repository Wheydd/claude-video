# séculos antes: terraço do templo antigo ao pôr do sol, a estátua sendo coberta de gesso de baixo para cima (t = 0..60)
malha("piso", *junta([cx(i*.9+(j % 2)*.45, -.12, j*.9, .885, .12, .885, .012) for i in range(-9, 10) for j in range(-8, 6)]), T_("pedra"), liso=False); xs, zs = esp(-120, 120, 160, 0, 2.6), esp(-120, 120, 160, 0, 2.6); V, F = grade(xs, zs, lambda x, z: -1.2-.4*fbm(x*.1, z*.1, 3)); malha("ch", V, F, T_("grama"))
for x in (-3.4, 3.4):
    for z in (-3.2, 0.2): malha("cl", *junta([cx(x, 0, z, .95, .5, .95, .04), torno([(.5, .42), (.62, .42), (.66, .34), (4.2, .30), (4.3, .42), (4.7, .50), (4.72, .1)], 28, x, 0, z)]), T_("tijolo")); malha("clo", *junta([torno([(h, .36), (h+.10, .37), (h+.2, .36)], 28, x, 0, z) for h in (1.0, 3.8, 4.4)]), T_("ouro"))
for q in range(-6, 7):
    if abs(q) > 0 or True: malha("bal", *junta([cx(q*1.3, 0, -5.0, 1.26, .72, .30, .03), cx(q*1.3, .72, -5.0, 1.3, .10, .42, .03)]), T_("tijolo"), liso=False)
chedi(-7, -14, 1.7, "tijolo", -1); chedi(7.5, -17, 2.0, "tijolo", -1); chedi(0, -30, 2.4, "ouro", -1); templo(-16, -26, .6, 1.5, -1); templo(17, -28, -.6, 1.4, -1); PM = moldes_palma()
for i, (x, z) in enumerate(((-9, -8), (9.5, -9), (-13, -14), (13.5, -13), (-4, -21), (4.5, -23), (-20, -15), (21, -17))): palma(PM, x, z, 7+i % 3, i, -1, 1.35)
malha("plt", *junta([cx(0, 0, 0, 3.1, .22, 2.3, .04), cx(0, .22, 0, 2.8, .20, 2.0, .04)]), T_("pedra"), liso=False); Yb = .42; estatua(Yb)
# baldes de gesso, escadas, tochas
for x, z, e in ((1.95, 1.25, 1), (-1.95, 1.45, .85), (2.4, .7, .8)): malha("bd", *torno([(0, .20*e), (.02, .22*e), (.36*e, .28*e), (.38*e, .30*e), (.36*e, .26*e), (.30*e, .25*e)], 24, x, 0, z), T_("mad")); malha("bdg", *torno([(.31*e, .25*e), (.335*e, .12*e), (.34*e, .001)], 24, x, 0, z), T_("cal"))
malha("esc", *junta([tubo([[s*.24-2.15, 0, .95], [s*.20-1.15, 3.3, -.35]], .035, 8) for s in (-1, 1)]+[tubo([[-2.15+k*.105-.24, k*.34+.2, .95-k*.135], [-2.15+k*.105+.24, k*.34+.2, .95-k*.135]], .024, 6) for k in range(9)]), T_("bambu")); fogo = mat("fogo", ((0, (1, .5, .12)), (1, (1, .75, .35))), bump=0, emis=(1, .42, .10), forca=22)
for x in (-2.7, 2.7): malha("tc", *tubo([[x, 0, -1.7], [x, 2.1, -1.7]], .05, 10), T_("mad")); malha("tcb", *torno([(2.05, .06), (2.2, .20), (2.32, .22), (2.25, .16)], 20, x, 0, -1.7), T_("ferro")); malha("fg", *torno([(2.2, .10), (2.35, .15), (2.55, .10), (2.8, .02)], 14, x, 0, -1.7), fogo); luz([x*.93, 2.6, -1.3], (1, .46, .14), 120, r=.15)
ceu(elev=.13, rot=2.5, forca=.75, nuv=.55, topo=(.10, .09, .24), base=(1.0, .40, .13), nc=(1.0, .40, .24), sol=(1, .46, .20), fsol=3.6, tam=.02, escn=1.6); luz([-3, 4.2, 5.5], (1, .72, .46), 420, tam=(3, 3), alvo=[0, 1.5, 0]); luz([5, 3, 4], (.45, .5, 1), 120, tam=(3, 3), alvo=[0, 1.5, 0])
LS = gesso(Yb, n=120); alt = [c[1]+.25*math.sin(i*2.4) for i, (o, c, n, m) in enumerate(LS)]; mn, mx = min(alt), max(alt)
def antes(t):
    for (o, c, n, m), h in zip(LS, alt): a = 2+(h-mn)/(mx-mn)*46; f = sm(t, a, a+7); o.hide_render = bool(f <= 0); pose(o, t=c+n*(.30*(1-f)-.012*f)); s = max(.02, f); o.scale = (s, s, s)
filma("antigo", 126, lambda t: al(-.30+.60*t/126, .03, 5.9-.3*t/126, 0, 1.75, 0), 4, lambda t: antes(t*60/118))
