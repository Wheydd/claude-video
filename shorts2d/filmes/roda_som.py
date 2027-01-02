# som do vídeo-teste `roda` (45 s, sem voz): efeitos gravados (CC0) + sino sintetizado + trilha de roda_trilha.py
from reais import *
import wave, numpy as np
N=1350; o=np.zeros((int(SR*N/30)+SR,2))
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
# fora: vento contínuo; ponteiro; pulo; CLAC
for a,b,g in ((204,448,.34),(578,1000,.42),(1112,1272,.34)): poe(a,m("wind-2",(b-a)/30,90,1400,fi=.3,fo=.3),g)
for q in (204,217,230,243): poe(q,m("metalLatch",None,300,None),.5,0)
poe(256,m("clang-2",1.1,80,None,vel=.6,fo=.6),.6); poe(256,m("impactMetal_heavy_003",None,35,3000,vel=.5),.8); poe(262,m("creak3",.8,100,3000,vel=.6),.5)
for q in (328,354,380): poe(q,m("metalClick",None,400,None,vel=.7),.45)
poe(390,m("creak1",1.,100,2500,vel=.6),.35)
for a,b in ((458,482),(492,520),(528,544)): poe(a,m("creak2",.9,90,3000,vel=.6),.5,.2); poe(a+4,m("impactMetal_heavy_001",None,40,1500,vel=.5),.40,.2); poe(b,m("impactWood_heavy_002",None,40,1200,vel=.7),.45,.2)
for i,q in enumerate(range(614,676,9)): poe(q,m(f"footstep_wood_00{i%5}",None,None,None),.35,.2)
poe(728,m("whoosh-2",.6,100,None,vel=.8),.7); poe(742,m("impactMetal_heavy_003",None,40,3000,vel=.7),.9); poe(742,m("clang-3",1.1,80,None,vel=.8,fo=.6),.45); poe(750,m("creak3",.9,100,3000,vel=.6),.5)
for q in (806,842,878): poe(q,m("creak2",1.,90,3000,vel=.55),.60)
for q in (904,918,931,944): poe(q,m("whoosh-4",.5,60,2000,vel=.8),.4)
poe(958,m("impactMetal_heavy_000",None,35,4000,vel=.6),1.1); poe(958,m("mechanical-ratchet-heavy",.5,80,None,vel=.9,fo=.1),.7); poe(976,m("impactMetal_heavy_003",None,35,3500,vel=.5),1.15); poe(976,m("clang-2",1.3,80,None,vel=.55,fo=.7),.7)
def sino(g,T=4.2): t=np.arange(int(T*SR))/SR; x=sum(a*np.sin(2*np.pi*146.8*k*t+i)*np.exp(-t*d) for i,(k,a,d) in enumerate([(.5,.55,.5),(1,.9,.8),(1.19,.55,1.1),(1.5,.35,1.4),(2,.8,1.5),(2.51,.3,2.4),(3,.32,3),(4.1,.24,4.5),(5.4,.16,7),(6.8,.1,11)])); x[:60]*=np.linspace(0,1,60); x[-4000:]*=np.linspace(1,0,4000); return x*g/3
for j,q in enumerate((1033,1055,1077,1099,1121,1143)): g=[1.5,1.5,1.5,1.5,.9,.6][j]; poe(q,sino(g),1.); poe(q,m("impactMetal_heavy_003",None,60,2500,vel=.5),.4*g)
poe(1000,m("creak1",1.,90,2500,vel=.6),.5)
poe(1231,m("mechanical-ratchet-heavy",1.4,30,420,vel=.4,fi=.2,fo=.2),1.1); poe(1231,m("handleCoins",.9,300,2500,vel=.6),.3)
for q in (1274,1284,1295,1306,1318,1330): poe(q,m("metalLatch",None,250,None,vel=.8),.55,-.2)
poe(1272,m("mechanical-ratchet-heavy",1.5,60,900,vel=.5),.45); poe(1342,m("metalClick",None,300,None,vel=.6),.8)
o=np.tanh(o[:int(SR*N/30)]*1.1)
import subprocess; B="/tmp/claude-0/s/912631383763/scratchpad/"; M=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","audio/metodo/roda_mus.mp3","-f","s16le","-ac","2","-ar",str(SR),"-"],capture_output=True,check=True).stdout,"<i2").reshape(-1,2)/32768; M=np.pad(M,((0,max(0,len(o)-len(M))),(0,0)))[:len(o)]
e=np.convolve(np.abs(o).max(1)[::48],np.ones(250)/250,"same"); e=np.repeat(np.clip(e/.25,0,1),48)[:len(o)]; e=np.pad(e,(0,len(o)-len(e))); x=o*.95+M*.62*(1-.35*e)[:,None]; x[-900:]*=np.linspace(1,0,900)[:,None]; x/=np.abs(x).max()/.95
w=wave.open(B+"roda_raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
L=lambda f:float(subprocess.run(f"ffmpeg -hide_banner -i {f} -af ebur128 -f null - 2>&1 | tail -12 | grep ' I:'",shell=True,capture_output=True,text=True).stdout.split("I:")[1].split()[0])
subprocess.run(["ffmpeg","-y","-v","error","-i",B+"roda_raw.wav","-af",f"volume={-14-L(B+'roda_raw.wav')+.4}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"roda.wav"],check=True); print("LUFS",L(B+"roda.wav"))
