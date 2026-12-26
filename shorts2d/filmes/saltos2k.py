# procura saltos entre quadros: python3 saltos2k.py <nome> <N> "cortes" . Lista só picos fora dos cortes; mostra o fechamento do ciclo.
import sys, os, numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
n, N, cut = sys.argv[1], int(sys.argv[2]), {int(x) for x in sys.argv[3].split(",")}; B = os.path.expanduser(f"~/canal/web3/f_{n}/frames/")
def L(i): im = Image.open(f"{B}f{i:05d}.jpg"); im.draft("RGB", (180, 320)); return np.asarray(im.resize((90, 160)), np.float32)
with ThreadPoolExecutor(3) as X: F = list(X.map(L, range(N)))
d = np.array([np.abs(F[i]-F[i-1]).mean() for i in range(N)]); med = np.array([np.median(d[max(0, i-6):i+7]) for i in range(N)])
print("ciclo", round(d[0], 2)); print("cortes", {c: round(float(d[c]), 1) for c in sorted(cut)}); print("suspeitos", [(i, round(float(d[i]), 1), round(float(med[i]), 1)) for i in range(1, N) if i not in cut and d[i] > 4 and d[i] > 2.6*med[i]])
