# gera filmes/metodo/mina_mista.js a partir de mina.js: mesma ação, natureza realista, roupas novas
import re,sys
b='/home/user/claude-video/shorts2d/filmes/metodo/'; s=open(b+'mina.js').read()
s=s.replace('// mina.js:','// mina_mista.js (gerado por motor/aux/mina_mista.py; não editar à mão): mina na MISTURA aprovada. Original:',1)
s=s.replace('import * as Q from "./minak.js";','import { Q, VEST, banho } from "./mina_mista_kit.js";',1)
s=s.replace('{ G1, G2, COMP, DONO, MIN, OURO, PRATA, MAD, grao } = Q','{ OURO, PRATA, MAD, grao } = Q, { G1, G2, COMP, DONO, MIN } = VEST',1)
s=s.replace('CENAS.push([N, N + 1, CAPA]);','CENAS.push([N, N + 1, CAPA]); for (const c of CENAS) if (![63, 1596].includes(c[0])) c[2] = banho(c[2], [125, 392, 616, 746, 885, 939, 992, 1070, 1160, 1318, 1386].includes(c[0]) ? .7 : .35);',1)
open(b+'mina_mista.js','w').write(s)
