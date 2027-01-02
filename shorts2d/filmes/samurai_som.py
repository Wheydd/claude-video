# som da prévia do samurai: tudo sintetizado aqui (sem voz, sem música comprada)
import sys, os, subprocess, numpy as np
from scipy.io import wavfile
from natal_som import *; from oriente_som import *; from corda_som import estalo, ding; from remo_som import chuva_s, vento_s, splash, pulo_passo; from buda_som import bril, entulho
N = 900; D = N/30; n = int(D*SR); mus = np.zeros((n+SR*4,2)); fx = np.zeros((n+SR*4,2)); amb = np.zeros((n+SR*4,2)); rng = np.random.default_rng(5); f2s = lambda f: f/30
def poe(b, x, t, v=1, p=0):
    i = int(t*SR); x = x[:len(b)-i]; b[i:i+len(x),0] += x*v*np.sqrt((1-p)/2)*1.414; b[i:i+len(x),1] += x*v*np.sqrt((1+p)/2)*1.414
def koto(m, d=2.2, v=1): # corda dedilhada (Karplus-Strong)
    f = 440*2**((m-69)/12); L = int(SR/f); b = rng.uniform(-1,1,L); b = np.convolve(b,[.25,.5,.25],"same"); K = int(d*SR/L)+1; o = []
    for k in range(K): o.append(b); b = .996*(.5*b+.5*np.roll(b,1))
    x = np.concatenate(o)[:int(d*SR)]; return fade(norm(x),.002,.3)*v
def flauta(m, d, v=1): f = 440*2**((m-69)/12); t = T(d); vib = 1+.008*np.sin(6.2832*5*t)*np.clip(t*1.5,0,1); ph = 6.2832*np.cumsum(f*vib*(1-.03*np.exp(-t*14)))/SR; x = np.sin(ph)+.25*np.sin(2*ph)+.08*np.sin(3*ph)+.14*norm(filt(rng.normal(size=len(t)),f*.9,min(f*3,12000))); return fade(norm(x)*np.sin(np.pi*np.clip(t/d,0,1))**.45,.08,.25)*v
def taiko(f=58, d=1.1): t = T(d); return norm(np.sin(6.2832*np.cumsum(f*(1+.9*np.exp(-t*32)))/SR)*np.exp(-t*5)+.22*filt(rng.normal(size=len(t)),150,1100)*np.exp(-t*28))
# música: escala japonesa (ré mi♭ sol lá si♭), 92 bpm; para no silêncio e volta cheia no sol
B = 60/92; ESC = [62,63,67,69,70,74,75,79,81,82]
FR = [(0,5),(1,4),(1.5,3),(2,2),(3,3),(4,4),(5,5),(5.5,6),(6,5),(7,3)]
def frase(t0, tr=0, v=.5):
    for b,k in FR: poe(mus, koto(ESC[k]+tr), t0+b*B, v, .25*np.sin(k*2+b))
    poe(mus, koto(50+tr,3), t0, v*.8); poe(mus, koto(45+tr,3), t0+4*B, v*.7)
frase(.05); frase(.05+8*B)
for i in range(16): poe(mus, taiko(), .05+i*B, (.62 if i%4==0 else .30 if i%2==0 else .16))
for t,m,d in [(7.9,74,1.5),(9.35,70,.8),(10.1,69,1.6),(11.9,67,1.2)]: poe(mus, flauta(m,d), t, .30, -.1)
for i,t in enumerate([14.2,15.2,15.75,16.05]): poe(mus, taiko(50), t, .35+.1*i)
t1 = f2s(712)+.55
for i in range(12): poe(mus, taiko(60), t1+i*B/1, .75 if i%2==0 else .42)
for i in range(24): poe(mus, taiko(120,.4), t1+i*B/2, .16, .3)
AC = [(62,69,74),(58,65,74),(60,67,72),(62,69,74)]
for i in range(4):
    for a,m in enumerate(AC[i]): poe(mus, koto(m,3), t1+i*2*B+a*.05, .5, a*.3-.3); poe(mus, koto(m-12,3), t1+i*2*B, .35)
    for a,m in enumerate(AC[i]+(AC[i][1]+12,)): poe(mus, koto(m+12), t1+(i*2+.5+a*.375)*B, .30, .3)
for t,m,d in [(0,81,1.3),(2,82,.6),(3,81,.6),(4,79,1.2),(6,86,1.9)]: poe(mus, flauta(m,d*B*1.5), t1+t*B, .38)
poe(mus, koto(74,3), 29.0, .6); poe(mus, koto(62,3), 29.0, .5)
# ambiente: chuva que quase some quando ele respira e acaba no sol
x = chuva_s(D+.5)[:n]; tt = np.arange(n)/SR; K = np.interp(tt,[0,.2,11,12.3,14.4,15.2,16.9,17.2,19,20.4,25.0,26.4,30],[.4,1,1,.45,.4,.06,.03,.0,.12,.9,.8,0,0]); amb[:n,0] += x*K*.30; amb[:n,1] += np.roll(x,911)*K*.30
FX = [(vento_s(1.4),.0,.30,0),(vento_s(.5),4.85,.45,0)]
for f in range(4,84,13): FX.append((splash(.5),f2s(f),.10,0)); FX.append((pulo_passo(),f2s(f),.35,0))
FX += [(batida(80,.5),f2s(89),.5,0),(impacto_s(.8),f2s(114),.8,0),(metal(.5,900),f2s(114),.15,0),(impacto_s(.5),f2s(176),.5,0)]
def gargalha(d,v=5.2,f=135): t = T(d); u = (t*v)%1; ff = f*(1.25-.35*u)*(1-.12*t/d); ph = 6.2832*np.cumsum(ff)/SR; x = sum(np.sin(h*ph)/h**.8 for h in range(1,14)); x = norm(filt(x,480,1000))+.5*norm(filt(x,1050,1700))+.3*norm(filt(rng.normal(size=len(t)),900,3000)); return fade(norm(x*np.exp(-u*4.2)*np.clip(u*22,0,1)),.02,.15)
FX += [(gargalha(1.5),f2s(180),.34,.2),(gargalha(1.7,5.6,140),f2s(624),.42,0),(entulho(.6),f2s(624),.10,0)]
FX += [(ding(880,1.4),f2s(330),.16,0),(vento_s(1.5),f2s(346),.45,0),(ding(1760,1.6),f2s(396),.40,0),(metal(1.2,2100),f2s(396),.35,0),(splash(.5),f2s(396),.28,0)]
FX += [(vento_s(1.6),f2s(430),.28,0),(ding(2400,.9),f2s(466),.22,0),(metal(.8,2600),f2s(495),.28,-.4)]
def zum(d=.45): t = T(d); return fade(norm(norm(filt(rng.normal(size=len(t)),1800,9500))*np.exp(-((t-.10)/.055)**2)+.6*norm(filt(rng.normal(size=len(t)),300,1500))*np.exp(-((t-.13)/.08)**2)),.004,.08)
FX += [(zum(),f2s(510),1.0,.1),(impacto_s(1.0),f2s(513),.95,0),(metal(2.2,1750),f2s(513),.42,.2),(bril(1.6),f2s(518),.08,0),(estalo(),f2s(580),.25,-.3)]
FX += [(metal(.9,1500),f2s(680),.25,-.2),(vento_s(.9),f2s(682),.22,0),(estalo(),f2s(709),.9,0),(metal(1.0,2300),f2s(709),.45,0),(batida(110,.35),f2s(709),.7,0)]
for i in range(26): t = f2s(738+i*2.1+rng.random()*3); FX += [(estalo(),t,.34*(.5+.5*rng.random()),rng.uniform(-.8,.8))]
for i in range(9): FX.append((entulho(1.2),f2s(768+i*6),.24,rng.uniform(-.6,.6))); FX.append((folhas(.9),f2s(756+i*7),.16,rng.uniform(-.6,.6)))
FX += [(impacto_s(1.4),f2s(786),.6,0),(bril(2.4),f2s(776),.10,0),(metal(.7,1900),f2s(854),.40,-.3),(ding(1500,.8),f2s(854),.25,-.3),(metal(.6,1300),f2s(889),.40,-.2),(metal(.4,1700),f2s(893),.2,-.2)]
for x,t,v,p in FX: poe(fx, x, t, v, p)
# eco curto na música
r = mus.copy()
for a,g in [(.11,.28),(.23,.2),(.37,.13)]: k = int(a*SR); r[k:] += mus[:-k]*g
m = r*.42+fx*.62+amb; m = m[:n]; m[-int(.25*SR):] *= np.linspace(1,0,int(.25*SR))[:,None]; m = np.tanh(m/np.abs(m).max()*2.0)
o = os.path.expanduser("~/canal/web3/f_samurai/"); os.makedirs(o,exist_ok=True); wavfile.write(o+"cru.wav",SR,(m*.8*32767).astype(np.int16))
subprocess.run(["ffmpeg","-y","-v","error","-i",o+"cru.wav","-af","loudnorm=I=-14.5:TP=-1.6:LRA=11,alimiter=limit=.84,volume=-1.4dB","-ar","48000",o+"mix.wav"],check=True)
