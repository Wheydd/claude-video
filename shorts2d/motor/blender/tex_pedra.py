# tex_pedra.py: texturas de construção que emendam (sem Blender): marmore (blocos claros), pedraj (muralha japonesa de pedras), telhaj (telha cinza japonesa), telhar (telha de barro), trilha (terra batida), nuv0..3 (nuvens com luz)
# uso: python3 motor/blender/tex_pedra.py motor/web/tex/ [nomes]
import numpy as np, sys; from PIL import Image; from scipy import ndimage as nd
W = sys.argv[1]; Q = sys.argv[2:] or ["marmore", "pedraj", "telhaj", "telhar", "trilha", "nuv0", "nuv1", "nuv2", "nuv3"]; n = 1024
def pn(cut, seed, p=1.6, n=n):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n)*n; k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1; a = np.real(np.fft.ifft2(np.fft.fft2(r.normal(size=(n, n)))*k**-p*(k > cut))); return (a-a.mean())/a.std()
def sm(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def salva(q, c, h, f=.1):
    dx = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*f; dy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*f; l = 1/np.sqrt(dx**2+dy**2+1)
    Image.fromarray(np.clip(c, 0, 255).astype("uint8")).save(W+q+".jpg", quality=93); Image.fromarray(np.clip(np.stack([127.5-dx*l*127, 127.5-dy*l*127, 127.5+l*127], -1), 0, 255).astype("uint8")).save(W+q+"_n.jpg", quality=94)
Y, X = np.mgrid[0:n, 0:n]; mix = lambda a, b, k: a*(1-k[..., None])+np.array(b, float)*k[..., None]
if "marmore" in Q:
    R = np.random.default_rng(3); L = 8; hb = n//L; j = Y//hb; col = np.zeros((n, n)); d = np.full((n, n), 99.); idc = np.zeros((n, n))
    wob = pn(2, 8, 1.6)*1.3
    for r in range(L):
        c = np.sort((np.arange(4)*n/4+R.uniform(-34, 34, 4)+(r % 2)*n/8) % n); m = j == r; x = X[m]; q = np.searchsorted(c, x) % 4; idc[m] = r*4+q; dd = np.min(np.abs((x[:, None]-c[None]+n/2) % n-n/2), 1); d[m] = np.minimum(dd, np.minimum(Y[m] % hb, hb-Y[m] % hb))
    d = d+wob; e = sm(1.5, 8, d); tom = R.normal(0, 1, 40)[idc.astype(int)]; ve = np.abs(pn(2, 5, 1.7)+.25*pn(12, 6, 1.2)); veia = np.exp(-(ve/.055)**2); f = pn(30, 7, .9); g = pn(1, 9, 1.8)
    c = np.array([233, 224, 208.])*(1+.045*tom+.022*f+.03*g)[..., None]; c = mix(c, [236, 212, 176], np.clip(.18+.16*tom, 0, .5)); c = mix(c, [168, 160, 158], veia*.42); c = mix(c, [128, 110, 88], (1-e)*.80); c = mix(c, [186, 162, 124], np.clip(pn(2, 21, 1.5)-1.1, 0, 1)*.4)
    salva("marmore", c, e*9+f*.35+tom*1.2*e-veia*.6)
if "pedraj" in Q:
    R = np.random.default_rng(12); P = []; 
    while len(P) < 74:
        p = R.uniform(0, n, 2); s = R.uniform(.75, 1.5)
        if all(np.hypot((p[0]-q[0]+n/2) % n-n/2, ((p[1]-q[1]+n/2) % n-n/2)*1.35) > 62*(s+q[2])/1.6 for q in P): P.append((*p, s))
        elif R.random() < .002: P.append((*p, .6))
    wx, wy = pn(3, 31, 1.7)*9, pn(3, 32, 1.7)*9; D = []
    for x, y, s in P: dx = (X+wx-x+n/2) % n-n/2; dy = ((Y+wy-y+n/2) % n-n/2)*1.35; D.append(np.maximum(np.abs(dx), np.abs(dy))*.45+np.hypot(dx, dy)*.62-s*34)
    D = np.array(D); o = np.argsort(D, 0)[:2]; d1 = np.take_along_axis(D, o[:1], 0)[0]; d2 = np.take_along_axis(D, o[1:2], 0)[0]; i = o[0]; e = d2-d1; k = sm(1, 17, e); t = R.normal(0, 1, len(P))[i]; a = R.uniform(0, 6.28, len(P))[i]; f = pn(14, 33, 1.0); g = pn(40, 34, .7); px = np.array([p[0] for p in P])[i]; py = np.array([p[1] for p in P])[i]; tl = (np.cos(a)*((X-px+n/2) % n-n/2)+np.sin(a)*((Y-py+n/2) % n-n/2))/60
    c = np.array([150, 144, 134.])*(1+.13*t+.07*f+.05*g+.05*tl)[..., None]; c = mix(c, [176, 156, 124], np.clip(.25*R.normal(0, 1, len(P))[i], 0, .5)); mu = np.clip(pn(3, 35, 1.4)-.7, 0, 1)*(.5+.5*(1-k)); c = mix(c, [92, 116, 60], mu*.7); c = mix(c, [40, 36, 32], (1-k)*.88); lq = np.clip(pn(8, 37, 1.1)-1.5, 0, 1); c = mix(c, [206, 204, 186], lq*.6)
    salva("pedraj", c, k*17+f*1.1+g*.5+tl*4*k)
for q, cs, seed in (("telhaj", [(92, 104, 120), (60, 70, 86), (150, 162, 176)], 41), ("telhar", [(196, 104, 62), (150, 66, 40), (232, 160, 108)], 51)):
    if q in Q:
        nx, ny = 8, 6; u = (X/n*nx) % 1; v = (Y/n*ny) % 1; ci = (Y*ny//n)*nx+(X*nx//n); R = np.random.default_rng(seed); t = R.normal(0, 1, nx*ny)[ci]; ca = np.sqrt(np.clip(1-((u-.5)/.30)**2, 0, 1)); vale = 1-ca; h = ca*.9+.16*(1-v)+.0; f = pn(20, seed+1, 1.0); c = np.array(cs[0], float)*(1+.12*t+.07*f)[..., None]; c = mix(c, cs[1], np.clip(vale*.62, 0, 1)); c = mix(c, cs[2], sm(.75, 1, ca)*.35); bor = np.exp(-((v-.97)/.028)**2); c = mix(c, [24, 20, 26], bor*.75); c = mix(c, cs[2], np.exp(-((v-.90)/.03)**2)*ca*.5); c = mix(c, [96, 110, 60], np.clip(pn(3, seed+3, 1.4)-1.3, 0, 1)*.45); salva(q, c, h*34+f*.5-bor*8, .10)
if "trilha" in Q:
    f, g, a = pn(1, 61, 1.7), pn(24, 62, .9), pn(60, 63, .5); c = np.array([196, 160, 112.])*(1+.10*f+.05*g+.05*a)[..., None]; h = f*2+g*.9+a*.5; R = np.random.default_rng(64)
    for i in range(520):
        x, y = R.uniform(0, n, 2); r = R.uniform(2.5, 9)*(1 if i % 9 else 1.8); dx = (X[:60, :60]-30); dy = (Y[:60, :60]-30); an = R.uniform(0, 3.1); d = np.hypot(dx*np.cos(an)+dy*np.sin(an), (dy*np.cos(an)-dx*np.sin(an))*R.uniform(1.1, 1.8))/r; m = sm(1.05, .8, d); so = sm(1.5, .9, np.hypot(dx-2, dy-3)/r)*.35; I = np.ix_((np.arange(60)+int(y)) % n, (np.arange(60)+int(x)) % n); co = np.array([170, 156, 138])*R.uniform(.75, 1.25); c[I] = c[I]*(1-so[..., None]); c[I] = c[I]*(1-m[..., None])+co*(1.1-.25*d.clip(0, 1))[..., None]*m[..., None]; h[I] += m*np.sqrt(np.clip(1.1-d**2, 0, 1))*r*.9
    salva("trilha", c, h, .12)
for q in Q:
    if not q.startswith("nuv"): continue
    s = int(q[3:]); R = np.random.default_rng(100+s); nx, ny, nz = 360, 190, 110; f = lambda sz, sd: nd.zoom(np.random.default_rng(sd).normal(size=[max(2, int(v/sz)+3) for v in (nz, ny, nx)]), [sz]*3, order=1)[:nz, :ny, :nx]
    z, y, x = np.mgrid[0:nz, 0:ny, 0:nx].astype("f"); D = np.full((nz, ny, nx), -9., "f"); nb = [15, 11, 19, 9][s]
    for i in range(nb*2):
        t = R.uniform(-1, 1); alt = (1-t*t)**.8; r = R.uniform(20, 44)*(1-.42*abs(t)); D = np.maximum(D, 1-np.sqrt(((x-nx/2-t*nx*.34)/r)**2+((y-ny*.80+R.uniform(0, 1)*alt*ny*.46)/r)**2+((z-nz/2+R.normal(0, 9))/r)**2))
    D = D+.20*f(22, s*9+1)+.13*f(10, s*9+2)+.075*f(4.6, s*9+3)+.035*f(2, s*9+4); D -= np.clip((y-ny*.80)/22, 0, 3); bo = lambda v, m: sm(0, 14, np.minimum(v, m-1-v)); D = np.clip(D*2.2, 0, 1)*bo(x, nx)*bo(y, ny)*bo(z, nz)*.15
    # luz de cima e da direita: soma da densidade no caminho até o sol
    sh = np.zeros_like(D); q2 = D.copy()
    for k in range(1, 34): sh += nd.shift(D, (-k*.9*0, k*1.6, -k*.95), order=0, mode="constant")*1.9; 
    T = np.exp(-sh*.55); amb = .5+.5*np.clip(1-(y/ny), 0, 1); tr = np.ones((ny, nx), "f"); C = np.zeros((ny, nx, 3), "f"); sol = np.array([1.0, .965, .90]); so = np.array([.60, .70, .86])
    for k in range(nz-1, -1, -1): a = 1-np.exp(-D[k]*1.5); C += (tr*a)[..., None]*(sol*(T[k]*(1.10-.25*T[k])*.72)[..., None]+so*(.46+.22*amb[k])[..., None]); tr *= 1-a
    A = 1-tr; C = C/np.maximum(A, 1e-3)[..., None]; im = Image.fromarray(np.dstack([C.clip(0, 1)*255, (A*255).clip(0, 255)]).astype("uint8")).resize((nx*3, ny*3), Image.BICUBIC); im.save(W+q+".png")
    Image.new("RGB", (4, 4), (127, 127, 255)).save(W+q+"_n.jpg")
print("ok")
