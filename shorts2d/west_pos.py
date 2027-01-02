import sys, subprocess, math, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FR=os.path.expanduser("~/canal/web3/west/"); FPS=30; N=900; W,H=1080,1920; CY=.165
F=lambda s: ImageFont.truetype(os.path.expanduser("~/canal/fonts/ArchivoBlack-Regular.ttf"), s)
Y=(255,214,60); O=(255,120,60); WH=(255,255,255)
# (quadro ini, fim, texto, cor, tamanho)
CAP=[(3,36,"DOIS PISTOLEIROS",WH,96),(38,69,"UMA SÓ RUA",WH,112),(82,122,"FRENTE A FRENTE",Y,100),
(131,157,"QUEM É",WH,120),(159,190,"O MAIS RÁPIDO",WH,104),(192,222,"DO GATILHO?",Y,120),(232,292,"MÃO NO COLDRE…",WH,100),(306,360,"NINGUÉM PISCA…",WH,100),
(369,396,"QUANDO O SINO TOCAR…",WH,88),(420,437,"SACA!",Y,220),(576,622,"BALA CONTRA BALA!",Y,96),(668,712,"EMPATE!",Y,170),
(723,749,"OS CHAPÉUS VOARAM!",WH,92),(752,778,"E ELES RIRAM!",Y,112),(792,832,"DE RIVAIS…",WH,120),(836,892,"A AMIGOS!",Y,150)]
C={}
def img(t,col,sz):
    if (t,sz) not in C:
        f=F(sz); sw=11; b=f.getbbox(t,stroke_width=sw); im=Image.new("RGBA",(b[2]-b[0]+50,b[3]-b[1]+60)); s=im.copy(); p=(25-b[0],22-b[1])
        ImageDraw.Draw(s).text((p[0]+2,p[1]+10),t,font=f,fill=(20,8,40,170),stroke_width=sw,stroke_fill=(20,8,40,170)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(4)))
        ImageDraw.Draw(im).text(p,t,font=f,fill=col+(255,),stroke_width=sw,stroke_fill=(34,20,46,255)); C[(t,sz)]=im
    return C[(t,sz)]
def fr(i): return Image.open(f"{FR}frames/f{i:05d}.jpg").convert("RGB")
def comp(i):
    a=fr(i)
    for c,n in ((780,10),):          # fusões
        if c<=i<c+n: k=(i-c+1)/(n+1); a=Image.blend(fr(c-1),a,k*k*(3-2*k))
    a=a.convert("RGBA")
    for s,e,t,col,sz in CAP:
        if s<=i<e:
            q=(i//2*2-s)/2; k=min(1,(q+1)/4); sc=.6+.4*(1-(1-k)**3)+.12*math.sin(k*math.pi); im=img(t,col,sz); sc*=min(1,W*.92/im.width)
            im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS).rotate([-.7,.5,-.2,.8][(i//4)%4],resample=Image.BICUBIC,expand=True)
            a.alpha_composite(im,(max(0,W//2-im.width//2),int(H*CY-im.height/2)))
    return a.convert("RGB")
def part(k,P=4):
    a,b=N*k//P,N*(k+1)//P; o=f"{FR}p{k}.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","19","-preset","fast","-threads","1","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(comp(i).tobytes())
    p.stdin.close(); assert p.wait()==0; return o
def audio():
    import sound, orchestra; SR=orchestra.SR; n=int(30.5*SR); mus=np.zeros(n); fx=np.zeros(n); amb=np.zeros(n); f=lambda x:x/30
    for a,b,mood,bpm,g in [(0,402,"tense",84,.8),(569,722,"drama",128,1),(720,900,"triumph",112,1.15)]:
        L=f(b-a); m=orchestra.music(L,[(0,mood)],bpm); s=int(f(a)*SR); m=m[:int((L+.12)*SR)]; m=m/(np.sqrt(np.mean(m**2))+1e-9)*g; r=int(.12*SR); m[-r:]*=np.linspace(1,0,r); m[:200]*=np.linspace(0,1,200); m=m[:n-s]; mus[s:s+len(m)]+=m
    cues=[(0,"boom",.5),(82,"boom",.7),(83,"clink",.4),(102,"boom",.8),(103,"clink",.45),(125,"whoosh",.5),(126,"impact",.5),(152,"whoosh",.5),(153,"impact",.6),(173,"creak",.25),(225,"whoosh",.4),(230,"heartbeat:2.2",.75),(259,"shimmer",.4),(300,"whoosh",.4),(304,"heartbeat:1.9",.85),(334,"shimmer",.4),(420,"swish",.9),(424,"clunk",.5),(429,"swish",.9),(433,"clunk",.5),(438,"whoosh",.7),(445,"metal_bend",.2),(448,"clunk",.7),(458,"gunshot",1.1),(465,"gunshot",.7),(466,"boom",.8),(478,"whoosh",.5),(495,"heartbeat:2.3",.8),(509,"whoosh",.4),(541,"riser",.7),(569,"impact",1.1),(570,"clink",.7),(571,"cymbal",.6),(574,"braam",.6),(600,"shimmer",.5),(640,"whoosh",.5),(664,"shimmer",.5),(697,"whoosh",.8),(700,"clink",.5),(720,"impact",.7),(721,"whoosh",.6),(742,"clink",.6),(746,"boom",.3),(751,"clink",.3),(752,"pop",.4),(782,"shimmer",.6),(786,"cymbal",.3)]
    cues+=[(374+8.5*i,"tick",.6) for i in range(3)]+[(788+8*i,"tick",.18) for i in range(13)]
    def ad(b,x,t,g):
        x=np.asarray(x,float); s=int(t*SR); x=x[:n-s]; b[s:s+len(x)]+=x*g
    ck=lambda k:sound.LIB[k.split(":")[0]](*[float(v) for v in k.split(":")[1:]])
    for i,k,g in cues: ad(fx,ck(k),f(i),g/ (np.max(np.abs(ck(k)))+1e-9))
    t=np.arange(int(3.2*SR))/SR                      # sino
    bell=sum(a*np.sin(2*np.pi*392*r*t)*np.exp(-t*d) for r,a,d in [(.5,.6,.9),(1,1,1.3),(1.19,.6,1.8),(1.5,.5,2.2),(2,.7,2.6),(2.74,.35,4),(4.1,.2,7)])*np.minimum(1,t/.002)
    ad(fx,bell/np.max(np.abs(bell)),f(399),1.0)
    def whi(notes,t0,g):                             # assobio solitário (melodia original)
        for m,d in notes:
            q=np.arange(int(d*1.12*SR))/SR; hz=440*2**((m-69)/12)*(1-.03*np.exp(-q*22)); vib=1+.007*np.sin(2*np.pi*5.4*q)*np.minimum(1,q/.35); ph=2*np.pi*np.cumsum(hz*vib)/SR
            e=np.minimum(1,q/.05)*np.minimum(1,(q[-1]-q)/.12); y=(np.sin(ph)+.08*np.sin(2*ph)+.03*np.random.default_rng(int(m)).standard_normal(len(q)))*e
            for k,v in ((0,1),(.23,.35),(.46,.16)): ad(fx,y,t0+k,g*v)
            t0+=d
    whi([(76,.36),(81,.36),(79,.36),(76,1.25),(74,.36),(76,1.1)],.35,.16); whi([(76,.36),(81,.36),(84,.72),(83,.36),(79,1.3)],4.3,.13)
    whi([(76,.27),(79,.27),(84,.8),(83,.27),(79,.27),(76,.9),(72,1.0)],26.2,.13)
    for a,b,k,g in [(0,402,"amb_wind",1.5),(465,569,"amb_wind",.8),(720,900,"amb_birds",.5)]: x=np.asarray(ck(f"{k}:{f(b-a):.2f}"),float); ad(amb,x/(np.sqrt(np.mean(x**2))+1e-9),f(a),g)
    m=mus*.10+fx*.55+amb*.018; r=int(.6*SR); e=int(30*SR); m=m[:e]; m[-r:]*=np.linspace(1,0,r)
    from scipy.io import wavfile; wavfile.write(FR+"mix.wav",SR,(m/np.max(np.abs(m))*.9*32767).astype(np.int16)); return FR+"mix.wav"
if __name__=="__main__":
    out=sys.argv[1]
    with ProcessPoolExecutor(4) as X: au=X.submit(audio); ps=list(X.map(part,range(4))); au=au.result()
    open(FR+"l.txt","w").write("".join(f"file '{p}'\n" for p in ps))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",FR+"l.txt","-i",au,"-c:v","copy","-af","loudnorm=I=-14:TP=-1.2:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-t","30","-movflags","+faststart",out],check=True)
