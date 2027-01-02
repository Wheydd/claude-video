# gera lago_misto.js, planador_misto.js, coroa_misto.js (mesma ação; base3_misto.js no lugar de base3.js)
import re,sys
b='/home/user/claude-video/shorts2d/filmes/metodo/'
def gera(n, roupas='', extra=()):
    s=open(b+n+'.js').read(); s=f'// {n}_misto.js GERADO por motor/aux/base_misto.py (não editar à mão). Original: {n}.js\n'+s
    for a,c in [('from "./gl3.js"','from "./gl4.js"'),('import * as B from "./base3.js"','import * as B from "./base3_misto.js"; import { R, V, banho, atorV, foto } from "./misto_kit.js"'),('import * as V from "../natal/vida.js"; ',''),('import * as R from "./trem3.js"; ',''),*extra]:
        assert a in s,(n,a); s=s.replace(a,c)
    s=re.sub(r'\bactor([,} ][^\n]*?\} = C\b)',r'actor: actor0\1',s,count=1)
    if 'actor: actor0' in s: s=s.replace('\n// ----------','\nconst actor = atorV(actor0);\n// ----------',1)
    s=re.sub(r'D\.malha\(g, M, (\w+),', r'D.malha(g, M, foto(\1, 0),', s)
    s=re.sub(r'\n(const CENAS = )', lambda m:'\n'+roupas+m.group(1), s, count=1); s=re.sub(r'\n(T\.hub\()', r'\nfor (const c of CENAS) c[2] = banho(c[2], .3);\n\1', s, count=1)
    open(b+n+'_misto.js','w').write(s)
gera('lago', extra=[('L3.margem(','B.margem(L3)(')])
j=open(b+'planador3.js').read(); assert 'import * as R from "./trem3.js"' in j; open(b+'planador3_misto.js','w').write('// GERADO por motor/aux/base_misto.py\n'+j.replace('import * as R from "./trem3.js"','import { R } from "./misto_kit.js"'))
gera('planador',extra=[('./planador3.js','./planador3_misto.js')])
gera('coroa')
k=open(b+'sabao3.js').read(); assert 'import * as R from "./trem3.js"' in k; open(b+'sabao3_misto.js','w').write('// GERADO por motor/aux/base_misto.py\n'+k.replace('import * as R from "./trem3.js"','import { R } from "./misto_kit.js"').replace(' PA.flores(P, -70, 70, -3.4, -6.6, 420, { seed: 4 });',''))
gera('sabao',extra=[('...S.rua([], {}).map(','...foto(S.rua([], {}), 0).map('),('./sabao3.js','./sabao3_misto.js'),('(f / 48) ** 1.25','Math.max(0, f / 48) ** 1.25')])
