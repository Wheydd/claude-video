# efeitos do oriente feitos por código: mar, tambor de guerra, canhão, aço, flecha, madeira, fogo, gongo, cavalo, boi
from natal_som import *
R=lambda n:rng.normal(size=n)
def ondas(d): t=T(d); return fade(norm(filt(R(len(t)),90,900)*(.45+.55*np.sin(6.2832*.27*t+.6)**2)+.3*filt(R(len(t)),1200,5200)*(.2+.8*np.sin(6.2832*.27*t+.2)**4)),.25,.6)
def batida(f=70,d=.7): t=T(d); return norm(np.sin(6.2832*np.cumsum(f*(1+1.1*np.exp(-t*30)))/SR)*np.exp(-t*7)+.25*filt(R(len(t)),200,1400)*np.exp(-t*45))
def tambor_s(d,v=2.5):
    o=np.zeros(int(SR*(d+.9))); 
    for k in range(int(d*v)): i=int(k/v*SR); b=batida(64 if k%4 else 54)*(1 if k%2==0 else .65); o[i:i+len(b)]+=b[:len(o)-i]
    return norm(o)
def impacto_s(d=.8): t=T(d); return fade(norm(np.sin(6.2832*np.cumsum(52*(1+2*np.exp(-t*26)))/SR)*np.exp(-t*6)+.5*filt(R(len(t)),90,900)*np.exp(-t*14)),.002,.2)
def canhao_s(d=1.5): t=T(d); return fade(norm(np.sin(6.2832*np.cumsum(44*(1+2.4*np.exp(-t*22)))/SR)*np.exp(-t*4.5)+.8*filt(R(len(t)),50,700)*np.exp(-t*5)+.4*filt(R(len(t)),900,5000)*np.exp(-t*30)),.002,.4)
def metal(d=.9,f=1180): t=T(d); return fade(norm(sum(np.sin(6.2832*f*r*t+i)*np.exp(-t*(4.5+2.2*i))/(1+.4*i) for i,r in enumerate([1,1.52,2.31,2.94,4.13,5.41]))+.4*filt(R(len(t)),3000,9000)*np.exp(-t*60)),.001,.15)
def flecha(d=.42): t=T(d); return fade(norm(filt(R(len(t)),1400,6000)*np.exp(-((t-.16)/.08)**2)+.0*t+np.where(t>.3,np.sin(6.2832*190*t)*np.exp(-(t-.3)*50),0)*.9),.02,.03)
def madeira(d=.9): t=T(d); x=norm(filt(R(len(t)),70,600)*np.exp(-t*11))+.0; e=np.zeros(len(t)); 
def madeira(d=.9):
    t=T(d); x=norm(filt(R(len(t)),60,520)*np.exp(-t*10))
    for a,b in [(.0,1),(.07,.6),(.16,.7),(.3,.4),(.42,.3)]: i=int(a*SR); q=filt(R(len(t)-i),500,3200)*np.exp(-T(d)[:len(t)-i]*55); x[i:]+=norm(q)*b*.6
    return fade(norm(x),.001,.2)
def fogo(d): t=T(d); x=.5*norm(filt(R(len(t)),70,700)*(.7+.3*np.sin(6.2832*2.3*t))); k=(rng.random(len(t))>.9996)*R(len(t)); x+=1.0*norm(filt(np.convolve(k,np.exp(-np.arange(500)/70))[:len(t)],900,7000)); return fade(norm(x),.4,.7)
def bolhas(d):
    o=np.zeros(int(SR*(d+.2)))
    for a in np.arange(0,d,.075): i=int((a+rng.random()*.04)*SR); t=T(.09); f=340+rng.random()*500; b=np.sin(6.2832*np.cumsum(f*(1+t*9))/SR)*np.exp(-t*40); o[i:i+len(b)]+=b[:len(o)-i]
    return norm(o)
def gaivota_s():
    o=[]
    for k in range(3): t=T(.22); f=1500+500*np.sin(np.pi*t/.22)-k*70; o+=[fade(sum(np.sin(h*6.2832*np.cumsum(f)/SR)/h for h in (1,2,3)),.03,.06),np.zeros(int(.07*SR))]
    return norm(np.concatenate(o))
def galo():
    o=[]
    for k in range(4): t=T(.09); f=620+260*np.sin(np.pi*t/.09); o+=[fade(sum(np.sin(h*6.2832*np.cumsum(f)/SR)/h for h in (1,2,3,4)),.01,.04),np.zeros(int(.08*SR))]
    return norm(np.concatenate(o))
def treme(d): t=T(d); return fade(norm(filt(R(len(t)),1500,4500)*(np.sin(6.2832*17*t)>.6)),.1,.2)
def vivas(d): t=T(d); return fade(norm(sum(filt(R(len(t)),f*.93,f*1.07)*(.6+.4*np.sin(6.2832*(2+i*.6)*t+i)) for i,f in enumerate([420,610,830,1150,1500]))),.15,.7)
def redemoinho(d): t=T(d); return fade(norm(filt(R(len(t)),160,900)*(.5+.5*np.sin(6.2832*(1+t*.9)*t))),.3,.8)
def gongo_s(d=3.2): t=T(d); return fade(norm(sum(np.sin(6.2832*98*r*t*(1+.002*np.sin(6.2832*3*t))+i)*np.exp(-t*(1.1+.5*i))*(1-np.exp(-t*(30/(1+i)))) for i,r in enumerate([1,1.47,2.09,2.56,3.39,4.1]))),.002,.6)
def cavalo(d,v=2.6):
    o=np.zeros(int(SR*(d+.3)))
    for k in range(int(d*v)):
        for j,a in enumerate((0,.10,.20)): i=int((k/v+a)*SR); t=T(.12); b=(np.sin(6.2832*(150-j*14)*t)+.8*norm(filt(R(len(t)),300,1600)))*np.exp(-t*42); o[i:i+len(b)]+=b[:max(0,len(o)-i)]
    return norm(o)
def boi(d=.9,f=120): t=T(d); fr=f*(1+.28*np.sin(np.pi*t/d)); ph=6.2832*np.cumsum(fr)/SR; return fade(norm(filt(sum(np.sin(h*ph)/h**.7 for h in range(1,14)),120,900)),.12,.25)
def estouro(d): # manada: muitos cascos graves
    t=T(d); o=.5*norm(filt(R(len(t)),35,160)); 
    for k in range(int(d*26)): i=int(rng.random()*(len(t)-8000)); u=T(.14); b=np.sin(6.2832*(70+rng.random()*60)*u)*np.exp(-u*32)*(.4+.6*rng.random()); o[i:i+len(b)]+=b[:len(o)-i]
    return fade(norm(o),.2,.8)
def nivela(m,forca=.75,maxi=6.0,jan=1.6): # sobe os trechos muito baixos da música, devagar, sem mexer no caráter
    k=int(SR*.05); p=(m**2).mean(1); q=np.add.reduceat(p,np.arange(0,len(p),k))/k; w=np.hanning(int(jan/.05)*2+1); w/=w.sum(); r=np.sqrt(np.convolve(np.pad(q,len(w)//2,"edge"),w,"valid"))+1e-6
    alvo=np.percentile(r,70); g=np.clip((alvo/r)**forca,.5,maxi); return m*np.interp(np.arange(len(m)),np.arange(len(g))*k+k/2,g)[:,None]
