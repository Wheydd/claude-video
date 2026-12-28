# som da PRÉVIA do túnel na montanha: SEM voz; trilha já paga do `trilho` + efeitos feitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s
N=780; n=int(SR*N/30)
def passo_s(): x=T(.09); return norm(filt(R(len(x)),180,1400)*np.exp(-x*60))
def casco(f=420): x=T(.10); return norm((np.sin(6.2832*f*x)+.6*filt(R(len(x)),500,2400))*np.exp(-x*48))
def faisca(d): x=T(d); return fade(norm(filt(R(len(x)),2600,9000)*(.5+.5*(R(len(x))>.4))),.03,.05)
def pedreira(d=2.0): x=T(d); return fade(norm(filt(R(len(x)),40,520)*np.exp(-x*1.8)),.01,.4)
def marreta(): return norm(metal(.6,2500)*.8+norm(filt(R(int(.6*SR)),300,2200)*np.exp(-T(.6)*45)))
X=[(6,voo(.35),.09,0),(17,eco(pica(),.2,.35,3),.44,.2),(17,impacto_s(.9),.44,.1),(18,pedras_s(1.2),.26,.2),(24,voo(1.2),.16,0),(58,arpejo((72,76,79,84,88),.08),.11,0),(74,voo(1.0),.13,0),(106,ding(520,.7),.08,0),(112,ding(390,.8),.08,0),(122,voo(.4),.10,0),(190,graos_s(.9),.07,.1),(222,ding(1760,1),.09,.2),(248,voo(.4),.10,0),(322,ding(330,1),.10,0),(326,pedras_s(1.4),.20,.2),(328,voo(1.2),.18,0),(330,vento_s(2.2),.20,0),(362,ding(1200,.5),.05,.1),(388,voo(.25),.09,0),(404,ding(260,.6),.09,0),(434,ding(220,.6),.09,0),(446,arpejo((72,76,79),.10),.08,0),(461,voo(.3),.08,0),(491,ding(1980,1),.11,.1),(495,arpejo((79,84,88,91),.06),.10,.1),(510,voo(1.1),.20,0),(540,impacto_s(.6),.26,0),(597,voo(.3),.12,0),(600,arpejo((76,79,84,88,91,96),.05),.13,0),(614,ding(2100,.8),.08,0),(634,voo(.3),.09,0),(648,ding(300,.6),.09,0),(660,faisca(.25),.10,.1),(672,faisca(1.95),.13,.2),(680,ding(1400,.6),.08,0),(692,voo(.5),.11,0),(730,eco(tiro(),.3,.4,3),.60,0),(730,impacto_s(1.4),.60,0),(732,pedreira(),.34,0),(734,pedras_s(1.4),.24,.2),(758,ding(980,.35),.07,0),(770,ding(700,.8),.09,0)]
X+=[(q,eco(pica(),.18,.35,3),.34,.2) for q in (548,562)]+[(q+1,pedras_s(.4),.11,.3) for q in (548,562,573,585)]+[(q,eco(marreta(),.16,.32,3),.30,.2) for q in (573,585)]
X+=[(q,passo_s(),.12 if i%2 else .09,(-1)**i*.1) for i,q in enumerate(list(range(40,104,8))+list(range(126,220,9))+list(range(252,322,8)))]+[(q,passo_s(),.20,(-1)**i*.12) for i,q in enumerate(range(693,731,5))]
X+=[(q+d,casco(380+60*(i%3)),.09,-.25) for i,q in enumerate(list(range(126,218,13))+list(range(254,320,12))) for d in (0,4)]
if __name__=="__main__":
    m=mus(load(S.V+"trilho_mus.mp3"),n); a=np.abs(m[:,0])>.02; m*=.12/np.sqrt((m[a]**2).mean()); q_=np.arange(n)/SR*30; m*=np.interp(q_,[655,675,722,730,752,765],[1,.6,.6,.12,.12,.9])[:,None]; m[:200]*=np.linspace(0,1,200)[:,None]; assert len(m)==n; fx=np.zeros((n,2))
    for q,s,g,p in X: i=int(q/30*SR); s=s[:n-i]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
    x=m+fx*.75; x/=max(1,np.abs(x).max()/.97); B=os.path.expanduser("~/canal/web3/f_montanha/"); os.makedirs(B,exist_ok=True); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
    r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
    g=-14-float(r("raw.wav").split("I:")[1].split()[0])+.4; subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(g,r("mix.wav"))
