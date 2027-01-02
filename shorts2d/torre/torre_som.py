"""Trilha e efeitos de "O homem que vendeu a Torre Eiffel" (versão 2: 50 s, sem voz, em loop).
Tudo original e sintetizado aqui (numpy/scipy), sem amostras.   Uso: python3 torre_som.py [saida.wav]
Ajuste de sincronia: edite só a lista CUES (quadros globais, 30 fps)."""
import sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve

FPS, SR, TOTAL = 30, 48000, 1500
OUT = "/root/canal/web3/torre2/mix.wav"
FX_GAIN, MUS_GAIN, LUFS = 1.0, 1.0, -15.0     # volume geral de efeitos, de música e alvo do arquivo

# ------------------------------------------------------------------ EFEITOS
# (quadro inicial, efeito, volume (0.1 discreto, 0.5 presente, 1+ marcante), pan -1 esq..+1 dir, duração em quadros [opcional])
TECLAS = [("APRENDIZ DE", 1326, 1346), ("VENDEDOR", 1354, 1370)]     # texto, primeira e última tecla
CARRO = (1348, 1353)       # retorno do carro da máquina
CUES = [
    # A1/A2 torre e placa
    (0,    "vento",        0.19,  0.0, 170),
    (4,    "rangido",      0.34,  0.25, 26),
    (44,   "rangido",      0.22,  0.15, 24),
    (88,   "rangido",      0.14,  0.1,  22),
    (144,  "tecido",       0.25,  0.1,  12),   # ajeita o chapéu
    # A3 café
    (168,  "salao",        0.10,  0.0, 134),   # café ao longe
    (170,  "jornal",       0.44, -0.15, 20),
    (196,  "xicara",       0.13,  0.5),
    (210,  "jornal",       0.68,  0.0,  26),   # jornal desce
    (260,  "ideia",        0.20,  0.1),
    # B1 carimbo
    (304,  "papel",        0.48, -0.2,  14),
    (338,  "carimbo",      1.26,  0.05),
    (366,  "papel",        0.48,  0.2,  14),
    # B2 salão
    (386,  "salao",        0.25,  0.0, 134),
    (414,  "xicara",       0.14, -0.5),
    (464,  "tecido",       0.18,  0.0,  16),   # inclina-se, segredo
    # B3 brilho no olho
    (560,  "brilho",       0.20,  0.0,  80),
    (606,  "sopro",        0.22,  0.0,  34),   # cresce até encher a tela
    # C1 aperto de mão e envelope
    (655,  "aperto",       0.84,  0.0),
    (692,  "tecido",       0.18,  0.0,  18),   # câmera desce
    (729,  "envelope",     0.80,  0.1,  20),
    (768,  "papel",        0.20, -0.1,   7),   # folheia as notas
    (775,  "papel",        0.20,  0.0,   7),
    (783,  "papel",        0.20,  0.1,   7),
    (790,  "papel",        0.22,  0.0,   8),
    (809,  "placa",        0.22,  0.05),        # mala fecha
    (884,  "papel_molhado",0.22,  0.0,  14),   # dedos apertam o contrato
    # C2 trem
    (757,  "trem",         0.40,  0.0,  96),
    (768,  "apito_trem",   0.13, -0.45, 38),
    # C3 chuva
    (844,  "chuva",        0.30,  0.0, 146),
    (918,  "papel_molhado",0.36,  0.1,  22),   # esconde o contrato
    # D1 jornais e placa de volta
    (998,  "jornal",       0.56, -0.1,  18),
    (1032, "jornal",       0.44,  0.15, 16),
    (1050, "corrente",     0.34,  0.1,  20),
    (1068, "placa",        0.84,  0.05),
    # D2 fuga
    (1097, "passos",       0.30,  0.6,  34),   # policiais, ao longe
    (1110, "apito_policia",0.16,  0.65),
    (1138, "passos_leves", 0.54, -0.2,  38),   # ele sai
    (1142, "apito_policia",0.11,  0.75),
    # D3 mar e farol
    (1166, "mar",          0.34,  0.0, 128),
    (1176, "farol",        0.20, -0.4,  56),
    (1212, "sopro",        0.10,  0.3,  30),   # facho passa
    # D4 certidão (as teclas são geradas por TECLAS e CARRO)
    (1284, "tom_de_sala",  0.035, 0.0, 152),   # fio de ar: o silêncio não é zero digital
    (1372, "sininho",      0.26,  0.3),
    # D5 torre acesa
    (1426, "vento",        0.19,  0.0,  74),
    (1436, "corrente",     0.22,  0.2,  22),
    (1452, "rangido",      0.29,  0.2,  26),
    (1488, "rangido",      0.17,  0.2,  22),
    # TRANSIÇÕES (a emenda da imagem cai no pico do som)
    (160,  "varre_papel",  0.42,  0.0,  16),   # emenda 168
    (292,  "mergulho",     0.40,  0.0,  14),   # emenda 300
    (382,  "avanco",       0.42,  0.0,  16),   # emenda 390
    (632,  "dourado",      0.26,  0.0,  16),   # emenda 640
    (754,  "tunel",        0.62,  0.0,  16),   # emenda 760
    (842,  "vapor",        0.30,  0.0,  16),   # emenda 850
    (975,  "ao_ceu",       0.34,  0.0,  20),   # emenda 985
    (1088, "placa_camera", 0.46,  0.0,  14),   # emenda 1095
    (1164, "facho",        0.30,  0.0,  14),   # emenda 1170
    (1282, "luar_papel",   0.30,  0.0,  16),   # emenda 1290
]
VOL_TECLAS = .5
CADENCIA = (1378, 1386)    # os dois acordes secos (E7, Am) depois da digitação

# ------------------------------------------------------------------ BASE
N = TOTAL * SR // FPS
TAIL = 4 * SR              # cauda que é somada ao começo (loop)
rng = np.random.default_rng(1925)
T = lambda d: np.arange(int(d * SR)) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
nz = lambda n: rng.standard_normal(int(n))
nrm = lambda x: x / (np.max(np.abs(x)) + 1e-9)


def flt(x, lo=None, hi=None, o=2):
    if lo and hi: s = butter(o, [lo, hi], "band", fs=SR, output="sos")
    elif lo: s = butter(o, lo, "high", fs=SR, output="sos")
    else: s = butter(o, hi, "low", fs=SR, output="sos")
    return sosfilt(s, x, axis=0)


def edge(x, a=.004, r=.02):
    """rampas cosseno nas pontas: nada começa nem termina com degrau"""
    n = len(x); a, r = min(int(a * SR), n // 2), min(int(r * SR), n // 2)
    e = np.ones(n)
    e[:a] = .5 - .5 * np.cos(np.pi * np.arange(a) / a)
    e[n - r:] = .5 + .5 * np.cos(np.pi * (np.arange(r) + 1) / r)
    return (x.T * e).T


def put(buf, x, t, g=1.0, pan=0.0):
    s = max(0, int(round(t * SR))); x = x[:len(buf) - s]
    if x.ndim == 1:
        a = (pan + 1) * np.pi / 4
        x = np.stack([x * np.cos(a), x * np.sin(a)], 1) * 1.19
    else:
        x = x * np.array([min(1, 1 - pan), min(1, 1 + pan)])
    buf[s:s + len(x)] += x * g


def reverb(x, sec, lo=250, hi=7000, seed=1, pre=.012, prim=0.0):
    """cauda de ruído decaindo (agudos morrem antes) + primeiras reflexões da mesma sala"""
    r = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; z = r.standard_normal((n, 2))
    ir = flt(z, hi=2200, o=1) * np.exp(-6.9 * t / sec)[:, None] * 1.3 + flt(z, lo=2200, o=1) * np.exp(-6.9 * t / (sec * .6))[:, None]
    ir = flt(flt(ir, lo=lo), hi=hi, o=1) * np.minimum(1, t / .006)[:, None]
    ir = np.concatenate([np.zeros((int(pre * SR), 2)), ir]); ir /= np.sqrt((ir ** 2).sum(0))
    if prim:
        for ms, g, pn in ((7.1, .5, .2), (11.3, .42, .85), (17.9, .34, .35), (23.7, .28, .7), (31.3, .2, .1), (41.9, .15, .9)):
            k = int(ms / 1000 * SR); ir[k:k + 3] += prim * g / 1.7 * np.array([1 - pn, pn])     # 3 amostras: parede macia
        ir /= np.sqrt((ir ** 2).sum(0))
    return fftconvolve(x, ir, axes=0)[:len(x)]


# ------------------------------------------------------------------ INSTRUMENTOS
def acordeao(m, d, v=1.0):
    """dois bancos de palhetas levemente desafinados; o fole comanda volume, brilho e um fio de afinação"""
    d += .07; t = T(d); u = t / d; f = hz(m); out = np.zeros((len(t), 2))
    pico = rng.uniform(.3, .55)                                                   # onde o fole aperta mais nesta nota
    arco = np.where(u < pico, .5 - .5 * np.cos(np.pi * u / pico), .5 + .5 * np.cos(np.pi * (u - pico) / (1 - pico)))
    fole = 1 - (.16 + .2 * min(1, d)) * (1 - arco) + .018 * np.sin(2 * np.pi * rng.uniform(3, 4.2) * t + rng.uniform(0, 6))
    fole = fole * (1 - .35 * np.exp(-t / .05)); br = np.clip(fole * (.75 + .25 * v), 0, 1.1)
    amps = (1, .78, .60, .52, .40, .31, .25, .20, .15, .12, .10, .08, .06, .05)
    desaf = 1.35 / f * 1200 / np.log(2) if f < 400 else 5.8 + 400 / f              # batimento de ~1,5 a 4 Hz, nunca azedo
    for c, lados in ((-desaf / 2, (.92, .55)), (desaf / 2, (.55, .92))):
        w = 2 * np.pi * np.cumsum(f * 2 ** ((c - 5 * np.exp(-t / .035) - 2.5 * (1 - fole)) / 1200)) / SR; y = np.zeros(len(t))
        for h, a in enumerate(amps, 1):
            if f * h < 10000:
                y += a * rng.uniform(.88, 1.12) / (1 + (f * h / 3500) ** 2) * br ** (.35 * (h - 1) ** .7) * np.sin(h * w + rng.uniform(-.7, .7)) * np.minimum(1, t / (.012 + .004 * h))
        out += y[:, None] * lados
    ar = flt(nz(len(t)), 1800, 6500) * .010 * fole; tec = flt(nz(len(t)), 700, 2400) * np.exp(-t / .006) * .05   # ar e botão
    return edge(out * fole[:, None] + (ar + tec)[:, None], rng.uniform(.034, .05), .085) * v * .145


def clarinete(m, d, v=1.0):
    d += .035; t = T(d); u = t / d; f = hz(m)
    vib = np.clip((t - .32) / .4, 0, 1) ** 1.5 * np.sin(2 * np.pi * rng.uniform(4.7, 5.3) * t)        # vibrato entra tarde
    cents = 7 * vib - 16 * np.exp(-t / .022) + 1.5 * flt(nz(len(t)), hi=3) * 60
    w = 2 * np.pi * np.cumsum(f * 2 ** (cents / 1200)) / SR; x = np.zeros(len(t))
    din = (.80 + .20 * np.sin(np.pi * u ** .8)) * (1 + .035 * vib); par = np.clip((m - 60) / 20, .1, 1)   # agudo ganha pares
    for h, a in ((1, 1), (2, .13 * par), (3, .44), (4, .13 * par), (5, .22), (6, .09 * par), (7, .13), (8, .06 * par), (9, .08), (11, .05), (13, .03)):
        if f * h < 10000: x += a / (1 + (f * h / 3300) ** 2) * din ** (.6 * h) * np.sin(h * w + rng.uniform(0, 6.28)) * np.minimum(1, t / (.014 + .007 * h))
    n = nz(len(t)); sopro = flt(n, 1200, 7000) * (.016 + .05 * np.exp(-t / .03)) * (.7 + .3 * din) + flt(n, 350, 900) * .010
    return edge(x * din + sopro, .018, .05) * v * .24


def baixo(m, d=.9, v=1.0):
    """contrabaixo pinçado: corda em duas polarizações, caixa de madeira e dedo"""
    t = T(max(d, .3)); f = hz(m); g = f * (1 + .010 * v * np.exp(-t / .03)); w = 2 * np.pi * np.cumsum(g) / SR; x = np.zeros(len(t))
    for h, a in enumerate((1, .85, .62, .42, .30, .2, .14, .09, .06), 1):
        caixa = 1 + .7 * np.exp(-((f * h - 105) / 32) ** 2) + .55 * np.exp(-((f * h - 215) / 50) ** 2) + .3 * np.exp(-((f * h - 420) / 110) ** 2)
        k = 1.9 + 1.7 * h; x += a * caixa * np.abs(np.sin(np.pi * h * .27)) ** .5 * np.sin(h * w + .4 * h) * (.65 * np.exp(-t * k * 1.5) + .35 * np.exp(-t * k * .55))
    n = nz(len(t)); x += flt(n, 85, 240) * np.exp(-t / .035) * 1.1 + flt(n, 500, 2600) * np.exp(-t / .007) * .30         # corpo e dedo
    return edge(x, .004, .10) * v * .27


def piano(m, d, v=1.0):
    t = T(d + .25); f = hz(m); x = np.zeros(len(t)); br = .55 + .45 * v
    for h in range(1, 15):
        fh = f * h * np.sqrt(1 + .0004 * h * h)
        if fh > 9000: break
        a = br ** h / h ** .7 * (1 - .5 * (h % 7 == 0)); k = (.7 + (m - 40) * .025) * (1 + .22 * h)
        dec = .7 * np.exp(-t * k * 2.2) + .3 * np.exp(-t * k * .6)
        for c in (-.0004, .0005): x += .5 * a * np.sin(2 * np.pi * fh * (1 + c) * t + h) * dec
    x += flt(nz(len(t)), 250, 1800) * np.exp(-t / .012) * .07
    return edge(x, .002, .22) * v * .24


def guitarra(notas, d=.13, v=1.0):
    """'la pompe': acorde curto e abafado"""
    n = int((d + .12) * SR); x = np.zeros(n + int(.05 * SR))
    for i, m in enumerate(notas):
        t = np.arange(n) / SR; f = hz(m)
        y = sum(np.sin(2 * np.pi * f * h * t + .35 * h * h) * np.sin(np.pi * h * .19) / h * np.exp(-t * (5 + 2.2 * h)) for h in range(1, 13))
        y = edge(y * np.where(t < d, 1, np.exp(-(t - d) / .02)), .002, .02); s = int(.007 * i * SR); x[s:s + n] += y
    return x * v * .17


def celesta(m, d=1.1, v=1.0):
    t = T(d); f = hz(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.2) + .22 * min(1, (900 / f) ** 2) * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 9) + .1 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t * 5)
    return edge(x, .003, .2) * v * .22


def cordas(m, d, v=1.0, a=.5, r=.7):
    t = T(d + r); f = hz(m); out = np.zeros((len(t), 2))
    for k in range(6):
        det = (k - 2.5) * 3.2 / 1200 * (1 + .1 * rng.uniform(-1, 1)); vb = .0022 * np.sin(2 * np.pi * (4.6 + .25 * k) * t + k)
        w = 2 * np.pi * np.cumsum(f * 2 ** det * (1 + vb)) / SR + k * 1.7
        y = sum(np.sin(h * w) / h / (1 + (f * h / 1700) ** 2) for h in range(1, 12) if f * h < 7000)
        out[:, 0] += y * (1 - k / 7); out[:, 1] += y * (1 - (5 - k) / 7)
    return edge(out, a, r) * v * .05


def pizz(m, v=1.0):
    t = T(.4); f = hz(m)
    return edge(sum(np.sin(2 * np.pi * f * h * t) / h ** 1.1 * np.exp(-t * (9 + 4 * h)) for h in range(1, 9)), .002, .08) * v * .28


def vassoura(v=1.0, toque=False):
    if toque:
        t = T(.16); x = flt(nz(len(t)), 1800, 7500) * np.exp(-t / .028) + flt(nz(len(t)), 180, 420) * np.exp(-t / .03) * .7
        return edge(x + .5 * flt(x, lo=5000), .003, .03) * v * rng.uniform(.15, .19)
    t = T(.34); return edge(flt(nz(len(t)), 2400, 9500) * np.sin(np.pi * t / .34) ** 1.6, .01, .03) * v * .075


def prato(v=1.0):
    t = T(.6); x = flt(nz(len(t)), 5200, 11000) * np.exp(-t / .09)
    x += sum(np.sin(2 * np.pi * f * t + f) for f in (3710, 4390, 5230, 6170)) * np.exp(-t / .13) * .1
    return edge(x, .002, .1) * v * .055


# ------------------------------------------------------------------ PARTITURA (valsa, lá menor)
AC = {  # baixo, quinta do baixo, acorde
    "Am": (45, 40, (57, 60, 64)), "E7": (40, 47, (56, 59, 62, 64)), "Dm": (38, 45, (57, 62, 65)), "B7": (47, 42, (57, 59, 63, 66)),
    "F": (41, 36, (57, 60, 65)), "G": (43, 38, (55, 59, 62)), "A": (45, 40, (57, 61, 64)), "A7": (45, 40, (55, 61, 64)),
    "Bb": (46, 41, (58, 62, 65)), "Gm": (43, 38, (55, 58, 62)), "F#o": (42, 45, (57, 60, 64)), "Am/G#": (44, 40, (56, 59, 64)), "Am/G": (43, 40, (57, 60, 64)),
}


def musica():
    B = np.zeros((N + TAIL, 2)); R = np.zeros((N + TAIL, 2)); H = np.zeros((N + TAIL, 2))   # seco, sala, salão grande
    F = lambda q: q / FPS
    sw = lambda b: b + (.08 if abs(b % 1 - .5) < .01 else 0)      # suingue leve

    def nota(x, t, g=1, pan=0, sala=1.0, salao=0.0, puxa=0.0, solto=.005):
        """puxa: atraso (+) ou adianto (-) próprio do músico; solto: variação humana, em segundos"""
        t = max(0, t + puxa + np.clip(rng.normal(0, solto), -.013, .013)); g = g * (1 + np.clip(rng.normal(0, .045), -.1, .1)); put(B, x, t, g, pan)
        if sala: put(R, x, t, g * sala, pan)
        if salao: put(H, x, t, g * salao, pan)

    def base(t, bt, ac, v=1.0, pompe=1.0, esc=1.0, anda=False, tec=0.0):
        bx, qt, ch = AC[ac]
        nota(baixo(bx, bt * 1.6, v), t, .95, 0, .4, puxa=-.004, solto=.003)
        if anda: nota(baixo(qt, bt * .8, v * .7), t + 2 * bt, .9, 0, .4)
        for k in (1, 2):
            if pompe: nota(guitarra(ch, bt * rng.uniform(.25, .31), pompe * v * (1 if k == 1 else .85)), t + k * bt, 1, -.35, .7, puxa=.002)
            if tec: [nota(piano(m, bt * .3, tec * v * .55), t + k * bt, .8, .3) for m in ch]
            if esc: nota(vassoura(esc * v, True), t + k * bt, 1 if k == 1 else .8, .25, .5)
        if esc:
            nota(vassoura(esc * v), t + .05 * bt, 1, .15, .5)
            nota(prato(esc * v), t, .8, .4, .5); nota(prato(esc * v), t + sw(2.5) * bt, .55, .4, .5)

    def mel(inst, t, bt, notas, v=1.0, pan=0.0, leg=.95, **k):
        alto = max(m for _, _, m in notas)                 # a frase cresce até a nota mais alta
        for b, d, m in notas:
            f = v * (1.03 - .012 * min(8, alto - m)) * (1.03 if b == 0 else 1) * rng.uniform(.96, 1.03)
            nota(inst(m, d * bt * leg * rng.uniform(.96, 1.01), f), t + sw(b) * bt, 1, pan, puxa=.008 if inst is clarinete else .003, **k)

    def compassos(q0, q1, n):
        L = F(q1 - q0) / n; return [F(q0) + i * L for i in range(n)], L / 3

    # 1. curioso (0-300): 8 compassos
    t, b = compassos(0, 300, 8)
    for i, a in enumerate(("Am", "Am", "E7", "E7", "Dm", "Am", "B7", "E7")):
        base(t[i], b, a, .95, pompe=.9, esc=.75 if i > 0 else .45, anda=i % 2 == 1, tec=.5 if i >= 4 else 0)
    tema = [[(0, .5, 69), (.5, .5, 72), (1, 1.8, 76)], [(0, .5, 77), (.5, .5, 76), (1, 1.8, 72)],
            [(0, .5, 68), (.5, .5, 71), (1, 1.8, 74)], [(0, .5, 76), (.5, .5, 74), (1, 1.7, 71)]]
    for i, m in enumerate(tema): mel(acordeao, t[i], b, m, .92, .08)
    for b0, d, m in tema[0]: nota(celesta(m + 12, 1.0, .35), t[0] + sw(b0) * b, 1, .3)
    resp = [[(0, 1.4, 77), (1.5, .5, 76), (2, .9, 74)], [(0, 1.4, 72), (1.5, .5, 71), (2, .9, 69)],
            [(0, .5, 63), (.5, .5, 66), (1, 1, 69), (2, .9, 72)], [(0, 1.3, 71), (2, .4, 68), (2.5, .4, 64)]]
    for i, m in enumerate(resp): mel(clarinete, t[4 + i], b, m, .85, -.12)
    for i, m in ((4, 65), (5, 64), (6, 63), (7, 62)): nota(acordeao(m, 2.8 * b, .38), t[i], 1, .25)
    # 2. astuto (300-520): 6 compassos, na ponta dos pés
    t, b = compassos(300, 520, 6)
    for i, a in enumerate(("Am", "Am/G#", "Am/G", "F#o", "F", "E7")):
        base(t[i], b, a, .95, pompe=.7 if i != 5 else .45, esc=.7 if i < 4 else .4, anda=True, tec=.3 if i in (2, 3) else 0)
    riff = [[(.5, .4, 64), (1, .4, 69), (1.5, .4, 72), (2, .4, 71), (2.5, .4, 69)], [(.5, .4, 64), (1, .4, 68), (1.5, .4, 71), (2, .7, 64)],
            [(.5, .4, 64), (1, .4, 67), (1.5, .4, 72), (2, .4, 71), (2.5, .4, 67)], [(0, .4, 66), (.5, .4, 69), (1, 1.4, 72)],
            [(0, .9, 74), (1, .4, 69), (1.5, .4, 65), (2, .8, 62)], [(0, .4, 64), (.5, .4, 68), (1, .4, 71), (1.5, 1.3, 74)]]
    for i, m in enumerate(riff):
        mel(clarinete, t[i], b, [(x, d, p - 12 if i in (0, 1) else p) for x, d, p in m], .8, -.1, .72)
        if i in (2, 3, 4): [nota(pizz(p + 12, .4), t[i] + sw(x) * b, 1, .3) for x, d, p in m]
    for i, m in ((2, 60), (3, 60), (4, 57), (5, 56)): nota(acordeao(m, 2.7 * b, .3), t[i], 1, .25)
    # 3. mágico e crescente (520-640): 3 compassos largos
    t, b = compassos(520, 640, 3)
    arp = ((65, 69, 72, 76, 81, 84), (67, 71, 74, 79, 83, 86), (69, 73, 76, 81, 85, 88))
    for i, a in enumerate(("F", "G", "A")):
        g = (.55, .78, 1.0)[i]; bx, _, ch = AC[a]
        nota(baixo(bx, 3 * b, .8 * g), t[i], 1); nota(baixo(bx, 1.2 * b, .5 * g), t[i] + 2 * b, 1)
        for m in (bx, *ch, ch[1] + 12): nota(cordas(m, 3 * b - .15, .85 * g, .5 if i == 0 else .28, .45), t[i], 1, 0, .5, .6)
        for k in range(12): nota(celesta(arp[i][k % 6] + (12 if k >= 6 and i < 2 else 0), 1.3, .5 * g), t[i] + k * b / 4, .75, .5 * np.sin(k), .3, .7)
        for m in ch: nota(piano(m, 2.6 * b, .4 * g), t[i], 1, -.2, .5, .4)
    for i, m in enumerate(([(0, 1, 72), (1, 1, 76), (2, 1, 81)], [(0, 1.5, 83), (1.5, .5, 81), (2, 1, 79)], [(0, 1, 81), (1, 1.9, 85)])):
        mel(acordeao, t[i], b, m, (.55, .68, .74)[i], .05, .98, salao=.4)
    # 4a. astuto, ré menor (640-760)
    t, b = compassos(640, 760, 3)
    for i, a in enumerate(("Dm", "Bb", "A7")): base(t[i], b, a, .95, pompe=.75, esc=.7, anda=True)
    for i, m in enumerate(([(0, .45, 62), (.5, .45, 65), (1, 1.5, 69)], [(0, .45, 70), (.5, .45, 69), (1, 1, 65), (2, .4, 64), (2.5, .4, 65)], [(0, .45, 64), (.5, .45, 67), (1, .9, 73), (2, .9, 69)])):
        mel(clarinete, t[i], b, m, .85, -.1, .85); mel(acordeao, t[i], b, [(1, .3, m[2][2] - 8 if i else 65), (2, .3, 64 if i == 2 else 62)], .45, .25)
    # 4b. trem (760-850): compassos de 1 s, roda de trem na vassourinha
    t, b = compassos(760, 850, 3)
    for i, a in enumerate(("Dm", "Gm", "E7")):
        v = (.95, .9, .65)[i]; base(t[i], b, a, v, pompe=.8, esc=0, tec=.3)
        for k in range(6 if i < 2 else 4): nota(baixo(AC[a][0] + (12 if k % 2 else 0), .3, .4 * v), t[i] + k * b / 2, 1)
        for k in range(12 if i < 2 else 8): nota(vassoura(.6 * v * (1, .4, .65, .4)[k % 4], True), t[i] + k * b / 4, 1, .2)
    for i, m in enumerate(([(0, .5, 74), (.5, .5, 77), (1, 1, 81), (2, .9, 77)], [(0, .5, 82), (.5, .5, 81), (1, 1, 79), (2, .9, 74)], [(0, 2.7, 76)])):
        mel(acordeao, t[i], b, m, (.8, .78, .5)[i], .1)
    # 5. triste (850-985): piano, um fio de cordas
    t, b = compassos(850, 985, 3)
    for i, (lh, ml) in enumerate((((45, 52, 60), [(0, .5, 69), (.5, .5, 72), (1, 2, 76)]), ((41, 48, 57), [(0, .5, 77), (.5, .5, 76), (1, 2, 72)]),
                                  ((38, 45, 53), [(0, 1, 74), (1, 1, 72), (2, 1, 71)]))):
        for k, m in enumerate(lh if i < 2 else (38, 53, 40)): nota(piano(m, (3 - k) * b if i < 2 else (1.9, 1, 1)[k] * b, .52), t[i] + k * b, 1, -.15, .5, .45)
        if i == 2: nota(piano(56, b, .3), t[i] + 2 * b, 1, -.1, .5, .45)
        for x, d, m in ml: nota(piano(m, d * b + .3, .8 if i == 0 else .72), t[i] + x * b + .012, 1, .12, .5, .5)
    for i, ms in enumerate(((57, 64), (57, 65), (57, 62))): [nota(cordas(m, 3 * b - .1, .26, .5, .5), t[i], 1, 0, 0, .7) for m in ms]
    # 6. malandro de volta (985-1095)
    t, b = compassos(985, 1095, 3)
    for i, a in enumerate(("Am", "Dm", "E7")): base(t[i], b, a, 1, pompe=.95, esc=.85, anda=True, tec=.5)
    for i, m in enumerate((tema[0], [(0, .5, 77), (.5, .5, 76), (1, 1, 74), (2, .9, 69)], [(0, .5, 71), (.5, .5, 74), (1, .5, 76), (2, .4, 80), (2.5, .4, 76)])):
        mel(clarinete, t[i], b, m, .8, -.12, .85); mel(acordeao, t[i], b, [(x, d, p - 12) for x, d, p in m] if i != 1 else m, .7, .12, .85)
    # 7. perseguição leve (1095-1170)
    t, b = compassos(1095, 1170, 3)
    for i, (a, m) in enumerate((("Am", (69, 71, 72, 74, 76, 77)), ("Dm", (76, 75, 76, 77, 74, 69)), ("E7", (71, 72, 74, 71, 68, 64)))):
        base(t[i], b, a, .9, pompe=.7, esc=.6)
        for k, p in enumerate(m):
            v = 1 - .12 * i; nota(clarinete(p, b * .36, .7 * v), t[i] + k * b / 2, 1, -.1); nota(pizz(p, .7 * v), t[i] + k * b / 2, 1, .25)
    # 8. sombrio (1170-1290): 3 compassos; no terceiro, o tema volta de longe na celesta (a torre de giz)
    t, b = compassos(1170, 1290, 3)
    for i, ms in enumerate(((33, 45, 52, 60), (33, 45, 53, 58), (45, 52, 57))):
        for m in ms: nota(cordas(m, 3 * b - (.1 if i < 2 else .75), (.80, .68, .46)[i], (.35, .35, .3)[i], (.5, .5, .75)[i]), t[i], 1, 0, .3, .6)
        if i < 2: nota(piano(33, 3 * b, .5), t[i], 1, -.1, .3, .6)
        nota(piano(45, (3 if i < 2 else 1.8) * b, (.4, .4, .3)[i]), t[i], 1, .1, .3, .6)
    mel(clarinete, t[0], b, [(.5, .5, 57), (1, 1.9, 64)], .55, -.1, 1, salao=.6); mel(clarinete, t[1], b, [(0, 1, 65), (1, 1.7, 62)], .45, -.1, 1, salao=.6)
    for x, m, v in ((0, 81, .34), (.55, 84, .38), (1.15, 88, .42)): nota(celesta(m, 1.2, v), t[2] + x * b, 1, .15, .4, .8)
    # 9. quase silêncio (1290-1430): só a cadência seca da piada
    for q, a, v in ((CADENCIA[0], "E7", .52), (CADENCIA[1], "Am", .64)):
        bx, _, ch = AC[a]; s = F(q)
        nota(baixo(bx, .35, v), s, 1, 0, .2, solto=0); nota(guitarra(ch, .09, v), s, 1, -.25, .25, solto=0)
        for m in (*ch, ch[-1] + (8 if a == "Am" else 7) - 3): nota(pizz(m, .4 * v), s, 1, .2, .25, solto=0)
        nota(clarinete(68 if a == "E7" else 69, .08, .55 * v), s, 1, .05, .25, solto=0)
    # 10. tema final (1430-1500): F, E7 -> resolve no lá menor do quadro 0
    t, b = compassos(1430, 1500, 2)
    for i, a in enumerate(("F", "E7")):
        base(t[i], b, a, .98, pompe=.95, esc=.75, anda=i == 1, tec=.45)
        for m in AC[a][2][:3]: nota(cordas(m, 3 * b - .32, .38, .25, .30), t[i], 1, 0, .4, .3)
    fim = ([(0, .5, 72), (.5, .5, 77), (1, 1.8, 81)], [(0, 1, 80), (1, 1, 76), (2, .5, 74), (2.5, .34, 71)])
    for i, m in enumerate(fim):
        mel(acordeao, t[i], b, m, .9, .08); [nota(celesta(p + 12, 1, .28), t[i] + sw(x) * b, 1, .3) for x, d, p in m]

    B += flt(B, lo=2600, o=1) * .30 + flt(flt(B, lo=5000, o=1), hi=11000, o=1) * .75      # ar entre 4 e 10 kHz
    out = B + reverb(R, .75, seed=3, prim=1) * .24 + reverb(H, 1.7, seed=3, pre=.02) * .30
    return out


# ------------------------------------------------------------------ EFEITOS (todos devolvem pico 1)
def _amb(d, x, a=.5, r=.6): return nrm(edge(x, min(a, d / 3), min(r, d / 3)))
def _env(n, *p):  # envelope por pontos (fração, valor), suave
    return np.interp(np.linspace(0, 1, n), [a for a, _ in p], [v for _, v in p])


def fx_vento(d):
    t = T(d); x = np.stack([flt(nz(len(t)), 160, 620) for _ in "LR"], 1) * (.65 + .35 * np.sin(2 * np.pi * .21 * t + 1))[:, None]
    return _amb(d, x, .3, .7)

def fx_rangido(d):
    t = T(d); w = np.sin(np.pi * t / d); f = 34 + 26 * w + 3 * np.sin(2 * np.pi * 7 * t)      # atrito prende-e-solta
    p = np.cumsum(f) / SR; pul = np.exp(-(p % 1) * 9) * (1 + .3 * flt(nz(len(t)), hi=40))
    x = flt(pul, 520, 760) + .6 * flt(pul, 1050, 1500) + .25 * flt(pul, 1900, 2500)
    return nrm(edge(x * w ** 1.5, .02, .05))

def fx_tecido(d):
    n = int(d * SR); x = flt(nz(n), 500, 3200) * (.6 + .4 * np.abs(flt(nz(n), hi=30)) / .03).clip(0, 1.6)
    return nrm(edge(x * np.sin(np.pi * np.arange(n) / n) ** 1.5, .02, .05))

def _folha(d, dens, lo, hi, corpo):
    n = int(d * SR); w = np.sin(np.pi * np.arange(n) / n) ** .8; x = flt(nz(n), lo, hi) * .12 * w
    for _ in range(int(dens * d)):                       # estalinhos irregulares da folha
        s = int(rng.beta(1.6, 1.9) * n * .92); m = int(rng.uniform(.004, .022) * SR); q = np.arange(m) / m
        y = nz(m) * np.minimum(1, q * 8) * (1 - q) ** 2 * rng.uniform(.15, 1) ** 2; x[s:s + m] += y[:max(0, min(m, n - s))]
    return nrm(edge(flt(x, lo, hi) + corpo * flt(x, 180, 500), .01, .06))

def fx_jornal(d): return _folha(d, 95, 700, 5200, .9)
def fx_papel(d): return _folha(d, 45, 1100, 6200, .3)
def fx_papel_molhado(d): return _folha(d, 40, 350, 2200, .9)
def fx_envelope(d): x = _folha(d, 60, 700, 4200, .8); n = len(x); put_ = _batida(130, .09, 900); m = len(put_); s = int(n * .72); x = np.pad(x, (0, m)); x[s:s + m] += .5 * put_; return nrm(x)

def _batida(f, dec, br):
    t = T(dec * 5); w = 2 * np.pi * np.cumsum(f * (1 + .8 * np.exp(-t / .012))) / SR
    return nrm(edge(np.sin(w) * np.exp(-t / dec) + .5 * flt(nz(len(t)), hi=br) / (br / SR) ** .5 * .5 * np.exp(-t / (dec * .3)), .0015, .03))

def fx_carimbo(d):
    x = np.zeros(int(.6 * SR)); a = _batida(92, .06, 1800); x[:len(a)] += a
    t = T(.12); c = flt(nz(len(t)), 900, 3200) * np.exp(-t / .01); x[:len(c)] += nrm(c) * .35            # borracha no papel
    e = _batida(210, .025, 1500) * .22; s = int(.17 * SR); x[s:s + len(e)] += e                           # solta
    return nrm(x)

def fx_xicara(d):
    t = T(.5); x = sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / k) for f, g, k in ((2140, 1, .09), (3390, .5, .06), (4870, .2, .035)))
    y = x.copy(); s = int(.085 * SR); y[s:] += .5 * x[:-s]; return nrm(edge(y, .001, .05))

def fx_salao(d):
    """murmúrio de gente ao longe: vozes sintéticas borradas, sem nenhuma palavra"""
    t = T(d); out = np.zeros((len(t), 2))
    for k in range(16):
        f0 = rng.uniform(95, 210); mel = np.interp(t, np.arange(0, d + 1, .31), rng.uniform(.88, 1.14, int(d / .31) + 5)[:len(np.arange(0, d + 1, .31))])
        p = (np.cumsum(f0 * mel) / SR) % 1; src = np.exp(-p * 7) - .14 + .03 * nz(len(t))
        g = np.arange(0, d + 1, .13); sil = np.interp(t, g, rng.uniform(0, 1, len(g)) ** 1.6) * np.interp(t, g[::9], (rng.uniform(0, 1, len(g[::9])) > .4) * 1.0)
        fm = np.interp(t, g, rng.uniform(0, 1, len(g)))
        y = flt(src, 260, 520) * (1 - fm) + flt(src, 520, 950) * fm + .25 * flt(src, 1100, 1900) * fm
        pan = rng.uniform(.1, .9); out += (y * sil)[:, None] * [np.sqrt(1 - pan), np.sqrt(pan)]
    out = flt(out, hi=1500); out = out / np.sqrt(np.mean(out ** 2)) * .22
    return edge(np.tanh(out) + reverb(out, 1.3, seed=8) * .8, .5, .7) * .8

def fx_ideia(d):
    x = np.zeros(int(1.6 * SR))
    for i, m in enumerate((88, 95)): y = celesta(m, 1.3); s = int(i * .11 * SR); x[s:s + len(y)] += y
    return nrm(x)

def fx_brilho(d):
    x = np.zeros((int((d + 1.2) * SR), 2)); esc = (81, 85, 88, 93, 97, 100)
    for i in range(int(d * 13)):
        u = (i + rng.uniform(0, .7)) / (d * 13); y = celesta(esc[min(5, int(rng.integers(0, 3) + u * 4))], .9, .25 + .75 * u); put(x, y, u * d, 1, rng.uniform(-.8, .8))
    return nrm(x)

def fx_sopro(d):
    t = T(d); u = t / d; x = np.stack([flt(nz(len(t)), 250, 900) * (1 - u) + flt(nz(len(t)), 700, 2600) * u for _ in "LR"], 1)
    return nrm(edge(x * (np.sin(np.pi * u ** 1.6) ** 2)[:, None], .02, .05))

def fx_aperto(d):
    x = np.zeros(int(.55 * SR)); a = _batida(150, .035, 1300); x[:len(a)] += a
    c = fx_tecido(.3) * .3; s = int(.05 * SR); x[s:s + len(c)] += c; b = _batida(120, .03, 700) * .3; s = int(.24 * SR); x[s:s + len(b)] += b
    return nrm(x)

def fx_trem(d):
    t = T(d); x = np.stack([flt(nz(len(t)), 45, 170) * 1.6 + flt(nz(len(t)), 300, 900) * .25 for _ in "LR"], 1); x = x / np.max(np.abs(x)) * .55
    s = 0.1
    while s < d - .3:                                     # tá-tac nos trilhos, no tempo da música (1 s)
        for o, g in ((0, 1), (.13, .75)):
            y = _batida(105, .035, 1500) * .4 + np.pad(nrm(flt(nz(.03 * SR), 1200, 3200) * np.exp(-T(.03) / .006)) * .10, (0, 10 ** 6))[:len(_batida(105, .035, 1500))]; put(x, y, s + o, g)
        s += .5
    return _amb(d, x, .25, .7)

def fx_apito_trem(d):
    t = T(d); x = sum(g * np.sin(2 * np.pi * hz(m) * (t - .012 * np.exp(-t * 9) / 9) + i) for i, (m, g) in enumerate(((62, 1), (65, .8), (69, .8), (74, .4))))
    return nrm(edge(x + flt(nz(len(t)), 500, 1800) * .25, .12, .45))

def fx_chuva(d):
    n = int(d * SR); x = np.stack([flt(nz(n), 900, 6500) for _ in "LR"], 1) * .055 + np.stack([flt(nz(n), 250, 900) for _ in "LR"], 1) * .06
    for _ in range(int(d * 75)):                          # pingos
        m = int(.03 * SR); q = np.arange(m) / SR; f = rng.uniform(700, 2600)
        y = edge(np.sin(2 * np.pi * f * (1 + 6 * q) * q) * np.exp(-q / .006), .001, .005) * rng.uniform(.05, 1) ** 3 * .5; s = rng.integers(0, n - m); pn = rng.uniform(0, 1); x[s:s + m] += y[:, None] * [1 - pn, pn]
    x = x / np.max(np.abs(x)); return edge(np.tanh(x * 1.6), .45, .6)

def _elo(): t = T(.16); f = rng.uniform(1500, 2700); return edge(sum(g * np.sin(2 * np.pi * f * h * t) * np.exp(-t / k) for h, g, k in ((1, 1, .03), (1.53, .7, .022), (2.31, .35, .012))), .001, .03)

def fx_corrente(d):
    x = np.zeros((int((d + .25) * SR), 2)); t = 0
    while t < d: put(x, _elo(), t, rng.uniform(.25, 1) * (1 - .6 * t / d), rng.uniform(-.3, .3)); t += rng.uniform(.035, .1)
    return nrm(flt(x, hi=4500))

def fx_placa(d):
    x = np.zeros((int(1.0 * SR), 2)); put(x, _batida(185, .04, 1400), 0, 1); put(x, _batida(240, .03, 1600), .16, .35); put(x, _batida(200, .03, 1200), .29, .15)
    for i in range(7): put(x, _elo(), .02 + i * .055, .16 * (1 - i / 9), rng.uniform(-.3, .3))
    return nrm(x)

def _passo(f, br): x = _batida(f, .022, br); c = nrm(flt(nz(len(x)), 900, 2600) * np.exp(-np.arange(len(x)) / SR / .005)) * .3; return nrm(x + c)

def _andar(d, passo, f, br):
    x = np.zeros((int((d + .3) * SR), 2)); i = 0
    while i * passo < d: put(x, _passo(f * (1 + .08 * (i % 2)), br), i * passo + rng.uniform(0, .012), rng.uniform(.75, 1), .12 * (-1) ** i); i += 1
    return x

def fx_passos(d): return nrm(flt(_andar(d, .33, 95, 600) + np.roll(_andar(d, .33, 85, 500), int(.09 * SR), 0) * .7, hi=1200))
def fx_passos_leves(d): x = _andar(d, .8333 / 3, 170, 1500); return nrm(x * np.linspace(1, .35, len(x))[:, None])   # no pulso da música

def fx_apito_policia(d):
    d = .62; t = T(d); f = 2050 + 45 * np.sin(2 * np.pi * 24 * t); am = .72 + .28 * np.sin(2 * np.pi * 24 * t + 1)
    x = (np.sin(2 * np.pi * np.cumsum(f) / SR) + .1 * flt(nz(len(t)), 1700, 2600)) * am * _env(len(t), (0, .4), (.15, 1), (.36, .9), (.42, .05), (.47, .05), (.52, .9), (.85, .8), (1, 0))
    return nrm(flt(edge(x, .02, .1), hi=2600))

def fx_mar(d):
    t = T(d); x = np.zeros((len(t), 2))
    for k, (c, w) in enumerate(((.28, .5), (.72, .6))):
        e = np.exp(-((t / d - c) / (w * .32)) ** 2)[:, None]; x += np.stack([flt(nz(len(t)), 220, 1500) for _ in "LR"], 1) * e
    x += np.stack([flt(nz(len(t)), 60, 260) for _ in "LR"], 1) * .8
    return _amb(d, x, .35, .8)

def fx_farol(d):   # buzina de neblina distante, na nota lá
    t = T(d); x = sum(np.sin(2 * np.pi * 110 * h * t) / h ** 1.1 for h in range(1, 7)); return nrm(edge(flt(x, hi=520), .25, .7))

def fx_sininho(d):
    t = T(1.1); x = sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / k) for f, g, k in ((2093, 1, .28), (4210, .28, .12), (5790, .1, .06))); return nrm(edge(x, .0015, .25))

# --- transições: pico no quadro da emenda (p = fração da duração), pontas em zero
def _onda(d, lo0, hi0, lo1, hi1, p=.5, de=0.0, para=0.0, agudo=1.0):
    """sopro de ar cujo filtro caminha de (lo0,hi0) a (lo1,hi1) e cujo som atravessa o quadro"""
    d += .12; t = T(d); u = t / d; e = np.where(u < p, np.sin(np.pi / 2 * u / p) ** 2, np.cos(np.pi / 2 * (u - p) / (1 - p)) ** 2); z = nz(len(t))
    y = (flt(z, lo0, hi0) / (hi0 - lo0) ** .5 * (1 - u) + flt(z, lo1, hi1) / (hi1 - lo1) ** .5 * u * agudo) * e; pn = (de + (para - de) * u + 1) * np.pi / 4
    return nrm(edge(np.stack([y * np.cos(pn), y * np.sin(pn)], 1), .02, .04))

def _soma(*xs):
    n = max(len(x) for x, _ in xs); o = np.zeros((n, 2))
    for x, g in xs: put(o, x, 0, g)
    return nrm(o)

def fx_varre_papel(d): return _soma((_onda(d, 500, 2200, 700, 3600, .5, .8, -.8), 1), (_folha(d, 90, 900, 6500, .5), .8))
def fx_mergulho(d): return _soma((_onda(d, 600, 2600, 160, 700, .56), 1), (_folha(d, 40, 900, 5200, .5), .45))
def fx_avanco(d): return _soma((_onda(d, 140, 500, 350, 1500, .5), 1), (edge(np.sin(2 * np.pi * 73.4 * T(d)) * np.sin(np.pi * T(d) / d) ** 2, .02, .05), .35))
def fx_dourado(d):
    o = np.zeros((int((d + 1.3) * SR), 2)); put(o, _onda(d, 1500, 5000, 3500, 9000, .5), 0, .35)
    for i, m in enumerate((81, 88, 93, 88, 93)): put(o, celesta(m, 1.2, 1), d * (.22 + .09 * i), 1.1, (-1) ** i * .5)     # lá e mi: servem ao A e ao Dm
    return nrm(o)
def fx_tunel(d): return _soma((_onda(d, 45, 170, 60, 260, .4), 1), (_onda(d, 250, 900, 500, 2200, .55, -.6, .6), .45))
def fx_vapor(d): return _soma((_onda(d, 1300, 5000, 2200, 7500, .5, -.4, .2), 1), (_onda(d, 250, 800, 200, 700, .5), .35))
def fx_ao_ceu(d): return _onda(d, 200, 600, 900, 3200, .5, 0, 0, 1.2)
def fx_placa_camera(d): return _soma((_onda(d, 180, 700, 300, 1300, .5), 1), (fx_rangido(d), .4), (fx_corrente(d * .7), .22))
def fx_facho(d): return _onda(d, 700, 2600, 1800, 6500, .43, .7, -.7)
def fx_luar_papel(d): return _soma((_onda(d, 400, 1500, 1500, 5500, .5), 1), (_folha(d, 45, 1100, 6500, .3), .5))
def fx_tom_de_sala(d):
    n = int(d * SR); x = np.stack([flt(nz(n), 70, 420, 1) + .25 * flt(nz(n), 1500, 6000, 1) for _ in "LR"], 1); return _amb(d, x, .7, .6)

def tecla(v=1.0):
    t = T(.13); x = nrm(flt(nz(len(t)), 1100, 4200) * np.exp(-t / .005)) * .6 + .7 * np.sin(2 * np.pi * rng.uniform(165, 195) * t) * np.exp(-t / .018)
    x += .22 * np.sin(2 * np.pi * rng.uniform(880, 1050) * t) * np.exp(-t / .012); s = int(.042 * SR); x[s:] += .16 * nrm(flt(nz(len(t) - s), 1500, 4000) * np.exp(-t[:-s] / .004))
    return edge(x, .001, .03) * v

def carro(d):   # retorno do carro: catraca que corre da direita para a esquerda e encosta no batente
    x = np.zeros((int((d + .25) * SR), 2)); n = 9; dz = nrm(flt(nz(d * SR), 700, 3200)) * np.sin(np.pi * np.arange(int(d * SR)) / (d * SR)) * .12; put(x, edge(dz, .02, .03), 0)
    for i in range(n): put(x, edge(tecla(.30)[:int(.04 * SR)], .001, .01), d * .92 * (i / (n - 1)) ** .85, 1, .3 - .6 * i / n)
    put(x, _batida(190, .022, 1400), d, .5, -.3); return x


def efeitos():
    X = np.zeros((N + TAIL, 2)); G = globals()
    for q, nome, g, pan, *d in CUES:
        put(X, G["fx_" + nome](d[0] / FPS if d else 1.0), q / FPS, g, pan)
    for txt, a, b in TECLAS:
        for i, c in enumerate(txt):
            q = (a + (b - a) * i / (len(txt) - 1)) / FPS + (rng.uniform(-.006, .006) if 0 < i < len(txt) - 1 else 0)
            put(X, tecla(.6 if c == " " else rng.uniform(.8, 1)), q, VOL_TECLAS, -.12 + .2 * i / len(txt))
    put(X, carro((CARRO[1] - CARRO[0]) / FPS), CARRO[0] / FPS, VOL_TECLAS)
    return X * .62 + reverb(X, .75, seed=3, prim=1) * .15          # mesma sala da música


# ------------------------------------------------------------------ MIXAGEM
def limitar(x, teto):
    """limitador com antecipação: ganho suavizado, sem distorcer"""
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    w = int(.012 * SR); p = np.max(np.abs(x), 1); g = np.minimum(1, teto / np.maximum(p, 1e-9))
    g = minimum_filter1d(g, 2 * w + 1, mode="wrap"); g = uniform_filter1d(g, w, mode="wrap"); g = uniform_filter1d(g, w, mode="wrap")
    return x * g[:, None]


def lufs(x):
    """BS.1770 aproximado, com portas, em 48 kHz"""
    from scipy.signal import lfilter
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x, axis=0)
    y = lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y, axis=0)
    w, h = int(.4 * SR), int(.1 * SR); e = np.array([np.sum(np.mean(y[i:i + w] ** 2, 0)) for i in range(0, len(y) - w, h)])
    L = -.691 + 10 * np.log10(e + 1e-12); m = L > -70; r = -.691 + 10 * np.log10(e[m].mean()) - 10
    return -.691 + 10 * np.log10(e[m & (L > r)].mean())


def main(out=OUT):
    t0 = time.time()
    with ProcessPoolExecutor(2) as P:
        a, b = P.submit(musica), P.submit(efeitos); mus, fx = a.result(), b.result()
    if "--stems" in sys.argv:
        for k, x in (("mus", mus), ("fx", fx)): wavfile.write(out.replace(".wav", f"_{k}.wav"), SR, (x * 32767 * .5).clip(-32767, 32767).astype(np.int16))
    m = mus * MUS_GAIN + fx * FX_GAIN
    m[:TAIL] += m[N:]; m = m[:N]                          # a cauda do fim soa sobre o começo: loop contínuo
    m = sosfiltfilt(butter(2, 32, "high", fs=SR, output="sos"), np.concatenate([m[-SR:], m, m[:SR]]), axis=0)[SR:-SR]
    for _ in range(3): m = limitar(m * 10 ** ((LUFS - lufs(m)) / 20), 10 ** (-2.0 / 20))
    m = edge(m, .002, .002)                               # 2 ms: o arquivo abre e fecha em zero (sem clique ao dar play)
    m += (rng.uniform(-.5, .5, m.shape) + rng.uniform(-.5, .5, m.shape)) / 32768
    wavfile.write(out, SR, np.round(m * 32767).astype(np.int16))
    print(f"{out}  {len(m) / SR:.3f}s  pico {20 * np.log10(np.abs(m).max()):.2f} dBFS  {lufs(m):.1f} LUFS  em {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main(next((a for a in sys.argv[1:] if not a.startswith("--")), OUT))
