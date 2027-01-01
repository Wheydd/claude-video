# som do `fiscal`: voz + trilha composta em fiscal_trilha.py (0 crédito) + efeitos GRAVADOS (reais.py, CC0)
from reais import *
from dubla_som import previa, fecha
N=1368
pn=lambda i:(-1)**i*.15
moe=lambda q,g,v=1.3:[(q,r("metalClick",None,900,None,vel=v),g,.15),(q+2,r("handleCoins",.22,700,None,vel=1.3),g*.8,.15)]
rolo=lambda a,b,g:[(a,r("mechanical-ratchet-light",(b-a)/30,300,6000,vel=1.5,fo=.1),g,0)]
para=lambda qs,g:[(q,r("metalLatch",None,150,None,vel=.9),g,pn(i)) for i,q in enumerate(qs)]
chuva=lambda q,d,g:[(q,r("money-coins-pour",d,250,None,fo=.4),g,0)]
pas=lambda qs,g,m="carpet":[(q,r(f"footstep_{m}_00{i%4}",None,None,None),g,pn(i)) for i,q in enumerate(qs)]
vento=lambda q,g,d=.45,v=.9,p=0:[(q,r("whoosh-1",d,120,None,vel=v),g,p)]
X=vento(0,.30,.6)+[(20,r("whoosh-2",.25,400,None,vel=1.2),.10,-.2),(46,r("metalClick",None,800,None),.16,.2)]
for q in (70,79,88): X+=moe(q,.30)
X+=vento(92,.12,.3,1.2)+[(103,r("handleCoins2",.35,600,None),.16,0)]
for i in range(5): X+=moe(122+5*i,.28,1.35+.05*i)
X+=rolo(146,157,.20)+para((148,152,156),.36)+[(158,r("impactMetal_heavy_002",None,150,None),.24,0)]+chuva(159,2.0,.62)+[(188,r("money-coins-pour",1.0,500,None,fo=.8),.22,.2)]
X+=vento(204,.18,.5,.7)+[(222,r("handleCoins2",.4,500,None),.12,.3)]+vento(236,.22,.4,.8)+[(256,r("paper-1",.25),.12,-.1),(282,r("whoosh-2",.25,300,None),.12,0)]
# daqui em diante os quadros são os da 1ª prévia; muda() leva cada um ao lugar novo (2ª prévia, com a cidade)
X+=vento(408,.16,.3)+[(417,r("impactMetal_heavy_001",None,120,6000),.34,0)]
X+=vento(434,.20,.6,.6)+[(467,r("lever-1",None,300,None,vel=1.4),.30,0),(470,r("impactMetal_heavy_003",None,60,400,vel=.6),.34,0),(492,r("creak2",.4,200,4000,vel=1.3),.14,0),(508,r("impactMetal_heavy_001",None,120,6000),.30,0)]
X+=[(512,r("lever-1",None,120,None),.28,.3)]+rolo(514,540,.16)+para((526,533,540),.28)+[(551,r("whoosh-3",.5,60,1500,vel=.6),.14,0)]
X+=chuva(568,2.1,.56)+[(596,r("handleCoins",.6,400,None),.20,0)]
X+=vento(630,.16,.4)+[(641,r("impactPlank_medium_001",None,200,None),.12,.1)]+vento(682,.16,.4,.8)+[(684,r("metalLatch",None,300,None),.18,.2)]
X+=vento(736,.34,.45,.8)+[(744,r("impactWood_heavy_001",None,45,900,vel=.6),.44,0)]
X+=[(q,r("metalClick",None,1200,None,vel=1.5+.1*(i%3)),.10,pn(i)) for i,q in enumerate((770,774,779,783,790,795,841,846,851,856,861,866))]
X+=[(806,r("creak3",.25,200,4000,vel=1.3),.16,.1),(826,r("impactPlate_heavy_001",None,200,None),.34,.2)]+chuva(822,1.0,.46)+vento(834,.16,.5,.7)
X+=[(876,r("handleCoins2",.9,80,1200,vel=.6),.18,-.2)]+vento(892,.16,.9,.5)+[(892+7*i,r("metalLatch",None,300,None,vel=1.2+.06*i),.24,0) for i in range(1,6)]
X+=[(941,r("impactMetal_heavy_002",None,100,None),.32,0)]+vento(941,.30,.6,.7)+[(942,r("handleCoins",.5,400,None),.20,0)]
X+=[(980,r("paper-1",.3),.20,.1),(1000,r("paper-2",.3),.14,.1)]+[(1023,r("gate-2",.5,100,None,vel=1.2),.34,.1),(1030,r("impactMetal_heavy_000",None,50,None,vel=.9),.60,.1),(1032,r("clang-2",.8,100,None,fo=.4),.24,.1)]+pas((1033,1037),.16)
X+=[(1076,r("whoosh-4",1.0,50,None,vel=.9),.40,-.2),(1084,r("creak2",.5,500,6000,vel=2.1,fo=.3),.20,0)]
X+=[(1094,r("whoosh-1",.3,120,None),.18,.2),(1112,r("metalClick"),.12,0)]+pas((1093,1099,1105),.20)+[(1118,r("paper-2",.3),.16,.2)]
X+=[(1140,r("gate-3",.7,60,None),.44,0),(1142,r("impactMetal_heavy_003",None,45,2500,vel=.7),.44,0)]+[(1145+5*i,r("pencil-1",.13,800,None,vel=1.3),.20,-.2) for i in range(6)]
X+=vento(1188,.16,.5,.7)+pas((1190,1196,1202),.20,"wood")+[(1203,r("whoosh-2",.25,200,None),.18,.1)]
X+=[(1245,r("lever-1",None,120,None),.28,.3)]+rolo(1248,1276,.16)+para((1262,1269,1276),.28)+vento(1288,.20,.5,.7)
muda=lambda q:q if q<302 else q+48 if q<1050 else q+48 if q<1076 else q+48 if q<1086 else q+64
X=[(muda(q),s,g,p) for q,s,g,p in X]
carro=lambda q,g,p,d=1.3:[(q,r("wind-2",d,90,900,vel=1.5,fi=d*.45,fo=d*.5),g,p),(q+4,r("hiss-1",d*.8,1200,5200,fi=d*.35,fo=d*.4),g*.20,p)]
# cidade: ar da rua, carros passando no asfalto molhado, passos
X+=[(302,r("wind-1",2.1,80,700,fi=.3,fo=.4),.20,0)]+vento(302,.24,1.0,.6)+carro(304,.34,.5)+carro(322,.30,-.5)+carro(338,.34,.4,1.0)
X+=vento(362,.16,.4,.8)+pas(range(366,404,11),.22)
X+=[(406,r("metalLatch"),.30,0),(409,r("creak2",.5,200,4000,vel=1.1),.20,0),(426,r("metalClick"),.20,-.1),(435,r("metalClick",None,900,None,vel=1.7),.16,.1),(442,r("metalClick",None,900,None,vel=1.9),.16,.1)]
X+=[(1098,r("wind-1",1.0,80,700,fi=.1,fo=.3),.16,0)]+carro(1096,.40,.3,1.1)
# ---------- camada de cassino (pedido do dono: "as moedas caindo da maquina"): quadros da 2ª prévia ----------
def caem(d,n,cresce=.25,bandeja=1): # moedas UMA A UMA batendo na bandeja de metal: muitas batidas gravadas, cada uma com altura e força próprias
    o=np.zeros(int(SR*(d+.9))); b=[r("money-coin-drop",None,500,None,vel=v) for v in np.linspace(.78,1.5,14)]+[r("handleCoins",.18,900,None,vel=v) for v in (1.1,1.4)]; t=rng.random(n)**(1-cresce)*d; t[:3]=(0,.07,.15)
    for k in t:
        x=b[rng.integers(len(b))]*(.35+.65*rng.random()); i=int(k*SR); o[i:i+len(x)]+=x[:len(o)-i]
        if rng.random()<.35: j=i+int((.06+.07*rng.random())*SR); o[j:j+len(x)]+=x[:max(0,len(o)-j)]*.35 # quique
    if bandeja: o=norm(o)+.55*norm(filt(o,280,1100))+.25*norm(r("money-coins-pour",d,250,5000,fo=.3).tolist()+[0]*(len(o)-int(d*SR)))
    return fade(norm(np.tanh(norm(o)*2.2)),.002,.25)
def sino(d,f=17): # campainha de prêmio: batidas rápidas de sino
    b=r("bell-3",.5,300,None,vel=1.12); c=r("bell-5",.3,1500,None); o=np.zeros(int(SR*(d+.6)))
    for k in range(int(d*f)): i=int(k/f*SR); x=b if k%2 else c; o[i:i+len(x)]+=x*(.8 if k%2 else .35)
    return fade(norm(o),.004,.4)
def bip(L,pas_=.07,d=.16): # notinhas eletrônicas da máquina
    o=np.zeros(int(SR*(pas_*len(L)+d+.1))); q=T(d)
    for i,m in enumerate(L): f=440*2**((m-69)/12); x=(np.sin(6.2832*f*q)+.35*np.sin(6.2832*3*f*q)+.12*np.sin(6.2832*5*f*q))*np.exp(-q*16); j=int(i*pas_*SR); o[j:j+len(x)]+=x
    return fade(norm(o),.002,.05)
def salao(d): # ar do cassino: gente ao fundo + máquinas longe
    o=.8*r("crowd-1",d,150,3000,ini=2,fi=.25,fo=.3)
    for k in range(int(d*1.6)):
        x=bip([int(rng.choice((72,76,79,84,88)))+j for j in (0,4,7)][:2+k%2],.09)*.16; i=int(rng.random()*max(.1,d-.6)*SR); e=min(len(x),len(o)-i); o[i:i+e]+=x[:e]
    return norm(filt(o,150,4500))
def cai1(q,g,p=.2): return [(q,r("money-coin-drop",None,500,None,vel=1.1),g,p)]
Y=[(a,salao((b-a)/30*.97),g,0) for a,b,g in ((0,146,.10),(188,302,.10),(362,482,.13),(558,814,.10),(924,1024,.10),(1150,1204,.06),(1306,1367,.10))]
# 1ª cena: a moeda entra, conta os pontos, a alavanca, os rolos e a CASCATA
Y+=cai1(30,.22)+[(33,bip((79,84)),.10,.2)]
for i,q in enumerate((72,81,90)): Y+=cai1(q,.44)+[(q+3,bip((76+2*i,83+2*i)),.15,.2)]
Y+=cai1(106,.42)
for i in range(5): Y+=cai1(123+5*i,.44)+[(125+5*i,bip((76+2*i,)),.16,.2)]
Y+=[(146,r("lever-1",None,120,None),.34,.3),(147,bip((72,76,79,84)*2,.045),.14,0),(157,sino(1.0),.22,0),(158,caem(1.05,58),.86,.05),(166,bip((84,88,91,96)*3,.06),.10,.3),(190,caem(.9,14,-.6),.28,.25)]
Y+=[(302,r("traffic-5",2.0,90,3500,fi=.2,fo=.4),.22,0)]
Y+=[(456,r("lever-1",None,200,None),.20,0),(500,bip((88,)),.14,0),(512,bip((91,)),.14,0),(524,bip((96,)),.16,0),(534,bip((60,67,72),.09,.3),.16,0)]
# pra você: gira e nada; pro parceiro: caixa eletrônico despejando
Y+=[(562,bip((72,76,79)*3,.05),.10,0),(598,bip((67,63,60),.11,.25),.18,0),(612,bip((84,91)),.12,0)]+[(616,caem(1.9,95),.80,.1),(617,sino(.55),.16,0),(640,r("money-register",None,200,None),.26,-.2),(662,caem(.8,18,-.5),.30,.2)]
Y+=[(686,r("phone_ring-1",.5,300,None),.05,-.4),(760,r("phone_ring-1",.9,250,None),.12,.3)]
Y+=[(828,r("typing-1",.9,300,None),.16,.1),(868,caem(.7,16,-.3,0),.46,.25),(892,r("typing-1",.9,300,None,ini=1),.26,0),(872,r("money-coin-spin",1.1,600,None),.16,.3)]
# sorteio: bolas no globo, números acendendo, prêmio
Y+=[(924,r("dice-shake-1",.95,250,None,vel=.85),.34,0)]+[(948+6*i,bip((72+[0,2,4,7,9,12][i],)),.20,pn(i)) for i in range(6)]
Y+=[(988,sino(1.15),.34,0),(989,bip((84,88,91,96)*4,.06),.14,.2),(990,r("crowd-1",1.3,300,5000,ini=5,vel=1.15,fi=.1,fo=.5),.22,0),(992,caem(1.0,46),.44,-.1)]
Y+=[(1066,bip((58,52),.16,.3),.20,0)]
# polícia
Y+=[(1096,r("siren-1",2.1,350,4000,fi=.25,fo=.5,vel=1.04),.30,.1),(1098,r("traffic-2",1.7,90,3000,fi=.1,fo=.4),.18,0),(1150,r("siren-1",1.2,250,1300,ini=2.2,fi=.05,fo=.9),.10,.3)]
# última: mais uma moeda, mais uma alavanca (laço com o começo)
Y+=cai1(1312,.34)+[(1316,bip((79,84)),.12,.2),(1326,bip((72,76,79)*4,.05),.08,0)]
X+=Y
X=[(q,s,g,p) for q,s,g,p in X if q<N]
env=([0,302,304,362,366,558,1200,1206,1300,1310,1367],[1,1,.9,.9,1,1,1,1.15,1.15,1.05,1.05]) # a trilha já foi escrita para as cenas: quase não mexe
if __name__=="__main__": previa("fiscal",N,X,"fiscal",gm=.09,gf=.55,env=env) if "previa" in sys.argv else fecha("fiscal",X,"fiscal",env,gm=-13.5,gf=.85)
