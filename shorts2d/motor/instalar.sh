#!/usr/bin/env bash
# Monta o motor dos shorts 2D em ~/canal (CANAL=outra/pasta para mudar). Seguro para repetir; não apaga nada.
set -e; R=$(cd "$(dirname "$0")/.." && pwd); C=${CANAL:-$HOME/canal}
mkdir -p $C/web3/web $C/fonts $C/work $C/web3/f_mona/frames $C/web3/f_voo/frames $C/web3/torre2/frames $C/web3/f_tunel/frames $C/web3/f_senna/frames
cp $R/motor/{render.mjs,package.json,sh.sh,prova.sh} $C/web3/; cp -r $R/motor/web/* $C/web3/web/; cp $R/motor/fonts/* $C/fonts/; cp $R/motor/saltos.py $C/work/
cp $R/torre/torre*.js $R/filmes/*.js $C/web3/web/; cp $R/torre/torre_som.py $R/filmes/*.py $C/work/; cp $R/filmes/*.md $R/torre/TORRE_V2.md $C/web3/
command -v montage >/dev/null && command -v ffmpeg >/dev/null || { apt-get update -qq; apt-get install -y -qq imagemagick ffmpeg; }
python3 -c "import numpy, PIL, scipy" 2>/dev/null || pip install -q numpy pillow scipy || pip install -q --break-system-packages numpy pillow scipy
cd $C/web3; [ -d node_modules/playwright-core ] || npm i --silent; echo "motor pronto em $C"
D=$R; mkdir -p ~/canal/web3/web/torre2k ~/canal/web3/f_amostra/frames ~/canal/web3/f_torre2k/frames; cp "$D"/filmes/torre2k/*.js ~/canal/web3/web/torre2k/; cp ~/canal/web3/web/ArchivoBlack.ttf ~/canal/web3/web/torre2k/
mkdir -p $C/web3/web/voo2k $C/web3/f_voo2k/frames; cp "$D"/filmes/voo2k/*.js $C/web3/web/voo2k/; cp $C/web3/web/ArchivoBlack.ttf $C/web3/web/voo2k/
mkdir -p $C/web3/web/mona2k $C/web3/f_mona2k/frames; cp "$D"/filmes/mona2k/*.js $C/web3/web/mona2k/; cp $C/web3/web/ArchivoBlack.ttf $C/web3/web/mona2k/
mkdir -p $C/web3/web/natal $C/web3/f_noel/frames $C/web3/f_selva/frames $C/web3/f_espaco/frames; cp "$D"/filmes/natal/*.js $C/web3/web/natal/; cp $C/web3/web/ArchivoBlack.ttf $C/web3/web/natal/
mkdir -p $C/web3/web/oriente $C/web3/f_navios/frames $C/web3/f_leque/frames $C/web3/f_dragoes/frames; cp "$D"/filmes/oriente/*.js $C/web3/web/oriente/; cp $C/web3/web/ArchivoBlack.ttf $C/web3/web/oriente/
mkdir -p $C/web3/web/guerra $C/web3/web/metodo $C/web3/f_fogo/frames $C/web3/f_corda/frames; cp "$D"/filmes/guerra/*.js $C/web3/web/guerra/; cp "$D"/filmes/metodo/*.js $C/web3/web/metodo/; cp $C/web3/web/ArchivoBlack.ttf $C/web3/web/guerra/; cp $C/web3/web/ArchivoBlack.ttf $C/web3/web/metodo/
mkdir -p $C/web3/web/placas $C/web3/f_remo/frames $C/web3/f_gigante/frames $C/web3/f_buda/frames $C/web3/f_maquina/frames; cp -n "$D"/filmes/placas/* $C/web3/web/placas/; [ "$C" = "$HOME/canal" ] && bash "$D"/motor/aux/lista.sh
# three.js 0.170 (npm), usado pelo motor atual (filmes/palco)
[ -s $C/web3/web/three.module.js ] || { t=$(mktemp -d); (cd $t && npm pack three@0.170.0 --silent >/dev/null && tar xzf three-0.170.0.tgz package/build/three.module.js) && cp $t/package/build/three.module.js $C/web3/web/; rm -rf $t; }
echo "palco pronto"
