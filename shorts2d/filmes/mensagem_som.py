# som do filme `mensagem` (modo prévia, sem voz, 0 crédito): motores sintetizados + tiros e objetos GRAVADOS + graves de explosão + trilha de tensão feita aqui
import sys, json; from arvore_som import tiro, r, load, SR, D, os, np, filt, norm
import wave, subprocess
N=1579; PU=28; Q=lambda q:q+PU if q>=1034 else q # a tomada da bazuca ganhou 28 quadros: os tempos abaixo de 1034 em diante são os antigos, Q passa para os novos
 L=int(SR*N/30); t=np.arange(L)/SR; fn=t*30; fr=np.interp(fn,[0,1008,1062,1579],[0,1008,1034,1551]); rg=np.random.default_rng(9); fx=np.zeros((L,2)); mu=np.zeros((L,2))
cv=lambda K:np.interp(fr,[a for a,_ in K],[b for _,b in K]); pn=lambda i:(-1)**i*.35
def poe(q,x,g,p=0,o=None):
    q=Q(q) if o is None else q; o=fx if o is None else o; i=int(q/30*SR); x=np.asarray(x); x=x[:max(0,L-i)]; o[i:i+len(x),0]+=x*g*min(1,1-p); o[i:i+len(x),1]+=x*g*min(1,1+p)
def port(a,b,f=3): return np.clip((fr-a)/f,0,1)*np.clip((b-fr)/f,0,1) # liga no quadro a, desliga no b
# ---------- tijolos ----------
def sub(d,f0,f1,k): x=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-x*9))/SR)*np.exp(-x*k)*np.minimum(1,x*400)
def bum(q,g,p=0,d=2.0):
    n=int(d*SR); x=np.arange(n)/SR; c=filt(rg.normal(size=n),30,1400)*np.exp(-x*3.2); e=filt(rg.normal(size=n),900,7000)*np.exp(-x*16); poe(q,norm(np.tanh(1.8*(sub(d,120,34,2.6)+.5*norm(c)+.35*norm(e)))),g,p); poe(q,tiro("tiro_bar",1.2,40,2600,.55),g*.7,p); [poe(q+9+3*i,r(f"impactWood_light_00{i%4}",None,200,5000,vel=.8+.1*i),g*.10,pn(i)) for i in range(4)]
longe=lambda q,g,p=0: poe(q,norm(sub(1.6,80,32,3)+.4*tiro("tiro_bar",1.2,30,380,.45)[:int(1.2*SR)].mean()),g,p)
pou=lambda q,g,p=0,n="tiro1",v=1.,d=.5: poe(q,tiro(n,d,70,9000,v),g,p)
def raj(a,b,pas,g,p=0,v=.9): # rajada do avião: tiro pesado repetido
    for i,q in enumerate(np.arange(a,b,pas)): poe(q,tiro(("tiro2","tiro1")[i%2],.32,50,6500,v+.04*(i%3)),g*(.85+.15*(i%2)),p+pn(i)*.4); poe(q,sub(.16,150,60,18),g*.5,p)
def batalha(a,b,g): # tiroteio ao fundo
    s=np.random.default_rng(int(a))
    for q in np.arange(a+2,b-3,5.5): poe(q+s.random()*4,tiro(("tiro1","tiro2")[s.integers(2)],.4,90,1500+900*s.random(),.85+.3*s.random()),g*(.35+.5*s.random()),1.4*(s.random()-.5))
    for q in np.arange(a+7,b-10,23): longe(q+s.random()*6,g*1.2,s.random()-.5)
    poe(a,r("wind-4",(b-a)/30,80,2200,fi=.1,fo=.1),g*.35)
passos=lambda a,b,pas,g,k="snow",v=1: [poe(q,r(f"footstep_{k}_00{i%4}",None,90,6000,vel=v),g*(1 if i%2 else .8),pn(i)*.5) for i,q in enumerate(np.arange(a,b,pas))]
def zum(q,d,f0,f1,g,p0=-.8,p1=.8): # algo passando: tom caindo e vento, atravessa o estéreo
    n=int(d*SR); x=np.linspace(0,1,n); e=np.sin(np.pi*x)**2; y=filt(rg.normal(size=n),f1,f0*3)*e; i=int(Q(q)/30*SR); n=min(n,L-i); pp=(p0+(p1-p0)*x)[:n]; y=norm(y)[:n]*g; fx[i:i+n,0]+=y*np.minimum(1,1-pp); fx[i:i+n,1]+=y*np.minimum(1,1+pp)
# ---------- motores (o volume acompanha a câmera) ----------
def motor(hz,am,pan=0,brilho=1.):
    ph=2*np.pi*np.cumsum(hz*(1+.006*np.sin(2*np.pi*5*t)))/SR; m=0
    for d,g in ((1,.75),(1.013,.5)): q=ph*d; m=m+np.tanh(.8*sum(np.sin(q*k+k*k)*a for k,a in ((.5,.5),(1,1),(1.5,.45),(2,.6),(3,.4),(4,.28),(5,.2),(6,.14))))*g
    m+=filt(rg.normal(size=L),180,1500)*np.maximum(0,np.sin(ph*.5))**6*.6*brilho; fx[:,0]+=m*am*np.minimum(1,1-pan); fx[:,1]+=m*am*np.minimum(1,1+pan)
motor(cv([(0,74),(30,88),(36,64),(62,70),(100,58),(170,60),(310,58),(360,62),(394,68),(414,90),(440,80),(460,62),(590,64),(600,84),(640,76),(690,58),(1208,60),(1246,62),(1250,70),(1278,98),(1281,92),(1330,80),(1496,74),(1550,82)]),
 cv([(0,.34),(14,.6),(34,.7),(36,.22),(60,.26),(62,.36),(99,.36),(100,.16),(168,.16),(170,.30),(209,.30),(210,0),(309,0),(310,.34),(400,.48),(424,.6),(440,.45),(459,.38),(460,.28),(534,.28),(535,.16),(589,.18),(590,.45),(644,.45),(645,.24),(689,.24),(690,.10),(722,.12),(723,.10),(774,.03),(776,.10),(800,.22),(821,.03),(823,0),(1207,0),(1208,.28),(1245,.28),(1246,.34),(1280,.66),(1281,.45),(1310,.7),(1335,.2),(1337,.05),(1440,.03),(1496,.05),(1520,.12),(1550,.34)]))
motor(cv([(0,70),(535,70),(560,78),(640,74),(723,92),(774,46),(1550,50)]),cv([(0,0),(530,0),(536,.30),(589,.34),(590,.10),(644,.10),(645,.34),(689,.34),(690,.36),(722,.36),(723,.36),(760,.16),(774,0),(1550,0)]),pan=.25)
# ---------- 1. gancho ----------
raj(5,34,2.6,.55,0); [poe(q,r("impactPlate_heavy_000",None,35,900,vel=.6),.26,pn(i)) for i,q in enumerate(range(8,34,5))]; zum(18,.8,1600,200,.5); raj(36,56,2.6,.40,.1); [bum(q,.30,pn(i),1.0) for i,q in enumerate((38,45,52))]; raj(64,84,2.6,.30)
al=filt(np.sin(2*np.pi*880*t)+.4*np.sin(2*np.pi*1760*t),500,2600)*(np.sin(fr*.30)>.25); fx+=(al*(.05*port(62,100)+.045*port(460,535)+.03*port(1208,1246)))[:,None]
# ---------- 2. um minuto antes ----------
zum(97,.6,3000,300,.6); batalha(100,170,.30); zum(150,.9,1800,150,.45); [(poe(q,r("metalLatch",None,600,None,vel=1.5),.45),poe(q+1,r("mechanical-ratchet-light",.2,600,8000,vel=1.4),.16)) for q in (182,194,205)]; batalha(210,310,.16); poe(236,sub(2.2,60,36,1.2),.8); [poe(q,r("metalClick",None,500,None),.16,pn(i)) for i,q in enumerate(range(250,306,14))]; poe(262,r("creak2",1.2,60,2500,vel=.6),.3)
poe(310,r("wind-1",5,90,2800,fi=.05,fo=.3),.34); poe(398,r("creak1",.8,90,3000,vel=.6),.4); zum(408,.9,1400,120,.9,.7,-.7); poe(421,r("whoosh-2",None,50,1300,vel=.5),.8); poe(424,r("impactPlate_heavy_001",None,80,3000,vel=.7),.3)
# ---------- 3. rádio, caça ----------
poe(466,r("metalClick",None,300,None),.4); i=int(470/30*SR); n=int(1.35*SR); poe(470,norm(filt(rg.normal(size=n),500,3400)*(.55+.45*np.sin(np.arange(n)/SR*31)*np.sin(np.arange(n)/SR*7.3))),.13); raj(513,533,2.6,.5,.3); [poe(q,r(f"clang-{1+i%3}",.5,300,None,fo=.3),.30,pn(i)) for i,q in enumerate((515,519,524,529))]; poe(518,r("frying_sizzle-1",.7,900,9000,ini=2),.34)
zum(535,1.3,2200,200,.6,.8,-.5); raj(556,586,2.6,.40,.4,.82); zum(594,1.1,1700,140,.8,-.8,.8); raj(618,643,2.6,.55); raj(655,687,2.6,.45,.2,.8); raj(692,714,2.6,.5); [poe(q,r(f"impactMetal_heavy_00{i%4}",None,90,5000),.32,pn(i)) for i,q in enumerate((697,703,709))]
bum(724,.8,.1); n=int(1.7*SR); x=np.arange(n)/SR; poe(726,np.sin(2*np.pi*np.cumsum(900-360*x)/SR)*np.minimum(1,x*3)*np.exp(-x*.6),.14,.2); poe(752,r("whoosh-1",None,60,2500,vel=.6),.5); poe(768,r("whoosh-5",None,50,1500,vel=.5),.4)
# ---------- 4. batalha no chão ----------
poe(775,r("wind-2",1.6,100,3500,fi=.3,fo=.2),.5); zum(796,.9,2400,200,.5); batalha(796,862,.42); passos(822,862,5,.34,"wood",.9); bum(838,.5,-.4); bum(856,.35,.5)
# sniper: silêncio, respiração, coração, engatilha
batalha(862,908,.10); co=sub(.35,85,48,11); [(poe(q,co,g),poe(q+5,co,g*.6)) for q,g in ((864,.6),(882,.7),(900,.85),(918,1.))]; poe(872,load("audio/arma/engatilha.mp3").mean(1) if os.path.exists("audio/arma/engatilha.mp3") else r("metalLatch"),.45); poe(886,r("whoosh-3",1.0,60,1800,fi=.6,fo=.05,vel=.6),.6)
n=int(1.05*SR); x=np.arange(n)/SR; poe(904,np.tanh(norm(filt(rg.normal(size=n),70,420))*1.2)*np.minimum(1,x*3),.22); poe(908,np.sin(2*np.pi*(110*x+30*x*x))*np.minimum(1,x),.12); poe(926,r("metalClick",None,200,None),.9)
# o disparo por dentro do cano, a saída pela boca, a bala em câmera lenta
bum(928,1.0,0,1.3); poe(928,tiro("tiro_bar",.9,45,4200,.6),.9); n=int(.68*SR); x=np.linspace(0,1,n); poe(928,np.sin(2*np.pi*np.cumsum(180+1500*x**1.5)/SR)*(.3+.7*x)*.5+norm(filt(rg.normal(size=n),250,3200))*x,.42)
pou(948,1.0,0,"tiro_bar",.85,1.1); poe(948,sub(1.6,140,32,2.4),1.0); n=int(1.42*SR); x=np.arange(n)/SR; z=np.sin(2*np.pi*np.cumsum(210+40*np.sin(2*np.pi*13*x)+330*x)/SR)*(.5+.5*np.sin(2*np.pi*26*x)); poe(951,(z*.45+norm(filt(rg.normal(size=n),900,6500))*.5)*np.minimum(1,x*4),.26); [zum(q,.5,1500,200,.36,-pn(i)*2,pn(i)*2) for i,q in enumerate((961,968,975,982))]
def vidro(q,g):
    for i in range(34): n=int((.10+.35*rg.random())*SR); x=np.arange(n)/SR; poe(q+abs(rg.normal())*7,np.sin(2*np.pi*(2300+6200*rg.random())*x)*np.exp(-x*(12+22*rg.random())),g*(.2+.8*rg.random())*.22,rg.random()-.5)
bum(990,.55,0,1.0); vidro(990,1.); poe(990,r("clang-2",.9,300,None,fo=.5),.5); n=int(.6*SR); x=np.arange(n)/SR; poe(991,np.sin(2*np.pi*np.cumsum(420*np.exp(-x*5)+40)/SR)*np.exp(-x*5),.3)
# bazuca, primeira pessoa, corte
PU=0; batalha(1008,1062,.34); poe(1012,r("metalLatch",None,300,None,vel=.9),.35,-.3); pou(1025,.9,-.3,"tiro_bar",.7,.9); poe(1025,sub(.9,110,38,5),.7,-.2); poe(1025,r("whoosh-4",.7,90,5000,vel=1.),.95,.1); bum(1037,1.1,.2,2.2); bum(1043,.7,.35); [poe(q,r(f"impactMetal_heavy_00{i%4}",None,90,5000),.26,pn(i)) for i,q in enumerate((1041,1050,1058))]; PU=28
batalha(1034,1122,.46); passos(1035,1075,4.6,.46,"wood"); passos(1077,1091,5.5,.42,"wood",.8); passos(1094,1121,4.6,.40); bum(1060,.55,.5); bum(1086,.5,-.5); [(pou(q,.8,.1,"tiro1"),poe(q,sub(.2,140,55,14),.5),poe(q+3,r("metalLatch",None,400,None,vel=1.3),.14,.2)) for q in (1103,1110,1117)]
batalha(1122,1208,.24); passos(1124,1206,3.4,.26); passos(1126,1206,4.3,.2,"snow",.85); [poe(q,r("metalClick",None,400,None),.16,-.3) for q in (1180,1192)]
# 5. mergulha, atira, todo mundo para
zum(1246,1.3,1500,160,.9,-.5,.5); raj(1290,1322,2.6,.6); [poe(q,r("impactPlate_heavy_000",None,35,1000,vel=.6),.34,pn(i)) for i,q in enumerate(range(1293,1324,5))]; zum(1312,1.,1900,160,.9,-.8,.8)
passos(1337,1350,5,.3,"snow",.8); poe(1336,r("wind-4",3.5,90,1600,fi=.3,fo=.8),.24); poe(1380,r("wind-3",1.9,90,1500,fi=.3,fo=.05),.20); poe(1404,r("creak1",.25,500,6000,vel=1.5),.22,.1); poe(1414,r("metalLatch",None,300,None,vel=.9),.75,.15)
bum(1441,1.,-.3,1.6); [bum(q,.7,p,1.2) for q,p in ((1446,.4),(1451,-.5),(1457,.3))]; bum(1467,1.,0,2.6); bum(1473,.6,.5); [poe(q,r(f"impactWood_light_00{i%4}",None,120,5000,vel=.8),.20,pn(i)) for i,q in enumerate(range(1478,1504,3))]; poe(1484,r("frying_sizzle-1",2.0,300,6000,ini=2,fi=.3,fo=.6),.14); [poe(q,co,g) for q,g in ((1500,.6),(1516,.55),(1532,.6))]
# ---------- trilha: baixo pulsante, cordas graves e tambor, em ré menor ----------
W=lambda a,b,v,f=8: v*port(a,b,f)
def nota(a,b,f0,g,vz=5,br=1.6): i,j=int(a/30*SR),min(L,int(b/30*SR)); x=np.arange(j-i)/SR; y=sum(np.sin(2*np.pi*f0*h*(1+d)*x+h)/h**br for h in range(1,vz) for d in (-.003,0,.0034)); e=np.minimum(1,x*2.5)*np.minimum(1,(x[-1]-x)*2.5); mu[i:j]+=(y*e*g)[:,None]
BP=14; tens=cv([(0,.9),(95,.9),(100,.45),(210,.55),(310,.6),(440,.85),(460,.6),(535,1),(724,1),(760,.4),(796,.8),(858,.9),(862,0),(946,0),(990,0),(1010,1),(1122,1),(1208,.7),(1246,1),(1330,1),(1338,0),(1550,0)])
bax=[73.4,73.4,58.3,65.4]
for k,q in enumerate(np.arange(0,1366,BP/2)):
    g=float(np.interp(q,fn[::400],tens[::400])); f0=bax[int(q//(BP*8))%4]
    if g<.02: continue
    x=np.arange(int(.22*SR))/SR; poe(q,np.tanh(1.5*sum(np.sin(2*np.pi*f0*h*x)/h for h in (1,2,3,4)))*np.exp(-x*13),.16*g*(1 if k%2==0 else .6),0,mu)
    if k%8 in (0,3,6): poe(q,sub(.5,110,46,8),.42*g,0,mu)
    if k%4==2: poe(q,norm(filt(rg.normal(size=int(.12*SR)),1500,7000)*np.exp(-np.arange(int(.12*SR))/SR*40)),.05*g,0,mu)
for k,q in enumerate(range(0,1366,BP*8)):
    for f0 in ((146.8,174.6,220),(146.8,174.6,220),(116.5,146.8,174.6),(130.8,164.8,196))[k%4]:
        if not 862<=q<1000: nota(q,min(q+BP*8+6,1368),f0,.030*max(.35,float(np.interp(q,fn[::400],tens[::400]))))
nota(862,948,36.7,.16,4); nota(862,948,110,.022); nota(880,948,116.5,.022); nota(951,1008,73.4,.07); nota(951,1008,220,.03); nota(951,1008,261.6,.03); nota(1366,1466,36.7,.10,4); nota(1378,1466,233,.014); nota(1406,1466,220,.014)
nota(1514,1579,73.4,.08); nota(1514,1579,146.8,.04); nota(1520,1579,174.6,.035); nota(1538,1579,220,.03)
MUS=mu
if __name__=="__main__":
    n=L; mx=mu/np.percentile(np.abs(mu),99.5)*.34; f=np.tanh(fx*.9); o=f*.8+mx; o*=cv([(0,1),(1436,1),(1438,.10),(1440.5,.10),(1441,1),(1551,1)])[:,None]; o[-400:]*=np.linspace(1,.3,400)[:,None]; o/=np.abs(o).max()/.97; w=wave.open(sys.argv[1]+".raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype("<i2").tobytes()); w.close()
    m=lambda p:subprocess.run(f"ffmpeg -hide_banner -i {p} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
    g=-14-float(m(sys.argv[1]+".raw.wav").split("I:")[1].split()[0]); subprocess.run(["ffmpeg","-y","-v","error","-i",sys.argv[1]+".raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),sys.argv[1]],check=True); print(m(sys.argv[1]))
    l=lambda y,i:20*np.log10(np.sqrt((y[i*SR*2:(i+1)*SR*2]**2).mean())+1e-9); print("efeitos/trilha por 2 s:"," ".join(f"{l(f*.8,i):.0f}/{l(mx,i):.0f}" for i in range(L//SR//2)))
