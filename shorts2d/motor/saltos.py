import numpy as np, os, sys; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
B=os.path.expanduser(f"~/canal/web3/f_{sys.argv[1]}/frames/")
def im(i):
    p=f"{B}f{i:05d}.jpg"
    if not os.path.exists(p): return None
    a=Image.open(p); a.draft("L",(270,480)); return np.asarray(a.convert("L").resize((108,192)),float)
with ThreadPoolExecutor(2) as X: A=list(X.map(im,range(1500)))
m=[0]+[abs(A[i]-A[i-1]).mean() if A[i] is not None and A[i-1] is not None else 0 for i in range(1,1500)]
if A[-1] is not None: print(sys.argv[1],"loop",round(float(abs(A[0]-A[-1]).mean()),1))
print("picos",[(i,round(float(m[i]),1)) for i in range(2,1499) if m[i]>1.9*max(m[i-1],m[i+1]) and m[i]>2]); print("parados",[i for i in range(2,1499) if m[i]<.01 and m[i-1]<.01 and A[i] is not None])
print("escuros",[i for i in range(1500) if A[i] is not None and A[i].mean()<22])
