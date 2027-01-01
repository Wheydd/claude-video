# DUBLAGEM dos filmes do palco: python3 dubla.py NOME [velocidade] -> audio/metodo/NOME.mp3 (voz pronta) + palco/NOME_voz.js (legenda por palavra e ritmo)
# A animação não é refeita: RIT leva cada momento falado do filme mudo ao instante em que Paulo fala. Pausa de ação que o filme pede vira silêncio na voz.
import sys,re,json,subprocess,difflib,unicodedata,os,numpy as np
from scipy.optimize import lsq_linear
A=os.path.dirname(os.path.abspath(__file__)); n=sys.argv[1]; vel=float(sys.argv[2]) if len(sys.argv)>2 else 1.; SR=44100; V=A+"/audio/metodo/"
js=open(f"{A}/palco/{n}_p.js").read(); bl=js[js.index("const SEG = "):js.index("\nfilme({")]; SEG=[(float(a),float(b),s) for a,b,s in re.findall(r'\[([\d.]+), ([\d.]+), "([^"]+)"\]',bl)]; N=int(re.search(r"\bN = (\d+)",js).group(1))
raw=subprocess.run(["ffmpeg","-v","error","-i",V+n+"_raw.mp3","-ac","1","-ar",str(SR)]+(["-af",f"atempo={vel}"] if vel!=1 else [])+["-f","f32le","-"],capture_output=True,check=True).stdout; v=np.frombuffer(raw,"f4")
W=[(w,float(t)/vel) for w,t in re.findall(r"(\S+)\[([\d.]+)\]",open(V+n+"_tempos.txt").read())]
NUM={"7":"sete","1":"um","2":"duas","3":"tres","4":"quatro","6":"seis","250":"duzentasecinquenta","42":"quarentaedois","180":"centoeoitenta","14":"catorze","18":"dezoito","100":"cem","800":"oitocentos","5":"cinco","10":"dez","500":"quinhentos","1500":"milequinhentos"}
def nz(s): s="".join(c for c in unicodedata.normalize("NFD",s.lower()) if c.isalnum() and ord(c)<128); return NUM.get(s,s)
k=441; e=np.sqrt(np.convolve(v[:len(v)//k*k].reshape(-1,k).__pow__(2).mean(1),np.ones(3)/3,"same"))+1e-7; d=20*np.log10(e); som=d>np.percentile(d,80)-26
def acha(t): # se cai no silêncio, vai até o começo da fala
    i=int(t*100)
    for j in range(i,min(i+70,len(som)-4)):
        if som[j:j+4].all(): return max(t,j/100-.02)
    return t
# letras da fala com tempo; letras da legenda por pedaço
F="";Ft=[]
for i,(w,t) in enumerate(W):
    z=nz(w); t2=min(W[i+1][1] if i+1<len(W) else t+.4,t+.12*max(2,len(z)))
    for q,c in enumerate(z): F+=c; Ft.append(t if q==0 else t+(t2-t)*q/len(z))
P=[(i,x) for i,(a,b,s) in enumerate(SEG) for x in s.split(" ")]; L="";Li=[]
for i,(_,x) in enumerate(P):
    for y in x.split("_"):
        for c in nz(y): L+=c; Li.append(i)
T=[[] for _ in P]
for m in difflib.SequenceMatcher(None,L,F,autojunk=False).get_matching_blocks():
    for q in range(m.size): T[Li[m.a+q]].append((m.a+q-Li.index(Li[m.a+q]),Ft[m.b+q]))
ini=[min(x)[1] if x else None for x in T]; print("sem par:",[P[i][1] for i,x in enumerate(T) if len(x)<2])
for i,x in enumerate(ini):
    if x is None: ini[i]=(ini[i-1]+next(y for y in ini[i+1:] if y))/2
ini=[acha(x) for x in ini]; ini[0]=.0
for i in range(1,len(ini)): ini[i]=max(ini[i],ini[i-1]+.12)
fimv=(len(som)-np.argmax(som[::-1]))/100
def fim_fala(t): # último som antes do instante t
    i=int(t*100)-3
    while i>0 and not som[i]: i-=1
    return i/100
prim=[next(i for i,(s,_) in enumerate(P) if s==q) for q in range(len(SEG))]; pausas=[]
for q in range(1,len(SEG)): # começo de frase = fim do maior silêncio em volta (o transcritor às vezes marca cedo ou tarde)
    i=prim[q]; a=int((ini[i-1]+.12)*100); b=int(((ini[i+1] if i+1<len(ini) and prim[min(q+1,len(SEG)-1)]!=i+1 else ini[i]+.3)-.02)*100); best=(0,0); j=a
    while j<min(b,len(som)):
        if som[j]: j+=1; continue
        z=j
        while z<len(som) and not som[z]: z+=1
        if z<=b+5 and z-j>best[0]: best=(z-j,z)
        j=z
    if best[0]>=10: ini[i]=best[1]/100-.02
for y in os.environ.get("FIXA","").split(): # FIXA="palavra:segundos" = começo certo (na voz já acelerada) quando a busca de silêncio erra
    w_,t_=y.split(":"); i=next(i for i,(_,x) in enumerate(P) if nz(x.split("_")[0])==w_); ini[i]=float(t_)
for y in os.environ.get("FIXQ","").split(): q_,t_=y.split(":"); ini[prim[int(q_)]]=float(t_) # FIXQ="12:21.35" = começo certo da frase número 12 de SEG (contando de 0)
EXTRA=dict((k_,float(p)) for k_,p in (x.split(":") for x in sys.argv[3:])) # "palavra:segundos" = respiro antes da frase que começa com a palavra
for q in range(1,len(SEG)):
    gv=SEG[q][0]-SEG[q-1][1]; t=ini[prim[q]]; f_=fim_fala(t); p=gv-(t-f_)-.2
    x=SEG[q][2].replace('*','').split('_')[0].split(' ')[0]+str(q)
    if x in EXTRA or str(q) in EXTRA: pausas.append((f_+(t-f_)*.6,EXTRA.get(str(q),0)))
    elif gv>=.6 and p>.15: pausas.append((f_+(t-f_)*.6,min(p,1.4)))
o=[];a=0
for t,p in pausas: i=int(t*SR); z=v[a:i].copy(); z[-200:]*=np.linspace(1,0,200); o+=[z,np.zeros(int(p*SR),"f4")]; a=i
o=np.concatenate(o+[v[a:int((fimv+.12)*SR)]]); add=lambda t:t+sum(p for x,p in pausas if x<=t); ini=[add(x) for x in ini]; fimv=add(fimv); NN=round((fimv+.34)*30)
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5","-ar",str(SR),"-b:a","192k",V+n+".mp3"],input=o.astype("f4").tobytes(),check=True)
CAP=[[round(ini[i],3),round(min(ini[i+1] if i+1<len(P) else NN/30,ini[i]+1.6),3),x.replace("_"," ").replace("*",""),int("*" in x)] for i,(_,x) in enumerate(P)]
# ritmo: nós = começo de cada frase; inclinação entre .72 e 1.4, suave
K=np.array([0]+[s[0] for s in SEG[1:]]+[N/30]); Y=np.array([0]+[ini[prim[q]] for q in range(1,len(SEG))]+[NN/30]); dk=np.diff(K); m=len(dk); R=[];Z=[]
for i in range(m): r=np.zeros(m); r[:i+1]=dk[:i+1]; w=60 if i==m-1 else 4; R.append(r*w); Z.append(Y[i+1]*w)
for i in range(m-1): r=np.zeros(m); r[i]=-.35; r[i+1]=.35; R.append(r); Z.append(0)
r=lsq_linear(np.array(R),np.array(Z),(float(os.environ.get("RMIN",".70")),1.42)).x; M=np.concatenate([[0],np.cumsum(r*dk)]); M*=NN/30/M[-1]
at=M-Y; print(n,"filme",N/30,"-> voz",NN/30,"pausas",[(round(t,1),round(p,2)) for t,p in pausas]); print("atraso da cena (s): pior",round(np.abs(at).max(),2)," acima de .2:",[(SEG[i][2] if i<len(SEG) else "fim",round(at[i],2)) for i in range(m) if abs(at[i])>.2]); print("ritmo",round(r.min(),2),round(r.max(),2))
RIT=[[round(float(a)*30,2),round(float(b)*30,2)] for a,b in zip(K,M)]
open(f"{A}/palco/{n}_voz.js","w").write("// feito por filmes/dubla.py: não editar à mão\nexport const VOZ = "+json.dumps({"N":NN,"RIT":RIT,"CAP":CAP},ensure_ascii=False)+";\n")
json.dump({"N":NN,"RIT":RIT},open(V+n+"_ritmo.json","w"))
