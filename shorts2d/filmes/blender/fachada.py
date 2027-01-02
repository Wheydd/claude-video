# fachada.py: o relógio visto DE FORA, a 60 m do chão -> ../palco/fachada.bin. Parede em z=0 virada para a câmera; centro do relógio (0, 3.55).
from kit import *
CX, CY, CR = 0., 3.55, 1.75; WX = 4.75; JX, JW, J0, J1 = 3.05, .42, 1.25, 3.15; BASE, ALTO = -6.5, 7.0; FE = (.16, .13, .15)
def corta(cy):
    L = [(JX - JW - .22, JX + JW + .22)] if J0 - .1 < cy < J1 + .5 else []; d = (CR + .42) ** 2 - (cy - CY) ** 2
    if d > 0: L.append((CX - d ** .5, CX + d ** .5))
    return L
parede(True, 0., -WX, WX, 1, corta, lambda x: "pedra_f" + str(int((x + 4) // 4)), ALTO, BASE)
for s in (-1, 1): parede(False, s * WX, -6., 0., s, lambda y: [], lambda z: "pedra_" + "ed"[s > 0], ALTO, BASE)
p = np.array([(-WX, BASE, -.3), (WX, BASE, -.3), (WX, ALTO, -.3), (-WX, ALTO, -.3)], float)
for a, b, c, d in [(-WX, -2.25, BASE, ALTO), (2.25, JX - JW - .1, BASE, ALTO), (JX + JW + .1, WX, BASE, ALTO), (-2.3, 2.3, BASE, CY - 2.0), (-2.3, 2.3, CY + 2.0, ALTO), (2.2, WX, BASE, J0 - .1), (2.2, WX, J1 + .35, ALTO)]: q = np.array([(a, c, -.3), (b, c, -.3), (b, d, -.3), (a, d, -.3)], float); poe("pedra_chapa", q, np.tile([0, 0, 1.], (4, 1)), q[:, :2], np.array((.12, .09, .10)), np.array([(0, 1, 2), (0, 2, 3)]))
for s in (-1, 1): # cunhais: pedra grande na quina
    y = BASE; i = 0
    while y < ALTO - .1: w = .72 if i % 2 else .46; caixa("pedra", (s * (WX - w / 2 + .05), y + .24, -.16), (w, .46, .52), pedra() * 1.12, r=.035, irr=.010, passo=.18); y += .48; i += 1
n = 28
for r0, e, z in [(CR + .24, .44, .10), (CR + .52, .14, .14)]:
    for i in range(n): a = (i + .5) / n * 2 * math.pi; caixa("pedra", (CX + math.cos(a) * r0, CY + math.sin(a) * r0, z - .2), (e, 2 * math.pi * r0 / n - .014, .5), pedra() * (1.12 if e > .2 else .92), r=.03, M=rot(0, 0, a), irr=.008, passo=.15)
# mostrador: vidro leitoso em gomos, aros, marcas
for i in range(12):
    for r0, r1 in [(.30, .74), (.76, 1.20), (1.22, CR - .02)]: a = (i + .5) * math.pi / 6; r = (r0 + r1) / 2; caixa("vidro", (CX + math.cos(a) * r, CY + math.sin(a) * r, -.10), (r1 - r0, 2 * r * math.tan(math.pi / 12) + .06, .03), tom((.98, .88, .66), .07, .02), r=.008, M=rot(0, 0, a), passo=.12, faces="ZxXyY")
torno("vidro", (CX, CY, -.12), [(.32, 0), (.32, .03), (.001, .03)], (.98, .88, .66), M=rot(math.pi / 2), n=40)
rosca("ouro", (CX, CY, -.02), CR - .01, .085, (.90, .58, .20), 84, 12); rosca("ferro", (CX, CY, -.06), 1.21, .030, FE, 72); rosca("ferro", (CX, CY, -.06), .75, .026, FE, 56); rosca("ferro", (CX, CY, -.06), .30, .035, FE, 40)
for i in range(12): a = i * math.pi / 6; M = rot(0, 0, a); caixa("ferro", (CX + math.cos(a) * .98, CY + math.sin(a) * .98, -.07), (1.42, .030, .04), FE, r=.008, M=M); caixa("ferro", (CX + math.cos(a) * 1.45, CY + math.sin(a) * 1.45, -.045), (.34 if i % 3 == 0 else .28, .17 if i % 3 == 0 else .10, .06), FE, r=.014, M=M)
for i in range(60): a = i * math.pi / 30; caixa("ferro", (CX + math.cos(a) * 1.66, CY + math.sin(a) * 1.66, -.06), (.07, .022, .04), FE, r=.004, M=rot(0, 0, a), passo=1)
# cornija, mísulas, faixa
for y, d, h in [(5.98, .46, .24), (6.24, .66, .20), (.62, .30, .18)]:
    x = -WX - .2
    while x < WX + .2: w = R0.uniform(.55, .85); caixa("pedra", (x + w / 2, y, d / 2 - .1), (w - .012, h, d), pedra() * 1.1, r=.03, irr=.008, passo=.18); x += w
for x in np.arange(-4.2, 4.3, .7): caixa("pedra", (x, 5.68, .10), (.22, .40, .36), pedra() * 1.06, r=.04, irr=.008)
# janela: moldura, parapeito (beiral), folhas abertas, escuro lá dentro
for s in (-1, 1):
    for i in range(5): caixa("pedra", (JX + s * (JW + .12), J0 + .19 + i * .38, -.02), (.25, .37, .46), pedra() * 1.14, r=.03, irr=.008)
    if s > 0: caixa("mad", (JX + s * (JW + .46), (J0 + J1) / 2, .25), (.42, 1.84, .055), (.20, .42, .40), r=.012, M=rot(0, .25, 0)); [caixa("mad", (JX + s * (JW + .42), y, .295), (.38, .10, .04), (.15, .32, .32), r=.01, M=rot(0, .25, 0)) for y in (1.55, 2.85)]
for i in range(7): a = math.pi * (i + .5) / 7; caixa("pedra", (JX + math.cos(a) * (JW + .12), J1 + math.sin(a) * (JW + .02), -.02), (.25, .25, .46), pedra() * 1.14, r=.03, M=rot(0, 0, a), irr=.006)
caixa("mad", (JX, 2.3, -.9), (1.2, 2.8, .05), (.10, .07, .07)); caixa("mad", (JX, J0 - .02, -.45), (.9, .05, .9), MA)
for i, x in enumerate((2.38, 2.97, 3.60)): caixa("pedra", (x, J0 - .10, .20), (.60, .20, .78), pedra() * 1.16, r=.035, irr=.010, passo=.14); caixa("pedra", (x, J0 - .38, .10), (.20, .40, .36), pedra(), r=.04)
# lanternas de ferro e vasos
for x in (-2.75,): caixa("ferro", (x, 3.9, .22), (.04, .04, .6), FE, r=.008); caixa("ferro", (x, 4.1, .08), (.03, .44, .03), FE, r=.008)
for x, c in [(3.62, (.72, .34, .20))]: torno("liso", (x, J0, .30), [(.001, 0), (.10, 0), (.14, .20), (.155, .21), (.155, .25), (.12, .25), (.11, .2), (.001, .2)], c, n=20)
for i in range(70): a, r = R0.random() * 6.3, R0.random() ** .5 * .17; caixa("liso", (3.62 + math.cos(a) * r, J0 + .26 + R0.random() * .26, .30 + math.sin(a) * r), (.09, .018, .05), tom([(.28, .48, .22), (.36, .56, .24), (.86, .30, .34)][i % 7 == 0 and 2 or i % 2], .15), r=.006, M=rot(R0.random() * 2, R0.random() * 6, R0.random() * 2), passo=9)
# hera: sobe pela quina esquerda
for i in range(900):
    t = R0.random() ** 1.5; x = -WX + .1 + abs(g(.55)) * (1 - t * .6); y = BASE + t * 9.5 + math.sin(x * 3) * .4; caixa("liso", (x, y, .05 + R0.random() * .09), (R0.uniform(.08, .15), R0.uniform(.08, .14), .012), tom([(.20, .40, .22), (.30, .50, .22), (.52, .46, .18), (.66, .32, .20)][min(3, int(R0.random() ** 1.6 * 4))], .2), r=.004, M=rot(g(.4), g(.4), R0.random() * 6), passo=9, faces="ZzxXyY")
if __name__ == "__main__": grava(assa((-.72, .52, .80), (1, .70, .40), [((-2.75, 3.66, .55), 30, (1, .55, .22))], ceu=(.52, .44, .86), kceu=1.15, ks=11), "fachada")
