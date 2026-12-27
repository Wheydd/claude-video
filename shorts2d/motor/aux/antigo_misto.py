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
# ---------- Natal ----------
def natal(n, linhas, extra=()):
    o=open(f+'natal/'+n+'.js').read().split('\n')
    for i in linhas:
        a=o[i-1]; o[i-1]=re.sub(r'g\.fillStyle = grad\(g, ([^,]+), ([^,]+), (\[\[.*?\]\])\); g\.fillRect\([^;]*\);', lambda m: f'ceuP(g, typeof F === "undefined" ? 0 : F, {m[1]}, {m[2]}, {m[3]});', a, count=1); assert a!=o[i-1],(n,i)
    s='\n'.join(o); s,k=re.subn(r'M\.face\(g, \[\[[^;]*?\]\], grad\(g, hz, 1920, (\[\[.*?\]\])\), 0\)', r'pisoP(g, M, typeof F === "undefined" ? 0 : F, \1)', s); print(n,'pisos',k)
    for a,c in extra: assert a in s,(n,a); s=s.replace(a,c)
    open(f+'natal/_tmp.js','w').write(s)
    import os; s=re.sub(r'\n([^\n]*V\.hub\()', r'\n/*H*/\1', s); open(f+'natal/_tmp.js','w').write(s); gera('natal','_tmp',hub='/*H*/')
    t=open(f+'metodo/_tmp_misto.js').read().replace('_tmp',n).replace('banho }','banho, cena, ceuP, pisoP, arvM, pinhR }',1); t=re.sub(r'import \{ cena \} from "[^"]*kit3d.js";','',t); open(f+'metodo/'+n+'_misto.js','w').write(t); os.remove(f+'metodo/_tmp_misto.js'); os.remove(f+'natal/_tmp.js')
natal('noel',[42,65,69,93],[('K.pinheiro(g, p[0], p[1], p[3] * (3.4 + hs(i) * 2) / 600, F, { enfeite: 0, est: 0 })','pinhR(g, p[0], p[1], p[3] * (3.4 + hs(i) * 2) / 600, F, i)')])
natal('selva',[15,53,70],[('tronco(g, h || 11, l, s)','arvM(g, F, h || 11, l, s)')])
natal('espaco',[35]); e=f+'metodo/espaco_misto.js'; t=open(e).read().replace('K.globo(','globoR(').replace('K.lua(','luaR(').replace('\nimport ','\nimport { globoR, luaR } from "./terra_misto.js"; import ',1); open(e,'w').write(t)
