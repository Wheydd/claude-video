# som do GUARDA-CHUVA: trilha já paga do `pepita` + chuva, trovão, moedas e água feitos por código (0 crédito)
from clipe_som import *
from dubla_som import fecha, previa
N=2620
def chuva(d,g=1): x=T(d); y=norm(filt(R(len(x)),900,7000)); p=norm(filt(R(len(x))*(rng.random(len(x))>.9985),600,5000)); return fade(norm(y*.6+p*.8),.25,.3)
def agua(d): x=T(d); return fade(norm(filt(R(len(x)),500,3800)*(.55+.45*np.sin(6.2832*(7+3*np.sin(x*5))*x))),.08,.2)
def trovao(d=2.2): x=T(d); return fade(norm(filt(R(len(x)),35,420)*np.exp(-x*1.7)*(.7+.3*np.sin(6.2832*5*x+2*np.sin(9*x)))+.35*filt(R(len(x)),800,5000)*np.exp(-x*14)),.004,.3)
def pop(): x=T(.12); return norm(np.sin(6.2832*np.cumsum(420+1500*x/.12)/SR)*np.exp(-x*30))
def gota(): x=T(.22); return norm(np.sin(6.2832*np.cumsum(700+1500*(x/.22)**.6)/SR)*np.exp(-x*22))
def moedas(d,k=14): y=np.zeros(int(SR*d)+1); [None for i in range(k) if poe_(y,ding(2200+900*rng.random(),.35),rng.random()*(d-.4),.5+.5*rng.random())]; return fade(norm(y),.01,.1)
def poe_(y,s,t,g): i=int(t*SR); m=min(len(s),len(y)-i); y[i:i+m]+=s[:m]*g
def mola(): x=T(.6); return norm(np.sin(6.2832*np.cumsum(180+120*np.sin(6.2832*11*x)*np.exp(-x*5))/SR)*np.exp(-x*6))
P=lambda a,b,s,g=.09:[(q,passo_s(),g,(-1)**i*.12) for i,q in enumerate(range(a,b,s))]
bate=lambda a,b,s,g,pan=.1:[y for q in range(a,b,s) for y in ((q,madeira(.5),g,pan),(q,estalo(),g*.5,pan))]
X=[(4,voo(1.3),.16,0),(40,ding(1568,.7),.10,0),(76,ding(500,.6),.10,0),(114,voo(.3),.10,0),(140,ding(392,.8),.12,0),(165,turba(1.8),.15,0),(225,voo(.3),.08,0),(271,voo(.3),.08,0),(300,voo(1.0),.12,0),(355,voo(.3),.08,0),(379,impacto_s(.7),.40,0),(379,madeira(.6),.30,0),(384,vento_s(.9),.12,0),(413,range_(.7,150),.08,-.2),(438,range_(.6,140),.07,-.2),(452,voo(.3),.12,0),(509,voo(.6),.14,0),(511,arpejo((72,76,79,84),.08),.13,0),(551,arpejo((84,88,91),.06),.10,0),
(584,voo(.3),.10,0),(598,range_(.4,190),.16,0),(606,clique(),.30,0),(611,mola(),.14,0),(613,vento_s(.4),.12,0),(627,ding(330,.7),.12,0),(644,voo(.25),.10,0),(652,range_(.25,210),.16,0),(657,impacto_s(.8),.40,0),(658,motor(2.0,70),.10,0),(659,vento_s(2.0),.22,0),(660,arpejo((60,67,72,79,84),.05),.12,0),(696,trovao(1.6),.42,.1),
(728,gota(),.34,0),(745,gota(),.34,-.1),(754,trovao(2.4),.46,0),(757,turba(1.0),.14,0),(784,voo(.3),.10,0),(824,trovao(1.8),.22,.2),(850,moedas(1.0),.16,0),(852,vivas(.9),.09,0),(875,voo(.8),.14,0),
(921,voo(.3),.14,.2),(931,impacto_s(.4),.22,.2),(932,arpejo((79,84),.06),.12,.1),(974,voo(.3),.14,.2),(981,impacto_s(.6),.30,.2),(982,arpejo((79,84,88),.06),.13,.1),(987,turba(.6),.08,0),(1012,voo(.5),.12,0),(1014,arpejo((72,76,79,84,88,91),.06),.14,0),(1030,moedas(2.0,24),.09,0),(1085,ding(2400,1.2),.12,.1),(1115,voo(.3),.10,0),(1118,agua(1.8),.16,0),(1143,ding(311,.9),.14,0),(1180,agua(1.6),.20,0),(1182,voo(1.0),.12,0),(1202,trovao(1.8),.28,.1),(1226,turba(1.9),.17,0),(1291,voo(.3),.08,0),
(1347,voo(.3),.08,0),(1383,impacto_s(.8),.40,0),(1384,ding(277,1.2),.15,0),(1412,range_(1.0,110),.16,-.2),(1420,impacto_s(.6),.26,-.2),(1424,agua(3.0),.17,-.2),(1440,turba(1.6),.10,-.2),(1450,moedas(2.0,16),.07,-.3),(1519,voo(.3),.10,0),(1530,voo(.6),.16,.1),(1541,ding(1760,.8),.11,.1),(1560,splash(.5),.24,0),(1636,agua(1.6),.20,0),(1650,splash(.7),.30,0),(1652,ding(294,1.0),.15,0),
(1687,agua(2.0),.12,.3),(1709,arpejo((72,76,79),.07),.11,.1),(1762,voo(.25),.08,0),(1794,voo(.25),.08,0),(1826,ding(2400,.9),.12,0),(1826,impacto_s(.4),.18,0),(1886,moedas(.7,9),.18,0),(1908,madeira(.5),.12,-.2),(1918,vento_s(.7),.07,-.2),(1953,voo(.25),.06,0),(1997,ding(622,.8),.13,.1),(2000,voo(.6),.12,.1),(2027,impacto_s(1.0),.46,0),(2028,acorde(1.2),.12,0),(2030,ding(2600,1.2),.15,.1),
(2073,voo(.3),.10,0),(2097,arpejo((67,72,76,79,84),.08),.15,0),(2100,vivas(1.6),.10,0),(2157,agua(1.6),.10,0),(2208,voo(.4),.12,0),(2210,vento_s(1.9),.06,0),(2273,voo(.3),.08,0),(2291,madeira(.5),.26,-.2),(2297,ding(1320,.8),.10,0),(2321,voo(.35),.18,0),(2327,pop(),.24,0),(2328,ding(1976,.8),.10,0),(2338,voo(.9),.16,0)]
X+=[(q,gota(),.10,(-1)**i*.3) for i,q in enumerate(range(1570,1632,10))]+[(q,agua(.6),.13,(-1)**i*.2) for i,q in enumerate(range(1566,1634,11))]
X+=bate(237,352,16,.22)+bate(459,506,9,.18)
X+=[(752+i*88,chuva(3.4),.085,(-1)**i*.25) for i in range(16)]+[(2160,chuva(1.6),.085,0)]
X+=P(414,452,8)+P(786,848,3,.13)+P(1118,1140,10,.07)+P(1293,1346,8,.12)+P(1349,1366,8,.12)+P(2210,2272,9,.12)
# versão 2: cenas novas dentro da máquina (os tempos de cima são os da v1; aqui andam para o lugar novo)
nv=lambda q: q if q<452 else q+57 if 509<=q<584 else q+27 if 584<=q<644 else q+256 if q>=719 else None
X=[(nv(x[0]),*x[1:]) for x in X if nv(x[0]) is not None]
def fogo(d): x=T(d); return fade(norm(filt(R(len(x)),60,700)*.7+norm(filt(R(len(x))*(rng.random(len(x))>.9992),900,6000))*.9),.08,.2)
def ferve(d,k=26): y=np.zeros(int(SR*d)+1); [poe_(y,gota(),rng.random()*(d-.3),.3+.7*rng.random()) for i in range(k)]; return fade(norm(y),.05,.15)
X+=[(452,voo(.3),.12,0),(490,voo(.4),.10,0)]+[y for q in (461,472,483) for y in ((q,impacto_s(.35),.24,-.15),(q,ding(1900,.35),.10,-.15))]+bate(494,560,9,.18)
X+=[(q,voo(.35),.07,(-1)**i*.3) for i,q in enumerate(range(496,560,8))]
X+=[(671,voo(.25),.10,0),(678,range_(.25,210),.16,0),(682,impacto_s(.8),.38,0),(684,voo(.8),.20,0),(704,impacto_s(.6),.24,0),(704,fogo(1.9),.20,0),(722,ferve(1.3),.16,0),(738,vento_s(.6),.10,0),
(755,voo(.25),.10,0),(755,motor(1.8,55),.10,0),(806,voo(.4),.12,0),(806,vento_s(1.9),.18,0),(840,mola(),.09,0),(860,voo(.5),.16,0),(862,vento_s(2.1),.24,0),(890,voo(1.1),.22,0),(926,impacto_s(.9),.40,0),(926,vento_s(1.7),.20,0),(927,arpejo((60,67,72,79,84),.05),.12,0),(954,trovao(1.6),.42,.1)]
X+=[(q,clique(),.16,(-1)**i*.25) for i,q in enumerate(range(757,806,5))]+[(782,ding(2093,.5),.08,.2)]
if __name__=="__main__": fecha("guardachuva",X,"pepita",([0,671,704,926,1896,1943,2464,2529,2620],[1,1,.8,1,.8,1,.85,1,1]))
