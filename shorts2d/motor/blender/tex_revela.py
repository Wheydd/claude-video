# tex_revela.py: EXR das texturas de natureza -> cor (com recorte) e normal para o motor (motor/web/tex)
import numpy as np, OpenEXR, os, sys; from PIL import Image; from scipy import ndimage as nd
O = os.path.expanduser("~/canal/work/tex/"); W = sys.argv[1]
for q in sys.argv[2:]:
    ch = {k: v.pixels for p in OpenEXR.File(O+q+".exr", separate_channels=True).parts for k, v in p.channels.items()}; f = lambda s: next(v for k, v in ch.items() if k.endswith(s)).astype("f")
    C = np.stack([f("Combined."+c) for c in "RGB"], -1); A = np.clip(f("Combined.A"), 0, 1); N = np.stack([f("Normal."+c) for c in "XYZ"], -1); solido = q in ("chao", "grama")
    x = C/np.maximum(A, 1e-3)[..., None]; x = np.clip(x*1.15, 0, 1)**(1/2.2)
    if solido: N[N[..., 2] < 0] *= -1; n = N/np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-6); Image.fromarray((n*[127, -127, 127]+127.5).clip(0, 255).astype("uint8")).save(W+q+"_n.jpg", quality=93); Image.fromarray((x*255).astype("uint8")).save(W+q+".jpg", quality=92)
    else:
        i = nd.distance_transform_edt(A < .6, return_distances=False, return_indices=True); x = x[tuple(i)]; N = N[tuple(i)]; s = np.where(N[..., 2:] < 0, -1, 1); n = N*s; n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6)
        Image.fromarray(np.dstack([x*255, A*255]).astype("uint8")).save(W+q+".png"); Image.fromarray((n*[127, -127, 127]+127.5).clip(0, 255).astype("uint8")).save(W+q+"_n.jpg", quality=92)
    print(q, x.shape)
