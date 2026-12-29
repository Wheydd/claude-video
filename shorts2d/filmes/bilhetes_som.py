# som dos bilhetes (filme inteiro): voz do Paulo (dubla.py); trilha já paga do `diamante` + efeitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s
from lencol_som import passo_s, tensao, motor
def papel_s(d=.3): x=T(d); return fade(norm(filt(R(len(x)),1600,8200)*np.sin(np.pi*x/d)**1.3*(.5+.5*(rng.random(len(x)//500+1).repeat(500)[:len(x)]>.4))),.02,.08)
def chuva_p(d,v=22): # muitos papéis caindo
    o=np.zeros(int(SR*(d+.3)))
    for k in range(int(d*v)): i=int(rng.random()*d*SR); q=T(.09); b=norm(filt(R(len(q)),1500,7500)*np.sin(np.pi*q/.09))*(.3+.7*rng.random()); o[i:i+len(b)]+=b[:len(o)-i]
    return norm(o)
def cospe_s(d,v=13): # impressora de bilhete
    o=np.zeros(int(SR*(d+.1)))
    for k in range(int(d*v)): i=int(k/v*SR); q=T(.055); b=(.6*np.sign(np.sin(6.2832*(420+60*(k%4))*q))+norm(filt(R(len(q)),1200,6000)))*np.exp(-q*50); o[i:i+len(b)]+=b[:len(o)-i]
    return fade(norm(filt(o,200,7000)),.03,.06)
def tique(k=0): x=T(.07); return norm((np.sin(6.2832*(1900 if k else 1500)*x)+.5*filt(R(len(x)),1500,6000))*np.exp(-x*85))
def bola_s(n): return norm(np.concatenate([ding(700+n*120,.12),ding(900+n*120,.12)*.6,ding(1000+n*120,.5)*.5]))
def giz(d=.25): x=T(d); return fade(norm(filt(R(len(x)),2200,8000)*(.4+.6*np.abs(np.sin(6.2832*17*x)))),.02,.05)
def povo(d): x=T(d); return fade(norm(filt(R(len(x)),260,1500)*(.6+.4*np.sin(6.2832*3.3*x)*np.sin(6.2832*1.1*x))),.15,.3)
def globo_s(d): # bolinhas batendo no globo
    o=np.zeros(int(SR*(d+.2)))
    for k in range(int(d*20)): i=int(rng.random()*d*SR); q=T(.05); b=np.sin(6.2832*(900+900*rng.random())*q)*np.exp(-q*110)*(.3+.7*rng.random()); o[i:i+len(b)]+=b[:len(o)-i]
    return norm(o)
X=[(0,chuva_p(4.0),.12,0),(0,arpejo((76,79,84,88,91),.05),.10,0),(22,papel_s(),.10,.2),(42,papel_s(),.10,-.2),(56,voo(1.4),.14,0),(100,impacto_s(.4),.10,-.3),(112,ding(1900,.7),.09,0),
(124,voo(.6),.11,0),(126,motor(1.2),.05,-.3),(174,ding(1500,.5),.09,.2),(180,arpejo((72,76,79),.07),.09,.2),(209,giz(.3),.13,-.1),(220,giz(.22),.13,0),(230,giz(.26),.13,.1),(245,voo(.35),.10,0),(258,arpejo((76,83,88,95),.045),.16,0),
(278,voo(.8),.16,0),(282,arpejo((64,67,71,74,78,81,85,88),.09),.12,0),(330,ding(1200,.6),.07,0),(350,papel_s(.25),.13,-.2),(366,ding(1050,.3),.12,.1),(374,cospe_s(.4),.13,0),(384,papel_s(.2),.12,0),(388,ding(2100,.6),.09,0),
(402,tensao(1.1,90),.12,0),(404,papel_s(.8),.13,0),(438,impacto_s(.8),.36,0),(439,arpejo((72,76,79,84,88,91,96),.045),.20,0),(442,vivas(1.0),.09,0),(495,voo(.35),.12,0),(502,impacto_s(.4),.20,0),(505,ding(2300,.7),.10,-.1),(512,eco(ding(300,.5),.1,.3,2),.07,.2),
(530,voo(1.3),.13,0),(534,povo(2.0),.14,0),(560,vivas(1.0),.14,0),(590,voo(.5),.14,0),(634,voo(.25),.09,0),(634,cospe_s(.7),.17,.2),(655,cospe_s(.75),.18,0),(678,cospe_s(1.9,20),.24,0),(680,chuva_p(1.8,30),.16,0),(700,ding(1500,.2),.07,-.3),(712,ding(1700,.2),.07,.3),
(735,voo(.3),.08,0),(759,madeira(.4),.22,.1),(760,metal(.3,1600),.10,.1),(784,ding(2400,.5),.11,.2),(818,cospe_s(1.3,18),.20,0),(840,ding(1400,.4),.06,0),
(860,voo(.5),.10,0),(860,globo_s(3.0),.08,.1),(864,arpejo((72,76,79,84),.09),.13,0),(888,ding(880,.8),.09,0),(953,voo(.5),.16,0),(953,tensao(3.5,60),.16,0),(1017,cospe_s(.6,24),.18,0),(1035,tensao(.8,110),.16,0),
(1060,voo(.2),.12,0),(1066,impacto_s(1.0),.46,.1),(1067,madeira(.6),.20,.1),(1082,ding(300,1.2),.12,0),(1130,ding(240,1.2),.12,.2),(1165,voo(.8),.12,0),(1168,arpejo((81,85,88,92),.12),.09,.2),(1200,tensao(1.3,75),.12,0),
(1241,globo_s(3.9),.10,.1),(1355,tensao(1.1,55),.20,0),(1360,norm(canhao_s(1.1)),.10,0),(1372,norm(canhao_s(1.1)),.12,0),(1382,norm(canhao_s(1.1)),.12,0),(1396,impacto_s(.7),.30,0),(1397,arpejo((72,76,79,84,88,91,96),.04),.20,0),
(1412,voo(.9),.13,0),(1414,chuva_p(3.2,26),.17,0),(1515,papel_s(.3),.16,.2),(1520,arpejo((76,79,84,88,91,96,100),.045),.24,.1),(1522,ding(2400,.9),.12,.1),(1550,vivas(1.2),.26,0),(1550,chuva_p(1.0),.10,0),
(1576,voo(.4),.08,0),(1586,rodinha(.6),.10,-.1),(1602,impacto_s(1.1),.50,0),(1603,metal(.9,700),.20,0),(1612,clique(),.18,0),(1626,impacto_s(.4),.20,.1),(1640,range_(.5,120),.05,.1),
(1666,chuva_p(1.4,24),.14,0),(1700,papel_s(.3),.10,-.2),(1720,ding(360,.8),.09,-.1),(1746,ding(280,.9),.09,.1),(1772,arpejo((72,76,79,84,88),.05),.17,0),(1772,vivas(1.1),.14,0),(1786,papel_s(.3),.13,0),
(1810,papel_s(.3),.10,0),(1829,impacto_s(.7),.44,0),(1829,madeira(.4),.24,0),(1876,voo(1.2),.12,0),(1880,chuva_p(1.4),.12,0),(1912,arpejo((76,79,84),.05),.08,0)]
for i in range(27): X.append((953+i*(6 if i<6 else 4),tique(i%2),.16 if i<18 else .22,(-1)**i*.15))
for i,q in enumerate([1252,1281,1299,1323,1341]): X+=[(q-10,voo(.3),.05,-.2),(q,bola_s(i),.17,.3-.12*i)]
X+=[(q,passo_s(),.12 if i%2 else .08,(-1)**i*.1) for i,q in enumerate(list(range(130,180,9))+list(range(592,634,5))+list(range(62,98,8))+list(range(736,752,8))+list(range(990,1017,5))+list(range(1084,1132,8)))]
from dubla_som import fecha
if __name__=="__main__": fecha("bilhetes",X,"diamante",([0,950,960,1060,1068,1085,1240,1350,1360,1394,1400,1575,1600,1615,1770,1925],[1,1,.8,.75,.3,.9,1,.8,.35,.35,1.1,1.1,.6,.95,1.05,1]))
