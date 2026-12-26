# folha de conferência: bash sh.sh <filme> "0,40,80" <nome> <colunas> [largura da miniatura]   -> $SAIDA/<nome>.jpg (padrão /tmp/folhas)
D=${SAIDA:-/tmp/folhas}; mkdir -p $D; P=$(mktemp -d); IFS=, read -ra A <<< "$2"
node render.mjs $1 $P "$2" 1080 2>&1 | grep -v "GL Driver" | tail -8
montage $(for a in "${A[@]}"; do printf "$P/f%05d.jpg " $a; done) -tile $4x -geometry ${5:-400}x+4+4 $D/$3.jpg; rm -r $P; echo $D/$3.jpg
