# o exército chegando: colina ao pôr do sol vermelho, cidade antiga ao longe, fumaça e bandeiras
xs, zs = esp(-160, 160, 280, 0, 2.4), esp(-160, 160, 280, 0, 2.4); alt = lambda x, z: .10*fbm(x*.4, z*.4, 4)+(1.2*np.exp(-((x+13)/8)**2)+1.5*np.exp(-((x-15)/9)**2))*np.exp(-((z+8)/14)**2)-.8*np.clip((-z-14)/30, 0, 1); V, F = grade(xs, zs, alt); malha("ch", V, F, T_("terra"))
for x, z, e, m in ((-9, -58, 3.4, "ouro"), (6, -64, 4.2, "ouro"), (19, -56, 2.8, "tijolo"), (-24, -60, 3.0, "tijolo"), (33, -66, 3.4, "ouro"), (-38, -62, 3.0, "ouro")): chedi(x, z, e, m, -1.5)
for x, z, a in ((-2, -56, .1), (-16, -52, .3), (13, -52, -.3), (27, -52, -.4)): templo(x, z, a, 1.9, -1.5)
malha("murl", *junta([cx(i*4, -1.5, -46, 3.9, 3.4, 1.2, .05) for i in range(-16, 17)]+[cx(i*4+q, 1.9, -46, .9, .7, 1.2, .05) for i in range(-16, 17) for q in (-1.2, .8)]), T_("tijolo"), liso=False)
PM = moldes_palma()
for i in range(18): x = (-1 if i % 2 else 1)*(7+i*1.6); z = -4-i*1.9; palma(PM, x, z, 6+i % 4, i, float(alt(np.array(x), np.array(z))), 1.3)
def onde(): x, z = g.normal()*7, -abs(g.normal())*9+3.5; return (None, None) if abs(x) < 1.0 else (x, z)
capins(420, onde, 1.3); pano = mat("pano", ((0, (.34, .012, .02)), (1, (.62, .05, .04))), bump=.1, rug=(.7, .9))
for i, (x, z, h) in enumerate(((-2.9, -5, 4.2), (3.1, -6, 4.6), (-5.0, -10, 4.6), (5.4, -11, 5), (-1.6, -14, 4.8), (2.0, -17, 5))):
    malha("ms", *tubo([[x, 0, z], [x, h, z]], .045, 8), T_("mad")); U, Vv = np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 1, 12)); P = np.stack([x+U*1.5, h-.1-Vv*(1.5*(1-U*.55))-.10*U, z+.16*np.sin(U*7+i)*U], -1).reshape(-1, 3); k = np.arange(11*26).reshape(11, 26)[:, :-1].ravel(); malha("bd", P, np.stack([k, k+1, k+27, k+26], -1), pano, idx=3)
ceu(elev=.10, rot=2.95, forca=.95, nuv=.70, topo=(.12, .06, .14), base=(1.0, .26, .06), nc=(.95, .24, .10), sol=(1, .36, .12), fsol=4.0, tam=.03, escn=1.5); luz([-4, 5, 6], (1, .55, .34), 700, tam=(4, 4), alvo=[0, 1, -2]); luz([5, 4, 5], (.4, .4, 1), 240, tam=(4, 4), alvo=[0, 1, -2]); uma("campo", **al(0, .03, 6.4, 0, 1.75, -1.5))
