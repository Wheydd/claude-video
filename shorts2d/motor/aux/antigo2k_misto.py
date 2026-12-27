# gera filmes/metodo/{torre2k,mona2k,voo2k}_misto.js (e as partes <n>_m_x.js) com a natureza de cine_misto.js
import re
f='/home/user/claude-video/shorts2d/filmes/'
def sub1(s,a,b,todas=0): assert a in s,a[:80]; return s.replace(a,b) if todas else s.replace(a,b,1)
def ida(n,arq,muda=()):
    pre=n[:-2]; s=open(f+n+'/'+arq+'.js').read()
    s=s.replace('"../metodo/','"./').replace('"./cine.js"','"./cine_misto.js"').replace('"../natal/cine.js"','"./cine_misto.js"').replace('"./mundo.js"','"../natal/mundo.js"')
    s=re.sub(r'(["`])\./'+pre+r'_(\w+|\$\{m\})\.js', r'\1./'+n+r'_m_\2.js', s)
    for a,b in muda: s=sub1(s,a,b)
    d=n+'_misto' if arq=='filme' else n+'_m_'+arq.split('_')[1]
    open(f+'metodo/'+d+'.js','w').write(f'// GERADO por motor/aux/antigo2k_misto.py (não editar à mão). Original: {n}/{arq}.js\n'+s)
MARCA=('reset(); g.drawImage(vg, 0, 0); }\nwindow','reset(); g.drawImage(vg, 0, 0); marca(g); }\nwindow')
# ---------- Torre ----------
t=open(f+'torre2k/torre_a.js').read(); i=t.index('  C.sky(g, "dusk", hz + 60); if (n) {'); j=t.index('\n',i); ceuA=t[i:j]
i=t.index('  const sun = P(V, -.29, 15.5, far); glow'); j=t.index('\n',i); solA=t[i:j]
i=t.index('  g.save(); g.globalAlpha = 1 - .72 * n; const CL'); j=t.index('  // cidade em duas camadas'); nuvA=t[i:j]
i=t.index('  const G = P(V, 0, 0, 26)[1];'); j=t.index('  const seg = (a, b, w, col)'); chA=t[i:j]
i=t.index('  const tree = ([p, sd]) =>'); j=t.index('\n',i); arvA=t[i:j]
ida('torre2k','torre_a',[(ceuA,'  const MR = C.pracaReal(g, V, f);'),(solA,'  const sun = P(V, -.29, 15.5, far); glow(g, sun[0], sun[1], 700, "#ffd08a", .45 * (1 - n));'),(nuvA,''),(chA,'  const G = P(V, 0, 0, 26)[1]; C.pisoReal(g, MR, f);\n'),
  (arvA,'  const tree = ([p, sd]) => { g.save(); g.translate(p[0], p[1]); g.scale(p[3] / 100, p[3] / 100); dot(g, 0, 2, 60, "rgba(30,12,50,.3)", 10); g.restore(); C.arv(g, f, p[0], p[1], p[3] * 2.3, sd); };')])
for a in 'bcdn': ida('torre2k','torre_'+a)
ida('torre2k','filme',[MARCA,('import { varre }','import { marca } from "./kit.js"; import { varre }')])
# ---------- Mona ----------
for a in ['mona_a','mona_b','mona_c']: ida('mona2k',a)
ida('mona2k','mona_kit',[('ladrao: { coat','ladrao: { pronto: 1, coat')])  # o avental branco é o disfarce: fica igual em todas as cenas
ida('mona2k','filme',[('reset(); g.drawImage(vg, 0, 0); }','reset(); g.drawImage(vg, 0, 0); marca(g); }'),('import * as C from','import { marca } from "./kit.js"; import * as C from')])
# ---------- avião ----------
v=open(f+'voo2k/voo_a.js').read(); i=v.index('const nuvem = (k, t) =>'); j=v.index('const poeNuvem'); ida('voo2k','voo_a',[(v[i:j],'const nuvem = (k, t) => C.nuvemFoto(k, TINTA[t]);\n')])
b=open(f+'voo2k/voo_b.js').read(); i=b.index('const puffSpr = '); j=b.index('\n',i); ida('voo2k','voo_b',[(b[i:j],'const puffSpr = (sd, a, b, c) => C.tufoFoto(sd, a, b, c);')]); ida('voo2k','voo_kit')
ida('voo2k','voo_n',[('import * as V from "../natal/vida.js"; import * as O from "../oriente/ori.js";','import { V, O } from "./antigo_misto.js";')])
c=open(f+'voo2k/voo_c.js').read(); i=c.index('const pine = '); j=c.index('const forest = '); a='g.fillStyle = grad(g, 1080, 1700, [[0, "rgba(207,154,96,0)"], [.25, "#c98f58"], [1, "#7d4f3a"]]); g.fillRect(-900, 1080, 2900, 2400);'; b='{ fill: grad(g, 1200, 1900, [[0, "#1a3140"], [.4, "#10202e"], [1, "#13273a"]]), w: 0 });'
ida('voo2k','voo_c',[(c[i:j],'const pine = C.pinheiro;\n'),(a,a+' C.grao(g, -900, 1000, 2900, 1200, "trilha", .4);'),(b,b+' C.grao(g, -900, 1205, 2900, 1200, "grama", .9);')])
ida('voo2k','filme')
