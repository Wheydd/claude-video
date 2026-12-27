# revela.py nome [expo] [quente]: EXR -> cor JPG/PNG tratada + malha de posição + máscara, prontos para o motor
import sys, os, json, numpy as np, OpenEXR; from PIL import Image; from scipy import ndimage as nd
O = os.environ.get("PLACAS", os.path.expanduser("~/canal/placas")); W = os.path.expanduser("~/canal/web3/web/placas"); os.makedirs(W, exist_ok=True)
def le(p):
    ch = {k: v.pixels for q in OpenEXR.File(p, separate_channels=True).parts for k, v in q.channels.items()}; f = lambda t, s: next(v for k, v in ch.items() if k.endswith(t+"."+s)); return np.stack([f("Combined", x) for x in "RGBA"], -1).astype(np.float32), np.stack([f("Position", x) for x in "XYZ"], -1).astype(np.float32), next(v for k, v in ch.items() if "Index" in k).astype(np.float32)
def filme(x):  # curva de filme suave
    a, b, c, d, e = 2.51, .03, 2.43, .59, .14; return np.clip((x*(a*x+b))/(x*(c*x+d)+e), 0, 1)
P = dict(largo_c=(.078, (.88, .97, 1.16), .013), perto_c=(.080, (.88, .97, 1.16), .013), topo_c=(.095, (.90, .98, 1.12), .004), mar_c=(.12, (.88, .98, 1.14), .005), bainha_c=(.11, (.9, 1, 1.1), .004), largo_s=(.135, (1.07, 1, .90), .004), perto_s=(.135, (1.07, 1, .90), .004), topo_s=(.2, (1.04, 1, .94), .002), mar_s=(.2, (1.05, 1, .93), .002), bainha_s=(.28, (1.03, 1, .95), .004), barco=(.2, (1.04, 1, .95), .003), quarto=(.13, (1.06, 1, .90), 0), sala=(.19, (1.02, 1, .96), 0))
# sequências dos filmes do buda e da máquina: exposição fixa (e névoa leve) para a cor não pular de uma placa para outra
SQ = dict(patio=(1.25, .004), patioo=(1.25, .004), sobe=(1.45, .005), racha=(1.45, .005), tira=(1.45, .005), estou=(1.45, .005), gira=(1.45, .005), dentro=(1.45, .005), antigo=(1.55, .004), campo=(1.45, .008), porco=(1.45, 0), chave=(1.45, 0), partes=(1.15, 0), hoje=(1.15, 0), sotao=(1.55, 0), salao=(1.2, 0), copia=(1.2, 0), caixa=(1.05, 0), rua=(1.25, .003), hotel=(1.25, 0), paris=(1.2, .004), delegacia=(1.2, 0), cela=(1.2, 0), loja=(1.05, 0), mesa=(1.15, 0))
for n in sys.argv[1:]:
    J = json.load(open(f"{O}/{n}.json")); al, wb, nev = P.get(n, (.28, (1, 1, 1), 0)); faz = n[:5] in ("volta", "arma_", "carro", "campo") or n == "mira" or n[:6] in ("ponte_", "guerra", "colina") or n == "vista" or n.split("_")[0] in SQ; eye = np.array(J["eye"]); ex = None
    if n[:6] in ("ponte_", "vista"): nev, CN = .006, np.array([.030, .052, .125])
    elif n[:6] == "guerra": nev, CN = .011, np.array([.42, .20, .12])
    elif n[:6] == "colina": nev, CN = .012, np.array([.022, .036, .090])
    else: CN = None
    if n.split("_")[0] in SQ: nev = SQ[n.split("_")[0]][1]
    for k in range(J["camadas"]):
        C, Q, I = le(f"{O}/{n}_{k}.exr"); A = np.clip(C[..., 3:], 0, 1); X = np.nan_to_num(C[..., :3], nan=1., posinf=40.); X = np.clip(X, 0, 40); pos = np.stack([Q[..., 0], Q[..., 2], -Q[..., 1]], -1); ceu = (abs(Q).sum(-1) < 1e-6); D = np.linalg.norm(pos-eye, axis=-1); D[ceu] = 900
        if ex is None: l = X@np.array([.2126, .7152, .0722]); m = l[~ceu]; ex = float(os.environ.get("EXF") or (SQ[n.split("_")[0]][0] if n.split("_")[0] in SQ else {"ponte_": 3.2, "vista": 3.2, "guerra": 2.2, "colina": 3.2}.get(n[:6], 2.7))) if faz else al/np.exp(np.log(m+1e-3).mean())
        X = X*ex*np.array(wb)
        if n.split('_')[0] in ('racha', 'tira'): r = X[..., 0]; q = np.clip((.42-X[..., 2]/np.maximum(r, 1e-3))/.2, 0, 1)*np.clip((r-.9)/.5, 0, 1); X = X*(1+q*((.95+.10*np.log1p(np.maximum(r-.95, 0)))/np.maximum(r, 1e-3)-1))[..., None]*(1+q[..., None]*(np.array([1, .96, .55])-1))      # ouro aceso continua dourado, sem estourar em branco
        if CN is not None and k == 0: f = 1-np.exp(-np.clip(D-9, 0, 160)*nev); f = np.minimum(f, .52); f[ceu] = 0; cz = CN*ex; f = nd.gaussian_filter(f, 1.0); X = X*(1-f[..., None])+cz*f[..., None]
        elif nev and k == 0: f = 1-np.exp(-np.clip(D-9, 0, None)*nev); f[ceu] = (.55 if n.endswith("_c") else .06)*(f[ceu] > 0); cn = X[ceu].mean(0) if ceu.sum() > 5000 else X[D > np.percentile(D, 97)].mean(0); X[ceu] *= .62 if n.endswith("_c") else 1; cn = cn*(.55 if n.endswith("_c") else 1); f = nd.gaussian_filter(f, 1.2); X = X*(1-f[..., None]*.86)+cn*f[..., None]*.86
        if k: X = X/np.maximum(A, 1e-3)
        Y = np.clip(filme(X*.82), 0, 1)**(1/2.2); L = Y@np.array([.3, .59, .11]); Y = np.clip(L[..., None]+(Y-L[..., None])*1.16, 0, 1); im = (np.concatenate([Y, A], -1)*255+.5).astype(np.uint8)
        if k: Image.fromarray(im, "RGBA").save(f"{W}/{n}_{k}.png")
        else: Image.fromarray(im[..., :3]).save(f"{W}/{n}_{k}.jpg", quality=95, subsampling=0)
        if faz: Y0 = Y; Y = np.clip(Y+(Y-nd.gaussian_filter(Y, (1.1, 1.1, 0)))*.55, 0, 1); im = (np.concatenate([Y, A], -1)*255+.5).astype(np.uint8); Image.fromarray(im[..., :3]).save(f"{W}/{n}_{k}.jpg", quality=93, subsampling=0); Image.fromarray((np.clip(3/np.clip(D, 1, 900), 0, 1)*255+.5).astype(np.uint8)).save(f"{W}/{n}_{k}d.png")   # d: 3/distância, para o cenário tapar quem está atrás
        # malha: distância suave por vértice (mediana), água/planta/pano em máscara
        gx, gy = 145, 257; h, w = D.shape; d = nd.median_filter(np.asarray(Image.fromarray(D.astype(np.float32)).resize((gx*4, gy*4), Image.NEAREST)), 5)
        if k: a = np.asarray(Image.fromarray(A[..., 0]).resize((gx*4, gy*4), Image.NEAREST)); idx = nd.distance_transform_edt(a < .5, return_distances=False, return_indices=True); d = d[tuple(idx)]
        solo = n.split('_')[0] in ('salao', 'copia', 'hotel', 'patio', 'gira', 'hoje', 'estou', 'tira', 'racha', 'antigo') and not k      # peça grande no centro: a frente manda na profundidade, senão a estátua dobra entre duas placas
        if solo: d = nd.minimum_filter(d, 13 if n[:5] == 'patio' else 21)
        lim = 140 if n[:4] in ('mar_', 'barc', 'bain') else 11 if n in ('quarto', 'sala') or n.split('_')[0] in ('hoje', 'partes', 'porco', 'sotao', 'chave') else 22; sg = 14 if k else (17 if n[:5] == 'patio' else 11) if solo else 30; pd = sg*3; i = np.pad(1/np.clip(d, .05, lim), pd, mode='reflect', reflect_type='odd'); d = 1/np.maximum(nd.gaussian_filter(i, sg)[pd:-pd, pd:-pd], 1/900);   # 1/profundidade borrada: o chão fica exato e nada entorta
        yy = np.clip(np.round(np.linspace(0, gy*4-1, gy)).astype(int), 0, gy*4-1); xx = np.round(np.linspace(0, gx*4-1, gx)).astype(int); d[yy][:, xx].astype("<f4").tofile(f"{W}/{n}_{k}.bin")
        mk = np.stack([nd.gaussian_filter(nd.maximum_filter((np.round(I) == q).astype(np.float32), 1+2*int(w/160)), w/260) for q in (1, 2, 3)], -1); rig = (np.round(I) == 0) & (D < (9 if n in ('quarto', 'sala') else 16)) & ((A[..., 0] > .5) if k else True); mk = mk*(1-np.clip(nd.gaussian_filter(nd.maximum_filter(rig.astype(np.float32), 1+2*int(w/130)), w/320)*1.15, 0, 1))[..., None]; Image.fromarray((mk*255).astype(np.uint8)).resize((w//3, h//3), Image.BILINEAR).save(f"{W}/{n}_{k}m.png")
    json.dump({**J, "gx": 145, "gy": 257}, open(f"{W}/{n}.json", "w")); print("ok", n, round(float(ex), 2))
