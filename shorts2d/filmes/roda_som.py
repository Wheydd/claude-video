# som da cena-teste da torre: só efeitos gravados (CC0), sem voz e sem trilha
from reais import *
import wave, numpy as np
N=204; o=np.zeros((int(SR*N/30)+SR,2))
def poe(q,x,g,p=0):
    i=int(q/30*SR); x=np.asarray(x)*g; n=min(len(x),len(o)-i); o[i:i+n,0]+=x[:n]*min(1,1-p); o[i:i+n,1]+=x[:n]*min(1,1+p)
m=lambda k,*a,**b:r(k,*a,**b)
poe(0,m("wind-1",6.8,80,900,fi=.2,fo=.5),.10); poe(0,m("mechanical-ratchet-heavy",.5,80,None,vel=.8,fo=.1),.30,-.3)
for q in (2,5): poe(q,m("metalLatch",None,300,None),.28,-.2)
poe(6,m("wrench-1",.4,300,None),.34,-.3); poe(7,m("metalClick",None,500,None,vel=.8),.4,-.3); poe(9,m("creak2",.45,120,4000,vel=.8),.4,-.3); poe(18,m("whoosh-4",.5,60,2000,vel=.8),.35,-.3); poe(24,m("metalLatch",None,200,None,vel=.7),.25,-.2)
poe(32,m("impactMetal_heavy_003",None,35,3500,vel=.55),.95,-.2); poe(32,m("clang-2",1.1,80,None,vel=.7,fo=.6),.42,-.2); poe(32,m("impactWood_heavy_001",None,35,900,vel=.5),.8,-.2); poe(42,m("impactMetal_heavy_001",None,40,3000,vel=.6),.45,-.2)
rol=m("mechanical-ratchet-heavy",2.2,45,1400,vel=.55,fi=.3,fo=.2); poe(46,rol,.42,-.15); poe(50,m("wind-2",2.7,50,500,vel=.7,fi=.5,fo=.4),.55)
for i,q in enumerate(range(50,112,5)): poe(q,m(f"footstep_wood_00{i%5}",None,None,None,vel=1.15),.30,.15)
for i,q in enumerate(range(48,138,6)): poe(q,m(f"impactMetal_heavy_00{i%4}",None,60,1800,vel=.7),.16,-.15)
def quebra(q,g,p):
    poe(q,m("impactWood_heavy_000",None,50,None,vel=.75),g,p); poe(q,m("impactPlank_medium_000",None,120,None,vel=.9),g,p)
    for i in range(9): poe(q+2+i*2.3,m(f"impactWood_light_00{i%4}",None,200,None,vel=.9+.07*i),g*.45*(1-i*.08),p+(-1)**i*.2)
    poe(q+2,m("handleCoins",.7,500,None,vel=.9),g*.35,p)
quebra(66,.62,-.1); quebra(93,.62,-.1); quebra(131,.72,.2)
poe(113,m("chain-1",.6,200,None,vel=1.2),.35,.1); poe(113,m("whoosh-2",.6,100,None,vel=.8),.40,.1); poe(130,m("impactWood_heavy_002",None,40,1200,vel=.6),.6,.3)
poe(140,m("impactMetal_heavy_000",None,35,4000,vel=.55),1.0,.3); poe(140,m("clang-3",1.3,70,None,vel=.65,fo=.7),.45,.3); poe(158,m("creak3",.6,100,3000,vel=.7),.25,.3); poe(150,m("creak1",.7,150,4000),.18,0)
poe(184,m("impactMetal_heavy_002",None,35,3500,vel=.55),.75,.3); poe(184,m("impactWood_heavy_001",None,35,900,vel=.55),.6,.3); poe(188,m("money-coin-spin",.5,300,None,vel=.6,fo=.3),.22,.3)
o=np.tanh(o[:int(SR*N/30)]*1.25); o*=.89/np.abs(o).max(); w=wave.open("/tmp/claude-0/s/912631383763/scratchpad/torre.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype("<i2").tobytes()); print("ok",o.shape)
