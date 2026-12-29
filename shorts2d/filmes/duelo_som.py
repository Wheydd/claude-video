# som da PRÉVIA do duelo (sem voz): trilha antiga já paga da `mina` + efeitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s
from lencol_som import passo_s, tensao, grilo
from bilhetes_som import tique
def chama_s(d): x=T(d); n=R(len(x)); return fade(norm(filt(n,60,700)*(.7+.3*np.sin(6.2832*7*x+2*np.sin(6.2832*1.7*x)))+.35*filt(R(len(x)),900,5000)*(rng.random(len(x)//400+1).repeat(400)[:len(x)]>.72)),.12,.35)
def sino(): return norm(eco(ding(196,2.2)+.6*ding(392,2.2)+.35*ding(523,2.2),.5,.35,2))
def assobio(d,f0,f1): x=T(d); f=f0+(f1-f0)*np.clip(x/d*1.6,0,1)+14*np.sin(6.2832*5.5*x); return fade(norm(np.sin(6.2832*np.cumsum(f)/SR)+.10*filt(R(len(x)),1200,3600)),.04,.12)
def freia(d=1.2): x=T(d); return fade(norm(np.sin(6.2832*np.cumsum(620*np.exp(-x*2.2)+45)/SR)+.4*filt(R(len(x)),100,900)*np.exp(-x*2)),.01,.3)
def zumbe(d,f=74): x=T(d); return fade(norm(np.sin(6.2832*f*x)+.5*np.sin(6.2832*f*1.505*x)+.25*np.sin(6.2832*f*4*x)*(.5+.5*np.sin(6.2832*.9*x))),.3,.4)
def gole(): x=T(.35); return fade(norm(filt(R(len(x)),500,2600)*(.5+.5*np.sin(6.2832*24*x))),.05,.08)
def batida(): x=T(.22); return norm(np.sin(6.2832*np.cumsum(70*np.exp(-x*9)+38)/SR)*np.exp(-x*14))
def rangido(d=.5): x=T(d); return fade(norm(filt(np.sign(np.sin(6.2832*np.cumsum(180+60*np.sin(6.2832*3*x))/SR)),400,2400)),.05,.1)
# sons de arma do ElevenLabs (audio/arma, 14 créditos). REGRA: a voz nunca imita tiro
def arq(n,ini=0,fim=None): y=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",A+f"/audio/arma/{n}.mp3","-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout,"<i2")/32768; y=y[int(ini*SR):int(fim*SR) if fim else None].copy(); y[-2400:]*=np.linspace(1,0,2400); return norm(y)
TB,TR,TJ,EN=arq("tiro1"),arq("tiro2",.07),arq("tiro_bar"),arq("engatilha",.28)
X=[(0,chama_s(1.9),.24,0),(4,EN,.34,.2),(4,metal(.4,1500),.12,.2),(252,chama_s(1.0),.26,0),(280,chama_s(.9),.16,0),(326,chama_s(1.2),.18,0),(880,chama_s(2.4),.24,0),(0,vento_s(3.0),.08,0),(6,batida(),.20,0),(28,voo(.9),.12,0),(94,voo(.4),.10,0),(110,voo(1.0),.10,0),(140,ding(1620,.6),.07,0),(170,tique(0),.2,0),(177,tique(1),.2,0),(184,sino(),.30,0),(208,rangido(),.06,-.2),(229,madeira(.6),.34,0),(229,impacto_s(.4),.22,0),(247,madeira(.6),.20,.3),
(252,assobio(.8,880,1180),.09,0),(252,tensao(2.4,58),.12,0),(268,batida(),.24,0),(276,batida(),.24,0),(290,gole(),.05,0),(304,vento_s(1.0),.14,0),(306,rangido(.6),.03,.2),(314,assobio(.6,1180,780),.08,0),(326,tensao(.45,80),.12,0),(339,voo(.3),.20,0),(340,metal(.4,1700),.16,0),(343,EN,.34,0),(372,clique(),.24,0),(376,voo(.6),.20,0),(392,zumbe(.5,96),.16,0),
(404,TB,.95,0),(406,voo(1.2),.20,0),(446,voo(2.0),.30,0),(512,freia(1.4),.30,0),(520,zumbe(8.4),.15,0),(562,ding(760,.6),.07,0),(612,gole(),.12,.1),(650,ding(1440,.7),.08,0),(682,ding(1802,1.2),.14,-.2),(686,rangido(.7),.05,-.2),
(772,voo(.45),.30,0),(783,metal(.7,900),.34,-.2),(783,madeira(.6),.26,-.2),(796,rangido(.6),.07,-.2),(833,impacto_s(.4),.20,0),(834,ding(420,.7),.09,0),(862,tensao(1.6,70),.18,0),(872,fade(norm(filt(R(int(SR*1.7)),1800,9000)),.2,.3),.12,0),(890,impacto_s(.8),.30,0),(902,metal(.35,1700),.16,0),(905,EN,.30,0),(924,voo(.5),.22,0),(942,TB,.80,0),
(1002,freia(1.0),.26,0),(1008,zumbe(7.2,82),.13,0),(1192,ding(2022,1.0),.13,0),(1210,arpejo((79,84,88),.07),.10,.2),(1346,chama_s(3.8),.30,0),(1348,impacto_s(.8),.26,0),(1344,tensao(3.6,58),.16,0),(1432,voo(.4),.20,0),(1432,EN,.32,0),
(1466,chama_s(1.6),.12,0),(1470,ding(660,1.2),.08,0),(1484,tensao(.9,80),.12,0),(1504,ding(2640,1.6),.26,-.1),(1505,arpejo((88,92,95,100),.045),.18,0),(1522,TR,1.0,-.1),(1524,clique(),.10,0),(1556,voo(1.6),.28,0),(1606,metal(.8,1500),.46,-.1),(1606,impacto_s(.7),.34,0),(1610,voo(.8),.20,-.2),(1638,ding(300,.6),.10,0),(1644,ding(520,.8),.08,0),(1692,voo(.4),.10,0),(1717,madeira(.6),.24,0),(1724,ding(1896,.4),.12,0),(1725,arpejo((72,76,79,84,88,91),.05),.17,0),(1756,vento_s(2.6),.14,0),(1760,assobio(.8,880,1180),.09,.1),(1786,assobio(.7,1180,780),.08,.1),(1818,tensao(.6,70),.12,0)]
X+=[(958+i*6,TB[:int(SR*1.4)],.62,(-1)**i*.12) for i in range(5)]
X+=[(1002+int((-2.35+.85*i-.46+3.4)/.036),ding(1500+i*180,.7),.12,.1) for i in range(5)]+[(1012+int((-2.35+.85*i-.46+3.4)/.036),metal(.35,2100+i*150),.17,.1) for i in range(5)]
X+=[(q,passo_s(),.13 if i%2 else .10,(-1)**i*.1) for i,q in enumerate(list(range(1004,1126,14))+list(range(1762,1789,14)))]
X+=[(1228,vento_s(1.0),.05,0),(1232,voo(.5),.26,0),(1242,voo(.4),.22,.2),(1252,voo(.4),.22,-.2),(1262,voo(.4),.20,0),(1284,impacto_s(.4),.18,0),(1292,ding(420,.8),.08,0),(1310,rangido(.4),.04,0)]+[(1235+i*4,ding(1600+i*180,.5),.10,(-1)**i*.1) for i in range(5)]
# tempos do filme novo: +72 da cena do café (252), +150 da cena do dono do bar
mp=lambda q: q if q<252 else q+72 if q<1340 else q+150
X=[(mp(q),a,g,p) for q,a,g,p in X if q<1756]
X+=[(252,voo(.4),.10,0),(256,gole(),.10,0),(300,ding(1440,.5),.05,.1)]+[(256+i*6,gole(),.05,.05) for i in range(6)]+[(308+i*7,passo_s(),.12,.2) for i in range(3)]
X+=[(1416+i*6,voo(.35),.16,(-1)**i*.3) for i in range(4)]+[(1436,assobio(.25,2400,1500),.10,.2),(1443,ding(2100,.9),.26,.1),(1443,metal(.35,2300),.22,.1),(1472,ding(880,.8),.08,0)]
X+=[(1908+i*9,passo_s(),.16,-.2+.04*i) for i in range(4)]+[(1906,rangido(.5),.06,-.3),(1961,madeira(.6),.20,0),(1961,ding(1650,.4),.10,0)]
X+=[(2012,voo(.35),.14,0),(2021,madeira(.6),.12,0),(2024,chama_s(2.0),.26,0),(2026,tensao(1.9,56),.20,0),(2036,ding(2640,1.6),.20,0),(2056,EN,.36,-.1)]
X+=[(2080,chama_s(.6),.10,0),(2100,ding(2200,.25),.06,0),(2106,ding(1700,.25),.05,0),(2112,ding(1200,.4),.05,0),(2104,EN[:int(.12*SR)],.20,-.1),(2113,EN[:int(.12*SR)],.20,-.1),(2122,EN[:int(.12*SR)],.20,-.1),(2126,tensao(1.7,52),.18,0)]+[(2130+i*13,batida(),.30,0) for i in range(4)]
X+=[(2180,TR,1.0,.1),(2184,voo(.9),.12,-.1),(2222,madeira(.6),.20,-.2),(2248,tensao(2.8,48),.16,0),(2268,madeira(.6),.26,.1),(2276,sino(),.26,0),(2314,chama_s(.8),.26,0)]+[(2282+i*14,batida(),.26,0) for i in range(4)]
if __name__=="__main__":
    N=2338; n=int(SR*N/30); M=load(S.V+"mina_mus.mp3") if hasattr(S,"V") else load("audio/metodo/mina_mus.mp3"); print("trilha",len(M)/SR,"s de",n/SR)
    c=int(51.9*SR); k_=int(.5*SR); u=(np.sin(np.linspace(0,np.pi/2,k_))**2)[:,None]; M=np.concatenate([M[:c],M[c:c+k_]*(1-u)+M[:k_]*u,M[k_:30*SR]]) # a trilha tem 54 s: volta ao começo na parede dos chapéus (e ajuda o laço)
    m=mus(M,n)
    if len(m)<n: m=np.concatenate([m,np.zeros((n-len(m),2))])
    a=np.abs(m[:,0])>.02; m*=.12/np.sqrt((m[a]**2).mean()); q_=np.arange(n)/SR*30; m*=np.interp(q_,[0, 248, 260, 316, 326, 394, 402, 462, 472, 512, 518, 580, 588, 838, 846, 932, 1072, 1078, 1196, 1294, 1298, 1414, 1420, 1490, 1492, 1496, 1570, 1610, 1616, 1654, 1670, 1678, 1706, 1754, 1760, 1784, 1790, 1840, 1846, 1900, 1906, 1990, 2012, 2030, 2090, 2122, 2172, 2216, 2242, 2316, 2338],[1, 1, 0.7, 0.7, 0.45, 0.45, 0.7, 0.35, 0.2, 0.6, 1, 1, 0.22, 0.22, 1, 1, 1, 0.28, 0.35, 0.35, 0.8, 0.8, 0.5, 0.8, 0.5, 0.95, 0.95, 0.8, 0.35, 0.15, 0.1, 0.2, 0.6, 0.6, 0.2, 0.3, 0.4, 0.4, 0.8, 0.8, 0.55, 0.5, 0.25, 0.12, 0.12, 0.05, 0, 0, 0.18, 0.35, 0.7])[:,None]; m[:200]*=np.linspace(0,1,200)[:,None]; fx=np.zeros((n,2))
    for q,s,g,p in X: i=int(q/30*SR); s=s[:n-i]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
    x=m+fx*.75; x/=max(1,np.abs(x).max()/.97); B=os.path.expanduser("~/canal/web3/f_duelo/"); os.makedirs(B,exist_ok=True); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
    r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
    g=-14-float(r("raw.wav").split("I:")[1].split()[0])+.4; subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(g,r("mix.wav"))
    l=lambda y,t:20*np.log10(np.sqrt((y[t*SR*4:(t+1)*SR*4]**2).mean())+1e-9); print("trilha/efeitos por 4 s:"," ".join(f"{l(m,t):.0f}/{l(fx,t):.0f}" for t in range(15)))
