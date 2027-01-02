# baixo.sh NOME N [faixas]: filme pequeno (180 px); com faixas, refaz só elas
cp /home/user/claude-video/shorts2d/filmes/metodo/*.js ~/canal/web3/web/metodo/; cd ~/canal/web3; mkdir -p f_$1/baixo; [ -z "$3" ] && rm -f f_$1/baixo/*; P=$((RANDOM%900+2000)); for k in 0 1 2 3; do PORT_OFF=$P node render.mjs metodo/$1 f_$1/baixo ${3:-0-$(($2-1))} 180 $k/4 > f_$1/b$k.log 2>&1 & done; wait; echo $(ls f_$1/baixo | wc -l) quadros; grep -hi "error:" f_$1/b?.log | sort | uniq -c | cut -c1-300
python3 /home/user/claude-video/shorts2d/filmes/saltos_baixo.py $1 $2 2>&1 | tail -4
