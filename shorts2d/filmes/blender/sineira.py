# sineira.py: sala do sino, aberta dos quatro lados -> ../palco/sineira.bin. Chão em y=0, sino pendurado no centro (boca em y=1.75).
from kit import *
A = 3.3; VO = 1.55; YI = 2.75
xp = -A
while xp < A:
    w = R0.uniform(.24, .34); z = -A - R0.random()
    while z < A: L = R0.uniform(1.5, 2.8); caixa("mad_p1", (xp + w / 2, -.05 + g(.005), z + L / 2), (w - .014, .10, L - .012), tom((.62, .42, .27), .2, .03), r=.012, M=rot(g(.002), 0, g(.008)), irr=.003, passo=.24, faces="YxXzZ", veio=2); z += L
    xp += w
caixa("pedra", (0, -.5, 0), (7.6, .7, 7.6), (.3, .25, .25), r=.03)
def lado(M, fr):
    for s in (-1, 1): caixa("pedra", tuple(M @ np.array((s * (VO + .12 + (A + .2 - VO) / 2), 2.25, -A - .2))), (A + .2 - VO, 4.5, .22), (.16, .12, .13), M=M, passo=.4)
    if fr: caixa("pedra", tuple(M @ np.array((0, .38, -A - .2))), (2 * VO + .2, .76, .20), (.16, .12, .13), M=M, passo=.4)
    def px(c, d, cor, a=0, **k): caixa("pedra", tuple(M @ np.array(c, float)), d, cor, M=M @ rot(0, 0, a), **k)
    for s in (-1, 1): # pilares de pedra
        y = 0.; i = 0
        while y < 4.5:
            h = R0.choice([.30, .36, .42]); x = VO; 
            while x < A + .25: w = R0.uniform(.42, .7); w = min(w, A + .3 - x); px((s * (x + w / 2), y + h / 2, -A - .2 + g(.015)), (w - .02, h - .02, .62), pedra(), r=.035, irr=.011, passo=.17) if w > .08 and not (y > YI and x < VO * max(0, 1 - ((y - YI) / VO) ** 2) ** .5) else None; x += w
            y += h; i += 1
    n = 13
    for i in range(n): a = math.pi * (i + .5) / n; px((math.cos(a) * (VO + .17), YI + math.sin(a) * (VO + .17), -A - .15), (.40, math.pi * (VO + .17) / n - .014, .74), pedra() * 1.12, a, r=.03, irr=.008, passo=.16)
    if fr:
        x = -VO
        while x < VO: w = min(R0.uniform(.4, .6), VO - x + .05); px((x + w / 2, .36, -A - .2), (w - .014, .70, .42), pedra(), r=.03, irr=.01, passo=.18); px((x + w / 2, .76, -A - .2), (w - .008, .12, .60), pedra() * 1.14, r=.03, irr=.006, passo=.18); x += w
for k, fr in [(0, 1), (1, 1), (3, 1)]: lado(rot(0, k * math.pi / 2, 0), fr)
# madeirame do sino e telhado
for z in (-.95, .95): caixa("mad", (0, 4.05, z), (7, .34, .30), tom(MA, .1), r=.03, irr=.012, passo=.2)
for x in (-2.9, 2.9):
    for z in (-.95, .95): caixa("mad", (x, 2.0, z), (.28, 4.0, .28), tom(MA, .1), r=.03, irr=.01); caixa("mad", (x * .84, 3.45, z), (.18, 1.3, .18), tom(MA, .1), r=.02, M=rot(0, 0, (1 if x < 0 else -1) * -.8))
for i in range(4):
    M = rot(0, i * math.pi / 2, 0)
    for x in np.arange(-3.4, 3.5, .36): L = 4.6 * (1 - abs(x) / 3.9) + .3; caixa("mad", tuple(M @ np.array((x, 4.55 + L * .36, -3.6 + L * .36))), (.372, .05, L), tom((.34, .22, .15), .2), r=.01, M=M @ rot(-.78, 0, 0), passo=.5)
    caixa("mad", tuple(M @ np.array((0, 4.5, -3.3))), (7.2, .28, .26), tom(MA), r=.03, irr=.01, passo=.25)
barril(-2.6, -2.5, .8, .28); barril(2.55, -2.55, .62, .25)
for i in range(5): rosca("mad", (2.1, .05, 2.2), .0, .0, MA, 3, 3) if 0 else None
for i in range(4): M = rot(math.pi / 2); P = [(.26 + .03 * math.cos(t), .03 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 9)]; torno("mad", (-2.35 + g(.01), .03 + i * .058, 1.5), P, (.80, .60, .38), n=28)
if __name__ == "__main__": grava(assa((-1., .42, -.55), (1, .62, .32), [((2.75, 2.6, -.95), 26, (1, .55, .22))], ceu=(.52, .46, .9), kceu=2.0, ks=12), "sineira")
