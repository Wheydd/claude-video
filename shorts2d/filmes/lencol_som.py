# som do balão (filme inteiro): voz do Paulo (dubla.py); trilha já paga dos `mineiros` + efeitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s, splash
def passo_s(): x=T(.09); return norm(filt(R(len(x)),180,1400)*np.exp(-x*60))
def costura_s(d,v=17): # máquina de costura: agulha + pedal
    o=np.zeros(int(SR*(d+.1)))
    for k in range(int(d*v)): i=int(k/v*SR); q=T(.045); b=(np.sin(6.2832*(1900+300*(k%2))*q)*.5+norm(filt(R(len(q)),900,5200)))*np.exp(-q*95)*(.7+.3*(k%2)); o[i:i+len(b)]+=b[:len(o)-i]
    return fade(norm(o+.18*norm(filt(np.sign(np.sin(6.2832*58*T(len(o)/SR)[:len(o)])),60,420))),.05,.08)
def pano_s(d=.4): x=T(d); return fade(norm(filt(R(len(x)),500,4200)*np.sin(np.pi*x/d)**1.5),.02,.1)
def fogo_s(d): x=T(d); return fade(norm(norm(filt(R(len(x)),90,900))*(.75+.25*np.sin(6.2832*7*x))+.5*norm(filt(R(len(x)),2200,8000)*(rng.random(len(x)//300+1).repeat(300)[:len(x)]>.72))),.08,.3)
def chia(d): x=T(d); return fade(norm(filt(R(len(x)),1800,9000)),.03,.2)
def rasga(d=.7): x=T(d); return fade(norm(filt(R(len(x))*(np.sin(6.2832*(60+90*x/d)*x)>.2),700,7000)*(.4+.6*x/d)),.01,.1)
def grilo(d): x=T(d); return fade(norm(np.sin(6.2832*4300*x)*(np.sin(6.2832*22*x)>.2)*(np.sin(6.2832*1.4*x)>.3)),.1,.2)
def motor(d,f=58): x=T(d); ph=6.2832*np.cumsum(f*(1+.03*np.sin(6.2832*5*x)))/SR; return fade(norm(filt(sum(np.sin(h*ph)/h**.6 for h in range(1,12)),70,1300)*(.75+.25*np.sin(ph/2))),.15,.25)
def sirene_(d): x=T(d); return fade(norm(filt(np.sin(6.2832*np.cumsum(np.where((x*2.4).astype(int)%2,587,440))/SR)+.3*np.sin(6.2832*2*np.cumsum(np.where((x*2.4).astype(int)%2,587,440))/SR),350,2600)),.1,.3)
def tensao(d,f=70): x=T(d); return fade(norm(filt(sum(np.sin(6.2832*f*r*x) for r in (1,1.19,2.01)),40,600)*(x/d)**1.4),.1,.06)
def queda_s(d): x=T(d); return fade(norm(filt(R(len(x)),200,2600)*(.3+.7*x/d)+.25*np.sin(6.2832*np.cumsum(900*np.exp(-x/d*1.1))/SR)),.1,.12)
X=[(0,costura_s(2.0),.13,.15),(0,arpejo((79,84,88),.06),.07,0),(26,ding(1500,.5),.06,0),(48,pano_s(),.09,-.2),(63,voo(.6),.12,0),(63,vento_s(2.4),.13,0),(66,fogo_s(1.9),.09,0),(133,voo(.4),.10,0),(140,motor(2.4),.08,-.3),(182,ding(620,.6),.07,.2),(197,tensao(.8),.10,0),(223,impacto_s(.5),.16,0),(223,grilo(3.2),.03,-.3),(290,ding(520,.8),.10,.1),(292,impacto_s(.4),.18,0),(300,ding(2100,.12),.08,.2),(309,ding(2100,.12),.08,.1),(318,ding(2100,.12),.08,0),
(334,ding(1760,.9),.09,0),(346,voo(1.0),.12,0),(348,arpejo((72,76,79,84,88),.08),.09,0),(390,ding(1980,.6),.10,.2),(392,pano_s(1.0),.12,.1),(420,pano_s(1.1),.12,.1),(450,pano_s(.7),.10,.1),(446,impacto_s(.2),.08,-.3),(481,ding(500,.6),.08,.2),(511,ding(420,.7),.08,-.1),(523,arpejo((76,79,83),.07),.07,-.1),(573,voo(.5),.11,0),(573,costura_s(2.5,14),.20,.1),(616,ding(620,.5),.05,-.1),(633,ding(1500,.4),.06,0),
(649,voo(.35),.10,0),(655,chia(1.9),.14,0),(664,queda_s(1.2),.10,.1),(687,eco(ding(300,.7),.12,.3,2),.10,-.1),(706,impacto_s(.4),.20,0),(719,ding(760,.4),.07,0),(726,costura_s(.45),.13,.1),(737,fogo_s(2.2),.12,0),(745,voo(1.2),.13,0),(799,vento_s(1.6),.15,0),(808,ding(980,.5),.05,.1),(833,impacto_s(.4),.20,0),(833,queda_s(.75),.24,0),(855,impacto_s(1.0),.42,0),(856,pano_s(.7),.15,.1),(860,pedras_s(.5),.10,.2),(885,tensao(1.4,62),.16,0),(885,ding(360,1.0),.10,0),(929,voo(.35),.10,0),(967,grilo(1.4),.04,.2),(970,vento_s(1.2),.07,0),(1015,ding(980,.4),.10,.1),(1016,impacto_s(.3),.16,.1),(1035,eco(impacto_s(.4),.16,.4,3),.20,0),
(1056,tensao(1.2,82),.12,0),(1072,ding(420,.7),.09,.3),(1092,costura_s(1.35,21),.20,.1),(1133,voo(.3),.12,0),(1140,eco(metal(.9,900),.16,.4,3),.36,0),(1140,impacto_s(.8),.30,0),(1166,grilo(2.4),.035,.3),(1170,fogo_s(4.1),.10,0),(1178,ding(1200,.4),.05,-.2),(1232,ding(1500,.4),.05,.2),(1248,voo(1.2),.20,0),(1250,arpejo((60,67,72,76,79,84),.07),.13,0),(1293,vento_s(3.0),.12,0),(1322,impacto_s(.6),.26,0),(1322,fogo_s(1.9),.30,0),(1330,eco(ding(300,.6),.1,.4,2),.10,0),(1355,chia(1.0),.24,.2),(1380,ding(1300,.6),.06,0),
(1386,vento_s(2.6),.11,0),(1414,rasga(.75),.40,0),(1418,chia(1.4),.14,.1),(1440,fade(chia(.5),.02,.4),.12,0),(1444,ding(260,1.0),.12,0),(1463,queda_s(3.9),.30,0),(1463,impacto_s(.4),.16,0),(1500,vento_s(2.8),.14,0),(1535,tensao(1.6,55),.20,0),(1583,impacto_s(1.1),.40,0),(1586,sirene_(1.4),.10,.4),(1588,motor(1.2),.16,.4),(1614,pano_s(.35),.10,.3),(1655,tensao(1.7,75),.10,0),(1677,ding(700,.8),.06,0),(1706,ding(1200,.5),.07,.2),
(1717,arpejo((67,72,76,79,84,88,91),.05),.20,0),(1717,vivas(1.0),.12,0),(1742,voo(.4),.09,0),(1744,grilo(1.2),.02,.3),(1782,ding(640,.6),.07,-.2),(1808,pano_s(.4),.08,.2),(1812,raspa_c(.5),.07,.3) if "raspa_c" in globals() else (1812,pano_s(.5),.07,.3),(1834,ding(420,.8),.08,0),(1862,voo(.4),.10,0),(1866,costura_s(1.5,18),.14,.15),(1870,arpejo((76,79,84),.07),.07,0)]
X+=[(q,passo_s(),.12 if i%2 else .09,(-1)**i*.1) for i,q in enumerate(list(range(136,214,9))+list(range(226,296,10))+list(range(392,434,9))+list(range(931,966,5))+list(range(972,1018,9))+list(range(1622,1650,9))+list(range(1866,1894,9)))]
from dubla_som import fecha
if __name__=="__main__": fecha("lencol",X,"mineiros",([0,640,650,735,850,930,1290,1390,1420,1583,1600,1712,1720,1910],[1,1,.8,1,.7,1,1,1,.8,.75,.8,.8,1.2,1]))
