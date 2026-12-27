# tex_campo.py: texturas do campo ensolarado (gl4 "foto:"): grama (chão), tufo0/1 (capim, capim com flores), arv0/1 (copa larga), cipr (cipreste), pinho, cedro.
# uso: /root/bl/bin/python motor/blender/tex_campo.py grama|tufo0|tufo1|arv0|arv1|cipr|pinho|cedro   depois: tex_revela.py motor/web/tex/ <nomes>
import sys, os, math; Q = sys.argv[1]; SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tex_natureza.py")).read()
exec(SRC.split('TAM = 1024')[0].replace('sys.argv[1]', 'Q'))   # pnoise, mat, poe, malha, folha, cor_folha, rot, luz, cam
import numpy as np
def lamina(L, w, curva, n=6):  # folha de capim em pé: sobe em z, curva para +x
    V, F = [], []
    for i in range(n+1):
        u = i/n; a = curva*u; x = L*u*math.sin(a*.6); z = L*u*math.cos(a*.6); la = w*(1-u**2.2)+w*.04
        V += [(x, -la, z), (x+la*.25, 0, z), (x, la, z)]
    for i in range(n):
        for k in (0, 1): a = i*3+k; F.append([a, a+1, a+4, a+3])
    return np.array(V), F
def cor_l(V, base, L, seco=.0):
    u = (np.linalg.norm(V, axis=1)/L).clip(0, 1); r = rng.uniform(.75, 1.25); c = np.array(base)*r*(.45+.75*u)[:, None]; m = np.abs(np.arange(len(V)) % 3-1); c = c*np.where(m == 0, 1.22, 1)[:, None]; p = np.clip((u-.75)*4, 0, 1)[:, None]*seco; return c*(1-p)+np.array([.42, .36, .12])*p
VD = [(.075, .27, .018), (.10, .33, .022), (.055, .20, .016), (.16, .38, .030)]
TAM = 1024
if Q == "grama":
    TAM = 1536; S = 2.0; g = np.linspace(-S*.62, S*.62, 40); X, Y = np.meshgrid(g, g); poe(np.stack([X, Y, X*0], -1).reshape(-1, 3), [[j*40+i, j*40+i+1, j*40+41+i, j*40+40+i] for j in range(39) for i in range(39)], np.tile([.030, .075, .012], (1600, 1))); malha("terra", mat("t", rough=.9))
    den = pnoise(256, 0, 4, 1.8); den /= abs(den).max()
    for i in range(15000):
        x, y = rng.uniform(-S/2, S/2, 2); d = den[int((y/S+.5)*256) % 256, int((x/S+.5)*256) % 256]; L = rng.uniform(.05, .13)*(1+.3*d); V, F = lamina(L, rng.uniform(.0022, .0046), rng.uniform(.4, 2.2), 4); q = [.45-.2*d, .28, .17-.05*d, .10+.25*max(d, 0)]; q = np.clip(q, .02, 1); c = cor_l(V, VD[rng.choice(4, p=np.array(q)/sum(q))], L, rng.uniform(0, .35)); V = V@rot(rng.uniform(0, 6.3), rng.normal(.45, .4), 0).T+[x, y, 0]
        for dx in (-S, 0, S):
            for dy in (-S, 0, S):
                if abs(x+dx) < S*.58 and abs(y+dy) < S*.58: poe(V+[dx, dy, 0], F, c)
    malha("capim", mat("c", trans=.25, rough=.45)); luz(1.7); cam(S)
elif Q.startswith("tufo"):
    s = int(Q[4:]); flor = []
    for i in range(330 if s == 0 else 230):
        L = rng.uniform(.35, .95)*(1 if rng.random() < .5 else .7); V, F = lamina(L, rng.uniform(.007, .0125), rng.normal(0, 1.1), 9); c = cor_l(V, VD[rng.choice(4, p=[.36, .32, .18, .14])], L, rng.uniform(0, .5)); x = rng.normal(0, .20); fi = rng.uniform(-1, 1); poe(np.c_[V[:, 0]+x+V[:, 1]*math.cos(fi), -.49+V[:, 2]*(1-.35*abs(x)), V[:, 1]*math.sin(fi)+i*.0006], F, c)
    if s == 1:
        for i in range(15):
            x0 = rng.normal(0, .22); L = rng.uniform(.5, .9); cv = rng.normal(0, .5); V, F = lamina(L, .004, cv, 9); poe(np.c_[V[:, 0]+x0+V[:, 1], -.49+V[:, 2], V[:, 1]*0+.25], F, cor_l(V, VD[1], L)); p = V[-2]; cx, cy = p[0]+x0, -.49+p[2]; t = i % 3; n = [9, 5, 12][t]; R = [.036, .046, .030][t]; col = [(.95, .95, .92), (.85, .055, .03), (.95, .62, .03)][t]
            for k in range(n):
                a = k/n*6.283+.3; W = [.011, .026, .008][t]; P = [(0, 0), (R*.55, -W), (R, -W*.55), (R*1.06, 0), (R, W*.55), (R*.55, W)]; tl = rng.uniform(.6, .9); poe([(cx+(u*math.cos(a)-v*math.sin(a)), cy+(u*math.sin(a)+v*math.cos(a))*tl, .30+.004*k+u*.3) for u, v in P], [list(range(6))], np.tile(np.array(col)*rng.uniform(.8, 1.05), (6, 1)))
            P = [(cx, cy, .335)]+[(cx+.011*math.cos(b), cy+.009*math.sin(b), .33) for b in np.linspace(0, 6.283, 11)]; poe(P, [[0, k, k+1] for k in range(1, 11)], np.tile([(.8, .5, .03), (.03, .02, .02), (.45, .22, .02)][t], (12, 1)))
    malha("tufo", mat("t", trans=.3, rough=.4)); luz(1.6); cam(1.0); sc.render.film_transparent = True
else:  # árvores em 1 unidade de altura; massas de folhas (elipsoides) + tronco e galhos
    G, FT, cor, tr = [], 1, None, []
    if Q in ("arv0", "arv1"):
        s = int(Q[3]); rs = np.random.default_rng(7+s*5); tr = [((0, -.49, 0), (.01, -.16, 0), .030)]; cor = [(.060, .19, .018), (.085, .25, .022), (.045, .14, .016), (.14, .31, .03)]; FT = .017
        for i in range(30): a = rs.uniform(0, 6.283); e = rs.uniform(-.25, 1.4); r = rs.uniform(.6, 1); c = (math.cos(a)*math.cos(e)*.30*r, .10+math.sin(e)*.24*r, math.sin(a)*math.cos(e)*.26*r); G.append((c, rs.uniform(.085, .135))); tr.append(((.01, -.18, 0), c, .008))
    elif Q == "cipr":
        cor = [(.028, .095, .020), (.040, .13, .024), (.020, .070, .018), (.06, .16, .03)]; FT = .012; tr = [((0, -.49, 0), (0, .3, 0), .012)]
        for i in range(46): u = i/45; r = .088*math.sin(math.pi*min(1, u*.93+.07)**.8)**.7; a = i*2.4; G.append(((math.cos(a)*r*.5, -.43+u*.88, math.sin(a)*r*.5), max(.018, r*.72)))
    elif Q == "pinho":
        cor = [(.035, .13, .030), (.055, .18, .034), (.028, .095, .026), (.09, .23, .04)]; FT = .021; P = [(0, -.49), (.035, -.32), (-.02, -.14), (.05, .04), (.02, .20), (.05, .33)]; tr = [((*P[i], 0), (*P[i+1], 0), .024-.0035*i) for i in range(5)]
        for (x, y, w) in [(-.20, -.10, .16), (.24, -.02, .17), (-.15, .10, .15), (.20, .19, .15), (-.06, .27, .15), (.08, .39, .12), (.02, -.02, .10)]:
            tr.append(((P[2][0], y-.05, 0), (x, y, 0), .010))
            for k in range(9): t = (k/8-.5)*2; G.append(((x+t*w*.72, y+.018*(1-t*t), rng.uniform(-.06, .06)), (.048*(1-.4*t*t), .030, .05)))
    else:  # cedro (sugi)
        cor = [(.030, .12, .024), (.045, .16, .028), (.022, .085, .020), (.075, .20, .032)]; FT = .021; tr = [((0, -.49, 0), (0, .42, 0), .017)]
        for i in range(74): u = i/73; r = .205*(1-u)**.8+.012; a = i*2.4; R = r*rng.uniform(.62, .95); G.append(((math.cos(a)*R, -.36+u*.84-.02*(1-u), math.sin(a)*R), (.055*(1-u*.62), .034*(1-u*.5), .055*(1-u*.62))))
    for a, b, r in tr:
        a, b = np.array(a, float), np.array(b, float); V = []; ns = 8; d = b-a; d /= np.linalg.norm(d); p = np.cross(d, [0, 0, 1.]); p /= np.linalg.norm(p); q = np.cross(d, p)
        for j in range(7):
            u = j/6; c = a+(b-a)*u+p*math.sin(u*7+r*900)*r*.5; w = r*(1-.45*u); V += [c+(p*math.cos(6.283*k/ns)+q*math.sin(6.283*k/ns))*w for k in range(ns)]
        poe(V, [[j*ns+k, j*ns+(k+1) % ns, (j+1)*ns+(k+1) % ns, (j+1)*ns+k] for j in range(6) for k in range(ns)], np.array([.16, .105, .06])*rng.uniform(.7, 1.2, (len(V), 1)))
    malha("tronco", mat("tr", rough=.8)); nf = {"cipr": 420, "pinho": 330, "cedro": 420}.get(Q, 620)
    for c, r in G:
        r = np.array(r if isinstance(r, tuple) else (r, r*.82, r)); c = np.array(c); base = rng.uniform(.8, 1.2)
        for i in range(nf):
            v = rng.normal(size=3); v /= np.linalg.norm(v); p = c+v*r*rng.uniform(.55, 1.05); L = FT*rng.uniform(.7, 1.35); w = L*(.10 if Q in ("pinho",) else .22 if Q in ("cedro", "cipr") else .36); up = v+rng.normal(0, .45, 3)+(np.array([0, .8, 0]) if Q == "pinho" else np.array([0, .9, 0]) if Q == "cipr" else np.array([0, -.5, 0]) if Q == "cedro" else 0); up /= np.linalg.norm(up); sd = np.cross(up, rng.normal(size=3)); sd /= np.linalg.norm(sd); q = [p-up*L*.5, p+sd*w, p+up*L*.6, p-sd*w]; k = base*rng.uniform(.7, 1.3)*(.72+.42*(v[1]*.5+.5)); poe(q, [[0, 1, 2, 3]], np.tile(np.array(cor[rng.choice(4, p=[.38, .30, .20, .12])])*k, (4, 1)))
    malha("folhas", mat("f", trans=.2, rough=.5)); luz(1.9); cam(1.0); sc.render.film_transparent = True
exec("sc.render.resolution_x"+SRC.split("sc.render.resolution_x")[1])
