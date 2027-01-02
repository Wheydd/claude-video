# lista.sh: refaz web/placas/lista.json (o filme só enxerga as placas que estão na lista)
python3 -c "
import os,json;W=os.path.expanduser('~/canal/web3/web/placas');l=sorted(f for f in os.listdir(W) if f!='lista.json');json.dump(l,open(W+'/lista.json','w'));print(sum(f.endswith('.json') for f in l),'placas')"
