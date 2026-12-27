# salão de hotel de luxo, art déco: verde-petróleo e ouro. salao = arco em volta da mesa; copia = a caixa trabalhando de perto (107 quadros)
Y = .74; [J([VF(cx((i-9)*.72, -.05, (j-9)*.72, .705, .05, .705, .006), PI/4) for i in range(19) for j in range(19) if (i+j) % 2 == k], m, coat=None) if False else malha("ps", *junta([VF(cx((i-9)*.72, -.05, (j-9)*.72, .705, .05, .705, .006), PI/4) for i in range(19) for j in range(19) if (i+j) % 2 == k]), m, liso=False) for k, m in enumerate((mat("mc", ((0, (.50, .42, .32)), (.6, (.74, .66, .54)), (1, (.86, .80, .70))), esc=1.4, bump=0, rug=(.05, .12), coat=.8), mat("mp", ((0, (.012, .014, .016)), (.7, (.035, .04, .042)), (1, (.20, .20, .19))), esc=1.8, bump=0, rug=(.05, .12), coat=.8)))]; malha("sb", *cx(0, -.2, 0, 30, .13, 30), T_("nogue")); malha("tapete", *torno([(0, 2.5), (.02, 2.52), (.03, 2.45), (.03, .01)], 90), T_("verm")); J([torno([(.028, r), (.034, r+.03), (.028, r+.06)], 90) for r in (2.28, 2.10)], "latao", True)
ZP = -3.3; J([cx(0, 0, ZP, 16, 6, .2), cx(-5.2, 0, 1, .2, 6, 12), cx(5.2, 0, 1, .2, 6, 12)], "verde"); J([cx(i*1.05, .16, ZP+.12, .92, .84, .05, .02) for i in range(-6, 7)]+[cx(0, 0, ZP+.13, 14, .16, .08, .01), cx(0, 1.08, ZP+.14, 14, .08, .10, .01)], "mogno")
# leque art déco dourado na parede e frisos
for x0 in (-3.15, 0, 3.15):
    J([tubo([[x0+math.sin(a)*.32, 2.55+math.cos(a)*.32, ZP+.12], [x0+math.sin(a)*1.25, 2.55+math.cos(a)*1.25, ZP+.12]], .018, 8) for a in np.linspace(-1.45, 1.45, 11)]+[tubo([[x0+math.sin(a)*r, 2.55+math.cos(a)*r, ZP+.12] for a in np.linspace(-1.5, 1.5, 40)], .022, 8) for r in (.32, .8, 1.25)], "latao", True); J([VF(disco([(0, .24), (.05, .2), (.06, .001)]), 0, x0, 2.55, ZP+.1)], luzm("arand", (1, .66, .30), 5), True); luz([x0, 2.6, ZP+.55], (1, .66, .32), 26, r=.12)
for x in (-1.6, 1.6, -4.7, 4.7): J([cx(x, 0, ZP+.16, .34, 6, .22, .02)], "mogno"); J([cx(x+q, 1.3, ZP+.28, .03, 4, .03) for q in (-.1, 0, .1)]+[cx(x, 1.16, ZP+.18, .42, .10, .30, .02), cx(x, .2, ZP+.18, .42, .08, .30, .02)], "latao")
J([cx(0, 4.6, ZP+.2, 14, .12, .3, .02), cx(0, 4.9, ZP+.24, 14, .06, .36, .02)], "latao"); malha("teto", *cx(0, 5.6, 0, 16, .1, 14), T_("creme")); poltrona(-3.3, -1.9, .7); poltrona(3.3, -1.9, -.7); vaso(-2.35, -2.75, 1.15); vaso(2.35, -2.75, 1.15); J([torno([(0, .22), (.03, .24), (.05, .04), (.62, .035), (.64, .30), (.67, .30)], 32, sx*4.2, 0, -2.4) for sx in (-1, 1)], "nogue", True); abajur(-4.2, .67, -2.4, 26, .9); abajur(4.2, .67, -2.4, 26, .9); lustre(0, 3.7, -1.2, 130)
mesa(Y); B1, B2, PB = maquina(Y)
luz([-3.2, 4.4, 4.4], (1, .84, .62), 330, tam=(1.8, 1.8), alvo=[0, .9, 0]); luz([3.8, 3.0, 3.2], (.42, .66, 1), 150, tam=(2, 2), alvo=[0, .9, 0]); luz([1.5, 3.6, -2.4], (1, .70, .36), 120, tam=(1, 1), alvo=[0, 1.2, 0]); ceu(elev=.7, rot=.4, forca=.18, fsol=0)
if modo == "salao":
    pose(B1, np.eye(3), PB); pose(B2, np.eye(3), PB)
    for i in range(1, 7, 2):
        R = rot([0, 1, 0], g.uniform(-.7, .7)); P = [-.72+g.uniform(-.1, .1), Y+.004+i*.004, .44+g.uniform(-.03, .03)]
        for o in cedula(w=.26, b=g.uniform(0, .05)): pose(o, R, P)
    arco("salao", 47, -.52, .52, .07, 4.9, 1.28)
else:       # copia: 0-38 a nota entra; 38-70 o botão gira; 70-107 saem duas
    E1, S1, S2 = cedula(w=.32, b=.10), cedula(w=.32, b=.12), cedula(w=.32, b=.05)
    def antes(t):
        vib = .004*math.sin(t*2.9)*sm(t, 38, 44)*(1-sm(t, 72, 78)); u = sm(t, 4, 34); z = BD/2+.42-.62*u
        for o in E1: pose(o, rot([0, 1, 0], PI/2)@rot([1, 0, 0], 0), [-.36, Y+.312+.05*(1-u), z]); o.hide_render = bool(z < BD/2-.15)
        a = -2*PI*1.5*sm(t, 40, 68); pose(B1, rot([0, 0, 1], a), PB); pose(B2, rot([0, 0, 1], a), PB)
        for o, d0, lado in ((S1, 0, -.10), (S2, 5, .13)): v = sm(t, 70+d0, 90+d0); [(pose(q, rot([0, 1, 0], PI/2+lado*4.2*sm(t, 78+d0, 96+d0)*.62)@rot([0, 0, 1], .10*v), [.36+lado*.95*sm(t, 78+d0, 96+d0), Y+.312-.05*v+(.012 if d0 else 0), BD/2-.14+.36*v]), setattr(q, "hide_render", bool(t < 70+d0))) for q in o]
    def cam_(t): u, v = sm(t, 34, 48), sm(t, 66, 80); return al(-.42+.42*u+.36*v, .20-.03*u+.10*v, 2.15-.30*u+.10*v, -.26*(1-u)+.26*v, 1.16, .30)
    filma("copia", 108, cam_, 3, antes)
