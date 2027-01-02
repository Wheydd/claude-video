import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
from corda_som import range_, estalo, ding, catraca, t
from mina_som import graos_s, pedras_s, clique, eco, rodinha
TAU=6.2832
def trem_s(d,v0=6,v1=6,chega=0,vai=0): # vapor em 4 tempos + roncar das rodas; v = batidas por segundo
    x=T(d); n=R(len(x)); f=np.cumsum(np.linspace(v0,v1,len(x)))/SR; k=np.floor(f)%4; p=(f%1); env=np.exp(-p*5)*np.minimum(1,p*30)*(1+.5*(k==0)); o=norm(filt(n,300,3200)*env)+.8*norm(filt(R(len(x)),40,170))+.35*norm(filt(R(len(x)),1500,5000)*(np.exp(-((f*.5)%1)*22)+.7*np.exp(-((f*.5+.82)%1)*22)))
    e=np.ones(len(x)); 
    if chega: e*=np.linspace(0,1,len(x))**2.2
    if vai: e*=(1-np.linspace(0,1,len(x)))**1.6
    return fade(norm(o*e),.05,.12)
def apito(d=1.1,f=1.0): # apito a vapor: acorde com sopro
    x=T(d); vib=1+.006*np.sin(TAU*5.5*x)+.02*np.exp(-x*9)*-1; ph=np.cumsum(vib)/SR; o=sum(a*np.sin(TAU*q*f*ph) for q,a in ((466,.9),(587,.8),(698,.7),(932,.35),(1174,.25)))+.5*filt(R(len(x)),900,4500); return fade(norm(o),.07,.25)
def freio(d=1.2): # aço rangendo
    x=T(d); f=2300+420*np.sin(TAU*.7*x)+60*np.sin(TAU*31*x); o=np.sin(TAU*np.cumsum(f)/SR)+.6*np.sin(TAU*np.cumsum(f*1.51)/SR)+.9*filt(R(len(x)),2000,7000); return fade(norm(o*(.6+.4*np.sin(TAU*47*x))),.03,.4)
def serra_s(n,per=11,seed=3): # serra no aço: vai e vem (ida mais forte), dentes raspando e um cantar metálico
    m=int(per/30*SR); o=np.zeros(m*n+SR//3)
    for k in range(n):
        for h in (0,1):
            L=m//2; q=np.arange(L)/SR; u=q/(L/SR); e=np.sin(np.pi*u)**.7*(1 if h==0 else .62); f=(3100+260*np.sin(k*2.1))*(1-.10*u) if h==0 else 2650*(1+.06*u)
            b=norm(filt(R(L),1700,7200))*(.62+.38*np.sign(np.sin(TAU*92*q)))+.45*norm(filt(R(L),350,1100))+.16*np.sin(TAU*np.cumsum(f)/SR); i=k*m+h*L; o[i:i+L]+=e*b
    return fade(norm(o),.01,.12)
def queda(): # o trilho solta: tranco grave e badalada de aço
    return norm(np.pad(norm(eco(metal(.9,410),.13,.42,3)),(0,0)))
def boing(): x=T(.8); return norm(np.sin(TAU*np.cumsum(210+70*np.sin(TAU*15*x)*np.exp(-x*4))/SR)*np.exp(-x*5.5)+.4*np.sin(TAU*np.cumsum(630+120*np.sin(TAU*15*x)*np.exp(-x*4))/SR)*np.exp(-x*7))
def tanque_s(d): x=T(d); return fade(norm(norm(filt(R(len(x)),40,220)*(.6+.4*np.sin(TAU*11*x)))+.35*norm(filt(R(len(x)),900,3500)*np.exp(-((x*9)%1)*9))),.3,.4)
def vento_s(d=1.2): x=T(d); u=x/d; return fade(norm(filt(R(len(x)),250,1800)*np.sin(np.pi*u)**1.2),.05,.1)
def gotas(d):
    o=np.zeros(int(SR*(d+.3)))
    for k in range(int(d*9)): i=int(rng.random()*d*SR); q=T(.12); f=500+rng.random()*500; b=np.sin(TAU*np.cumsum(f*(1+2.2*q/.12))/SR)*np.exp(-q*30); o[i:i+len(b)]+=b[:len(o)-i]
    return norm(o)
C=[t(68,"tunel",.12,8),t(110,"tunel",.14,8),t(216,"papel",.16),t(275,"varre_papel",.16),t(331,"varre_papel",.22),t(494,"tunel",.2),t(621,"dourado",.18),t(725,"luar_papel",.22),t(898,"papel",.18),t(1034,"papel",.16),t(1098,"mergulho",.16),t(1226,"dourado",.16),t(1332,"varre_papel",.2),t(1444,"tunel",.2),t(1552,"papel",.18),t(1588,"varre_papel",.16)]
X=[(0,serra_s(4)[:int(SR*41/30)],.21,.15),(40,queda(),.30,.1),(40,impacto_s(.5),.26,.05),(42,pedras_s(.7),.14,.2),(52,vento_s(.5),.10,.2),(56,ding(2093,.8),.09,.2),(76,suspiro() if 'suspiro' in globals() else vento_s(.4),.10,0),(68,treme(1.6),.16,0),(70,pedras_s(1.2),.18,.2),(110,trem_s(1.7,5,6,chega=1),.34,-.2),(114,apito(.9),.17,-.3),(156,trem_s(2.6,7,7),.44,0),(158,apito(.75,1.04),.20,-.1),(169,impacto_s(.7),.34,0),(170,freio(.8),.07,.3),(214,vento_s(1.3),.22,.1),(247,vento_s(.8),.20,0),(246,trem_s(1.2,7,7,vai=1),.22,.2),(265,impacto_s(.6),.34,0),(259,estalo(),.2,-.2),(259,boing(),.14,-.2),(266,folhas(.5),.16,0),(275,trem_s(2.0,6,5.5,vai=1),.18,.4),(300,apito(.8,.97),.07,.5),
 (331,folhas(1.0),.05,0),(366,trem_s(4.3,2.5,3.5,chega=1),.13,-.4),(400,apito(.7),.05,-.5),(500,eco(metal(.5,900),.2,.3,2),.20,-.2),(528,eco(metal(.5,1100),.2,.3,2),.22,.2),(536,ding(1760,.7),.08,0),(547,trem_s(2.5,5,5),.26,0),(585,eco(metal(.7,620),.12,.4,2),.42,0),(585,impacto_s(.6),.30,0),(587,freio(.35),.06,.2),(596,apito(.7),.10,.2),
 (625,ding(2300,.8),.10,.2),(630,ding(2300,.6),.07,.2),(621,rodinha(3.3)*.6,.05,0),(680,impacto_s(.35),.20,0),(682,pedras_s(.4),.12,.1),(690,vivas(.8),.06,0),
 (725,grilos(5.6),.045,0),(728,tanque_s(5.2),.06,0),(898,grilos(4.4),.05,0),(930,folhas(.7),.08,.3),(982,folhas(.7),.08,-.3),(1034,grilos(2.2),.045,0),(1040,folhas(1.2),.07,.1),(1098,grilos(1.2),.03,0),(1134,ding(700,.5),.08,0),(1140,gotas(1.6),.16,.1),(1172,graos_s(1.8),.15,0),(1200,range_(.9,120),.08,0),(1230,graos_s(1.1),.12,-.1),(1228,catraca(9,9),.12,.1),(1260,range_(.7,170),.13,.1),(1261,estalo(),.16,0),
 (1284,trem_s(.35,5,3),.24,0),(1288,freio(1.5),.24,0),(1290,eco(metal(.6,540),.14,.4,3),.30,0),(1291,filt(R(int(1.1*SR)),1800,7500)*np.exp(-T(1.1)*1.6),.13,.2),(1326,filt(R(int(.9*SR)),900,5000)*np.exp(-T(.9)*3.5)*.9,.12,0),
 (1332,tanque_s(3.8),.16,0),(1371,madeira(.5),.16,.2),(1383,madeira(.5),.18,.2),(1444,filt(R(int(1.6*SR)),500,4000)*np.exp(-T(1.6)*2)*.8,.12,.1),(1446,arpejo((79,84,88,91),.07),.07,0),(1520,ding(1980,1),.08,0),(1554,graos_s(.9),.08,0),(1574,vento_s(.7),.16,-.2),(1574,graos_s(.9),.13,-.3),(1576,arpejo((84,88,91,96,100),.05),.08,0),(1592,vento_s(.5),.09,0),(1606,impacto_s(.3),.12,0),(1607,ding(1500,.5),.08,0),(1604,vento_s(.35),.10,-.2),(1613,clique(),.12,.1),(1613,serra_s(1)[:int(SR*7/30)],.17,.15)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("trem",1620,C,X,mus,[[0,2.2,2.6,4.9,5.3,7.1,7.3,9.1,9.4,11,11.4,20.5,20.9,24,24.4,29.8,30.1,36.4,36.7,42.6,42.9,44.4,44.8,48,48.3,51.7,52,54],[1,1,-4,-3,1,1,1,1,0,0,0,0,1,1,-1,-1,-4,-4,-2,-1,1,1,0,1,-1,0,-3,0]],quadros=[0,68,110,156,216,246,275,331,494,547,621,725,898,1034,1098,1226,1284,1332,1444,1552,1588,1620])
