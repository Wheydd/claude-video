# som do filme da estátua de ouro: voz do Paulo + música própria (Tailândia, emendada para 58 s) + efeitos feitos por código
import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
from corda_som import t, ding, range_, estalo
from remo_som import mus, raspa, vento_s, pulo_passo
def racha_s(d=.7): x=T(d); e=np.zeros(len(x)); r=np.random.default_rng(3); [e.__setitem__(slice(int(a*SR),int(a*SR)+900),e[int(a*SR):int(a*SR)+900]+r.normal(size=len(e[int(a*SR):int(a*SR)+900]))*np.exp(-np.arange(len(e[int(a*SR):int(a*SR)+900]))/170)*r.uniform(.4,1)) for a in np.sort(r.uniform(0,d*.8,26))]; return fade(norm(filt(e,350,6500)),.002,.1)
def entulho(d=1.4): x=T(d); return fade(norm(norm(filt(R(len(x)),90,900))*np.exp(-x*3)+.8*norm(filt(R(len(x))*(np.random.default_rng(1).random(len(x))>.997),600,5000))*np.exp(-x*1.8)),.002,.3)
def bril(d=2.6): x=T(d); return fade(norm(sum(np.sin(6.2832*f*x+i)*(.5+.5*np.sin(6.2832*(3+i*.7)*x+i)) for i,f in enumerate((1568,2093,2637,3136,3951)))*np.sin(np.pi*x/d)**.8),.1,.4)
def moedas(d=1.6):
    o=np.zeros(int(SR*(d+.6))); r=np.random.default_rng(7)
    for a in np.sort(r.uniform(0,d,40)**1.3/d**.3): s=ding(r.uniform(2200,4800),.35)*r.uniform(.3,1); i=int(a*SR); s=s[:len(o)-i]; o[i:i+len(s)]+=s
    return fade(norm(o),.002,.3)
def marcha(d=3.2,v=2.0): o=np.zeros(int(SR*(d+.4))); s=pulo_passo(); [o.__setitem__(slice(int(k/v*SR),int(k/v*SR)+len(s)),o[int(k/v*SR):int(k/v*SR)+len(s)]+s) for k in range(int(d*v))]; return norm(o)
def apito(): x=T(.42); return fade(norm(np.sin(6.2832*np.cumsum(2500+160*np.sign(np.sin(6.2832*28*x)))/SR)),.01,.05)
C=[t(q,"tunel",.13,9) for q in (163,277,318,882,970,1039,1138,1270,1496,1572,1686)]+[t(446,"varre_papel",.14),t(800,"varre_papel",.14),t(1366,"varre_papel",.14),t(1422,"varre_papel",.14),t(613,"mergulho",.16)]
X=[(0,raspa(),.05,.4),(20,raspa(),.05,.4),(40,raspa(),.05,.4),(108,bril(1.8),.13,0),(110,arpejo((72,76,79,84,88,91),.05),.11,0),(126,impacto_s(.6),.16,0),(170,ding(988,.6),.07,0),
 (344,batida(80,.3),.09,0),(392,apito(),.10,0),(402,vivas(1.3),.10,0),(404,batida(70,.5),.12,0)]+[(450+i*9,range_(.35,120),.11,-.4) for i in range(4)]+[(486,range_(1.1,150),.14,0),(500,madeira(.6),.10,0),(524,range_(1.0,190),.15,.2),(552,vento_s(.6),.24,0),(553,estalo(),.30,0),(572,canhao_s(1.4),.42,0),(572,entulho(1.6),.34,0),(573,impacto_s(1.0),.36,0),
 (584,racha_s(.8),.30,0),(606,racha_s(.5),.18,.2),(616,bril(3.4),.10,0),(652,racha_s(.7),.20,0),(660,bril(1.6),.14,0),(692,metal(.25,2100),.10,-.3),(700,metal(.25,2100),.10,-.3),(709,racha_s(.4),.26,-.3),(710,ding(1568,.7),.12,-.3),(724,metal(.25,2300),.10,.3),(735,racha_s(.4),.26,.3),(736,ding(1976,.7),.12,.3),
 (753,canhao_s(1.2),.30,0),(754,entulho(1.4),.24,0),(757,bril(2.8),.18,0),(757,arpejo((72,76,79,84,88,91,96),.045),.15,0),(804,vivas(2.4),.09,0),(830,gongo_s(2.4),.14,0),(886,madeira(.5),.08,-.2),(900,madeira(.5),.08,.2),(916,racha_s(.6),.30,0),(916,impacto_s(.6),.22,0),(918,moedas(1.6),.18,0),(923,ding(1318,.9),.12,0),
 (974,ding(740,.6),.09,-.2),(982,ding(784,.6),.09,.2),(992,ding(830,.6),.09,0),(1000,ding(880,.6),.09,.1),(1039,marcha(3.3,2.0),.18,0),(1039,tambor_s(3.2,2.0),.18,0),(1092,metal(1.0,1500),.14,.1)]+[(1142+i*11,raspa(),.10,(-1.)**i*.3) for i in range(7)]+[(1240,ding(523,.5),.09,0),(1236,batida(60,.4),.09,0),(1274,bril(2.6),.05,0)]+[(1276+i*13,ding(660+i*40,.3),.05,0) for i in range(6)]+[(1380,racha_s(.4),.16,0),(1382,bril(1.4),.12,0),(1392,ding(1760,1.0),.13,0)]+[(1426+i*4,metal(.4,900+i*90),.07,(-1.)**i*.3) for i in range(9)]+[(1456,ding(1568,.7),.10,0),(1498,gongo_s(2.6),.14,0),(1502,bril(2.2),.08,0),(1536,interruptor(),.14,.3),(1580,ding(784,.6),.08,0),(1660,bril(1.0),.14,0),(1662,ding(1760,.9),.12,0),(1690,ding(1318,.6),.09,0)]
if __name__=="__main__": monta("buda",1743,C,X,mus,[[0,3.4,3.8,5.2,5.6,14.8,15.2,18.4,18.7,20.4,23,24.6,25.2,29,29.4,34.4,34.8,42,45,55.5,58.1],[1.5,1,2,1,0,0,1.5,3,-5,-1,2,1,2,1,-1,-2,1,0,0,0,1.5]],gm=-12,quadros=[0,163,277,318,446,482,583,619,650,690,753,800,882,970,1039,1138,1215,1270,1366,1422,1496,1572,1686,1743])
