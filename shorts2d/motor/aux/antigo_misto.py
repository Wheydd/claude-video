# gera filmes/metodo/<n>_misto.js dos filmes antigos 2.5D: mesma ação, natureza de antigo_misto.js, roupas do alfaiate
import re
f='/home/user/claude-video/shorts2d/filmes/'
def gera(p, n, extra=(), hub='T.hub('):
    s=open(f+p+'/'+n+'.js').read(); s=f'// {n}_misto.js GERADO por motor/aux/antigo_misto.py (não editar à mão). Original: {p}/{n}.js\n'+s
    s=re.sub(r'from "\./([\w]+\.js)"', lambda m: f'from "../{p}/{m[1]}"' if p!='metodo' else m[0], s)
    nomes=[]
    for x,arq in [('O','oriente/ori'),('PC','oriente/pecas'),('P','oriente/pecas'),('G','guerra/kit'),('AB','oriente/ambiente'),('V','natal/vida')]:
        a=f'import * as {x} from "../{arq}.js"; '
        if a in s: s=s.replace(a,''); nomes.append('PC as P' if x=='P' else x)
    s=re.sub(r'(\nimport )', lambda m:'\nimport { '+', '.join(nomes+['banho'])+' } from "./antigo_misto.js"; import ', s, count=1)
    for a,c in extra: assert a in s,(n,a); s=s.replace(a,c)
    assert '\n'+hub in s,(n,'hub'); s=s.replace('\n'+hub, '\nfor (const c of CENAS) c[2] = banho(c[2], .3);\n'+hub, 1)
    open(f+'metodo/'+n+'_misto.js','w').write(s)
gera('metodo','fogo')
for p,n in [('guerra','inflaveis'),('oriente','navios'),('oriente','dragoes')]: gera(p,n,hub='V.hub(')
gera('oriente','leque',hub='V.hub(')
gera('metodo','corda')
gera('guerra','cesar',hub='V.hub(',extra=[('banho }','banho, piso }'),('fx(.5, areia)','piso(g, M, F, L(.5), areia)'),('r * .3]), areia2, 0)','r * .3]), "rgba(0,0,0,0)", 0)')])
