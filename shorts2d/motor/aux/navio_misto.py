# gera filmes/metodo/navio_misto.js a partir de navio.js: mesma ação, mar/céu/mata realistas, roupas novas
b='/home/user/claude-video/shorts2d/filmes/metodo/'; s=open(b+'navio.js').read()
def r(a,c,n=1):
    global s
    assert a in s,a[:70]; s=s.replace(a,c,n)
s='// navio_misto.js GERADO por motor/aux/navio_misto.py (não editar à mão). Original: navio.js\n'+s
r('import * as D from "./gl3.js"','import * as D from "./gl4.js"')
r('import * as R from "./trem3.js"','import { R, NT, cenaN, veste, banho } from "./misto_kit.js"')
i=s.index('const cena = (g, M, F, c, P'); j=s.index('\n',i)
s=s[:i]+'const cena = (g, M, F, c, P, o = {}) => cenaN(g, M, F, P, { hora: c === CEUS.dia ? "dia" : c === CEUS.noite ? "noite" : c === CEUS.tarde ? "tarde" : "aurora", sol: c.sol, cs: c.mar, L2: c === CEUS.noite ? undefined : { solf: .70, amb: .24 }, ...o });'+s[j:]
r('PA.fileiras(P, -40, 40, -20, -44, { cs: ["#2a5a2a", "#7ac04a", "#f0f08a"] });',''); r('PA.flores(P, -6, 6, -5, -1.2, 160, { seed: 21 });','')
r('// ================= 1a/1b','MR.forEach((m, i) => { MR[i] = veste(m, "cetim", ["#8c98bc", "#dfe6f6", "#ffffff", "#ffffff"]); }); Object.assign(CAP, veste({ ...CAP }, "veludo", ["#101c40", "#24386c", "#4a68ac", "#a8c4ff"], { ouro: 1 }));\n// ================= 1a/1b')
r('const Z = "zoom"','for (const c of CENAS) c[2] = banho(c[2], .3);\nconst Z = "zoom"')
r('[12, -15, 1.2, 1]], { y: 0 })','[12, -15, 1.2, 1]], { y: 0, mata: 1 })')
open(b+'navio_misto.js','w').write(s)
