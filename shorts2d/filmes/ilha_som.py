# som do FILME da ilha: SEM voz; trilha já paga do `serrou` + efeitos feitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s, splash, chuva_s
N=1910; n=int(SR*N/30)
def passo_s(): x=T(.09); return norm(filt(R(len(x)),180,1400)*np.exp(-x*60))
def range_b(d): x=T(d); fr=520+260*np.sin(6.2832*7*x)*np.exp(-x*3); return fade(norm(filt(np.sign(np.sin(6.2832*np.cumsum(fr)/SR)),500,2600)),.03,.08)
def fundo(d): x=T(d); return fade(norm(filt(R(len(x)),60,420)*(.7+.3*np.sin(6.2832*.7*x))),.12,.2)
def bolha_s(d,v=9,s=0): o=np.zeros(int(SR*(d+.2))); r=np.random.default_rng(s); [o.__setitem__(slice(i,i+int(.11*SR)),o[i:i+int(.11*SR)]+(lambda x,f:np.sin(6.2832*np.cumsum(f*(1+5*x))/SR)*np.exp(-x*32))(T(.11)[:int(.11*SR)],r.uniform(380,1100))*r.uniform(.3,1)) for i in r.integers(0,int(d*SR),int(d*v))]; return norm(o)
def plast(f=520): x=T(.13); return norm((np.sin(6.2832*f*x)+.6*np.sin(6.2832*f*2.31*x)+.5*filt(R(len(x)),700,3800))*np.exp(-x*38))
def tabua_s(f=150): x=T(.2); return norm((np.sin(6.2832*f*x)+.7*filt(R(len(x)),250,2200))*np.exp(-x*26))
def areia_s(d): x=T(d); return fade(norm(filt(R(len(x)),1400,7000)),.1,.25)
def ondas(d): x=T(d); return fade(norm(filt(R(len(x)),250,2600)*(.35+.65*np.sin(6.2832*.16*x)**2)),.3,.4)
X=[(0,fundo(2.3),.22,0),(0,bolha_s(2.2,10,1),.13,0),(0,arpejo((76,80,83,88),.07),.10,0),(24,ding(1760,1),.09,0),(64,splash(.7),.26,0),(66,voo(.6),.12,0),(88,ding(1400,.6),.08,0),(70,ondas(13.5),.055,0),(132,voo(.35),.11,0),(214,arpejo((79,83,86,91),.1),.07,.2),(253,impacto_s(.35),.20,0),(255,ding(500,.7),.08,.2),(280,ding(420,.5),.06,0),(302,voo(.35),.09,-.2),(349,plast(600),.20,-.2),(368,ding(2100,1),.12,0),(369,arpejo((84,88,91,96),.05),.10,0),(384,voo(.3),.10,0)]
X+=[(384+13+i*16+15,plast(430+70*(i%4)),.24,.25) for i in range(6)]+[(384+i*16+6,voo(.22),.07,-.1) for i in range(6)]
X+=[(480,voo(.35),.11,0)]+[(int(480+(k)*34/12)+1,tabua_s(130+9*(k%5)),.24,(-1)**k*.2) for k in range(12)]+[(522,areia_s(1.1),.13,0),(556,impacto_s(.3),.12,0),(578,splash(.5),.14,0),(580,range_b(.3),.05,-.2),(593,range_b(.3),.05,.2),(606,arpejo((79,84,88),.07),.10,0),(480,ondas(6.8),.05,0)]
X+=[(621,voo(.3),.09,0),(655,impacto_s(.25),.16,0),(666,arpejo((72,76,79,84),.06),.08,.1),(684,splash(.8),.28,0),(686,fundo(4.1),.22,0),(690,bolha_s(3.8,10,2),.12,0),(690,range_(2.4,90),.10,0),(772,ding(1200,.8),.07,0),(806,splash(.7),.24,0),(808,voo(2.1),.24,0),(840,vento_s(3.4),.13,0),(858,arpejo((67,72,76,79,84,88,91),.09),.13,0),(872,ding(1980,1.4),.10,0),(909,voo(1.3),.15,0),(946,ding(1400,.7),.07,0),(960,voo(.9),.12,0),(985,ding(2400,.9),.08,-.2),(992,bolha_s(1.2,8,3),.05,-.2),(1020,voo(1.1),.18,0),(1052,splash(.9),.34,0),(1054,fundo(1.9),.24,0),(1054,bolha_s(1.8,14,4),.15,0),(1088,ding(700,1),.07,0),(812,ondas(8),.05,0)]
X+=[(q,passo_s(),.12 if i%2 else .09,(-1)**i*.1) for i,q in enumerate(list(range(134,202,8))+list(range(306,344,7))+list(range(484,556,8))+[623,631,639])]
def trovao(d=2.2): x=T(d); return fade(norm(filt(R(len(x)),35,260)*(np.exp(-x*1.7)+.5*np.exp(-((x-.55)/.25)**2))+.5*filt(R(len(x)),400,3500)*np.exp(-x*14)),.005,.4)
def onda_g(d): x=T(d); u=x/d; return fade(norm(filt(R(len(x)),45,900)*u**1.6+.5*filt(R(len(x)),900,5000)*u**3),.1,.12)
def lavar(d): x=T(d); return fade(norm(filt(R(len(x)),250,1900)*(.35+.65*np.sin(6.2832*.95*x)**2)+.35*np.sin(6.2832*58*x)),.08,.15)
def motor_b(d): x=T(d); return fade(norm(filt(np.sign(np.sin(6.2832*46*x))+.4*R(len(x)),70,700)*(1-.6*x/d)),.05,.2)
def cam_s(): return norm(np.concatenate([plast(1900)[:int(.05*SR)],np.zeros(int(.03*SR)),plast(1300)]))
V=lambda *q:vento_s(*q)
X+=[(1124,splash(.8),.30,0),(1126,ondas(3),.05,0),(1146,V(2.8),.16,0),(1152,chuva_s(3.2),.13,0),(1180,trovao(),.36,-.2),(1194,trovao(1.6),.26,.2),(1181,ding(330,1),.08,0),(1200,V(1.7),.24,0),(1200,chuva_s(1.7),.09,0),(1208,trovao(1.6),.26,.2),(1230,voo(.6),.14,0),(1245,chuva_s(2),.15,0),(1245,V(2),.18,0),(1247,trovao(1.6),.26,.3),(1250,onda_g(1.55),.42,0),(1269,trovao(1.2),.24,-.2),(1296,splash(1.3),.46,0)]
X+=[(1272+i*4,tabua_s(110+40*(i%4)),.20,(-1)**i*.3) for i in range(6)]
X+=[(1307,ondas(5.2),.07,0),(1354,ding(420,.7),.10,0),(1372,arpejo((76,72,67),.16),.08,0),(1432,ding(1200,.6),.07,.2),(1451,plast(600),.24,.2),(1461,arpejo((79,84,88),.07),.09,0),(1465,voo(.3),.10,0)]
X+=[(1465+7+i*9+15,plast(430+60*(i%5)),.22,.25) for i in range(5)]+[(1465+i*9+3,voo(.2),.07,-.1) for i in range(6)]
X+=[(1525,fundo(.9),.16,0),(1525,bolha_s(.8,10,5),.11,0),(1547,splash(.7),.26,0),(1548,arpejo((72,76,79,84,88,91),.07),.12,0),(1565,ding(1980,1.2),.11,0),(1570,voo(1),.16,0),(1550,ondas(11),.05,0)]
X+=[(1600,lavar(3.3),.13,.15),(1600,bolha_s(3.2,5,6),.05,.2),(1630,ding(1760,.6),.07,0),(1668,splash(.5),.13,.3),(1700,motor_b(1.6),.10,.2),(1700,splash(.8),.12,.2),(1724,cam_s(),.20,-.3),(1742,cam_s(),.20,.3),(1738,arpejo((79,83,86,91),.07),.09,0),(1762,voo(.5),.09,0),(1768,ding(990,.4),.06,0),(1778,ding(990,.4),.06,0),(1788,ding(880,.4),.06,0),(1792,V(1.6),.18,0),(1795,chuva_s(1.5),.13,0),(1808,trovao(1.8),.32,0),(1824,trovao(1.2),.24,.2),(1818,onda_g(.7),.30,0),(1836,splash(1),.32,0),(1846,ondas(1.6),.05,0),(1852,arpejo((72,76,79,84),.1),.09,0),(1874,voo(.7),.16,0),(1890,splash(.5),.20,0),(1892,fundo(.6),.20,0),(1892,bolha_s(.5,12,7),.13,0)]
X+=[(q,passo_s(),.10,(-1)**i*.1) for i,q in enumerate(range(1387,1424,9))]
M=load(S.V+"serrou_mus.mp3"); print("trilha",len(M)/SR); c=int(44*SR); w_=int(3*SR); mo=lambda i:M[i:i+w_].mean(1) if M.ndim>1 else M[i:i+w_]
# a trilha tem 55 s: repete um trecho no ponto que mais combina com ela mesma (emenda no compasso, aos 44 s)
cor=lambda d:np.dot(mo(c),mo(c-d))/(np.linalg.norm(mo(c))*np.linalg.norm(mo(c-d))+1e-9)
D=max(range(int(9.9*SR),int(20*SR),40),key=cor); D=max(range(D-40,D+41),key=cor); print("emenda",D/SR,cor(D)); q_=int(.25*SR); k_=np.sin(np.linspace(0,np.pi/2,q_))**2; k_=k_[:,None] if M.ndim>1 else k_
M=np.concatenate([M[:c],M[c:c+q_]*(1-k_)+M[c-D:c-D+q_]*k_,M[c-D+q_:]]); m=mus(M,n); a=np.abs(m[:,0])>.02; m*=.12/np.sqrt((m[a]**2).mean()); fx=np.zeros((n,2)); q_=np.arange(n)/SR*30; m*=np.interp(q_,[1140,1180,1300,1330,1385,1430,1785,1800,1836,1850],[1,.5,.5,.7,.7,1,1,.6,.6,1])[:,None] # a trilha recua na tempestade
assert len(m)==n
for q,s,g,p in X: i=int(q/30*SR); s=s[:n-i]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
x=m+fx*.75; x/=max(1,np.abs(x).max()/.97); B=os.path.expanduser("~/canal/web3/f_ilha/"); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
g=-14-float(r("raw.wav").split("I:")[1].split()[0]); subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(g,r("mix.wav"))
