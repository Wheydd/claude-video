# montagem muda de um filme: python3 filme_pos.py mona|voo saida.mp4 | mona|voo --quadros 0,50 saida.jpg   (legenda + cor + brilho + grão; SEM faixa de áudio)
import sys, os, subprocess
import torre_pos2 as T
from concurrent.futures import ProcessPoolExecutor
FILMES={
"mona":dict(cap=[(-14,86,"Milhares foram ao/Louvre ver *NADA.*"),(94,172,"Porque alguém levou/a *Mona Lisa.*"),(192,322,"Paris, 1911. Ele já/*tinha trabalhado* ali."),(336,470,"Tirou da moldura/e escondeu *na roupa.*"),
 (492,652,"Mas a saída/estava *trancada…*"),(666,770,"…e um funcionário/*ajudou* ele a sair!"),(792,894,"Só notaram/*no dia seguinte.*"),(906,974,"A polícia falou/com o *ladrão.*"),(980,1040,"E foi *embora.*"),
 (1062,1190,"Ela passou *2 anos*/num baú."),(1210,1262,"Ele tentou *vender.*"),(1266,1312,"Foi *preso.*"),(1332,1396,"Ele queria *esconder*/o quadro…"),(1402,1492,"…e fez dele o *mais*/*famoso* do mundo.")],
 act=[(0,(1.03,1.0,.97),(12,3,16),1.05),(180,(.96,.99,1.06),(4,6,28),1.0),(480,(1.0,1.0,1.0),(8,6,20),1.03),(780,(1.03,1.0,.96),(14,4,12),1.05),(1050,(1.04,1.0,.94),(16,6,10),1.05),(1320,(1.03,1.0,.97),(12,3,16),1.06)]),
"voo":dict(cap=[(-14,86,"Este homem pulou com/*200 mil dólares…*"),(94,172,"…e *nunca* foi/encontrado."),(192,322,"1971. Um passageiro/*comum.*"),(340,470,"O bilhete dizia:/*“tenho uma bomba”.*"),(492,622,"Ele pediu dinheiro/e *paraquedas.*"),
 (640,698,"Soltou os/*passageiros…*"),(704,772,"…e mandou/*decolar de novo.*"),(794,872,"No meio da noite…"),(916,982,"…ele *saltou.*"),(1000,1050,"Nenhum corpo."),(1054,1102,"Nenhum *rastro.*"),(1122,1186,"9 anos depois,/um menino achou"),(1190,1282,"*5.800 dólares.*"),
 (1300,1338,"O resto?"),(1342,1402,"*Sumiu* com ele."),(1420,1456,"Ele morreu…"),(1460,1496,"…ou *escapou?*")],
 act=[(0,(.96,.99,1.06),(2,8,28),1.0),(180,(1.05,1.0,.94),(16,6,10),1.06),(480,(1.02,1.0,.98),(12,4,18),1.04),(630,(.97,.99,1.05),(4,6,26),1.02),(990,(.96,1.01,1.0),(2,10,18),.96),(1110,(1.05,1.0,.93),(18,8,8),1.07),(1290,(1.03,1.0,.95),(14,6,12),1.0),(1410,(1.0,1.0,1.01),(8,6,22),1.03)])}
def usa(n):
    f=FILMES[n]; T.B=os.path.expanduser(f"~/canal/web3/f_{n}/"); T.CAP=f["cap"]; T.ACT=f["act"]; T.SOFT={}; T.CYS=f.get("cys",{}); T.N=1500
def parte(a): usa(a[0]); return T.part(a[1])
if __name__=="__main__":
    n=sys.argv[1]; usa(n)
    if sys.argv[2]=="--quadros":
        from PIL import Image
        q=[int(x) for x in sys.argv[3].split(",")]; c=min(8,len(q)); s=Image.new("RGB",(c*250,-(-len(q)//c)*442))
        for j,i in enumerate(q): s.paste(T.comp(i).resize((246,438)),(j%c*250,j//c*442))
        s.save(sys.argv[4],quality=90); sys.exit()
    with ProcessPoolExecutor(4) as X: ps=list(X.map(parte,[(n,k) for k in range(4)]))
    open(T.B+"l.txt","w").write("".join(f"file '{p}'\n" for p in ps))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",T.B+"l.txt","-an","-c:v","copy","-movflags","+faststart",sys.argv[3-1]],check=True)
