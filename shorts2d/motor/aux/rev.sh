# rev.sh: revela o que já saiu do Blender (ponte, colina, guerra, vista) e atualiza a lista de placas. PY = python com bpy
PY=${PY:-$HOME/bl/bin/python}; W=~/canal/web3/web/placas; cd "$(dirname "$0")/../blender"; export PLACAS=$HOME/canal/placas; mkdir -p $PLACAS $W
L=$(for j in $PLACAS/{ponte,colina,guerra,patio,patioo,sobe,racha,tira,estou,gira,antigo,porco,chave,partes,hoje,salao,copia,caixa,rua,hotel,paris}_*.json $PLACAS/{vista,campo,sotao,dentro,delegacia,cela,loja,mesa}.json; do [ -e $j ] || continue; n=$(basename $j .json); [ -e $W/$n.json ] && [ $W/$n.json -nt $PLACAS/${n}_0.exr ] || echo $n; done); [ -n "$L" ] && echo "$L" | xargs -P3 -n6 $PY revela.py > $PLACAS/rev.log 2>&1
bash ../aux/lista.sh
