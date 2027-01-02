# torre.py: interior da torre do relógio -> ../palco/torre.bin. Peças e luz em kit.py.
from kit import *
# ---------- arquitetura ----------
CX, CY, CR = 0., 3.05, 1.72; ZB = -4.; XP, TOPO = 7.4, 6.2; JAN = [-4.6, 4.6]
def jan(cy):
    L = [(q - .70, q + .70) for q in JAN if 1.45 < cy < 4.2]; d = (CR + .42) ** 2 - (cy - CY) ** 2
    if d > 0: L.append((CX - d ** .5, CX + d ** .5))
    return L
parede(True, ZB, -XP, XP, 1, jan, lambda x: "pedra_f" + str(int((x + 8) // 5.4)))
for s in (-1, 1): parede(False, s * XP, ZB, 5.5, -s, lambda y: [], lambda z: "pedra_" + "ed"[s > 0])
caixa("pedra", (-XP - .3, 3, 0), (.1, 7, 12), (.2, .17, .16)); caixa("pedra", (XP + .3, 3, 0), (.1, 7, 12), (.2, .17, .16))
# arco de pedra do relógio
n = 26
for i in range(n): a = (i + .5) / n * 2 * math.pi; caixa("pedra", (CX + math.cos(a) * (CR + .27), CY + math.sin(a) * (CR + .27), ZB - .18 + g(.01)), (.56, 2 * math.pi * (CR + .27) / n - .015, .62), pedra() * 1.08, r=.03, M=rot(0, 0, a + g(.01)), irr=.008, passo=.19)
for q in JAN:
    for y0, y1 in [(1.5 + i * .44, 1.5 + (i + 1) * .44) for i in range(6)]:
        for s in (-1, 1): caixa("pedra", (q + s * .60, (y0 + y1) / 2, ZB - .18), (.30, .42, .62), pedra() * 1.06, r=.03, irr=.008, passo=.19)
    caixa("pedra", (q, 1.40, ZB - .1), (1.6, .22, .80), pedra() * 1.1, r=.03, irr=.008); caixa("mad", (q, 4.24, ZB - .12), (1.75, .26, .70), (.40, .24, .14), r=.03, irr=.008)
    for x in (-.2, .2): caixa("ferro", (q + x, 2.8, ZB - .25), (.035, 2.7, .035), (.12, .10, .11), r=.008)
    for y in (2.1, 2.8, 3.5): caixa("ferro", (q, y, ZB - .25), (.95, .035, .035), (.12, .10, .11), r=.008)
# mostrador vazado: aros, raios, marcas das horas
FE = (.13, .11, .12); Z = ZB - .16
rosca("ferro", (CX, CY, Z), CR - .02, .075, FE, 72); rosca("ferro", (CX, CY, Z), CR * .70, .04, FE, 64); rosca("ferro", (CX, CY, Z), CR * .22, .05, FE, 40)
for i in range(12):
    a = i * math.pi / 6; M = rot(0, 0, a); rr = CR * .85; L = .36 if i % 3 else .44; caixa("ferro", (CX + math.cos(a) * rr, CY + math.sin(a) * rr, Z), (L, .15 if i % 3 == 0 else .085, .06), FE, r=.012, M=M); rr = CR * .46; caixa("ferro", (CX + math.cos(a) * rr, CY + math.sin(a) * rr, Z), (CR * .5, .032, .04), FE, r=.008, M=M)
for i in range(60): a = i * math.pi / 30; rr = CR * .965; caixa("ferro", (CX + math.cos(a) * rr, CY + math.sin(a) * rr, Z), (.09, .018, .04), FE, r=.004, M=rot(0, 0, a), passo=1)
# piso: tábuas largas, emendadas, com folga e prego
x = -XP
while x < XP:
    w = R0.uniform(.24, .34); kp = "mad_p" + str(int((x + 8) // 4)); z = ZB - .2 - R0.random() * 1.5
    while z < 5.6:
        L = R0.uniform(1.6, 3.0); c = tom((.66, .43, .26), .22, .03); caixa(kp, (x + w / 2, -.05 + g(.005), z + L / 2), (w - .014, .10, L - .012), c, r=.012, M=rot(g(.002), 0, g(.008)), irr=.003, passo=.24, faces="YxXzZ", veio=2)
        for zz in (z + .07, z + L - .07):
            for dx in (-.28, .28): torno("ferro", (x + w / 2 + dx * w, .002, zz), [(.0001, .006), (.008, .005), (.012, 0)], (.16, .13, .13), n=8)
        z += L
    x += w
caixa("pedra", (0, -.4, 1), (16, .1, 12), (.03, .02, .03), faces="Y")
# vigas, mãos-francesas e forro
for z in (-3.5, -1.2, 1.3, 3.8):
    caixa("mad", (0, 5.35, z), (15, .38, .32), tom(MA, .1), r=.03, irr=.012, passo=.2)
    for s in (-1, 1): caixa("mad", (s * 6.95, 2.7, z), (.34, 5.4, .34), tom(MA, .12), r=.03, irr=.012, passo=.2); caixa("mad", (s * 6.25, 4.65, z), (.22, 1.75, .22), tom(MA, .12), r=.02, M=rot(0, 0, -s * .8), irr=.008); caixa("pedra", (s * 6.95, .12, z), (.52, .26, .52), pedra(), r=.04, irr=.01)
for x in np.arange(-6.6, 7, 1.32): caixa("mad", (x, 5.66, .8), (.17, .22, 10), tom(MA, .14), r=.02, irr=.008, passo=.25)
for x in np.arange(-7.4, 7.5, .36): caixa("mad", (x, 5.84, .8), (.35, .05, 10), tom((.30, .18, .11), .2), r=.008, passo=.4, faces="yxX")
# chapa atrás da parede e do forro: tapa as frestas entre pedras e tábuas
def chapa():
    q = .1; xs = np.arange(-7.6, 7.6, q); ys = np.arange(-.4, 6.4, q); p, t = [], []
    for x in xs:
        for y in ys:
            a, b = x + q / 2, y + q / 2
            if math.hypot(a - CX, b - CY) < CR + .16 or any(abs(a - j) < .50 and 1.45 < b < 4.16 for j in JAN): continue
            k = len(p); p += [(x, y, ZB - .22), (x + q, y, ZB - .22), (x + q, y + q, ZB - .22), (x, y + q, ZB - .22)]; t += [(k, k + 1, k + 2), (k, k + 2, k + 3)]
    k = len(p); p += [(-9, 5.9, -6), (9, 5.9, -6), (9, 5.9, 7), (-9, 5.9, 7)]; t += [(k, k + 1, k + 2), (k, k + 2, k + 3)]
    p = np.array(p, float); n = np.tile([0, 0, 1.], (len(p), 1)); n[-4:] = (0, -1, 0); poe("pedra_chapa", p, n, p[:, :2], np.array((.10, .08, .09)), np.array(t))
chapa()
# trem de engrenagens: eixos e mancais presos à parede da esquerda (as rodas giram no motor)
BR = (.72, .48, .18)
for x, y, z0, z1 in [(-5.2, 2.35, -3.9, .62), (-3.38, 3.62, -3.9, -.55), (-6.35, 4.05, -3.9, -.2), (3.2, 4.35, -3.9, -1.0), (2.35, 3.55, -3.9, -1.9)]:
    torno("ferro", (x, y, (z0 + z1) / 2), [(.001, -(z1 - z0) / 2), (.07, -(z1 - z0) / 2), (.07, (z1 - z0) / 2), (.001, (z1 - z0) / 2)], (.22, .20, .22), M=rot(math.pi / 2), n=18)
for x, y, z in [(-5.2, 2.35, -1.2)]:
    caixa("mad", (x, 1.15, z), (.30, 2.3, .30), tom(MA), r=.03, irr=.01); caixa("ferro", (x, 2.35, z), (.42, .30, .36), (.20, .18, .2), r=.04)
# bancada com ferramentas, baldes, potes, livros: canto esquerdo e fundo
def banca(x, z, w=1.7):
    for i in range(3): caixa("mad", (x, .86, z - .24 + i * .24), (w, .07, .23), tom((.56, .36, .20), .12), r=.012, irr=.004)
    for a in (-1, 1):
        for b in (-1, 1): caixa("mad", (x + a * (w / 2 - .1), .42, z + b * .26), (.11, .84, .11), tom(MA), r=.012)
    caixa("mad", (x, .25, z), (w - .2, .05, .5), tom(MA), r=.01)
banca(-2.95, -3.35); banca(3.0, -3.35, 1.9)
CP = [(.70, .20, .16), (.18, .42, .46), (.82, .58, .22), (.30, .40, .24), (.46, .24, .42)]
for bx in (-2.95, 3.0):
    for i in range(7):
        x = bx - .68 + i * .225; h = R0.uniform(.14, .34); r = R0.uniform(.045, .085); torno("liso", (x, .895, -3.35 + g(.1)), [(.001, 0), (r, 0), (r * 1.1, h * .5), (r * .8, h * .85), (r * .5, h * .9), (r * .55, h), (.001, h)], tom(CP[R0.integers(5)]), n=16)
    for i in range(5): caixa("liso", (bx - .3 + g(.02), .30 + i * .06, -3.35), (.42, .055, .30), tom(CP[i]), r=.008, M=rot(0, g(.2), 0))
# prateleiras na parede com engrenagens penduradas e rolos
for x0, y in [(-2.9, 1.9), (2.95, 1.75)]:
    caixa("mad", (x0, y, ZB + .2), (1.5, .06, .36), tom(MA), r=.01)
    for i in range(6): h = R0.uniform(.15, .30); caixa("liso", (x0 - .6 + i * .11, y + .03 + h / 2, ZB + .18), (.07, h, .22), tom(CP[R0.integers(5)]), r=.008, M=rot(0, 0, g(.03)))
    torno("liso", (x0 + .45, y + .03, ZB + .2), [(.001, 0), (.11, 0), (.15, .12), (.09, .24), (.10, .28), (.001, .28)], tom(CP[2]), n=18)
# barris encostados
for x, z in [(-6.5, -2.6), (-5.85, -3.3), (5.9, -3.25), (6.55, -2.7), (1.9, -3.5), (-6.5, 2.4), (6.5, 2.9)]: barril(x, z, R0.uniform(.8, .95), R0.uniform(.27, .33))
# entulho de chão: aparas, parafusos, pedrinhas
for i in range(260):
    x, z = R0.uniform(-7, 7), R0.uniform(-3.8, 4.5); s = R0.uniform(.012, .04)
    if i % 3: caixa("mad", (x, .004 + s * .2, z), (s * 3.2, s * .35, s), tom((.74, .50, .28), .2), r=.003, M=rot(0, R0.random() * 6, 0), passo=9)
    else: caixa("pedra", (x, s * .5, z), (s * 1.4, s, s * 1.2), pedra(), r=s * .3, M=rot(0, R0.random() * 6, 0), passo=9)
# telhados e torres lá fora (silhueta da cidade)
# primeiro plano: coisas perto da câmera (passam borradas na frente)
for x, z, h in [(-5.6, 3.2, .8), (-1.9, 3.35, .55), (1.9, 3.3, .62)]: barril(x, z, h, .24 + h * .06)
for x in (-.4, 3.3): torno("liso", (x, 0, 3.3), [(.001, 0), (.15, 0), (.19, .30), (.20, .31), (.17, .31), (.14, .05), (.001, .05)], (.34, .46, .52), n=20); torno("ferro", (x, .29, 3.3), [(.19, 0), (.205, .01), (.19, .03)], (.2, .18, .2), n=20)
if __name__ == "__main__":
    L = (1, .55, .22); grava(assa((-.30, .56, -1.), (1, .66, .34), [((-2.35, 1.35, -3.1), 60, L), ((3.6, 1.35, -3.1), 60, L), ((-6.6, 2.5, 1.35), 80, L), ((6.55, 2.5, 1.35), 80, L)], [((0, 4.6, 7.5), 620, (.50, .62, 1), 7., (65, 0, 0))]), "torre")
