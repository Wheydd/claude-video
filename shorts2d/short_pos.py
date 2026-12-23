import sys, subprocess, math, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FR=os.path.expanduser("~/canal/web3/short/"); FPS=30; N=900; W,H=1080,1920; CY=.165
F=lambda s: ImageFont.truetype(os.path.expanduser("~/canal/fonts/ArchivoBlack-Regular.ttf"), s)
Y=(255,214,60); O=(255,120,60); WH=(255,255,255)
# (quadro ini, fim, texto, cor, tamanho)
CAP=[(3,24,"ELE ACENDEU",WH,104),(24,44,"UMA FOGUEIRA",WH,104),(44,60,"NA ILHA",WH,112),(60,80,"ERRADA!",Y,168),
(86,112,"PERDIDO",WH,120),(112,134,"NO MAR",WH,120),(138,178,"HÁ 40 DIAS…",Y,124),
(184,197,"ATÉ QUE VIU…",WH,104),(199,222,"TERRA!",Y,200),(228,264,"UMA ILHA PERFEITA",WH,88),
(270,304,"ELE CORREU",WH,112),(314,329,"PULOU",WH,130),(330,349,"ABRAÇOU A AREIA",WH,92),
(353,374,"E ACENDEU",WH,112),(377,410,"UMA FOGUEIRA",O,112),(415,434,"SÓ QUE O CHÃO…",WH,100),(437,484,"TREMEU!",Y,176),
(494,511,"E A ILHA…",WH,116),(516,552,"ABRIU O OLHO!",Y,118),
(628,664,"A ILHA INTEIRA",WH,108),(666,706,"ESTAVA VIVA!",Y,136),
(806,836,"E ELA LEVOU ELE",WH,96),(838,890,"PRA CASA!",Y,150)]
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
    for c,n in ((182,8),(800,10)):          # fusões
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
    for a,b,mood,bpm,g in [(0,80,"tense",84,.8),(80,198,"drama",128,1),(199,352,"calm",120,1.05),(350,436,"calm",92,.7),(446,498,"tense",92,.9),(575,900,"triumph",112,1.2)]:
        L=f(b-a); m=orchestra.music(L,[(0,mood)],bpm); s=int(f(a)*SR); m=m[:int((L+.12)*SR)]; m=m/(np.sqrt(np.mean(m**2))+1e-9)*g; r=int(.12*SR); m[-r:]*=np.linspace(1,0,r); m[:200]*=np.linspace(0,1,200); m=m[:n-s]; mus[s:s+len(m)]+=m
    cues=[(30,"rumble",.5),(34,"shimmer",.35),(50,"heartbeat:1",.5),(80,"splash",.5),(124,"boom",.8),(128,"crash",.3),(168,"boom",.6),(150,"splash",.35),(198,"impact",.6),(199,"pop",.5),(224,"shimmer",.6),(318,"whoosh",.5),(330,"hit",.7),(331,"pop",.3),(340,"pop",.3),(346,"pop",.3),(374,"whoosh",.7),(375,"boom",.35),(436,"impact",.9),(437,"rumble",.8),(462,"rumble",.7),(442,"creak",.4),(451,"clunk",.4),(457,"clunk",.4),(466,"clunk",.4),(475,"clunk",.4),(484,"clunk",.4),(494,"rumble",.5),(502,"creak",.6),(513,"impact",1.0),(514,"braam",.5),(530,"heartbeat:1.4",.7),(546,"riser",.7),(575,"impact",.9),(577,"cymbal",.6),(596,"splash",.7),(618,"splash",.5),(640,"shimmer",.5),(666,"impact",.55),(700,"splash",.25),(812,"splash",.4),(838,"shimmer",.6),(846,"splash",.3),(866,"splash",.3)]
    cues+=[(268+6*i,"tick",.25) for i in range(8)]+[(352+4*i,"tick",.3) for i in range(5)]
    def ad(b,x,t,g):
        x=np.asarray(x,float); s=int(t*SR); x=x[:n-s]; b[s:s+len(x)]+=x*g
    ck=lambda k:sound.LIB[k.split(":")[0]](*[float(v) for v in k.split(":")[1:]])
    for i,k,g in cues: ad(fx,ck(k),f(i),g/ (np.max(np.abs(ck(k)))+1e-9))
    for a,b,k,g in [(0,80,"amb_night",.5),(80,182,"amb_wind",1.3),(182,350,"amb_birds",.7),(350,490,"amb_night",.5),(575,900,"amb_birds",.6)]: x=np.asarray(ck(f"{k}:{f(b-a):.2f}"),float); ad(amb,x/(np.sqrt(np.mean(x**2))+1e-9),f(a),g)
    m=mus*.10+fx*.55+amb*.018; r=int(.6*SR); e=int(30*SR); m=m[:e]; m[-r:]*=np.linspace(1,0,r)
    from scipy.io import wavfile; wavfile.write(FR+"mix.wav",SR,(m/np.max(np.abs(m))*.9*32767).astype(np.int16)); return FR+"mix.wav"
if __name__=="__main__":
    out=sys.argv[1]
    with ProcessPoolExecutor(4) as X: au=X.submit(audio); ps=list(X.map(part,range(4))); au=au.result()
    open(FR+"l.txt","w").write("".join(f"file '{p}'\n" for p in ps))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",FR+"l.txt","-i",au,"-c:v","copy","-af","loudnorm=I=-14:TP=-1.2:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-t","30","-movflags","+faststart",out],check=True)
