# som da FILME do túnel na montanha: SEM voz; trilha já paga do `trilho` + efeitos feitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s
N=2080; n=int(SR*N/30)
def passo_s(): x=T(.09); return norm(filt(R(len(x)),180,1400)*np.exp(-x*60))
def casco(f=420): x=T(.10); return norm((np.sin(6.2832*f*x)+.6*filt(R(len(x)),500,2400))*np.exp(-x*48))
def faisca(d): x=T(d); return fade(norm(filt(R(len(x)),2600,9000)*(.5+.5*(R(len(x))>.4))),.03,.05)
def pedreira(d=2.0): x=T(d); return fade(norm(filt(R(len(x)),40,520)*np.exp(-x*1.8)),.01,.4)
def marreta(): return norm(metal(.6,2500)*.8+norm(filt(R(int(.6*SR)),300,2200)*np.exp(-T(.6)*45)))
X=[(6,voo(.35),.09,0),(17,eco(pica(),.2,.35,3),.44,.2),(17,impacto_s(.9),.44,.1),(18,pedras_s(1.2),.26,.2),(24,voo(1.2),.16,0),(58,arpejo((72,76,79,84,88),.08),.11,0),(74,voo(1.0),.13,0),(106,ding(520,.7),.08,0),(112,ding(390,.8),.08,0),(122,voo(.4),.10,0),(190,graos_s(.9),.07,.1),(222,ding(1760,1),.09,.2),(248,voo(.4),.10,0),(322,ding(330,1),.10,0),(326,pedras_s(1.4),.20,.2),(328,voo(1.2),.18,0),(330,vento_s(2.2),.20,0),(362,ding(1200,.5),.05,.1),(388,voo(.25),.09,0),(404,ding(260,.6),.09,0),(434,ding(220,.6),.09,0),(446,arpejo((72,76,79),.10),.08,0),(461,voo(.3),.08,0),(491,ding(1980,1),.11,.1),(495,arpejo((79,84,88,91),.06),.10,.1),(510,voo(1.1),.20,0),(540,impacto_s(.6),.26,0)]
X+=[(q,eco(pica(),.18,.35,3),.34,.2) for q in (548,562)]+[(q+1,pedras_s(.4),.11,.3) for q in (548,562,573,585)]+[(q,eco(marreta(),.16,.32,3),.30,.2) for q in (573,585)]
X+=[(q,passo_s(),.12 if i%2 else .09,(-1)**i*.1) for i,q in enumerate(list(range(40,104,8))+list(range(126,220,9))+list(range(252,322,8)))]
X+=[(q+d,casco(380+60*(i%3)),.09,-.25) for i,q in enumerate(list(range(126,218,13))+list(range(254,320,12))) for d in (0,4)]
def range_b(d): x=T(d); fr=420+220*np.sin(6.2832*6*x)*np.exp(-x*2); return fade(norm(filt(np.sign(np.sin(6.2832*np.cumsum(fr)/SR)),400,2400)),.03,.08)
def motor_b(d): x=T(d); u=x/d; return fade(norm(filt(np.sign(np.sin(6.2832*np.cumsum(50-9*u)/SR))+.4*R(len(x)),70,900)*(.6+.4*np.sin(6.2832*11*x)**2)*np.exp(-((u-.52)/.30)**2)),.1,.3)
def buzina(): x=T(.22); b=fade(norm(filt(np.sign(np.sin(6.2832*330*x))+np.sign(np.sin(6.2832*415*x)),250,2600)),.01,.04); return np.concatenate([b,np.zeros(int(.07*SR)),b])
def fosforo(): x=T(.45); return fade(norm(filt(R(len(x)),2200,9000)*(np.exp(-x*9)+.25*(x>.12))),.01,.15)
# dinamite na mão, encaixe, pavio, corrida e explosão
X+=[(593,voo(.3),.12,0),(596,arpejo((76,79,84,88,91,96),.05),.13,0),(619,voo(.5),.09,.1),(641,madeira(.5),.16,.2),(652,impacto_s(.4),.22,.2),(653,pedras_s(.5),.13,.2),(667,ding(1500,.7),.09,.1),(674,fosforo(),.16,.1),(689,faisca(2.6),.13,.2),(700,ding(300,.7),.10,0),(702,voo(.25),.10,0),(723,voo(.5),.12,0),(767,eco(tiro(),.3,.4,3),.60,-.2),(767,impacto_s(1.4),.60,0),(769,pedreira(),.34,0),(772,voo(1.0),.20,0),(772,pedras_s(1.4),.24,.2),(808,ding(980,.35),.07,0),(813,ding(700,.8),.09,0)]
X+=[(round(723+i*6.5),passo_s(),.24,(-1)**i*.12) for i in range(10)]
# preso, escuro, sai e volta
X+=[(823,voo(.3),.08,0),(836,treme(.6),.14,0),(839,pedreira(1.8),.40,0),(840,pedras_s(1.5),.34,-.2),(852,impacto_s(1),.40,.1),(862,impacto_s(.8),.30,-.1),(888,ding(240,1),.09,0),(927,ding(200,1),.08,0),(941,voo(.3),.10,0),(953,ding(1500,.25),.07,-.1),(964,ding(1500,.25),.07,.1),(973,voo(.4),.10,0),(1012,ding(1900,.7),.08,0),(1034,voo(.25),.08,0)]
X+=[(q,folhas(.22),.15,(-1)**i*.2) for i,q in enumerate(range(997,1029,5))]
A=[1073+i*11+7 for i in range(6)]+[1400+i*11+7 for i in range(6)]
X+=[(q,eco(pica(),.18,.35,3),.26,.2) for q in A+[1484,1504]]+[(q+1,pedras_s(.35),.10,.3) for q in A+[1484,1504]]+[(q,ding(2200,.10),.045,(-1)**i*.2) for i,q in enumerate(list(range(1076,1134,4))+list(range(1403,1458,3)))]+[(1134,ding(1320,1),.11,0),(1458,ding(1320,1),.11,0)]
# estrada, desânimo, picareta
X+=[(1148,voo(.4),.10,0),(1160,arpejo((72,76,79,84),.09),.09,0),(1172,motor_b(3.4),.20,0),(1198,buzina(),.16,-.2),(1214,voo(.8),.12,.2),(1279,ding(420,.6),.08,0),(1299,ding(310,.7),.09,0),(1301,ding(260,.9),.08,0),(1343,ding(1760,.8),.10,0),(1364,voo(.3),.10,0),(1377,madeira(.5),.18,.2),(1379,metal(.6,2100),.14,.2),(1382,voo(.35),.11,0),(1390,arpejo((76,79,84),.06),.09,0)]
# a luz, o outro lado, medida, vagonete
X+=[(1524,eco(pica(),.2,.4,4),.46,.1),(1524,impacto_s(1),.42,0),(1525,pedras_s(1.1),.22,.2),(1527,arpejo((72,76,79,84,88,91,96),.09),.15,0),(1534,ding(1980,1.6),.10,0),(1550,voo(1.1),.20,0),(1578,arpejo((67,72,76,79,84,88),.10),.12,0),(1582,vento_s(2),.12,0),(1614,ding(1760,1.2),.09,0),(1640,voo(1.0),.18,0),(1646,range_b(.9),.05,0),(1666,impacto_s(.4),.20,0),(1667,arpejo((79,84,88,91),.05),.12,0),(1718,voo(1.3),.12,0),(1762,voo(.5),.12,0),(1777,ding(300,1),.12,0),(1782,folhas(.8),.10,0),(1797,voo(.35),.10,0),(1800,ding(240,.8),.09,0)]
# vendeu, foi embora, laço
X+=[(1838,range_b(.5),.09,-.2),(1853,impacto_s(.35),.26,-.2),(1854,arpejo((76,79,84,88),.05),.11,-.1),(1880,voo(.4),.09,0),(1890,vento_s(4.6),.08,0),(1970,ding(520,.7),.08,0),(1976,ding(390,.8),.08,0),(2005,ding(1760,1),.08,0),(2034,voo(.7),.15,0),(2064,voo(.5),.09,0)]
X+=[(q,passo_s(),.11 if i%2 else .08,(-1)**i*.1) for i,q in enumerate(list(range(975,995,8))+list(range(1040,1073,8))+list(range(1150,1182,8))+list(range(1583,1614,8))+list(range(1882,1940,9)))]
X+=[(q+d,casco(380+60*(i%3)),.09,-.25) for i,q in enumerate(range(1884,1938,13)) for d in (0,4)]
if __name__=="__main__":
    M=load(S.V+"trilho_mus.mp3"); print("trilha",len(M)/SR); c=int(44*SR); w_=int(3*SR); mo=lambda i:M[i:i+w_].mean(1)
    # a trilha tem menos de 69 s: repete um trecho no ponto que mais combina com ela mesma
    cor=lambda d:np.dot(mo(c),mo(c-d))/(np.linalg.norm(mo(c))*np.linalg.norm(mo(c-d))+1e-9)
    D=max(range(int(N/30*SR)+SR-len(M),int(32*SR),40),key=cor); D=max(range(D-40,D+41),key=cor); print("emenda",D/SR,cor(D)); q_=int(.25*SR); k_=(np.sin(np.linspace(0,np.pi/2,q_))**2)[:,None]
    M=np.concatenate([M[:c],M[c:c+q_]*(1-k_)+M[c-D:c-D+q_]*k_,M[c-D+q_:]])
    m=mus(M,n); a=np.abs(m[:,0])>.02; m*=.12/np.sqrt((m[a]**2).mean()); q_=np.arange(n)/SR*30; m*=np.interp(q_,[690,705,758,767,790,805,835,850,935,945,968,980,1500,1523,1545,1560],[1,.6,.6,.12,.12,.9,.9,.45,.45,.10,.10,1,1,.35,.6,1])[:,None]; m[:200]*=np.linspace(0,1,200)[:,None]; assert len(m)==n; fx=np.zeros((n,2))
    for q,s,g,p in X: i=int(q/30*SR); s=s[:n-i]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
    x=m+fx*.75; x/=max(1,np.abs(x).max()/.97); B=os.path.expanduser("~/canal/web3/f_montanha/"); os.makedirs(B,exist_ok=True); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
    r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
    g=-14-float(r("raw.wav").split("I:")[1].split()[0])+.4; subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(g,r("mix.wav"))
