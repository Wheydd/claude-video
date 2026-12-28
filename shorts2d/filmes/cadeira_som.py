# som da PRÉVIA da cadeira: SEM voz; trilha já paga do `maquina` + efeitos feitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s, splash
N=600; n=int(SR*N/30)
def tecla(): x=T(.05); return norm(filt(R(len(x)),1500,6000)*np.exp(-x*110))
def frita(d): x=T(d); return fade(norm(filt(R(len(x)),2500,8000)*(.6+.4*(rng.random(len(x))>.6))),.1,.3)
def motor(d,f=62): x=T(d); fr=f*(1+.5*np.clip(x/d*1.6,0,1)+.03*np.sin(6.2832*5*x)); ph=6.2832*np.cumsum(fr)/SR; return fade(norm(filt(sum(np.sin(h*ph)/h**.6 for h in range(1,12)),70,1400)*(.75+.25*np.sin(ph/2))+.15*filt(R(len(x)),300,2500)),.15,.2)
def apito(d): x=T(d); ph=6.2832*np.cumsum(1300+900*np.clip(x/.35,0,1)+30*np.sin(6.2832*9*x))/SR; return fade(norm(.55*np.sin(ph)+.25*np.sin(2*ph)+.6*norm(filt(R(len(x)),2500,9000))),.12,.25)
def passo_s(): x=T(.09); return norm(filt(R(len(x)),180,1400)*np.exp(-x*60))
def range_b(d): x=T(d); fr=520+260*np.sin(6.2832*7*x)*np.exp(-x*3); return fade(norm(filt(np.sign(np.sin(6.2832*np.cumsum(fr)/SR)),500,2600)),.03,.08)
def corda_s(d): x=T(d); k=(np.sin(6.2832*(14+20*x)*x)>.86)*1.; return fade(norm(filt(R(len(x))*k,400,3800)),.05,.05)
def jatao(d): x=T(d); return fade(norm(filt(R(len(x)),90,1100)*np.sin(np.pi*x/d)**1.5+.25*filt(R(len(x)),1500,4200)*np.sin(np.pi*x/d)**3),.2,.3)
def grito_(d): x=T(d); ph=6.2832*np.cumsum(430+240*np.exp(-x*2)+26*np.sin(6.2832*8*x))/SR; return fade(norm(filt(sum(np.sin(h*ph)/h for h in range(1,9)),500,2600)),.03,.3)
X=[(0,arpejo((84,88,91,96),.06),.11,0),(0,vento_s(4.4),.07,0),(28,voo(.5),.12,0),(52,range_b(.35),.06,.1),(58,jatao(3.0),.26,0),(74,ding(700,.5),.08,0),(138,voo(.35),.11,0),(190,voo(.35),.11,0),(196,range_b(.3),.06,-.2),(214,range_b(.3),.05,0),(229,range_b(.3),.06,0),(230,voo(.6),.09,0),(244,ding(1760,.9),.08,.1),(260,range_(.45,170),.15,0),(263,impacto_s(.3),.16,0),(279,estalo(),.10,.2),(281,metal(.35,900),.12,.2),(297,metal(.3,1200),.12,.2),(300,clique(),.22,.2),(317,estalo(),.26,.2),(332,estalo(),.26,.2),(342,ding(1400,.6),.06,0),(356,voo(.3),.10,0),(391,ding(1980,.9),.12,0),(393,arpejo((79,84,88),.06),.08,0),(406,voo(.35),.10,0),(414,corda_s(1.55),.16,-.1),(420,range_(1.3,120),.12,-.1),(462,estalo(),.42,-.1),(462,impacto_s(.5),.34,0),(464,voo(.5),.16,-.3),(484,ding(560,.6),.08,0),(495,impacto_s(.6),.32,0),(495,voo(1.5),.26,0),(497,grito_(1.3),.09,0),(538,voo(.9),.18,0),(538,vento_s(2.0),.18,0),(566,ding(900,.6),.06,0),(580,ding(700,.6),.07,0)]
X+=[(q,passo_s(),.13 if i%2 else .10,(-1)**i*.1) for i,q in enumerate([142,150,158,166,174,182,192,200,208,216,223,236,243,250,358,366,374,382,498,503,508,513,518])]
m=mus(load(S.V+"maquina_mus.mp3"),n); a=np.abs(m[:,0])>.02; m*=.12/np.sqrt((m[a]**2).mean()); fx=np.zeros((n,2))
for q,s,g,p in X: i=int(q/30*SR); s=s[:n-i]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
x=m+fx*.75; x/=max(1,np.abs(x).max()/.97); B=os.path.expanduser("~/canal/web3/f_cadeira/"); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
g=-14-float(r("raw.wav").split("I:")[1].split()[0]); subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(g,r("mix.wav"))
