# som da PROVA da rodovia: trilha já paga do `pepita` + carros, batidas e faíscas por código (0 crédito, sem voz)
from clipe_som import *
from dubla_som import previa
def pneu(d=.35): x=T(d); return fade(norm(np.sign(np.sin(6.2832*np.cumsum(980-240*x/d+40*np.sin(6.2832*37*x))/SR))*.4+filt(R(len(x)),900,3800)*.6),.02,.06)
def lata_(d=1.2,n=22):
    y=np.zeros(int(SR*d)+1)
    for i in range(n):
        s=ding(700+2600*rng.random(),.18); t=(d-.25)*rng.random()**1.6; k=int(t*SR); y[k:k+len(s)]+=s[:len(y)-k]*(.3+.7*rng.random())
    return fade(norm(y),.004,.2)
def batida(g=1): x=T(.9); return fade(norm(filt(R(len(x)),40,5200)*np.exp(-x*9)+.8*np.sin(6.2832*(70*x-28*x*x))*np.exp(-x*6)),.002,.2)
P=lambda a,b,s,g=.07:[(q,passo_s(),g,(-1)**i*.12) for i,q in enumerate(range(a,b,s))]
X=[(0,motor(2.3,62),.10,0),(3,voo(.6),.14,.2),(26,voo(.7),.10,.3),(56,pneu(.24),.16,.3),(58,voo(.25),.16,0),(62,batida(),.62,0),(62,impacto_s(1.0),.45,0),(64,lata_(1.3),.22,.1),(70,voo(.5),.18,.3),(82,ding(1320,.7),.12,.3),(86,lata_(.4,8),.08,.2),
(92,voo(.25),.08,0),(102,ding(660,.3),.06,0),(112,ding(990,.3),.08,0),(138,ding(330,.5),.09,0),(151,ding(880,.4),.09,0),(161,ding(440,.4),.07,0),
(178,voo(.25),.08,0),(179,madeira(.6),.10,-.2),(192,voo(.9),.20,.4),(202,vento_s(1.4),.12,0),(204,arpejo((72,76,79,84),.09),.09,0),(236,ding(196,1.4),.12,0),(268,madeira(.6),.10,-.2),
(284,voo(.3),.10,0),(288,voo(.5),.10,-.2),(284,motor(1.5,48),.12,0),(327,voo(.5),.22,0),(327,motor(.6,90),.14,-.2),(347,batida(),.62,.2),(347,impacto_s(1.0),.45,.2),(349,lata_(.9),.16,.2),(354,impacto_s(.9),.42,0),(355,lata_(.5,10),.08,0),(376,ding(660,.4),.07,0),(384,ding(990,.4),.08,0),(390,arpejo((76,79,84),.06),.09,0)]
X+=[(q,impacto_s(.3),.10+.03*i,0) for i,q in enumerate(range(286,327,8))]
if __name__=="__main__": previa("provarod",399,X,"pepita",env=([0,58,64,178,236,284,326,354,399],[1,1,.8,1,.6,.7,.9,.8,1]))
