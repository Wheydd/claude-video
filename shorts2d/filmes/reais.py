# sons GRAVADOS (CC0, ver audio/reais/FONTES.md) para os filmes: r("clang-1", dur, lo, hi) -> mono normalizado
from mina_som import *
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"audio/reais/"); _c={}
def r(n,d=None,lo=None,hi=None,ini=0,fi=.004,fo=.05,vel=1.,cai=0):
    if n not in _c: _c[n]=load(D+n+".mp3").mean(1)
    x=_c[n][int(ini*SR):]
    if vel!=1: x=np.interp(np.arange(0,len(x)-1,vel),np.arange(len(x)),x)
    if d and len(x)<d*SR: # repete com emenda macia
        k=int(min(.25*SR,len(x)//3)); y=x.copy(); w=np.sqrt(np.linspace(0,1,k))
        while len(y)<d*SR: y=np.concatenate([y[:-k],y[-k:]*w[::-1]+x[:k]*w,x[k:]])
        x=y
    x=x[:int(d*SR)].copy() if d else x.copy()
    if lo or hi: x=filt(x,lo or 25,hi or 18000)
    if cai: x*=np.exp(-np.arange(len(x))/SR*cai)
    a,b=min(int(fi*SR),len(x)//3),min(int(fo*SR),len(x)//2); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return norm(x)
