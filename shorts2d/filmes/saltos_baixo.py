# saltos no filme inteiro a 180 px: python3 saltos_baixo.py <nome> <N>. Mostra picos de diferenca (media e bloco local) entre vizinhos, fora do que o entorno faz.
import sys, os, numpy as np
from PIL import Image
n, N = sys.argv[1], int(sys.argv[2]); B = os.path.expanduser(f"~/canal/web3/f_{n}/baixo/")
F = np.stack([np.asarray(Image.open(f"{B}f{i:05d}.jpg").convert("RGB").resize((90, 160)), np.float32) for i in range(N)])
d = np.zeros(N); b = np.zeros(N); r = np.zeros(N)
for i in range(N):
    x = np.abs(F[i]-F[i-1]).mean(2); d[i] = x.mean(); b[i] = x.reshape(16, 10, 9, 10).mean((1, 3)).max()
    y = np.minimum(x, np.abs(F[i]-F[(i+1) % N]).mean(2)); r[i] = np.where(np.abs(F[i-1]-F[(i+1) % N]).mean(2) < y*.5, y, 0).reshape(16, 10, 9, 10).mean((1, 3)).max()  # clarao de 1 quadro
med = lambda v, i: np.median(v[max(0, i-6):i+7])
print("ciclo", round(d[0], 2), "bloco", round(b[0], 1), "vizinhos", d[1].round(2), d[-1].round(2))
print("picos", [(i, round(float(d[i]), 1), round(float(b[i]))) for i in range(1, N) if (d[i] > 4 and d[i] > 2.6*med(d, i)) or (b[i] > 34 and b[i] > 2.8*med(b, i))])
print("clarao", [(i, round(float(r[i]))) for i in np.argsort(-r)[:14] if r[i] > 14])
