# som do filme do ladrão educado: SEM voz e SEM gasto. Música de velho oeste e efeitos feitos só por código.
import viking_som as W; from viking_som import *
from chernobyl_som import explode
from mineiros_som import povo
from scipy.signal import lfilter, fftconvolve
import os, wave, subprocess
N=1660; n=N*SR//30; BAT=N/30/112; rg=np.random.default_rng(1875); hz=lambda m:440*2**((m-69)/12); _c={}
def corda(m,d=1.6,br=.5,g=.996): # violão: corda dedilhada (Karplus-Strong), br = brilho da palheta
    k=(m,d,br,g)
    if k in _c: return _c[k]
    p=SR/hz(m); K=int(p)-1; s=p-1-K; L=int(SR*d); e=np.zeros(L); q=int(p); r=rg.uniform(-1,1,q); r=lfilter([br],[1,-(1-br)],r); r-=r.mean(); e[:q]=r; h=int(p*.18); e[h:h+q]-=r*.8
    a=np.zeros(K+4); a[0]=1; w=np.convolve([.12,.76,.12],[1-s,s])*g; a[K:K+4]=-w; y=lfilter([1],a,e); _c[k]=fade(norm(y),.001,.08); return _c[k]
def assobio(m,d,m0=None): x=T(d+.12); f0=hz(m0) if m0 else hz(m)*.94; f=hz(m)+(f0-hz(m))*np.exp(-x/.028); f*=1+.009*np.sin(6.2832*5.4*x)*np.clip((x-.15)*4,0,1); ph=6.2832*np.cumsum(f)/SR; y=np.sin(ph)+.07*np.sin(2*ph)+.05*filt(rg.normal(size=len(x)),1500,4500); return fade(y,.035,.13)
def bordao(ms,d): x=T(d); y=sum(np.sin(6.2832*hz(m)*r*x+h*1.3+i)/h for i,m in enumerate(ms) for r in (.997,1.003) for h in range(1,7)); return fade(norm(lfilter([.08],[1,-.92],y)),.35,.4)
def casco(f=420): x=T(.09); return norm(np.sin(6.2832*f*x)*np.exp(-x*70)+.6*filt(rg.normal(size=len(x)),500,2600)*np.exp(-x*90))
def bumbo(): x=T(.3); return norm(np.sin(6.2832*(58*x+3*(1-np.exp(-x*30))))*np.exp(-x*13))
def caixinha(): x=T(.12); return norm(filt(rg.normal(size=len(x)),2500,9000)*np.exp(-x*38))
O=np.zeros((n,2)); REV=np.zeros((n,2))
def poe(b,s,g,p=0.,rv=.2): # b em batidas; o que passa do fim volta ao começo (laço)
    i=int(round(b*BAT*SR)); ix=(i+np.arange(len(s)))%n; e=np.stack([s*g*min(1,1-p),s*g*min(1,1+p)],1); np.add.at(O,ix,e); np.add.at(REV,ix,e*rv)
AC={"Dm":(38,[50,57,62,65]),"C":(36,[48,55,60,64]),"Bb":(34,[46,53,58,62]),"A":(33,[45,52,57,61]),"F":(41,[53,57,60,65]),"Gm":(43,[50,55,58,62]),"D":(38,[50,57,62,66]),"G":(43,[50,55,59,62])}
SEQ="Dm Dm Dm C Dm Gm Dm A Gm A Dm Bb F C Gm A Dm C Dm Gm Dm A F C Bb C Dm A".split()
#    0  gancho  2 galope   5 educado 6 tensao 8 graveto 10 galope 12 fogueira 14 cartazes 15 1883 17 foge 18 misterio 20 lavand. 21 porta 23 cadeia 24 repórter 26 sumiu
EST="as as ga ga ga pi te te pi pi ga ga fo fo cr te te ga mi mi ga ga fo fo pi pi as as".split()
for c in range(28):
    b=c*4; ba,vo=AC[SEQ[c]]; e=EST[c]
    if e in("ga","cr"):
        for q in range(4):
            poe(b+q,corda(ba+(7 if q%2 and SEQ[c]!="F" else 0),.9,.45),.50,-.05,.08); poe(b+q,bumbo(),.36 if e=="ga" else .2+.05*q,0,.02)
            for k,m in enumerate(vo[1:]): poe(b+q+.5+k*.012,corda(m,.45,.6),.19,.3,.12)
            poe(b+q+.5,caixinha(),.10,.2,.1)
            for h,v in((0,.16),(.5,.10),(.75,.15)): poe(b+q+h,casco(380 if h else 520),v,-.3,.12)
        for q in range(8): poe(b+q*.5,corda(vo[(0,2,1,3,2,3,1,2)[q]]+12,.5,.75),.13,-.45,.15) # banjo
    if e=="as":
        poe(b,corda(ba,3,.35),.46,0,.3); [poe(b+1+k*.5,corda(m+(12 if k>3 else 0),1.8,.5),.20,.25,.35) for k,m in enumerate((vo+[vo[1],vo[2]])[:6])]; poe(b,bordao([ba+12,vo[1],vo[3]],BAT*4.2),.12,0,.4)
    if e=="pi":
        for q in range(4): poe(b+q,corda(ba+12 if q%2==0 else ba+19-(12 if SEQ[c]=="F" else 0),.32,.4,.985),.42,-.1,.15); poe(b+q+.5,corda(vo[2],.22,.5,.98),.20,.3,.15); poe(b+q+.75,corda(vo[3],.22,.5,.98),.17,.3,.15)
        poe(b+3.5,casco(700),.12,.3,.3)
    if e=="te":
        poe(b,corda(ba,3,.6),.55,0,.4); poe(b,bordao([ba+12,ba+19],BAT*4.2),.16,0,.4); [poe(b+q*.25,corda(vo[2]+(1 if (q//4)%2 else 0),.3,.6),.06+.008*q,.3,.25) for q in range(16)]; [poe(b+q,bumbo(),.22+.05*q,0,.1) for q in range(4)]
    if e=="mi":
        poe(b,corda(ba,2.4,.35),.42,0,.35); [poe(b+q*.5,corda(vo[(1,2,3,2,1,3,2,3)[q]]+12,.7,.4),.12,(-1)**q*.3,.4) for q in range(8)]; poe(b,bordao([ba+12,vo[3]],BAT*4.2),.10,0,.4)
    if e=="fo":
        poe(b,corda(ba,3,.3),.40,0,.3); [poe(b+q*.5,corda(vo[(0,1,2,3,2,1,2,3)[q]],1.6,.35),.21,.15*(-1)**q,.35) for q in range(8)]
    if c in(7,15,21): [poe(b+3+k*.25,bumbo(),.3+.08*k,0,.1) for k in range(4)]
# melodia própria: (batida, nota, duração em batidas)
MEL=[(0,74,1.),(1,81,1.5),(2.5,79,.5),(3,77,.5),(3.5,76,.5),(4,77,1),(5,74,2.),(7,69,.5),(7.5,72,.5)]
ME2=[(0,74,.5),(.5,77,.5),(1,81,1),(2,79,.5),(2.5,77,.5),(3,79,1),(4,76,1.5),(5.5,72,.5),(6,76,1.5),(8,77,.5),(8.5,76,.5),(9,74,2)]
def canta(L,b0,v,p=.1):
    a=None
    for b,m,d in L: poe(b0+b,assobio(m,d*BAT*.95,a if d<=.5 else None),v,p,.5); a=m
canta(MEL,0,.20); canta(ME2,8,.17); canta(ME2,40,.17)
canta([(0,81,1),(1,82,.5),(1.5,81,.5),(2,79,1),(3,77,1),(4,79,1.5),(5.5,76,.5),(6,72,2)],48,.13,-.1)
canta([(0,77,.5),(.5,76,.5),(1,74,1),(2,77,1),(3,81,1),],68,.16); canta([(0,81,.5),(.5,79,.5),(1,77,1),(2,81,1),(3,86,1),(4,85,1),(5,81,1),(6,79,.5),(6.5,77,.5),(7,76,1)],80,.17)
canta([(0,81,1.5),(1.5,79,.5),(2,77,1),(3,81,1),(4,79,1.5),(5.5,76,.5),(6,79,2)],88,.13,-.1)
canta([(0,74,1.),(1,81,1.5),(2.5,79,.5),(3,77,1),(4,76,1),(5,73,1),(6,76,1.),(7,73,1)],104,.20)
L=int(1.5*SR); x=np.arange(L)/SR
def sala(M): I=[filt(np.random.default_rng(s).normal(size=L),250,6000)*np.exp(-x*3.6) for s in(1,2)]; return np.stack([(lambda y:(y[:n]+np.pad(y[n:],(0,n-(len(y)-n)))))(fftconvolve(M[:,k],I[k]/np.sqrt((I[k]**2).sum()))) for k in(0,1)],1)
MUS=O+.9*sala(REV)
def pocoto(d,v=2.6): o=np.zeros(int(SR*(d+.3))); [o.__setitem__(slice(i,i+len(s)),o[i:i+len(s)]+s*a) for q in range(int(d*v)) for h,a,f in((0,1,480),(.28,.7,380),(.42,.9,420)) for s in(casco(f),) for i in(int((q+h)/v*SR),)]; return fade(norm(o),.05,.4)
def tiro(): x=T(1.2); return norm(rg.normal(size=len(x))*np.exp(-x*26)+.8*filt(rg.normal(size=len(x)),80,900)*np.exp(-x*6)+.9*np.sin(6.2832*(70*x+4*(1-np.exp(-x*25))))*np.exp(-x*9))
def relincho(d=1.1): x=T(d); u=x/d; f=(900-420*u)*(1+.10*np.sin(6.2832*13*x)); ph=6.2832*np.cumsum(f)/SR; return fade(norm(filt(sum(np.sin(h*ph)/h for h in range(1,7))*(.6+.4*np.sin(6.2832*13*x)),500,3800)+.15*filt(rg.normal(size=len(x)),900,4000)),.04,.3)
def fogo_s(d): x=T(d); y=.35*norm(filt(rg.normal(size=len(x)),200,1400)); [y.__setitem__(slice(i,i+500),y[i:i+500]+rg.uniform(.3,1)*rg.normal(size=500)*np.exp(-np.arange(500)/70)) for i in rg.integers(0,len(x)-600,int(d*9))]; return fade(norm(y),.2,.3)
X=[(0,vento_s(2.),.10,0),(24,passos(3,2.6),.10,-.4),(52,ding(1568,.5),.10,-.3),(56,bril(1.),.05,-.3),(65,zum(),.16,0),(68,estalo(),.16,0),(72,relincho(),.13,-.3),(80,impacto_s(.6),.16,0),
 (104,pocoto(3.2),.26,0),(104,ranger(1.1),.06,.2),(118,zum(),.14,0),(134,vento_s(1.6),.14,0),(200,pocoto(1.4),.24,-.2),(204,passos(5,5.),.10,.4),(236,ranger(.6),.12,-.2),(238,vento_s(.6),.14,-.2),(240,relincho(.8),.09,-.1),
 (302,ding(880,.4),.08,0),(338,ding(988,.4),.08,0),(382,batida(80,.4),.20,0)]+[(402+i*3,metal(.35,1500+i*60),.10,.3) for i in range(6)]+[(403+i*3,papel(.2),.10,.3) for i in range(6)]+[(432,impacto_s(.6),.16,0),(434,coracao(.8,2.4),.22,0),
 (470,zum(),.20,0),(488,impacto_s(1.),.40,.1),(489,madeira(.7),.24,.1),(490,metal(.8,900),.14,.1),(492,arpejo((74,78,81,86),.05),.10,.1),
 (520,passos(5,3.6),.14,0),(524,zum(),.10,.4),(558,papel(.4),.20,0),(561,estalo(),.20,0),(584,ding(392,.5),.16,0),(590,ding(370,.8),.16,0),
 (614,pocoto(3.),.20,-.3),(616,passos(16,5.6),.12,.2),(652,relincho(1.),.09,-.3),(708,fogo_s(3.2),.16,.2),(708,grilos(3.),.035,-.4),(716,papel(1.3),.08,0),(768,ranger(.35),.12,0),(772,papel(.5),.14,0),(776,arpejo((69,74,77,81,86),.06),.14,0)]
X+=[(810+i*9,batida(95,.3),.30,(-1)**i*.2) for i in range(5)]+[(810+i*9,papel(.25),.16,(-1)**i*.2) for i in range(5)]+[(820+i*3,estalo(),.06,0) for i in range(9)]+[(855,impacto_s(.8),.30,0),(856,ding(1318,.8),.12,0),
 (902,vento_s(2.),.12,0),(940,passos(3,3.4),.08,.4),(956,metal(.3,700),.14,.4),(966,tiro(),.62,.2),(970,vento_s(1.),.10,0),(976,ding(330,.7),.10,-.1),
 (1002,passos(7,5.6),.14,.3),(1006,vento_s(1.6),.12,0),(1034,ding(1175,.5),.07,0),(1056,impacto_s(.4),.12,0),(1058,bril(1.),.08,0),(1084,papel(.4),.14,.1),(1112,zum(),.16,0),(1118,arpejo((62,68,74,80),.07),.14,0),(1119,impacto_s(.6),.16,0),
 (1166,passos(16,5.2),.12,0)]+[(1170+i*6,ding(620+i*45,.3),.05+.003*i,0) for i in range(13)]+[(1249,impacto_s(.6),.22,0),(1250,ding(1568,.7),.14,0),(1264,batida(140,.2),.26,0),(1269,batida(140,.2),.26,0),(1275,ranger(.6),.16,.2),(1292,arpejo((65,69,72,77),.06),.12,.2),(1327,impacto_s(.7),.24,0),(1328,ding(233,1.),.16,0),
 (1354,metal(1.3,420),.24,0),(1355,impacto_s(.8),.28,0)]+[(1367+i*13,papel(.3),.20,.2) for i in range(4)]+[(1388,ding(1175,.6),.09,0),(1430,povo(1.),.06,-.3),(1434,papel(.3),.10,-.3),(1467,ding(294,.5),.12,.2),(1512,impacto_s(.6),.16,0),(1520,povo(1.),.10,-.3),
 (1540,vento_s(2.6),.16,0),(1546,passos(5,2.2),.08,0),(1576,zum(),.12,0),(1582,arpejo((86,81,77,74,69),.08),.12,0),(1586,pocoto(1.2,1.6),.06,-.4),(1612,vento_s(1.4),.12,0),(1630,relincho(.7),.05,-.4),(1644,zum(),.12,0)]
def mede(M): return 20*np.log10(np.sqrt((M**2).mean())+1e-9)
if __name__=="__main__":
    F=np.zeros((n,2))
    for q,s,g,p in X: i=int(q/30*SR); ix=(i+np.arange(len(s)))%n; np.add.at(F,ix,np.stack([s*g*min(1,1-p),s*g*min(1,1+p)],1))
    M=MUS*10**(-19/20)/np.sqrt((MUS**2).mean()); F*=1.0; M*=10**(np.interp(np.arange(n)/SR*30,[0,290,296,514,522,610,618,1074,1080,1164,1170,1428,1434,1536,1544,1660],[0,0,4,3,4,4,0,0,4,4,0,0,6,6,0,0])/20)[:,None]; f=np.arange(n)/SR*30; vol=[0,0]
    env=np.maximum.reduceat(np.abs(F).max(1),np.arange(0,n,480)); env=np.convolve(env,np.ones(12)/12,"same"); M*=(1-.35*np.clip(np.interp(np.arange(n),np.arange(len(env))*480,env)/.25,0,1))[:,None]
    B=os.path.expanduser("~/canal/web3/f_poeta/"); os.makedirs(B,exist_ok=True); mix=np.tanh((M+F)*1.0)
    w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes()); w.close()
    med=lambda p:float([l for l in subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("\n") if " I:" in l][-1].split()[1]); g=-14-med(B+"raw.wav")+.4
    subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.76:level=false","-ar",str(SR),B+"mix.wav"],check=True)
    print(subprocess.run(f"ffmpeg -hide_banner -i {B}mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|LRA:|Peak:'",shell=True,capture_output=True,text=True).stdout,"ganho",g)
    S=[0,104,200,292,372,458,518,614,708,806,900,1000,1076,1166,1260,1354,1430,1540,1660]
    for a,b in zip(S,S[1:]): i,j=a*SR//30,b*SR//30; print(f"{a:5d} musica {mede(M[i:j]):6.1f} fx {mede(F[i:j]):6.1f}")
    for m in(38,50,62,74): s=corda(m,1.6); s=np.pad(s,(0,SR*8)); q=np.abs(np.fft.rfft(s)); k0=hz(m)*len(s)/SR; w=q[int(k0*.96):int(k0*1.04)]; print(m,"desafino (cents)",round(1200*np.log2((int(k0*.96)+w.argmax())/k0),1))
