# corte.sh filme fim "inicios das cenas": quem sai da borda em cada cena, em metros (esquerda negativa), do começo ao fim da cena
cp /home/user/claude-video/shorts2d/filmes/metodo/*.js ~/canal/web3/web/metodo/; F=$1; D=$(mktemp -d); A=$(cd "$(dirname "$0")" && pwd); cd ~/canal/web3; for k in 0 1 2 3; do timeout 100 node $A/corte.mjs metodo/$F $2 ${4:-6} $k/4 > $D/$k 2>&1 & done; wait
sort -n $D/* | python3 -c "
import sys; I=[int(x) for x in '$3'.split(',')]; R={}
for l in sys.stdin:
    q=l.split()
    if len(q)<4 or not q[0].isdigit(): print('?',l[:120]); continue
    f=int(q[0]); c=max(i for i,a in enumerate(I) if a<=f); R.setdefault((c+1,q[1]),[]).append((f-I[c],float(q[2]) or float(q[3])))
for (c,n),v in sorted(R.items()): print(f'S{c} {n}:',' '.join(f'{a}:{b:+.2f}' for a,b in (v if len(v)<6 else [v[i*(len(v)-1)//5] for i in range(6)])), '' if n!='SEMPLACA' else f'({len(v)})')"
