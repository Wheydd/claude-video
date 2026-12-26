import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
t=lambda q,nome,g,d=16:(q-d/2,nome,g,0.0,d)
def risco(d=.6): x=T(d); return fade(norm(filt(R(len(x)),1800,8000)*np.exp(-((x-.12)/.07)**2)+.9*filt(R(len(x)),500,4200)*np.where(x>.2,np.exp(-(x-.2)*9),0)),.01,.1)
def helice(d): x=T(d); return fade(norm(sum(np.sin(6.2832*62*k*x+k)/k for k in (1,2,3,4))*(.7+.3*np.sin(6.2832*15*x))+.3*filt(R(len(x)),100,900)),.2,.5)
def clique(): return norm(np.concatenate([metal(.2,2400),metal(.3,1700)]))
def passos(d,v=4.6):
    o=np.zeros(int(SR*(d+.3)))
    for k in range(int(d*v)): i=int(k/v*SR); x=T(.13); b=norm(filt(R(len(x)),300,3800)*np.exp(-x*26))+.7*np.sin(6.2832*95*x)*np.exp(-x*34); o[i:i+len(b)]+=b*(1 if k%2 else .75)
    return norm(o)
def coracao(d,v=1.5):
    o=np.zeros(int(SR*(d+.6)))
    for k in range(int(d*v)):
        for a,g in ((0,1),(.2,.7)): i=int((k/v+a)*SR); x=T(.24); b=np.sin(6.2832*52*x)*np.exp(-x*16)*g; o[i:i+len(b)]+=b[:len(o)-i]
    return norm(o)
def nhac(): x=T(.14); return norm(filt(R(len(x)),700,4200)*np.exp(-x*30)+.6*np.sin(6.2832*(240-600*x)*x)*np.exp(-x*30))
C=[t(54,"tunel",.2),t(114,"ao_ceu",.24),t(209,"tunel",.22),t(262,"varre_papel",.24),t(318,"mergulho",.2),t(427,"tunel",.24,12),t(463,"varre_papel",.2,12),t(551,"tunel",.22,12),t(594,"tunel",.2,12),t(793,"varre_papel",.22),t(1078,"dourado",.2),t(1248,"luar_papel",.18),t(1307,"papel",.22),t(1388,"tunel",.18),t(1427,"ao_ceu",.2)]
X=[(0,fogo(4.2),.15,0),(0,impacto_s(.9),.30,0),(56,risco(),.42,.1),(66,fogo(2),.14,.1),(114,helice(3.6),.13,-.1),(226,clique(),.34,.1),(262,ondas(2.2),.10,0),(318,flecha(1.2),.16,-.2),(320,fogo(3.7),.06,-.3),(356,impacto_s(.6),.34,0),(357,fogo(2.6),.14,.1),(381,tambor_s(1.4,2.4),.20,0),(384,fogo(1.6),.14,0),(427,passos(2.8),.30,0),(427,fogo(5.4),.10,0),(466,tambor_s(1.3,4.2),.16,0),(505,passos(.5),.26,.1),(512,impacto_s(.8),.40,0),(520,coracao(1.6,2),.20,0),(552,risco(),.42,0),(562,fogo(1.6),.10,0),(606,risco(.5),.14,0),(606,fogo(4),.17,0),(680,fogo(4),.09,0),(690,passos(3.4,4.2),.20,.1),(806,impacto_s(.6),.34,-.1),(808,folhas(1.2),.07,0),(793,fogo(2),.08,0),(851,fogo(3.2),.20,0),(851,ondas(3),.12,0),(860,coracao(2.6,1.3),.24,0),(1008,fogo(2),.04,0),(1024,madeira(.5),.10,-.1),(1046,ondas(1.4),.05,0),(1118,metal(.9,1500),.16,.2),(1130,metal(.5,2100),.10,.1),(1174,ondas(5),.07,0),(1250,folhas(1.4),.05,0),(1310,risada(2),.025,0),(1388,grilos(1.6),.02,0),(1427,fogo(.6),.14,0)]
X+=[(952+i*8,nhac(),.13,(i%3-1)*.15) for i in range(7)]+[(1316+i*9,interruptor(),.05,-.1) for i in range(6)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("fogo",1440,C,X,mus,[[0,3.6,3.9,10.5,10.8,14,14.3,22.6,26,26.5,30.4,30.8,38.6,39.1,41.4,41.8,46.2,47.4,48],[1,1,0,0,-2,-2,1,0,-1,-4,-3,-1,-1,-4,-3,-2,-2,0,1]],quadros=[0,114,209,318,427,551,680,793,922,1078,1174,1248,1307,1388,1440])
