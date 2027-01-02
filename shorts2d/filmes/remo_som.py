# som do filme do remo: voz do Paulo + música já paga do `leque` (Japão, emendada para 55 s) + efeitos feitos por código. 0 crédito além da voz
import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
from corda_som import t, ding
def chuva_s(d): x=T(d); o=norm(filt(R(len(x)),500,5200))*.7+.35*norm(filt(R(len(x)),120,500)); return fade(norm(o*(1+.12*np.sin(6.2832*.31*x))),.25,.35)
def vento_s(d=1.2): x=T(d); u=x/d; return fade(norm(filt(R(len(x)),250,1800)*np.sin(np.pi*u)**1.2),.05,.1)
def splash(d=.9): x=T(d); return fade(norm(norm(filt(R(len(x)),300,6000))*np.exp(-x*5)+.7*np.sin(6.2832*np.cumsum(150*np.exp(-x*7)+50)/SR)*np.exp(-x*8)),.002,.3)
def raspa(): x=T(.42); return fade(norm(filt(R(len(x)),700,4200)*np.sin(np.pi*x/.42)**.7*(.6+.4*np.sin(6.2832*38*x))),.02,.06)
def ronco(d=1.0): x=T(d); return fade(norm(filt(R(len(x)),70,420)*(np.sin(6.2832*24*x)>.1)*np.sin(np.pi*x/d)),.05,.1)
def pulo_passo(): x=T(.10); return fade(norm(norm(filt(R(len(x)),200,2400))*np.exp(-x*38)+.6*np.sin(6.2832*95*x)*np.exp(-x*40)),.002,.02)
C=[t(q,"tunel",.14,9) for q in (106,209,441,541,747,872,978,1010,1155,1273,1492,1584)]+[t(292,"varre_papel",.16),t(648,"varre_papel",.18),t(1374,"varre_papel",.18),t(1095,"mergulho",.16),t(508,"brilho",.14,20)]
X=[(0,chuva_s(6.95),.055,0),(872,chuva_s(9.4),.06,0),(1374,chuva_s(3.95),.05,0),(1584,chuva_s(2.2),.055,0),(541,ondas(3.6),.10,0),(747,ondas(4.2),.13,0),(1492,ondas(3.1),.09,0),
 (74,vento_s(.4),.16,.2),(76,madeira(.5),.12,.2),(118,metal(1.0,1500),.14,.1),(150,metal(.8,1900),.08,.3),(215,gongo_s(2.0),.10,0),(292,ding(988,.5),.09,0),(341,ding(988,.5),.09,0),(409,ding(784,.7),.11,0),(300,batida(80,.3),.08,0),(322,batida(80,.3),.08,0),(352,batida(80,.3),.08,0),(374,batida(80,.3),.08,0),
 (443,ronco(1.0),.10,0),(476,ronco(.9),.10,0),(514,ding(1318,.8),.12,0)]+[(546+i*18,raspa(),.13,.2) for i in range(6)]+[(700,ding(1760,.7),.12,0),(702,arpejo((72,76,79,84),.06),.09,0),(770,metal(.7,1300),.14,-.2),(803,vento_s(.6),.20,.3),(838,splash(),.30,0),(880,batida(60,.5),.10,0),(990,metal(.5,1700),.10,.2)]+[(1012+i*5,pulo_passo(),.16,(-1.)**i*.4) for i in range(9)]+[(1012,tambor_s(1.5,6),.16,0),(1050,vento_s(.35),.22,0),(1058,metal(1.4,1180),.34,0),(1058,impacto_s(.8),.34,0),(1060,madeira(.6),.20,0),(1124,impacto_s(.6),.30,-.2),(1125,splash(.6),.12,-.2),(1190,arpejo((72,76,79,84,88),.06),.09,0),(1312,ding(1568,.7),.10,0)]+[(1390+i*4,pulo_passo(),.05,0) for i in range(12)]+[(1444,ding(1760,.9),.11,0),(1521,ding(1318,.6),.10,0),(1557,ding(1046,.6),.10,0),(1586,ding(1760,.6),.09,0)]
def mus(M,n): # emenda na batida: acha o salto para trás em que os dois trechos mais se parecem
    if len(M)>=n: return nivela(M[:n].copy())
    e=np.abs(M).max(1); k=480; e=e[:len(e)//k*k].reshape(-1,k).max(1); fal=(n-len(M))//k+60; a=int(30*SR/k); w=int(4*SR/k); best=max(range(fal,fal+500),key=lambda s:np.corrcoef(e[a:a+w],e[a-s:a-s+w])[0,1]); i=a*k; j=(a-best)*k; f=int(.12*SR); r=np.linspace(0,1,f)[:,None]; o=np.concatenate([M[:i],M[i:i+f]*(1-r)+M[j:j+f]*r,M[j+f:]]); print("emenda",round(i/SR,2),"->",round(j/SR,2),"total",round(len(o)/SR,1)); return nivela(o[:n].copy())
if __name__=="__main__": monta("remo",1650,C,X,mus,[[0,3.4,3.8,14.4,14.9,16.8,17.2,27.8,29,32.6,33.6,35.2,36.6,38.4,39.6,52.5,55],[1,1,0,-1,-3,-3,0,1,-4,-4,2,2,-4,-3,0,0,1]],gm=-12,quadros=[0,106,209,292,441,508,541,648,747,836,872,978,1010,1095,1155,1273,1374,1492,1584,1650])
