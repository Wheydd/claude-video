# buda3.py: escultura do buda sentado (estilo Sukhothai) por campo de distância. ouro() = estátua, casca() = gesso em lascas (Voronoi).
# Base em y = 0; cerca de 3 m de altura e 2,5 m de joelho a joelho; x direita, y cima, z frente. Guarda em npz para não recalcular.
import numpy as np, os; from skimage.measure import marching_cubes; from scipy.spatial import cKDTree; from scipy import ndimage as nd
AQ = os.path.expanduser("~/canal/placas/buda3.npz"); A_ = np.array
def elip(P, c, r, rot=None):
    q = P-A_(c, np.float32)
    if rot is not None: q = q@np.asarray(rot, np.float32)
    r = A_(r, np.float32); k0 = np.sqrt(((q/r)**2).sum(-1)); k1 = np.sqrt(((q/(r*r))**2).sum(-1))+1e-9; return k0*(k0-1)/k1
def cap(P, a, b, ra, rb):
    a, b = A_(a, np.float32), A_(b, np.float32); pa = P-a; ba = b-a; h = np.clip((pa@ba)/(ba@ba), 0, 1); return np.sqrt(((pa-h[..., None]*ba)**2).sum(-1))-(ra+(rb-ra)*h)
def su(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b+(a-b)*h-k*h*(1-h)
def ss_(a, b, k): h = np.clip(.5-.5*(b+a)/k, 0, 1); return a+(-b-a)*h+k*h*(1-h)     # a menos b
def linha(P, pts, ra, rb=None):
    rb = ra if rb is None else rb; n = len(pts)-1; d = None
    for i in range(n): e = cap(P, pts[i], pts[i+1], ra+(rb-ra)*i/n, ra+(rb-ra)*(i+1)/n); d = e if d is None else np.minimum(d, e)
    return d
RX = lambda a: A_([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]); RZ = lambda a: A_([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); RY = lambda a: A_([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
def tronco(P):
    d = elip(P, (0, .40, -.10), (.56, .36, .42)); d = su(d, elip(P, (0, .86, -.09), (.375, .46, .285)), .16); d = su(d, elip(P, (0, 1.34, -.07), (.53, .40, .315)), .16); d = su(d, cap(P, (-.50, 1.56, -.08), (.50, 1.56, -.08), .175, .175), .12)
    for s in (-1, 1): d = su(d, elip(P, (s*.235, 1.40, .15), (.24, .20, .11)), .12)
    return su(d, cap(P, (0, 1.6, -.05), (0, 2.02, -.01), .165, .145), .10)
def corpo(P):
    t = tronco(P); d = t
    # manto: camada fina de um lado do corte diagonal + faixa comprida no ombro
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; diag = (-(x-.02)*.80+(y-1.42)*.62); manto = np.maximum(t-.020, diag*.98); d = np.minimum(d, manto); xc = .20+.10*(y-1.0)
    f = np.maximum(np.maximum(t-.050, np.abs(x-xc)-.085), np.maximum(.86+.07*np.abs(x-xc)/.085-y, -z-.02)); d = su(d, f, .012); 
    for q in (-.045, .045): d = ss_(d, np.maximum(np.maximum(np.abs(x-xc-q)-.006, np.abs(t-.052)-.010), np.maximum(.92-y, -z)), .008)
    d = ss_(d, np.maximum(np.maximum(np.abs(y-.955)-.006, np.abs(t-.052)-.010), np.maximum(np.abs(x-xc)-.08, -z)), .008)
    # pernas cruzadas
    c = su(cap(P, (.36, .30, -.08), (1.02, .235, .30), .30, .215), cap(P, (1.02, .215, .30), (-.10, .20, .66), .205, .15), .05); r = su(cap(P, (-.36, .30, -.08), (-1.02, .24, .30), .30, .215), cap(P, (-1.02, .225, .30), (.16, .35, .60), .205, .145), .05)
    leg = su(c, r, .035); pe = su(elip(P, (.40, .435, .52), (.27, .085, .125), RZ(-.10)), elip(P, (.17, .40, .56), (.14, .12, .12)), .05)
    for i in range(5): pe = su(pe, elip(P, (.645-.012*i, .435-.004*i, .435+.045*i), (.052, .034, .024)), .02)
    leg = su(leg, pe, .03); d = su(d, leg, .07)
    for k in range(4): yk = .075+.055*k; d = np.where((y < .36), ss_(d, np.abs(np.sin((y+.10*np.abs(x)-.03*k)*1))*0+np.maximum(np.abs(y-yk-.05*np.sin(x*2.2+k))-.004, np.abs(d)-.007), .010), d)   # dobras do pano
    # braços: direito toca a terra, esquerdo no colo
    R = su(cap(P, (-.60, 1.56, -.08), (-.80, .98, -.05), .165, .120), cap(P, (-.80, .98, -.05), (-.88, .60, .36), .118, .078), .05); R = su(R, elip(P, (-.885, .515, .455), (.095, .13, .055), RX(.55)), .05)
    for i in range(4): xx = -.955+.047*i; l = (.20, .235, .225, .18)[i]; R = su(R, linha(P, [(xx, .45, .50), (xx, .45-l*.5, .555), (xx+.002, .45-l, .555)], .026, .017), .018)
    R = su(R, linha(P, [(-.80, .52, .44), (-.775, .43, .50), (-.785, .36, .53)], .028, .018), .02)
    L_ = su(cap(P, (.60, 1.56, -.08), (.80, .95, -.04), .165, .120), cap(P, (.80, .95, -.04), (.36, .60, .36), .118, .078), .05); L_ = su(L_, elip(P, (.23, .575, .43), (.15, .05, .095), RY(.5)), .05)
    for i in range(4): L_ = su(L_, linha(P, [(.12, .575, .375+.043*i), (-.02, .585, .40+.045*i), (-.125+.012*i, .575, .405+.045*i)], .026, .017), .016)
    L_ = su(L_, linha(P, [(.25, .60, .36), (.17, .645, .37), (.10, .655, .39)], .027, .018), .02); br = np.minimum(R, L_); return su(d, br, .035)
def cabeca(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; ax = np.abs(x); S = np.stack([ax, y, z], -1); d = su(elip(P, (0, 2.25, 0), (.268, .30, .285)), elip(P, (0, 2.10, .035), (.215, .235, .235)), .10); d = su(d, elip(P, (0, 1.925, .135), (.075, .055, .065)), .09); d = su(d, elip(S, (.12, 2.10, .165), (.085, .08, .07)), .08)   # queixo, maçãs
    d = su(d, cap(P, (0, 1.60, -.05), (0, 2.02, -.01), .160, .142), .06)
    for yy in (1.72, 1.79, 1.86): d = ss_(d, np.maximum(np.abs(y-yy-.03*(1-(x/.15)**2)*0+.05*z)-.0045, np.abs(d)-.007), .010)
    # testa e sobrancelha em arco que desce para o nariz
    a = [(.008, 2.225, .292), (.040, 2.262, .288), (.095, 2.285, .268), (.155, 2.272, .228), (.200, 2.235, .172)]; d = su(d, linha(S, a, .013, .008), .020); d = ss_(d, elip(S, (.100, 2.205, .300), (.078, .040, .042)), .035); d = su(d, elip(S, (.102, 2.185, .222), (.074, .044, .052)), .014)
    d = ss_(d, linha(S, [(.038, 2.172, .276), (.070, 2.158, .283), (.105, 2.155, .279), (.142, 2.164, .262), (.172, 2.180, .232)], .0065), .006)
    d = su(d, linha(S, [(.036, 2.165, .272), (.070, 2.149, .279), (.105, 2.145, .275), (.142, 2.155, .256)], .007), .006)
    n = su(linha(P, [(0, 2.245, .278), (0, 2.16, .312), (0, 2.095, .335)], .017, .030), elip(S, (.030, 2.082, .300), (.023, .020, .028)), .016); d = su(d, n, .020)
    # boca com sorriso leve
    lb = [(0, 2.010, .292), (.030, 2.016, .289), (.062, 2.018, .274), (.090, 2.029, .250)]; d = su(d, linha(S, [(p[0], p[1]+.012, p[2]-.002) for p in lb], .013, .005), .010); d = su(d, linha(S, [(p[0]*.86, p[1]-.017, p[2]-.004) for p in lb], .016, .006), .010); d = ss_(d, linha(S, lb, .0050, .0035), .005); d = ss_(d, elip(S, (.106, 2.030, .240), (.012, .012, .014)), .012); d = ss_(d, elip(P, (0, 2.056, .306), (.012, .022, .010)), .010)
    # orelhas compridas
    o = su(elip(S, (.278, 2.155, -.01), (.030, .110, .060), RZ(.06)), elip(S, (.268, 1.99, .005), (.026, .125, .036), RZ(-.06)), .03); o = ss_(o, elip(S, (.308, 2.16, .005), (.018, .075, .034)), .012); o = ss_(o, elip(S, (.292, 1.965, .005), (.020, .075, .012)), .010); d = su(d, o, .018)
    # cabelo de caracóis, coque e chama
    c0 = A_([0, 2.262, -.012]); cr = A_([.283, .306, .300]); hair = elip(P, c0, cr); lim = 2.335+.10*np.clip((z-.0)/.28, 0, 1)-.36*np.clip((.10-z)/.24, 0, 1); lim = lim-.03*np.exp(-(x/.03)**2); hair = np.maximum(hair, (lim-y)*.8); co = elip(P, (0, 2.545, -.035), (.150, .130, .150)); hair = su(hair, co, .05); d = np.minimum(d, hair)
    pts = []; m = 620; k = np.arange(m)+.5; ph = np.arccos(1-2*k/m); th = np.pi*(1+5**.5)*k; D = np.stack([np.sin(ph)*np.cos(th), np.cos(ph), np.sin(ph)*np.sin(th)], -1); q = c0+D*cr; l2 = 2.335+.10*np.clip(q[:, 2]/.28, 0, 1)-.36*np.clip((.10-q[:, 2])/.24, 0, 1)-.03*np.exp(-(q[:, 0]/.03)**2); ok = (q[:, 1] > l2+.012) & (elip(q, (0, 2.545, -.035), (.150, .130, .150)) > .005); pts = q[ok]; q2 = A_([0, 2.545, -.035])+D[::3]*A_([.150, .130, .150]); q2 = q2[(q2[:, 1] > 2.50) & (elip(q2, c0, cr) > .005)]; pts = np.concatenate([pts, q2]); ds = cKDTree(pts).query(P.reshape(-1, 3), distance_upper_bound=.09)[0]; ds = np.where(np.isfinite(ds), ds, .09).reshape(x.shape); d = su(d, ds-.0205, .006)
    # chama
    d = su(d, elip(P, (0, 2.665, -.03), (.068, .035, .068)), .015); r = np.sqrt(x*x+(z+.03)**2); an = np.arctan2(z+.03, x); u = np.clip((y-2.66)/.36, 0, 1); R = .070*np.sin(np.pi*np.clip(u*.86+.14, 0, 1))**.8*(1-.45*u)+.004; R = R*(1+.20*np.cos(an*6+u*5.5)); d = np.minimum(d, np.maximum((r-R)*.6, np.maximum(2.66-y, y-3.03))); return d
PV, EK = A_([0, 1.70, -.04], np.float32), 1.2      # cabeça um pouco maior que o real, para ler bem no celular
esc_ = lambda f: lambda P: f(PV+(P-PV)/EK)*EK
def malha_sdf(f, lo, hi, h, nivel=0.):
    ax = [np.arange(a, b, h, dtype=np.float32) for a, b in zip(lo, hi)]; D = np.empty([len(a) for a in ax], np.float32); n = 24
    for i in range(0, len(ax[0]), n): D[i:i+n] = f(np.stack(np.meshgrid(ax[0][i:i+n], ax[1], ax[2], indexing="ij"), -1))
    V, F, N, _ = marching_cubes(D, nivel, spacing=(h, h, h)); return V+A_([a[0] for a in ax]), F[:, ::-1], N
def tudo():
    if os.path.exists(AQ): z = np.load(AQ); return {k: z[k] for k in z.files}
    B = malha_sdf(corpo, (-1.45, -.02, -.75), (1.45, 1.98, 1.02), .0135); C = malha_sdf(esc_(cabeca), (-.48, 1.62, -.46), (.48, 3.36, .50), .0072); print("ouro", len(B[0]), len(C[0]))
    from b3 import vn
    def bruto(P):   # gesso grosso, com a forma por baixo quase sumida
        d = su(corpo(P), esc_(cabeca2)(P), .06); x, y, z = P[..., 0], P[..., 1], P[..., 2]; n = .016*vn(x*3.1+y*2.3, z*3.3-y*1.9)+.010*vn(x*7.7-z*3, y*7.1+z*4)+.004*vn(x*19+z*7, y*21-z*9); return d-.050+.020*np.clip((y-1.85)/.2, 0, 1)-n*(1-.45*np.clip((y-1.85)/.2, 0, 1))
    def cabeca2(P):
        S = np.stack([np.abs(P[..., 0]), P[..., 1], P[..., 2]], -1); d = su(elip(P, (0, 2.25, -.01), (.285, .315, .30)), elip(P, (0, 2.10, .03), (.22, .24, .235)), .10); d = su(d, elip(P, (0, 2.55, -.03), (.150, .150, .150)), .08); d = su(d, cap(P, (0, 2.62, -.03), (0, 2.96, -.03), .07, .012), .06); d = su(d, elip(S, (.250, 2.07, 0), (.050, .22, .070)), .10); d = su(d, linha(P, [(0, 2.24, .27), (0, 2.09, .33)], .018, .032), .04); d = su(d, linha(S, [(.03, 2.255, .285), (.10, 2.275, .27), (.17, 2.25, .21)], .012), .03)
        d = su(d, linha(S, [(.03, 2.255, .300), (.10, 2.280, .285), (.18, 2.245, .215)], .016), .015); d = ss_(d, linha(S, [(.045, 2.170, .325), (.10, 2.152, .325), (.165, 2.172, .285)], .020), .010); d = su(d, linha(S, [(0, 2.028, .290), (.05, 2.032, .282), (.09, 2.046, .255)], .020), .012); d = su(d, linha(S, [(0, 1.985, .285), (.05, 1.990, .275), (.075, 2.002, .255)], .020), .012); return ss_(d, linha(S, [(0, 2.007, .322), (.05, 2.011, .312), (.095, 2.030, .270)], .013), .006)
    G = malha_sdf(bruto, (-1.55, -.02, -.85), (1.55, 3.44, 1.12), .0165); print("gesso", len(G[0])); r = dict(bV=B[0], bF=B[1], cV=C[0], cF=C[1], gV=G[0], gF=G[1], gN=G[2]); np.savez(AQ, **{k: v.astype(np.int32 if "F" in k else np.float32) for k, v in r.items()}); return tudo()
def lascas(n=90, seed=3, gross=.042):   # [(V, F, centro, normal)] cada lasca com espessura; Voronoi com borda torta
    r = tudo(); V, F, g = r["gV"], r["gF"], np.random.default_rng(seed); from b3 import vn; VN = np.zeros_like(V); T = V[F]; fn = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); [np.add.at(VN, F[:, k], fn) for k in range(3)]; VN /= np.linalg.norm(VN, axis=1)[:, None]+1e-9
    if (VN*(V-A_([0, 1, 0]))).sum(1).mean() < 0: VN = -VN; F = F[:, ::-1]
    c = T.mean(1); w = c+.085*np.stack([vn(c[:, 0]*6, c[:, 1]*6+c[:, 2]*5), vn(c[:, 1]*6+9, c[:, 2]*6), vn(c[:, 2]*6+3, c[:, 0]*6-c[:, 1]*4)], -1)+.03*np.stack([vn(c[:, 0]*19, c[:, 1]*19+c[:, 2]*15), vn(c[:, 1]*19+9, c[:, 2]*19), vn(c[:, 2]*19+3, c[:, 0]*19)], -1); s = [c[g.integers(len(c))]]
    dd = np.linalg.norm(c-s[0], axis=1)
    for _ in range(n-1): i = g.choice(len(c), p=dd**2.2/(dd**2.2).sum()); s.append(c[i]); dd = np.minimum(dd, np.linalg.norm(c-c[i], axis=1))
    q = cKDTree(np.array(s)).query(w)[1]; out = []
    for i in range(n):
        f = F[q == i]
        if len(f) < 30: continue
        u, inv = np.unique(f, return_inverse=True); f = inv.reshape(-1, 3); v, vn_ = V[u], VN[u]; k = len(u); e = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); chave = e.min(1)*k+e.max(1); _, i1, ct = np.unique(chave, return_index=True, return_counts=True); b = e[i1[ct == 1]]; v = v.copy()
        for _ in range(3): A = np.zeros_like(v); c_ = np.zeros(k); [(np.add.at(A, b[:, p_], v[b[:, 1-p_]]), np.add.at(c_, b[:, p_], 1)) for p_ in (0, 1)]; j = c_ == 2; v[j] = v[j]*.5+A[j]/2*.5     # borda lisa
        W = np.concatenate([v, v-vn_*gross]); FF = [tuple(a) for a in f]+[tuple(a[::-1]+k) for a in f]+[(a[1], a[0], a[0]+k, a[1]+k) for a in b]; m = v.mean(0); n_ = vn_.mean(0); out.append((W, FF, m, n_/(np.linalg.norm(n_)+1e-9)))
    return out
