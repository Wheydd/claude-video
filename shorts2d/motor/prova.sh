# prova.sh filme quadros saida [largura] [colunas]: confere a sintaxe, desenha os quadros pedidos e junta numa folha
R=/home/user/claude-video/shorts2d/filmes/oriente; for f in $R/*.js; do cp $f /tmp/chk_$$.mjs; node --check /tmp/chk_$$.mjs 2>&1 | head -5 | cut -c1-200 | grep . && exit 1; done; cp $R/*.js ~/canal/web3/web/oriente/
cd ~/canal/web3; d=$(mktemp -d); P=$((RANDOM%3000+100)); for k in 0 1 2 3; do PORT_OFF=$P timeout 80 node render.mjs oriente/$1 $d $2 ${4:-400} $k/4 2>&1 | grep -iE "err|fim" | sort | uniq -c | cut -c1-300 | head -4 & done; wait
montage $d/*.jpg -tile ${5:-5}x -geometry +4+4 $3
