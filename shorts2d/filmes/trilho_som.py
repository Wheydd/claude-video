# trilho: som do trem até o quadro 1098 + efeitos das ações novas (martelo, caneca, boina)
import trem_som as Z; from trem_som import *
import os; import natal_som as S; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
N=1098
C=[c for c in Z.C if c[0]<N]
def pop(): x=T(.14); return norm(np.sin(TAU*np.cumsum(260+900*x/.14)/SR)*np.exp(-x*22))
def xicara(d=.9):
    o=np.zeros(int(SR*(d+.4)))
    for k in range(int(d*12)): i=int((k/12+.02*rng.random())*SR); q=T(.12); b=np.sin(TAU*(2900+300*rng.random())*q)*np.exp(-q*42); o[i:i+len(b)]+=b*(.4+.6*k/(d*12))
    return norm(o)
X=[x for x in Z.X if x[0]<N and x[0] not in (366,)]+[(72,xicara(),.07,.2),(312,pop(),.16,0),(312,folhas(.2),.08,0)]+[(h,madeira(.5),.2,.15) for h in (372,384,396)]+[(h,impacto_s(.2),.1,.1) for h in (372,384,396)]+[(430,trem_s(2.1,3,5,chega=1),.14,-.3),(898,clique(),.12,.1),(930-2,pop(),.05,.2),(960,pop(),.10,.2),(981,pop(),.09,-.3),(991,pop(),.09,.3)]
def mus(M,n):
    M=nivela(M[:n].copy()); k=int(.9*SR); M[-k:]*=(np.linspace(1,0,k)**1.3).reshape((-1,)+(1,)*(M.ndim-1)); return M
if __name__=="__main__": monta("trilho",N,C,X,mus,[[0,2.2,2.6,4.9,5.3,7.1,7.3,9.1,9.4,11,11.4,20.5,20.9,24,24.4,29.8,30.1,36.6],[1,1,-4,-3,1,1,1,1,0,0,0,0,1,1,-1,-1,-4,-4]],quadros=[0,68,110,156,216,246,275,331,430,494,547,596,621,725,768,842,1034,1098])
