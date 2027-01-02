# gera filmes/metodo/<n>_misto*.js dos filmes do kit3d (tunel3, senna3) com a natureza de antigo3_misto.js
import re
def sub1(s,a,b): assert a in s,a; return s.replace(a,b)
f='/home/user/claude-video/shorts2d/filmes/'
for n,ks in [('tunel3',['tunel3_kit','tunel3_a','tunel3_b']),('senna3',['senna3_kit','senna3_a','senna3_b'])]:
    for k in ks+[n]:
        s=open(f+k+'.js').read(); s=s.replace('import * as C from "./cine.js"','import { CA as C } from "./antigo3_misto.js"',1).replace('import * as T3 from "./kit3d.js"','import { T3 } from "./antigo3_misto.js"')
        for q in ks: s=re.sub(r'(["`])\./'+q+r'\.js', r'\1./'+q.replace(n,n+'_m')+'.js', s)
        s=s.replace(f'./{n}_${{m}}.js',f'./{n}_m_${{m}}.js').replace('"./kit3d.js"','"../natal/kit3d.js"').replace('"./tunel_kit.js"','"./tunel_kit_m.js"').replace('"./senna_kit.js"','"./senna_kit_m.js"').replace('./ArchivoBlack.ttf','./ArchivoBlack.ttf')
        if k=='senna3_kit': s=sub1(s,'dot(g, p[0], p[1] - r * .9, r + 5, BK, r * 1.15 + 5); dot(g, p[0], p[1] - r * .9, r, c ? "#27474c" : "#3f6a55", r * 1.15);','arv(g, F, p[0], p[1] + 4, r * 3.1, i);'); s=s.replace('import { T3 }','import { T3, arv, anda }'); s=sub1(s,'const G0 = c ?','anda(d); const G0 = c ?')
        if k=='senna3_b':
            s=sub1(s,'dot(g, p[0], p[1] + r * .3, r + 5, BK, r * .7 + 5); dot(g, p[0], p[1] + r * .3, r, i % 2 ? "#7a4f86" : "#8f5a88", r * .7);','for (let j = 0; j < 4; j++) arv(g, F, p[0] + (j - 1.5) * r * .8, p[1] + r * .22, r * (1.15 + .5 * Math.sin(i * 5 + j * 2)), i * 4 + j);')
            s=sub1(s,'"#8a6a94", "#55446e", 9)','"#8b8790", "#57545f", 9)').replace('chao: "#8a5a7c"','chao: "#6f8f58"').replace('import { T3 }','import { T3, arv }')
            i=s.index('dot(g, p[0], p[1] - k * 1.5, k * .72 + 5'); a=s.rindex('line(g, [[p[0], p[1]], [p[0], p[1] - k * 1.0]], 20)',0,i); b=s.index('});',i); s=s[:a]+'arv(g, F, p[0], p[1], k * 3, i); '+s[b:]
        if k=='tunel3_kit': s=sub1(s,'chao: "#574577", nuvem: "#f29a92"','chao: "#6f8a58"')
        if k==n: s=sub1(s,'reset(); vin(g); }','reset(); vin(g); marca(g); }'); s='import { marca } from "./kit.js"; '+s
        d=n+'_misto' if k==n else k.replace(n,n+'_m')
        open(f+'metodo/'+d+'.js','w').write(f'// GERADO por motor/aux/antigo3_misto.py (não editar à mão). Original: {k}.js\n'+s)
for k in ['tunel_kit','senna_kit']:
    s=open(f+k+'.js').read().replace('"./cine.js"','"../natal/cine.js"').replace('"./tunel_kit.js"','"./tunel_kit_m.js"')
    open(f+'metodo/'+k+'_m.js','w').write(f'// GERADO por motor/aux/antigo3_misto.py (não editar à mão). Original: {k}.js\n'+s)
