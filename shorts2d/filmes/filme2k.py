# Montagem 2K (1440x2560) com narração, música e efeitos. Quadros em ~/canal/web3/f_<n>/frames (render.mjs ... 1440).
#   python3 filme2k.py tunel saida.mp4 | tunel --quadros 0,50 saida.jpg | tunel --palavras
# O texto da legenda e a cor de cada filme ficam em <n>_leg.py: SEG=[(ini,fim,"texto")], ACT, N, CY.
#   no texto: "//" troca de cartela, "/" quebra linha, *dourado*, palavra|falada quando a escrita difere da fala (164|cento-e-sessenta-e-quatro)
import sys, os, re, subprocess, importlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H = 1440, 2560; E = W/1080
FT = ImageFont.truetype(os.path.expanduser("~/canal/fonts/ArchivoBlack-Regular.ttf"), round(84*E)); GOLD = (255, 206, 84); WH = (255, 255, 255); px = lambda v: round(v*E)
NOME = sys.argv[1]; M = importlib.import_module(NOME+"_leg"); N = M.N; B = os.path.expanduser(f"~/canal/web3/f_{NOME}/")
def peso(w): return max(1, len(re.findall(r"[aeiouáéíóúâêôãõàü]+", w.lower())))+.35
def cartelas():
    C = []
    for a, b, txt in M.SEG:
        toks = [t for t in txt.split() if t not in ("/", "//")]; P = [peso(t.split("|")[-1]) for t in toks]; tot = sum(P); t = a; card = [[]]; on = False; novo = True
        for tk in txt.split():
            if tk == "//": C.append(card); card = [[]]; continue
            if tk == "/": card.append([]); continue
            d = getattr(M, "RITMO", 1)*(b-a)*peso(tk.split("|")[-1])/tot; w = tk.split("|")[0]; ouro = "*" in w; card[-1].append((w.replace("*", "").replace("_", " "), GOLD if ouro else WH, t)); t += d
        C.append(card)
    out = []
    for i, c in enumerate(C):
        s = c[0][0][2]; fim = C[i+1][0][0][2] if i+1 < len(C) else N/30; seg_fim = next(b for a, b, _ in M.SEG if s < b-1e-6 and s >= a-1e-6); ult = min(fim, max(seg_fim+.30, 0) if fim > seg_fim else fim); out.append((s, ult, c))
    return out
CAP = cartelas(); IM = {}
def word(w, c):
    if (w, c) not in IM:
        b = FT.getbbox(w, stroke_width=px(12)); im = Image.new("RGBA", (b[2]-b[0]+px(48), px(144))); p = (px(24)-b[0], px(14))
        ImageDraw.Draw(im).text((p[0], p[1]+px(7)), w, font=FT, fill=(12, 8, 20, 170), stroke_width=px(12), stroke_fill=(12, 8, 20, 170)); im = im.filter(ImageFilter.GaussianBlur(6*E))
        ImageDraw.Draw(im).text(p, w, font=FT, fill=c+(255,), stroke_width=px(10), stroke_fill=(16, 11, 22, 255)); IM[(w, c)] = im
    return IM[(w, c)]
GR = [np.random.default_rng(s).normal(0, 1, (1920//2, 1080//2)).astype(np.float32) for s in range(6)]; GR = [np.asarray(Image.fromarray(x).resize((W, H), Image.BICUBIC)) for x in GR]
def film(a, i):
    v = np.concatenate([np.ravel(q) for q in M.ACT[0][1:]]).astype(float)
    for c, *p in M.ACT[1:]: t = min(1, max(0, (i-c+8)/16)); t = t*t*(3-2*t); v = v+(np.concatenate([np.ravel(q) for q in p])-v)*t
    g, sh, sat = v[:3], v[3:6], float(v[6]); x = np.asarray(a, np.float32)
    s = a.resize((180, 320), Image.BILINEAR); y = np.clip(np.asarray(s, np.float32)-178, 0, None)*(255/77); bl = Image.fromarray(y.astype(np.uint8)); bl = Image.blend(bl.filter(ImageFilter.GaussianBlur(5)), bl.filter(ImageFilter.GaussianBlur(16)), .5).resize((W, H), Image.BILINEAR)
    x = 255-(255-x)*(255-np.asarray(bl, np.float32)*.13)/255; l = x@np.float32([.299, .587, .114]); L = l[..., None]; x = L+(x-L)*np.float32(sat); x = x*np.float32(g)+np.float32(sh)*(1-L/255)**2*.45
    x += (np.roll(GR[i % 6], (i*37 % H, i*53 % W), (0, 1))*(.7+1.0*np.exp(-((l-105)/85)**2)))[..., None]
    return Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))
def comp(i):
    a = film(Image.open(f"{B}frames/f{i:05d}.jpg").convert("RGB"), i).convert("RGBA"); T = i/30
    for s, z, L in CAP:
        if not s-.05 <= T < z-(.05 if any(abs(z-s2) < 1e-6 for s2, _, _ in CAP) else 0): continue  # o cartão novo entra .05 s antes: o velho sai junto
        sp = px(27); wid = [sum(FT.getlength(w) for w, _, _ in l)+sp*(len(l)-1) for l in L]; sc = min(1, px(990)/max(wid)); lay = Image.new("RGBA", (W+px(600), px(360)))
        for r, l in enumerate(L):
            x = lay.width/2-wid[r]/2; y = px(180)-len(L)*px(53)+r*px(106)
            for w, c, t in l:
                k = max(0, min(1, (T-t+.05)*30/4+.25)) if i else 1.0 if t < .01 else 0; k = 1-(1-k)**3
                if k > 0 and T >= t-.05:
                    im = word(w, c); q = 1+.06*np.sin(min(1, (T-t+.05)*30/7)*np.pi)
                    if q > 1.005: im = im.resize((int(im.width*q), int(im.height*q)), Image.BICUBIC)
                    if k < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v*k)))
                    b = word(w, c); lay.alpha_composite(im, (max(0, int(x-px(24)-(im.width-b.width)/2)), max(0, int(y-px(14)-(im.height-b.height)/2))))
                x += FT.getlength(w)+sp
        if sc < 1: lay = lay.resize((int(lay.width*sc), int(lay.height*sc)), Image.LANCZOS)
        out = 1 if any(abs(z-s2) < .1 for s2, _, _ in CAP) or z >= N/30-.01 else min(1, (z-T)*30/3)
        if out < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v*out)))
        cx = (lay.width-W)//2; lay = lay.crop((cx, 0, cx+W, lay.height)); a.alpha_composite(lay, (0, px(M.CY(T, len(L)) if callable(M.CY) else M.CY)-lay.height//2))
    return a.convert("RGB")
P = 4
def part(k):
    a, b = N*k//P, N*(k+1)//P; o = f"{B}p{k}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "20.5", "-maxrate", "18M", "-bufsize", "24M", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", o], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(comp(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; return o
if __name__ == "__main__":
    if sys.argv[2] == "--palavras":
        for s, z, L in CAP: print(f"{s:6.2f}-{z:6.2f}", " / ".join(" ".join(w for w, _, _ in l) for l in L))
        sys.exit()
    if sys.argv[2] == "--quadros":
        q = [int(x) for x in sys.argv[3].split(",")]; c = min(8, len(q)); s = Image.new("RGB", (c*330, -(-len(q)//c)*586))
        with ProcessPoolExecutor(4) as X:
            for j, im in enumerate(X.map(comp, q)): s.paste(im.resize((326, 580)), (j % c*330, j//c*586))
        s.save(sys.argv[4], quality=90); sys.exit()
    with ProcessPoolExecutor(P) as X: ps = list(X.map(part, range(P)))
    open(B+"l.txt", "w").write("".join(f"file '{p}'\n" for p in ps))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", B+"l.txt", "-i", B+"mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{N/30}", "-movflags", "+faststart", sys.argv[2]], check=True)
