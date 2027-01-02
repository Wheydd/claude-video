# som do clipe (filme inteiro): voz do Paulo (dubla.py); trilha já paga do `sabao` + efeitos feitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s, splash
N=1680; n=int(SR*N/30)
def tecla(): x=T(.05); return norm(filt(R(len(x)),1500,6000)*np.exp(-x*110))
def frita(d): x=T(d); return fade(norm(filt(R(len(x)),2500,8000)*(.6+.4*(rng.random(len(x))>.6))),.1,.3)
def motor(d,f=62): x=T(d); fr=f*(1+.5*np.clip(x/d*1.6,0,1)+.03*np.sin(6.2832*5*x)); ph=6.2832*np.cumsum(fr)/SR; return fade(norm(filt(sum(np.sin(h*ph)/h**.6 for h in range(1,12)),70,1400)*(.75+.25*np.sin(ph/2))+.15*filt(R(len(x)),300,2500)),.15,.2)
def apito(d): x=T(d); ph=6.2832*np.cumsum(1300+900*np.clip(x/.35,0,1)+30*np.sin(6.2832*9*x))/SR; return fade(norm(.55*np.sin(ph)+.25*np.sin(2*ph)+.6*norm(filt(R(len(x)),2500,9000))),.12,.25)
X=[(0,ding(2100,1),.12,0),(2,arpejo((84,88,91,96),.06),.10,0),(24,voo(.85),.22,0),(48,impacto_s(.6),.24,0),(52,ding(1760,1),.12,.2),(56,arpejo((76,79,84,88,91),.05),.12,0),(110,voo(.35),.12,0),(143,ding(1980,.8),.11,0),(158,voo(.4),.10,.1),(166,ding(2400,.9),.10,.2),(200,voo(.35),.12,0)]
X+=[(208+int(i*2.3),tecla(),.16+.05*(i%3==0),(-1)**i*.2) for i in range(19)]+[(256,clique(),.26,0),(262,voo(.9),.18,0),(290,gaivota_s(),.05,.4),(308,estalo(),.22,0),(310,ding(1760,1),.14,0),(324,arpejo((79,84,88,91,96),.05),.13,0),(344,ding(620,.5),.08,-.1),(365,voo(.3),.14,0),(390,estalo(),.12,.1),(396,metal(.4,900),.16,.1),(400,clique(),.24,.1),(410,range_(.8,150),.14,-.1),(416,voo(.75),.14,0),(439,voo(.3),.08,0),(439,frita(2.4),.07,0),(441,voo(.7),.09,0),(463,estalo(),.14,0),(467,frita(.5),.22,-.2),(469,estalo(),.24,-.2),(476,apito(.95),.13,-.2),(497,ding(700,.4),.06,.3),(513,motor(1.55),.24,0),(554,motor(1.0,96),.17,0),(550,treme(.7),.07,0),(555,voo(1.0),.13,0),(589,impacto_s(.5),.42,0),(589,splash(.4),.22,0)]
def helice(d): x=T(d); return fade(norm(filt(R(len(x)),120,900)*(.55+.45*np.sin(6.2832*24*x))),.15,.25)
def freio(d): x=T(d); ph=6.2832*np.cumsum(1500-500*x/d+20*np.sin(6.2832*31*x))/SR; return fade(norm(np.sin(ph)+.4*np.sin(2*ph)),.05,.12)
def canta(d): x=T(d); fr=np.where((x*2.2).astype(int)%3==0,392,np.where((x*2.2).astype(int)%3==1,349,415)); ph=6.2832*np.cumsum(fr*(1+.045*np.sin(6.2832*6.5*x)))/SR; y=sum(np.sin(h*ph)/h for h in range(1,9)); return fade(norm(filt(y,350,2200)),.05,.12)
def turba(d): x=T(d); y=sum(np.sign(np.sin(6.2832*np.cumsum(f*(1+.10*np.sin(6.2832*(2.3+i*.7)*x+i)))/SR))*(.6+.4*np.sin(6.2832*(4+i)*x+i*2)) for i,f in enumerate((150,190,235,280,330))); return fade(norm(filt(y,350,1900)+.5*filt(R(len(x)),500,2500)),.08,.25)
def acorde(d,ns=(40,47,52,56)): x=T(d); y=sum(np.sign(np.sin(6.2832*440*2**((q-69)/12)*x)) for q in ns); return fade(norm(filt(np.tanh(y*1.5),100,3200)*np.exp(-x*1.6)),.005,.15)
X+=[(600,voo(.6),.14,0),(600,helice(1.75),.15,0),(638,ding(1400,.6),.07,0),(654,voo(.5),.16,-.2),(655,motor(.6,48),.17,-.3),(664,freio(.28),.07,-.1),(671,impacto_s(.3),.16,0),(673,arpejo((67,72),.09),.08,0),(694,voo(.8),.18,0),(716,voo(.4),.12,0),(728,canta(1.75),.13,-.25),(733,ding(620,.5),.08,.3),(776,canta(.8),.06,-.3),(778,metal(.4,500),.12,.2),(800,voo(.35),.12,0),(816,impacto_s(.35),.14,0),(820,arpejo((72,76,79,84),.09),.09,0),(849,ding(1760,.9),.08,.1),
 (868,acorde(1.4),.20,.1),(886,voo(.4),.10,0),(904,ding(2300,.5),.09,-.1),(914,ding(2600,.5),.09,.2),(940,acorde(.9,(45,52,57,61)),.13,0),(962,voo(.6),.14,0),(964,arpejo((88,91,95,96,100,103),.09),.11,0),(985,arpejo((96,91,88,84),.12),.07,0),(1008,ding(1980,1),.10,0),(1034,voo(.3),.10,0),(1048,turba(1.9),.22,0),(1048,impacto_s(.5),.22,0),(1103,voo(.7),.16,0),(1106,ding(500,.6),.05,0),(1132,ding(2640,1.2),.13,.05),(1152,voo(.4),.12,0),(1156,ding(1760,.8),.08,.2),(1180,voo(1.1),.15,0),(1194,arpejo((72,76,79,84,88,91,96,100),.09),.12,0),(1226,impacto_s(.5),.14,0),
 (1246,voo(.3),.10,0),(1262,estalo(),.22,0),(1264,ding(1760,1),.13,0),(1281,arpejo((91,88,84,81),.12),.07,.2),(1314,ding(2100,.8),.09,-.1),(1330,vento_s(2.5),.16,0),(1380,vento_s(.7),.08,.1),(1398,voo(.35),.12,0),(1414,estalo(),.22,0),(1416,ding(1980,1.2),.14,0),(1435,arpejo((79,84,88),.06),.09,-.1),(1456,voo(1.0),.18,0),(1470,arpejo((72,76,79,84,88,91,96),.06),.13,0),(1471,impacto_s(.6),.24,0),(1494,voo(.35),.12,0)]
X+=[(1504+int(i*5.6),ding(880*2**(k/12),.45),.085,-.2+.03*i) for i,k in enumerate((0,2,4,5,7,9,11,12,14,16,17,19,21,23))]
X+=[(1580,impacto_s(.7),.28,0),(1581,arpejo((84,88,91,96,100),.05),.13,0),(1604,voo(.5),.14,0),(1650,voo(.6),.12,0),(1660,clique(),.10,0)]
def passo_s(): x=T(.09); return norm(filt(R(len(x)),180,1400)*np.exp(-x*60))
X+=[(q,passo_s(),.13 if i%2 else .10,(-1)**i*.1) for i,q in enumerate([292,298,304,441,447,452,1248,1254,1259,1332,1340,1348,1356,1363,1400,1406,1411])]
from dubla_som import fecha
if __name__=="__main__": fecha("clipe",X,"sabao",None)
