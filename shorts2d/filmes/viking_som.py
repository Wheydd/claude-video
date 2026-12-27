# som do filme do viking: voz do Paulo + música própria + efeitos feitos por código
import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
from corda_som import t, ding, range_, estalo, catraca
from remo_som import mus, nivela, vento_s, pulo_passo, splash
from buda_som import bril, entulho
def fim(M,n,ini=51.6): # a música acabaria baixinho: emenda um trecho do meio, na batida, para o vídeo recomeçar sem buraco
    k=480; e=np.abs(M).max(1); e=e[:len(e)//k*k].reshape(-1,k).max(1); a=int(ini*SR/k); w=int(4*SR/k); off=max(range(int(5*SR/k),int(30*SR/k)),key=lambda s:np.corrcoef(e[a-w:a],e[a-s-w:a-s])[0,1])*k; i=a*k; f=int(.12*SR); r=np.linspace(0,1,f)[:,None]; o=np.zeros((n,M.shape[1])); o[:i]=M[:i]; o[i:]=M[i-off:n-off]; o[i-f:i]=M[i-f:i]*(1-r)+M[i-f-off:i-off]*r; return nivela(o)
def papel(d=.35): x=T(d); return fade(norm(filt(R(len(x)),1800,8000)*(.4+.6*np.sin(6.2832*19*x)**2)*np.sin(np.pi*x/d)),.01,.06)
def passos(n,v): o=np.zeros(int(SR*(n/v+.5))); s=pulo_passo(); [o.__setitem__(slice(int(k/v*SR),int(k/v*SR)+len(s)),o[int(k/v*SR):int(k/v*SR)+len(s)]+s) for k in range(n)]; return norm(o)
def sino_s(f=294,d=2.6): x=T(d); return fade(norm(sum(a*np.sin(6.2832*f*r*x+i)*np.exp(-x*k) for i,(r,a,k) in enumerate(((.5,.7,.9),(1,1,1.3),(1.19,.7,1.8),(1.5,.5,2.2),(2,.8,2.4),(2.74,.4,4),(4.1,.3,7))))+.3*np.pad(estalo(),(0,len(x)-len(estalo())))),.002,.4)
def mar_s(d): x=T(d); return fade(norm(filt(R(len(x)),200,3200)*(.5+.5*np.sin(6.2832*.42*x)**2)),.25,.3)
def passaros(d=1.6): x=T(d); o=np.zeros(len(x)); [o.__setitem__(slice(i,i+2600),np.sin(6.2832*np.cumsum(3300+k%3*420+700*np.sin(np.arange(2600)/2600*9))/SR)*np.hanning(2600)) for k,i in enumerate(range(0,len(x)-2600,5200))]; return norm(o)
def choro(d=1.4,f=310): x=T(d); u=(x*3.1)%1; ff=f*(1.18-.3*u)*(1+.03*np.sin(6.2832*7*x)); ph=6.2832*np.cumsum(ff)/SR; o=sum(np.sin(h*ph)/h for h in range(1,9)); return fade(norm(filt(o,350,2400)*np.sin(np.pi*u)**.6),.03,.2)
def zum(d=.45): x=T(d); return fade(norm(norm(filt(R(len(x)),1800,9500))*np.exp(-((x-.10)/.055)**2)+.6*norm(filt(R(len(x)),300,1500))*np.exp(-((x-.13)/.08)**2)),.004,.08)
def ranger(d=1.): x=T(d); return fade(norm(filt(np.sign(np.sin(6.2832*np.cumsum(46+22*np.sin(np.pi*x/d))/SR))*(1+.3*R(len(x))),240,1500)),.08,.2)
def gargalha(d,v=5.2,f=135): x=T(d); u=(x*v)%1; ph=6.2832*np.cumsum(f*(1.25-.35*u)*(1-.12*x/d))/SR; o=sum(np.sin(h*ph)/h**.8 for h in range(1,14)); o=norm(filt(o,480,1000))+.5*norm(filt(o,1050,1700))+.3*norm(filt(R(len(x)),900,3000)); return fade(norm(o*np.exp(-u*4.2)*np.clip(u*22,0,1)),.02,.15)
def coracao(d,v=1.5): o=np.zeros(int(SR*(d+.5))); b=batida(52,.3); [o.__setitem__(slice(int(k*SR),int(k*SR)+len(b)),o[int(k*SR):int(k*SR)+len(b)]+b*a) for q in range(int(d*v)) for k,a in ((q/v,1),(q/v+.2,.6))]; return norm(o)
C=[t(278,"mergulho",.18),t(370,"tunel",.12,9),t(492,"tunel",.13,9),t(596,"varre_papel",.13),t(652,"tunel",.12,9),t(724,"tunel",.10,9),t(848,"varre_papel",.12),t(928,"mergulho",.16),t(1034,"tunel",.13,9),t(1150,"tunel",.12,9),t(1201,"mergulho",.18),t(1306,"varre_papel",.13),t(1498,"varre_papel",.18),t(1590,"tunel",.12,9)]
X=[(2,passaros(2.4),.05,.4),(4,sino_s(220,2.2),.10,-.1),(76,ding(1760,.5),.16,.1),(80,bril(1.0),.07,0),(118,ding(1320,.5),.10,0),(142,passaros(1.),.05,.3),
 (162,papel(.5),.12,0),(222,papel(.3),.08,0),(250,impacto_s(.7),.18,0),(252,arpejo((72,76,79,84,88,91),.05),.12,0),(256,bril(1.6),.10,0),
 (278,mar_s(3.2),.20,0),(290,splash(.5),.10,-.3),(318,splash(.5),.10,.3),(346,splash(.5),.08,-.2),(300,ranger(.7),.05,.2),(370,mar_s(1.6),.12,0),(396,vento_s(1.4),.16,0),(414,arpejo((76,79,84,88,91),.06),.10,.2),(424,bril(1.8),.10,.2),
 (459,impacto_s(.7),.26,0),(463,ding(1046,.8),.14,0),(526,vento_s(1.),.14,0),(536,gargalha(1.6,5.2,160),.12,-.2),(560,batida(60,.5),.14,0),
 (621,ding(1568,1.),.20,0),(622,vento_s(.4),.14,0),(625,bril(1.),.10,0)]
X+=[(f,batida(92,.32),.34,p) for f,p in ((655,-.2),(660,.2),(665,-.2),(670,.2),(675,-.2),(680,.2),(686,-.2),(691,.2),(696,-.2),(701,.2))]
X+=[(712,choro(1.2,300),.09,-.3),(742,choro(1.4,210),.08,.3),(784,choro(1.2,300),.06,-.3),(802,ding(1760,.5),.16,0),(826,ding(1320,.4),.09,0),(850,choro(1.1,360),.10,-.2),(862,choro(.8,230),.07,.2),
 (884,ranger(1.1),.20,0),(886,catraca(7,9),.10,0),(890,bril(1.6),.10,0),(908,batida(66,.5),.16,0),(930,passos(9,4.2),.12,0),(934,tambor_s(2.0,2.),.10,0),
 (995,sino_s(294,2.4),.30,-.1),(1015,sino_s(247,2.2),.26,.1),(1036,vento_s(.6),.14,0),(1048,coracao(1.4,1.6),.26,0),(1055,ding(1318,.5),.09,0),(1066,zum(),.10,0),
 (1078,impacto_s(1.1),.42,0),(1079,madeira(.8),.26,0),(1080,entulho(.8),.14,.1),(1092,zum(),.22,.2),(1098,metal(1.1,1900),.16,.2),(1100,batida(70,.5),.16,0),(1128,madeira(.7),.12,.4),(1112,arpejo((67,72,76,79,84),.05),.10,0),
 (1152,impacto_s(.6),.14,0),(1158,ding(660,.4),.08,-.3),(1165,ding(622,.4),.08,.2),(1172,ding(587,.5),.08,0),(1203,vento_s(2.),.12,0),(1206,passos(8,4.8),.12,0),(1262,zum(),.20,.2),(1267,impacto_s(1.),.34,0),(1267,metal(1.4,1750),.16,.2),(1274,impacto_s(.6),.20,0),(1276,arpejo((67,72,76,79,84,88),.05),.12,0),
 (1308,passos(5,3.6),.09,.3),(1362,zum(),.08,-.2),(1364,metal(.7,1300),.10,-.2),(1374,madeira(.7),.12,.3),(1384,ding(392,.9),.16,0),(1394,ding(370,.9),.12,0),
 (1436,impacto_s(1.),.28,0),(1440,coracao(.9,1.8),.16,0),(1470,sino_s(147,1.8),.26,0),(1474,metal(.6,900),.16,0),(1502,papel(.5),.12,0),(1506,mar_s(1.6),.10,0),(1512,ding(988,.5),.07,-.2),(1530,ding(1175,.5),.07,0),(1558,madeira(.7),.12,-.2),(1562,arpejo((72,76,79,84),.06),.08,.2),
 (1598,papel(.45),.20,0),(1610,ding(440,.8),.16,0),(1612,impacto_s(.5),.14,0),(1618,papel(.4),.13,.4),(1628,batida(80,.3),.10,0),(1634,sino_s(220,.9),.08,0)]
if __name__=="__main__": monta("viking",1650,C,X,fim,[[0,1.9,2.1,5.3,8.5,9.2,12.9,15.4,16.4,19.8,21.8,24.1,28.3,29.8,31,33.2,34.4,35.9,36.1,38.4,40,42.2,43.5,43.7,47.2,48,49,50,53.3,55],[0,0,1,1,2,2,2.5,2,0,1,-1,-3,-2,2,.5,0,-6,-6,3,1.5,1,2.5,1,-5,-4,-2,1,1,1.5,1]],gm=-12,quadros=[0,61,160,278,370,459,492,596,652,724,848,928,995,1034,1078,1150,1201,1306,1436,1498,1590,1650])
