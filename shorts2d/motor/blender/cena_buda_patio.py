# pátio do templo: telheiro de zinco com a estátua de gesso esquecida
xs, zs = esp(-120, 120, 260, 0, 2.6), esp(-120, 120, 260, 0, 2.6); V, F = grade(xs, zs, lambda x, z: .035*fbm(x*.5, z*.5, 4)*np.clip(np.hypot(x, z)/3, .15, 1)); malha("chao", V, F, T_("terra"))
# telheiro
for x in (-1.75, 1.75):
    for z in (-1.35, 1.35): h = 3.85 if z < 0 else 3.45; malha("poste", *tubo([[x, 0, z], [x+.03, h*.5, z], [x, h, z]], .075, 12), T_("mad"))
malha("trave", *junta([tubo([[-2.1, 3.45, 1.35], [2.1, 3.42, 1.35]], .06, 10), tubo([[-2.1, 3.85, -1.35], [2.1, 3.83, -1.35]], .06, 10)]+[tubo([[x, 3.96, -1.8], [x, 3.36, 1.85]], .045, 8) for x in (-1.75, 0, 1.75)]), T_("mad"))
for i in range(6):
    n = 90; X, Z = np.meshgrid(np.linspace(-.46, .46, n), np.linspace(-2.05, 2.1, 30)); Y = .022*np.sin(X*2*PI/.076)+.02*np.sin(Z*2+i)*(1 if i % 2 else -.4); P = np.stack([X+(-2.05+i*.82), 3.70-Z*.155+Y+.012*i % .03, Z+g.uniform(-.08, .08)], -1).reshape(-1, 3); k = np.arange(29*n).reshape(29, n)[:, :-1].ravel(); malha("zn", P, np.stack([k, k+n, k+n+1, k+1], -1), T_("zinco"))
L = [(lambda q: (q[0]+[0, 0, 0], q[1]))(cx(-1.32+(i+.5*(j % 2))*.33, j*.098, zz, .31, .088, .16, .006)) for j in range(4) for i in range(9 if j % 2 == 0 else 8) for zz in np.arange(-.88, .95, .176)]; malha("plinto", *junta(L), T_("tijolo"), liso=False); malha("arg", *cx(0, 0, 0, 2.85, .385, 1.86), T_("pedra"), liso=False)
if "ouro" in sys.argv: estatua(.385); luz([0, 3.0, 2.6], (1, .72, .28), 160, tam=(1.5, 1.5), alvo=[0, 1.6, 0])
else: inteira(.385)
# tralhas do canto esquecido
jarro(-2.35, 1.0, 1.05); jarro(-2.75, .25, .8); caixote(2.35, .55, .62, .3); caixote(2.45, .60, .46, -.2, y=.62); caixote(2.55, -.45, .7, .1); malha("vara", *junta([tubo([[1.72, 0, 1.62], [1.60, 2.2, 1.42]], .022, 8), tubo([[-1.95, 0, 1.55], [-1.74, 1.7, 1.42]], .018, 8)]), T_("bambu")); V, F = torno([(.0, .05), (.10, .11), (.42, .20), (.44, .02)], 20); malha("vass", V*[1, 1, .35]+[-1.97, 0, 1.56], F, T_("corda")); malha("tel", *junta([VF(cx(0, 0, 0, .28, .02, .34), g.uniform(-.2, .2), 2.2+g.uniform(-.03, .03), i*.024, -1.35) for i in range(16)]), T_("telha"), liso=False)
# templo, chedis, muro, plantas
templo(-6.5, -17, .45, 1.15); templo(17, -13, -.75, .95); chedi(5.8, -15.5, 1.25); chedi(-17, -8, .9, "cal"); chedi(12.5, -22, 1.0)
for q in range(-9, 10):
    x = q*3.6
    if abs(x-1.0) > 3: malha("mur", *junta([cx(x, 0, -9.2, 3.55, 1.0, .28, .02), cx(x, 1.0, -9.2, 3.6, .12, .42, .03)]), T_("cal"), liso=False); malha("mrp", *junta([cx(x-1.8, 0, -9.2, .42, 1.45, .42, .03)]), T_("cal"), liso=False); malha("mrl", *torno([(1.45, .24), (1.55, .26), (1.62, .12), (1.80, .15), (2.0, .02)], 16, x-1.8, 0, -9.2), T_("ouro"))
PM = moldes_palma()
for i, (x, z, h, e) in enumerate(((-5.2, -4.6, 6.2, 1.15), (5.8, -5.4, 7.2, 1.25), (-9.5, -7.5, 8, 1.3), (9.8, -7.8, 7.4, 1.2), (-13, -13, 9, 1.4), (13, -4, 8, 1.3), (2.2, -24, 10, 1.5), (-24, -18, 10, 1.6), (23, -20, 10, 1.6), (-12, 3, 8, 1.3), (14, 5, 8, 1.3), (-1, -30, 11, 1.7))): palma(PM, x, z, h, i, e=e)
for i, (x, z, h) in enumerate(((-3.6, -2.6, 2.6), (3.9, -2.9, 2.9), (-4.6, -1.2, 2.1), (7.4, -3.6, 2.8), (-7.6, -5.0, 2.8), (4.9, -1.2, 2.2))): bananeira(x, z, h, i)
for i, (x, z, e) in enumerate(((-6.4, -8.6, 1.3), (4.8, -8.4, 1.2), (8.2, -8.5, 1.5), (-11, -8.6, 1.4), (-3.2, -8.7, 1.0), (6.3, -1.6, .8), (-6.2, -.6, .8))): arbusto(x, z, e, i)
def onde():
    x, z = g.normal()*6, g.normal()*5-2; return (None, None) if (abs(x) < 2.3 and abs(z) < 2.0) or (z > .5 and abs(x) < 3.2) else (x, z)
capins(420, onde)
ceu(elev=.80, rot=-.75, forca=.80, nuv=.42, topo=(.045, .20, .62), base=(.55, .74, .92), sol=(1, .88, .66), fsol=6.2, tam=.012, escn=1.9)
if "ouro" in sys.argv: arco("patioo", 26, -.56, .56, .075, 6.2, 1.75, fstop=3.2)
else: arco("patio", 51, -.56, .56, .075, 6.2, 1.75, fstop=3.2)
