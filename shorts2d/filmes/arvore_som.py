# som da prévia `arvore` (sem voz, 0 crédito): trilha já paga BEM baixa + efeitos GRAVADOS (reais.py, CC0) + tiros (audio/arma)
import sys
from reais import *
from dubla_som import previa, fecha
N=2020; pn=lambda i:(-1)**i*.15; AR=os.path.join(os.path.dirname(os.path.abspath(__file__)),"audio/arma/")
_t={n:load(AR+n+".mp3").mean(1) for n in ("tiro1","tiro2","tiro_bar")}
def tiro(n="tiro1",d=.7,lo=60,hi=9000,vel=1.):
    x=_t[n]; x=np.interp(np.arange(0,len(x)-1,vel),np.arange(len(x)),x); i=max(0,int(np.argmax(np.abs(x)>.15*np.abs(x).max()))-60); x=filt(x[i:i+int(d*SR)].copy(),lo,hi); k=min(len(x)//2,int(.3*SR)); x[-k:]*=np.linspace(1,0,k); return norm(x)
bum=lambda q,g,p=0:[(q,tiro("tiro_bar",1.5,30,1600,.50),g,p),(q,r("impactPlate_heavy_000",None,35,900,vel=.5),g*.6,p),(q+5,r("impactWood_light_001",None,200,5000,vel=.8),g*.16,-p),(q+9,r("impactWood_light_003",None,200,5000,vel=.9),g*.12,p)]
longe=lambda q,g,p=0:[(q,tiro("tiro_bar",1.2,30,420,.45),g,p)]
vento=lambda a,b,g,n="wind-4":[(a,r(n,(b-a)/30+.3,None,None,fi=.25,fo=.4),g,0)]
passos=lambda a,b,p,g,t="wood",v=1:[(q,r(f"footstep_{t}_00{i%4}",vel=v),g*(1 if i%2 else .85),pn(i)) for i,q in enumerate(range(a,b,p))]
gole=lambda q,g:[(q,r("hiss-3",.35,900,6000,fi=.08,fo=.12),g,0)]
X=vento(0,272,.10)+[(0,r("creak1",None,150,None),.22,0),(4,r("impactWood_medium_001" if os.path.exists(D+"impactWood_medium_001.mp3") else "impactWood_heavy_001"),.22,0)]+bum(29,.36,.3)+bum(45,.48,-.35)+bum(58,.40,.35)
X+=longe(92,.12,.3)+longe(116,.10,-.3)+[(141+i*8,r(f"impactWood_heavy_00{i%2}",None,60,3500,vel=.9+.1*i),.24,-.3+.3*i) for i in range(3)]+[(172,r("whoosh-4",1.0,120,None),.18,0)]
X+=[(q,r(f"impactWood_light_00{i%4}",None,150,5000,vel=.85),.17,pn(i)) for i,q in enumerate((222,228,234,240))]+[(q+1,r("creak1",.25,300,4000,ini=.1),.06,0) for q in (224,236)]+[(242,tiro("tiro1"),.44,0),(242,r("impactWood_heavy_000",None,100,6000),.24,0)]+[(q,tiro(("tiro2","tiro1")[i%2],.5),.24,pn(i)*2) for i,q in enumerate((249,254,259,264))]+[(250,r("whoosh-5",None,None,None,vel=.7),.18,0)]
X+=vento(272,440,.13,"wind-1")+[(q,r(f"footstep_snow_00{i%4}",None,60,3500,vel=.75),.15,pn(i)) for i,q in enumerate((274,283,292,301,310,336,345))]+[(304,r("whoosh-2",1.0,300,None,vel=.7),.16,-.3),(312,r("hiss-1",1.2,900,9000,fi=.05,fo=.5),.09,-.2)]+longe(330,.10,.3)
X+=[(q,r("pencil-1",.5,vel=1+.05*(i%3)),.20,.05) for i,q in enumerate((359,381,393,405,417,428))]
X+=[(q,r(f"clang-{1+i%3}",.8,150,None,fo=.4),.26,-.15) for i,q in enumerate((444,457,470,483,496))]+[(q,r("impactPlank_medium_001",None,60,5000,vel=.95+.05*i),.32,pn(i)) for i,q in enumerate((511,520,529,538))]+[(546,r("impactWood_light_002"),.14,.2)]
def canhoes(ini,f0,ate,per,dt,g): return [y for k,i in enumerate(range(4)) for n in range(4) for q in [ini-f0+3+((i*2)%4)*dt+n*per] if ini<=q<ate for y in ((q,tiro("tiro_bar",1.1,30,2200,.55+.03*i),g,-.3+.2*i),(q,r("impactMetal_heavy_001",None,60,2500,vel=.8),g*.22,-.3+.2*i))]
X+=vento(560,785,.06,"wind-3")+canhoes(560,0,612,26,5,.40)+canhoes(612,8,660,24,6,.40)+[y for i,q in enumerate(range(660,776,15)) for y in longe(q,.24-.01*i,pn(i)*2)]
X+=[(int(660+i*6.83),r("hiss-1",.24,(700,1000)[i%2],(4200,5600)[i%2],ini=.3,fi=.07,fo=.12),.26,pn(i)*1.5) for i in range(6)]+[(int(660+i*6.83),r("creak1",.22,900,5000,vel=1.7+.3*(i%2)),.06,pn(i)) for i in range(6)]+[(700,r("creak2",1.0,60,3000,vel=.55),.40,0),(703,r("impactPlank_medium_001",None,60,5000,vel=.8),.30,0),(716,r("impactWood_heavy_000",None,30,2000,vel=.45),.60,0),(717,r("footstep_snow_002",None,vel=.45),.34,0),(720,r("creak2",1.2,60,3000,vel=.65),.20,0),(738,r("creak3",1.0,60,3000,vel=.7),.20,.1),(766,r("impactWood_heavy_000",None,35,2500,vel=.6),.52,0),(767,r("footstep_snow_002",None,vel=.5),.28,0)]
X+=vento(785,905,.09)+[(811,r("metalClick"),.12,0),(843,r("creak1",None,300,None,vel=1.2),.10,0),(855,r("impactWood_light_000"),.10,0),(877,r("footstep_carpet_001"),.12,0)]
X+=passos(907,958,8,.13,"wood",.9)+[(q,r(f"impactMetal_light_00{i%3}" if os.path.exists(D+"impactMetal_light_000.mp3") else "metalLatch",None,200,6000),.12,pn(i)) for i,q in enumerate(range(961,1008,6))]+[(int(1010+(i+.8)*8.4),r("impactPlate_heavy_001",None,300,5000,vel=1.4+.08*(i%2)),.15,pn(i)) for i in range(6)]+[(int(1010+(i+.25)*8.4),r("footstep_wood_00%d"%(i%4),None,200,5000),.09,-pn(i)) for i in range(6)]
X+=[(1074,r("clang-2",.6,120,5000,fo=.3),.18,0),(1075,r("creak2",None,200,None,vel=1.2),.10,0),(1112,r("creak1",None,200,None),.18,.2),(1121,r("impactWood_light_001"),.10,.2)]+vento(1118,1235,.09)+[(1165,r("metalClick"),.10,0),(1205,r("whoosh-1",.5),.10,0),(1236,r("metalLatch"),.20,-.1)]+[(q,r("mechanical-ratchet-light",.25,300,6000),.10,-.1) for q in (1239,1247)]
X+=vento(1285,1390,.08)+[(1290,r("whoosh-3",.8,200,None,fi=.4,fo=.05),.18,-.2)]+bum(1302,.60,-.1)+[(1328,r("clang-1",1.0,100,None,fo=.4),.20,.1)]+[(1338,r("whoosh-3",.8,200,None,fi=.4,fo=.05),.18,.2)]+bum(1350,.66,.1)+[(1380,r("clang-3",1.2,80,None,fo=.5),.28,.1),(1380,r("impactPlate_heavy_000",None,40,2500,vel=.7),.34,.1),(1383,r("impactWood_heavy_001"),.16,.1)]
X+=[(1390+i*9,r("impactWood_heavy_000",None,60,2500),.18,0) for i in range(4)]+[(1391,r("hiss-2",.9,300,7000),.10,0)]+[(1433,r("impactPlate_heavy_001",None,300,None,vel=1.3),.18,.1),(1438,r("clang-3",.4,400,None,fo=.2),.08,.1)]+vento(1470,1505,.12)+[(1511,r("clang-2",.6,400,None,fo=.3),.12,-.1),(1505,r("frying_sizzle-1",2.0,800,9000,ini=2,fo=.3),.09,0)]
X+=[(1567,tiro("tiro1",.8),.50,.2),(1574,r("metalLatch",None,300,None),.20,0),(1577,r("metalClick",None,300,None),.18,0),(1580,r("clang-3",.3,1500,None,fo=.2),.06,-.2),(1583,tiro("tiro2",.6),.40,-.4),(1587,tiro("tiro1",.6,vel=1.05),.40,.4),(1591,r("metalLatch",None,300,None),.14,-.2)]+[(int(1595+i*3.2-4),tiro(("tiro1","tiro2")[i%2],.35,vel=1.05),.20,pn(i)*2) for i in range(2,10)]+bum(1601,.30,-.3)+bum(1612,.30,.3)
X+=[y for i,q in enumerate(range(1626,1678,9)) for y in ((q,tiro("tiro2",.4,60,700),.14,pn(i)*2),)]+longe(1635,.20,-.3)+gole(1653,.14)+[(1668,r("impactPlate_heavy_002",None,900,None,vel=2),.05,.1)]
X+=vento(1680,2020,.09)+[(q,r("footstep_snow_001",.14,700,6000,vel=1.5),.09,0) for q in (1683,1691,1699,1707,1715,1776,1783)]+[(1725+a,r(f"impactWood_heavy_00{i%2}",None,60,3500,vel=.9+.08*i),.20,0) for i,a in enumerate((1,13,25,38))]
X+=[(1846,r("impactWood_heavy_000",None,35,2500,vel=.55),.50,.1),(1846,r("whoosh-4",.8,100,None),.14,0),(1889,r("creak1",None,150,None,vel=.9),.24,0),(1897,r("impactWood_heavy_001"),.16,0),(2008,r("creak2",None,150,None),.20,0),(2015,r("impactWood_heavy_001"),.22,0)]
X=[(int(q),s,g,p) for q,s,g,p in X if q<N]
env=([0,555,560,785,790,1080,1300,1385,1390,1625,1630,1775,1786,1800,1846,2020],[1,1,.5,.5,1,.8,.6,.6,1.1,1.1,.8,.8,.12,.12,1.2,1])
if __name__=="__main__": fecha("arvore",X,"chernobyl",env,gm=-22,gf=.48)
