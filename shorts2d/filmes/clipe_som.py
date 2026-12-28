# som da PRÉVIA do clipe: SEM voz; trilha já paga do `sabao` + efeitos feitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s, splash
N=600; n=int(SR*N/30)
def tecla(): x=T(.05); return norm(filt(R(len(x)),1500,6000)*np.exp(-x*110))
def frita(d): x=T(d); return fade(norm(filt(R(len(x)),2500,8000)*(.6+.4*(rng.random(len(x))>.6))),.1,.3)
def motor(d,f=62): x=T(d); fr=f*(1+.5*np.clip(x/d*1.6,0,1)+.03*np.sin(6.2832*5*x)); ph=6.2832*np.cumsum(fr)/SR; return fade(norm(filt(sum(np.sin(h*ph)/h**.6 for h in range(1,12)),70,1400)*(.75+.25*np.sin(ph/2))+.15*filt(R(len(x)),300,2500)),.15,.2)
def apito(d): x=T(d); ph=6.2832*np.cumsum(1300+900*np.clip(x/.35,0,1)+30*np.sin(6.2832*9*x))/SR; return fade(norm(.55*np.sin(ph)+.25*np.sin(2*ph)+.6*norm(filt(R(len(x)),2500,9000))),.12,.25)
X=[(0,ding(2100,1),.12,0),(2,arpejo((84,88,91,96),.06),.10,0),(24,voo(.85),.22,0),(48,impacto_s(.6),.24,0),(52,ding(1760,1),.12,.2),(56,arpejo((76,79,84,88,91),.05),.12,0),(110,voo(.35),.12,0),(143,ding(1980,.8),.11,0),(158,voo(.4),.10,.1),(166,ding(2400,.9),.10,.2),(200,voo(.35),.12,0)]
X+=[(208+int(i*2.3),tecla(),.16+.05*(i%3==0),(-1)**i*.2) for i in range(19)]+[(256,clique(),.26,0),(262,voo(.9),.18,0),(290,gaivota_s(),.05,.4),(308,estalo(),.22,0),(310,ding(1760,1),.14,0),(324,arpejo((79,84,88,91,96),.05),.13,0),(344,ding(620,.5),.08,-.1),(365,voo(.3),.14,0),(390,estalo(),.12,.1),(396,metal(.4,900),.16,.1),(400,clique(),.24,.1),(410,range_(.8,150),.14,-.1),(416,voo(.75),.14,0),(439,voo(.3),.08,0),(439,frita(2.4),.07,0),(441,voo(.7),.09,0),(463,estalo(),.14,0),(467,frita(.5),.22,-.2),(469,estalo(),.24,-.2),(476,apito(.95),.13,-.2),(497,ding(700,.4),.06,.3),(513,motor(1.55),.24,0),(554,motor(1.0,96),.17,0),(550,treme(.7),.07,0),(555,voo(1.0),.13,0),(589,impacto_s(.5),.42,0),(589,splash(.4),.22,0)]
m=mus(load(S.V+"sabao_mus.mp3"),n); a=np.abs(m[:,0])>.02; m*=.12/np.sqrt((m[a]**2).mean()); fx=np.zeros((n,2))
for q,s,g,p in X: i=int(q/30*SR); s=s[:n-i]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
x=m+fx*.75; x/=max(1,np.abs(x).max()/.97); B=os.path.expanduser("~/canal/web3/f_clipe/"); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
g=-14-float(r("raw.wav").split("I:")[1].split()[0]); subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(g,r("mix.wav"))
