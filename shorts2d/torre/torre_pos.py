# montagem do filme da torre: legenda narrativa + fusões + som. uso: python3 torre_pos.py saida.mp4 | --quadros 0,50 saida.jpg
import sys, os, subprocess
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B=os.path.expanduser("~/canal/web3/torre/"); N=1440; W,H=1080,1920; CY=1335
FT=ImageFont.truetype(os.path.expanduser("~/canal/fonts/ArchivoBlack-Regular.ttf"),76); GOLD=(255,206,84); WH=(255,255,255)
# (ini, fim, texto; / quebra linha; *dourado*)
CAP=[(-14,90,"Este homem *vendeu*/a Torre Eiffel."),(100,165,"E ela *nem era dele.*"),(172,236,"Paris, 1925. Manter a torre/custava uma *fortuna.*"),(240,298,"E ele teve uma/ideia *absurda.*"),
(304,387,"*Falsificou* papéis/do governo…"),(394,452,"…e reuniu os maiores/sucateiros da cidade."),(456,518,"“A torre vai virar *sucata.*/É segredo.”"),(532,634,"Um deles *acreditou.*"),
(644,694,"Ele *pagou* pela torre…"),(700,757,"…e ainda pagou *propina!*"),(766,847,"O golpista *sumiu*/com o dinheiro."),(858,918,"E a vítima? Sentiu/tanta *vergonha…*"),(923,982,"…que *nunca* foi/à polícia."),
(992,1042,"Então ele *voltou…*"),(1048,1093,"…e tentou vender/a torre *DE NOVO.*"),(1100,1167,"Só que alguém/*avisou a polícia.*"),(1175,1222,"Anos depois, foi preso/por dinheiro *falso.*"),(1226,1262,"Destino: *Alcatraz.*"),
(1269,1366,"E na certidão de óbito,/a *profissão* dele:"),(1378,1434,"E você? *Compraria?*")]
CYS={240:1462,394:1500,456:1500}   # legenda fora do lugar padrão, por quadro inicial
CUTS=[96,168,300,390,520,640,760,850,985,1095,1170,1265,1370]; SOFT={168:10,850:12,985:10,1170:12,1265:12,1370:12}   # fusões suaves nas mudanças de tempo/lugar
def layout(t):
    out=[]; on=False
    for ln in t.split("/"):
        L=[]
        for w in ln.split(" "):
            s=w.startswith("*"); on=on or s; col=GOLD if on else WH
            if w.endswith("*"): on=False
            L.append((w.replace("*",""),col))
        out.append(L)
    return out
IM={}
def word(w,c):
    if (w,c) not in IM:
        b=FT.getbbox(w,stroke_width=11); im=Image.new("RGBA",(b[2]-b[0]+48,130)); p=(24-b[0],14)
        ImageDraw.Draw(im).text((p[0],p[1]+7),w,font=FT,fill=(12,8,20,170),stroke_width=11,stroke_fill=(12,8,20,170)); im=im.filter(ImageFilter.GaussianBlur(6))
        ImageDraw.Draw(im).text(p,w,font=FT,fill=c+(255,),stroke_width=9,stroke_fill=(16,11,22,255)); IM[(w,c)]=im
    return IM[(w,c)]
e=lambda t:(lambda t:1-(1-t)**3)(max(0,min(1,t)))
def fr(i): return Image.open(f"{B}frames/f{i:05d}.jpg").convert("RGB")
def comp(i):
    a=fr(i)
    for c,n in SOFT.items():
        if c<=i<c+n: k=(i-c+1)/(n+1); a=Image.blend(fr(c-1),a,k*k*(3-2*k))
    a=a.convert("RGBA")
    for s,z,t in CAP:
        if not s<=i<z: continue
        L=layout(t); nw=sum(map(len,L)); step=min(3.2,(z-s)*.32/nw); out=min(1,(z-i)/5); q=0
        lay=Image.new("RGBA",(W+500,340)); sp=22
        wid=[sum(FT.getlength(w) for w,_ in l)+sp*(len(l)-1) for l in L]; sc=min(1,970/max(wid))
        for r,l in enumerate(L):
            x=(W+500)/2-wid[r]/2; y=170-len(L)*48+r*96
            for w,c in l:
                k=e((i-s-q*step+1)/7); im=word(w,c)
                if k>0:
                    if k<1: im=im.copy(); im.putalpha(im.getchannel("A").point(lambda v:int(v*k)))
                    lay.alpha_composite(im,(int(x-24),max(0,int(y-14+(1-k)*16))))
                x+=FT.getlength(w)+sp; q+=1
        if sc<1: lay=lay.resize((int(lay.width*sc),int(lay.height*sc)),Image.LANCZOS)
        if out<1: lay.putalpha(lay.getchannel("A").point(lambda v:int(v*out)))
        cx=lay.width//2-W//2; lay=lay.crop((cx,0,cx+W,lay.height)); a.alpha_composite(lay,(0,CYS.get(s,CY)-lay.height//2))
    return a.convert("RGB")
def part(k,P=4):
    a,b=N*k//P,N*(k+1)//P; o=f"{B}p{k}.mp4"; p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","18","-preset","fast","-threads","1","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(comp(i).tobytes())
    p.stdin.close(); assert p.wait()==0; return o
if __name__=="__main__":
    if sys.argv[1]=="--quadros":
        q=[int(x) for x in sys.argv[2].split(",")]; c=min(6,len(q)); s=Image.new("RGB",(c*330,-(-len(q)//c)*586))
        for j,i in enumerate(q): s.paste(comp(i).resize((326,580)),(j%c*330,j//c*586))
        s.save(sys.argv[3],quality=90); sys.exit()
    with ProcessPoolExecutor(4) as X: ps=list(X.map(part,range(4)))
    open(B+"l.txt","w").write("".join(f"file '{p}'\n" for p in ps))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",B+"l.txt","-i",B+"mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","volume=1dB,alimiter=limit=0.86:level=false","-ar","48000","-c:a","aac","-b:a","192k","-t","48","-movflags","+faststart",sys.argv[1]],check=True)
