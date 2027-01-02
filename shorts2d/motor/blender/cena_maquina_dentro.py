# dentro da máquina: a câmera entra pela fenda e acha a gavetinha de notas de verdade. 0-90
J([cx(0, -.12, i*.34-3, 7.4, .12, .325, .01) for i in range(24)], "mogno"); J([cx(sx*3.6, 0, 0, .2, 5, 9) for sx in (-1, 1)]+[cx(0, 0, -3.6, 7.4, 5, .2), cx(0, 4.6, 0, 7.4, .2, 9)], "mogno"); J([cx(sx*3.46, .4+k*1.3, 0, .06, .12, 8, .02) for sx in (-1, 1) for k in range(4)]+[cx(0, .4+k*1.3, -3.47, 7, .12, .06, .02) for k in range(4)], "latao")
# parede da frente com a fenda (z = 3): a câmera passa por ela
J([cx(0, -.2, 3.1, 7.4, 1.5, .35, .03), cx(0, 2.0, 3.1, 7.4, 3.2, .35, .03), cx(-3.0, 1.2, 3.1, 2.4, .9, .35, .03), cx(3.0, 1.2, 3.1, 2.4, .9, .35, .03)], "mogno"); J([cx(0, 1.14, 3.34, 3.9, .16, .16, .04), cx(0, 2.02, 3.34, 3.9, .16, .16, .04), cx(-1.88, 1.14, 3.34, .16, 1.04, .16, .04), cx(1.88, 1.14, 3.34, .16, 1.04, .16, .04)], "latao")
def engr(r, n, e=.22, furo=.3):
    P = []; 
    for i in range(n*4): a = i/(n*4)*2*PI; q = r if i % 4 in (1, 2) else r*.86; P.append((math.cos(a)*q, math.sin(a)*q))
    N = len(P); V = [[x, y, e/2] for x, y in P]+[[x, y, -e/2] for x, y in P]+[[math.cos(i/(n*4)*2*PI)*r*.66, math.sin(i/(n*4)*2*PI)*r*.66, z] for z in (e/2, -e/2) for i in range(N)]; F = []
    for i in range(N): j = (i+1) % N; F += [(i, i+N, j+N, j), (i, j, j+2*N, i+2*N), (i+N, i+3*N, j+3*N, j+N), (i+2*N, j+2*N, j+3*N, i+3*N)]
    L = [(np.array(V, float), F), (lambda q: (q[0]*[1, 1, 1]-[0, 0, e*.6], q[1]))(disco([(0, .001), (0, r*.22), (e*1.2, r*.22), (e*1.2, .001)]))]+[(lambda q: (q[0]@rot([0, 0, 1], a).T, q[1]))(cx(r*.42, -r*.06, 0, r*.56, r*.12, e*.7, .01)) for a in np.linspace(0, 2*PI, 6)[:-1]]; return junta(L)
GE = [(malha("en", *engr(r, n), T_(m), liso=False), np.array(p, float), s/n*24, f) for r, n, p, m, s, f in ((1.05, 24, (-2.35, 2.2, -2.2), "latao", 1, 0), (.62, 14, (-1.02, 3.05, -2.2), "cobre", -1, .1), (.80, 18, (-2.55, 3.75, -1.7), "aco", -1, .2), (1.15, 26, (2.35, 2.4, -2.2), "latao", -1, .1), (.58, 13, (.98, 3.2, -2.2), "aco", 1, .15), (.72, 16, (2.55, 3.9, -1.6), "cobre", 1, 0), (.50, 12, (-2.95, .95, -.8), "cobre", -1, 0), (.55, 12, (2.95, 1.0, -.7), "aco", 1, .1))]
J([tubo([[p[0], p[1], -3.5], [p[0], p[1], p[2]+.3]], .07, 14) for _, p, _, _ in GE], "aco", True)
# rolos falsos em cima, mola e canos
R1 = [malha("rl", *(lambda q: (q[0][:, [1, 0, 2]]-[1.6, 0, 0], q[1]))(torno([(0, .001), (0, .17), (3.2, .17), (3.2, .001)], 32)), T_(m)) for m in ("cobre", "aco")]; J([cx(sx*1.68, 2.35, -1.2, .12, 1.1, .5, .02) for sx in (-1, 1)], "latao")
J([tubo([[sx*3.2, 0, -3.1], [sx*3.2, 1.9, -3.1], [sx*2.7, 2.3, -3.1], [sx*2.7, 4.6, -3.1]], .08, 14) for sx in (-1, 1)]+[tubo([[-1.4, 4.2, -3.2], [0, 4.35, -3.0], [1.4, 4.2, -3.2]], .06, 12)], "cobre", True)
# gaveta secreta com maços de notas, em cima de uma plataforma
J([torno([(0, .9), (.12, .9), (.14, .8), (.42, .55), (.62, .8), (.72, 1.0), (.74, .01)], 60, 0, 0, -1.2)], "nogue", True); J([torno([(.62, .84), (.68, 1.03), (.73, 1.02)], 60, 0, 0, -1.2)], "latao", True); J([cx(0, .74, -1.2, 1.55, .10, 1.0, .02), cx(0, .74, -.72, 1.6, .28, .06, .02), cx(-.80, .74, -1.2, .06, .28, 1.0, .02), cx(.80, .74, -1.2, .06, .28, 1.0, .02)], "verm")
for x, z, n in ((-.36, -1.42, 5), (.36, -1.42, 4), (-.36, -1.02, 3), (.36, -1.02, 2)):
    for k in range(n):
        q = .84+k*.135; malha("mc", *VF(cx(0, 0, 0, .66, .12, .32, .008), g.uniform(-.05, .05), x, q, z), T_("nota"), liso=False); malha("mcf", *VF(cx(0, -.004, 0, .15, .13, .335, .004), 0, x, q, z), T_("creme"), liso=False)
    for V, m in nota(w=.66): malha("mt", V[0]+[x, .84+n*.135-.012, z], V[1], T_(m))
NV = cedula(w=.80, b=.10); BR = J([tubo([[0, 0, 0], [0, .9, -.35], [0, 1.6, -.2]], .05, 12), torno([(-.05, .11), (.03, .13), (.05, .05)], 24)], "aco", True)
lz = luzm("lamp", (1, .66, .28), 20)
for x, y, z in ((-1.9, 3.6, .4), (1.9, 3.6, .4), (-3.1, 2.9, 1.2), (3.1, 2.9, 1.2)): J([torno([(y, .001), (y+.05, .09), (y+.17, .10), (y+.25, .05)], 20, x, 0, z)], lz, True); J([torno([(y+.24, .07), (y+.40, .07)], 16, x, 0, z), tubo([[x, y+.4, z], [x, 4.6, z]], .02, 6)], "latao", True); luz([x, y-.1, z], (1, .66, .32), 60, r=.12)
luz([0, 2.6, .9], (1, .86, .60), 130, tam=(.8, .8), alvo=[0, 1.0, -1.2]); luz([0, 3.6, -3.0], (.30, .62, 1), 130, tam=(3, 1), alvo=[0, 1.5, -1]); luz([0, 1.7, 5.4], (1, .88, .70), 120, tam=(3, 1), alvo=[0, 1.6, 3]); ceu(elev=.7, rot=.4, forca=.06, fsol=0)
def antes(t):
    for o, p, s, f in GE: pose(o, rot([0, 0, 1], f+s*t*.045), p)
    for o, y, s in zip(R1, (2.95, 2.58), (1, -1)): pose(o, rot([1, 0, 0], s*t*.12), [0, y, -1.2])
    u = (t-24)/46; h = 1.28+1.30*sm(t, 40, 74); k = sm(t, 40, 74); pose(BR, np.eye(3), [0, h+.06, -1.12]); [pose(o, rot([1, 0, 0], .55*k)@rot([0, 1, 0], .15*math.sin(t*.09)), [0, h, -1.02+.10*k]) for o in NV]
filma("caixa", 90, lambda t: al(.0+.30*math.sin(sm(t, 26, 90)*PI*.9), .015+.12*sm(t, 24, 50), 3.0, .0, 1.62-.30*sm(t, 22, 46)+.16*sm(t, 50, 88), 3.1-4.15*sm(t, 0, 48)+.30*sm(t, 50, 90)), 3, antes, fov=1250)
