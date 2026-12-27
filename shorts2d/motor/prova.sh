# prova.sh filme (navios, ou com a pasta: natal/noel) quadros saida [largura] [colunas]: confere a sintaxe, desenha os quadros pedidos e junta numa folha
R=/home/user/claude-video/shorts2d/filmes; Q=$1; [[ $Q == */* ]] || Q=oriente/$Q; for f in $R/{oriente,natal,guerra,metodo,voo2k}/*.js; do cp $f /tmp/chk_$$.mjs; node --check /tmp/chk_$$.mjs 2>&1 | head -5 | cut -c1-200 | grep . && exit 1; done; for p in oriente natal guerra metodo voo2k; do mkdir -p ~/canal/web3/web/$p; cp $R/$p/*.js ~/canal/web3/web/$p/; done
mkdir -p ~/canal/web3/web/tex; cp -u $R/../motor/web/tex/* ~/canal/web3/web/tex/
cd ~/canal/web3; d=$(mktemp -d); P=$((RANDOM%1500+100)); for k in 0 1 2 3; do PORT_OFF=$P timeout 80 node render.mjs $Q $d $2 ${4:-400} $k/4 2>&1 | grep -iE "err|fim" | sort | uniq -c | cut -c1-300 | head -4 & done; wait
montage $d/*.jpg -tile ${5:-5}x -geometry +4+4 $3
