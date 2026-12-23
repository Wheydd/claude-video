import sys, subprocess, math, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import ImageEnhance, Image, ImageDraw, ImageFont, ImageFilter
FR=os.path.expanduser("~/canal/web3/train/"); FPS=30; N=900; W,H=1080,1920; CY=.69
F=lambda s: ImageFont.truetype(os.path.expanduser("~/canal/fonts/ArchivoBlack-Regular.ttf"), s)
Y=(255,214,60); O=(255,120,60); WH=(255,255,255)
# (quadro ini, fim, texto, cor, tamanho)
FR_=[(2,92,"Esse ladrão serrou o trilho pra roubar um trem."),(97,182,"No meio do nada, sem ninguém por perto."),(188,283,"Aí botou uma moeda no trilho, só pra ver o que acontecia."),(290,362,"Só que a moeda começou a tremer."),(368,427,"E a serra ficou presa."),(436,477,"O trem chegou."),
(486,532,"A roda esmagou a moeda,"),(537,574,"não deu pra frear,"),(579,616,"o trilho abriu"),(624,694,"e a ponte inteira foi junto."),(750,802,"Ele queria o ouro."),(818,884,"Só sobrou a moeda.")]
CAP=[]
for a,b,t in FR_:                       # uma ou duas palavras por vez
    w=t.split(); g=[]; k=0
    while k<len(w):
        if len(w[k])<=3 and k+1<len(w) and w[k][-1] not in ",.": g.append(w[k]+" "+w[k+1]); k+=2
        else: g.append(w[k]); k+=1
    L=[len(x)+3 for x in g]; T=sum(L); x=a
    for q,l in zip(g,L): e=x+(b-a)*l/T; CAP.append((round(x),round(e),q,WH,86)); x=e
C={}
def img(t,col,sz):
    if t not in C:
        f=F(sz); f2=9; b=f.getbbox(t,stroke_width=15); im=Image.new("RGBA",(b[2]-b[0]+50,b[3]-b[1]+60)); s=im.copy(); p=(25-b[0],22-b[1])
        ImageDraw.Draw(s).text((p[0],p[1]+8),t,font=f,fill=(0,0,0,150),stroke_width=15,stroke_fill=(0,0,0,150)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(5))); ImageDraw.Draw(im).text(p,t,font=f,fill=(255,255,255,255),stroke_width=13,stroke_fill=(8,6,10,255)); C[t]=im
    return C[t]
def fr(i): return Image.open(f"{FR}frames/f{i:05d}.jpg").convert("RGB")
def comp(i):
    a=fr(i)
    if not 480<=i<735: a=ImageEnhance.Color(a).enhance(1.12)
    for c,n in ((805,10),):          # fusões
        if c<=i<c+n: k=(i-c+1)/(n+1); a=Image.blend(fr(c-1),a,k*k*(3-2*k))
    if 722<=i<735: a=Image.blend(a,Image.new("RGB",a.size,(12,9,16)),min(1,(i-721)/13))
    a=a.convert("RGBA")
    for s,e,t,col,sz in CAP:
        if s<=i<e:
            k=min(1,(i-s+1)/4); sc=.82+.18*(1-(1-k)**3)+.05*math.sin(k*math.pi); im=img(t,col,sz); sc*=min(1,W*.86/im.width)
            im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
            a.alpha_composite(im,(max(0,W//2-im.width//2),int(H*(.57 if 188<=i<362 or 486<=i<534 or i>=815 else CY)-im.height/2)))
    return a.convert("RGB")
def part(k,P=4):
    a,b=N*k//P,N*(k+1)//P; o=f"{FR}p{k}.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","19","-preset","fast","-threads","1","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(comp(i).tobytes())
    p.stdin.close(); assert p.wait()==0; return o
def audio():
    import sound, orchestra; SR=orchestra.SR; n=int(30.5*SR); mus=np.zeros(n); fx=np.zeros(n); amb=np.zeros(n); f=lambda x:x/30
    for a,b,mood,bpm,g in [(0,286,"tense",80,.75),(286,480,"tense",126,1),(530,712,"drama",132,1.1),(752,900,"sad",66,.9)]:
        L=f(b-a); m=orchestra.music(L,[(0,mood)],bpm); s=int(f(a)*SR); m=m[:int((L+.12)*SR)]; m=m/(np.sqrt(np.mean(m**2))+1e-9)*g; r=int(.12*SR); m[-r:]*=np.linspace(1,0,r); m[:200]*=np.linspace(0,1,200); m=m[:n-s]; mus[s:s+len(m)]+=m
    cues=[(0,"impact",.4),(95,"whoosh",.35),(140,"swish",.3),(185,"whoosh",.3),(219,"clink",.7),(221,"tick",.4),(247,"shimmer",.45),(290,"rumble",.4),(326,"rumble",.6),(350,"rumble",.7),(366,"impact",.6),(368,"heartbeat:2.2",.8),(382,"metal_bend",.25),(400,"metal_bend",.25),(430,"boom",.7),(462,"riser",.6),(480,"impact",.7),(532,"clink",.9),(533,"metal_bend",.35),(533,"hit",.7),(546,"whoosh",.7),(578,"impact",1.1),(579,"crash",.9),(581,"metal_bend",.6),(592,"braam",.7),(604,"creak",.7),(618,"crash",.6),(630,"creak",.8),(646,"boom",1),(652,"crash",.7),(668,"metal_bend",.6),(676,"boom",.8),(690,"crash",.6),(700,"boom",.7),(722,"splash",1),(724,"impact",1.2),(726,"boom",1.1),(770,"creak",.35),(845,"swish",.3),(886,"boom",.6)]
    cues+=[(292+4*i,"clink",.08+.02*i) for i in range(17)]
    def ad(b,x,t,g):
        x=np.asarray(x,float); s=int(t*SR); x=x[:n-s]; b[s:s+len(x)]+=x*g
    ck=lambda k:sound.LIB[k.split(":")[0]](*[float(v) for v in k.split(":")[1:]])
    for i,k,g in cues: ad(fx,ck(k),f(i),g/ (np.max(np.abs(ck(k)))+1e-9))
    from scipy.signal import butter,sosfilt
    rng=np.random.default_rng(4); bp=lambda x,a,b: sosfilt(butter(2,[a,b],"band",fs=SR,output="sos"),x); T=lambda d: np.arange(int(d*SR))/SR; nz=lambda q: rng.standard_normal(len(q))
    def nrm(x): return x/(np.max(np.abs(x))+1e-9)
    for k in range(24):                                 # serrote no metal, no ritmo do braço
        a=k*np.pi/.42
        if a>178: break
        q=T(.235); rasp=.5+.5*np.sign(np.sin(2*np.pi*(118 if k%2 else 96)*q)); y=nrm(bp(nz(q)*rasp,1700 if k%2 else 1300,6800))*np.sin(np.pi*q/.235)**.7; ad(fx,y,f(a),.5 if a<95 else .16)
    def apito(d): q=T(d); e=np.minimum(1,q/.09)*np.minimum(1,(d-q)/.25); return nrm((sum(np.sin(2*np.pi*h*(1-.02*np.exp(-q*9))*q+.5*np.sin(2*np.pi*5*q)*.3) for h in (311,370,466,554))+.35*bp(nz(q),500,3000))*e)
    ad(fx,apito(1.1),f(330),.16); ad(fx,apito(.5),f(434),.55); ad(fx,apito(1.2),f(452),.7)
    t0=f(300); k=0                                      # bufadas do vapor acelerando
    while t0<f(578):
        q=T(.2); g=np.clip((t0-f(300))/5.5,0,1)**1.5; ad(fx,nrm(bp(nz(q),90,1500))*np.exp(-q*17)*np.minimum(1,q/.008),t0,.75*g*(1 if k%4==0 else .65)); t0+=.26-.12*g; k+=1
    q=T(1.7); ad(fx,nrm(sum(np.sin(2*np.pi*(h+40*np.sin(2*np.pi*3*q))*q) for h in (2150,2870,3390))+bp(nz(q),2000,5200)*.7)*np.minimum(1,q/.3)*np.minimum(1,(1.7-q)/.5),f(540),.2)   # freio
    q=T(5.6); ru=nrm(bp(nz(q),30,160))*np.minimum(1,q/.6)*np.minimum(1,(5.6-q)/.4); ad(fx,ru,f(560),.75)
    q=T(5.7); ad(fx,nrm(bp(nz(q),900,7500))*np.minimum(1,q/1.2)*np.minimum(1,(5.7-q)/.7),f(730),.13)                                                                      # chuva
    for i,g in ((848,.3),(857,.34),(878,.26)):                                                                                                                       # corvo
        q=T(.26); z=np.sign(np.sin(2*np.pi*(520-260*q)*q))*(.6+.4*np.sin(2*np.pi*74*q)); ad(fx,nrm(bp(z+.5*nz(q),700,2600))*np.sin(np.pi*q/.26)**.5,f(i),g)
    for a,b,k,g in [(0,365,"amb_wind",1.1),(95,285,"amb_birds",.6),(735,900,"amb_wind",.8)]: x=np.asarray(ck(f"{k}:{f(b-a):.2f}"),float); ad(amb,x/(np.sqrt(np.mean(x**2))+1e-9),f(a),g)
    m=mus*.10+fx*.55+amb*.018; r=int(.6*SR); e=int(30*SR); m=m[:e]; m[-r:]*=np.linspace(1,0,r)
    from scipy.io import wavfile; wavfile.write(FR+"mix.wav",SR,(m/np.max(np.abs(m))*.9*32767).astype(np.int16)); return FR+"mix.wav"
if __name__=="__main__":
    out=sys.argv[1]
    with ProcessPoolExecutor(4) as X: au=X.submit(audio); ps=list(X.map(part,range(4))); au=au.result()
    open(FR+"l.txt","w").write("".join(f"file '{p}'\n" for p in ps))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",FR+"l.txt","-i",au,"-c:v","copy","-af","loudnorm=I=-14:TP=-1.2:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-t","30","-movflags","+faststart",out],check=True)
