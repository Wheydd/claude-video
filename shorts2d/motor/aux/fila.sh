# fila.sh NOME N TITULO: remake completo (áudio original em -14 LUFS, caça a saltos, 2K, capa, folha de conferência em $S)
cd "$(dirname "$0")/../.."; n=$1; N=$2; t=$3; k=${4:-$2}; S=${S:-/tmp}; m=${n}_misto; mkdir -p ~/canal/web3/f_$n ~/canal/web3/f_$m
cp filmes/${n}_leg.py filmes/${m}_leg.py; [ -f ~/canal/web3/f_$n/mix.wav ] || (cd filmes; python3 ${n}_som.py | tail -2)
ffmpeg -hide_banner -v error -y -i ~/canal/web3/f_$n/mix.wav -af "loudnorm=I=-14:TP=-1.4:LRA=11:linear=true" -ar 48000 ~/canal/web3/f_$m/mix.wav
# disco curto: apaga os quadros do remake mais antigo que já tem folha final
while [ $(df --output=avail -BG ~ | tail -1 | tr -dc 0-9) -lt 6 ]; do v=""; for d in $(ls -dtr ~/canal/web3/f_*_misto/frames); do q=$(basename $(dirname $d)); q=${q#f_}; q=${q%_misto}; [ "$q" != "$n" ] && [ -s "$S/fim_$q.jpg" ] && { v=$d; break; }; done; [ -z "$v" ] && break; rm -rf $v; done
bash motor/aux/baixo.sh $m $N; bash motor/aux/r2k.sh $m $((N-1)); bash motor/aux/fecha.sh $m $N $t $k
ffmpeg -hide_banner -i ~/canal/pronto/$t.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^ +(I:|Peak:)"; cp ~/canal/pronto/$t* $S/; ffmpeg -v error -y -i $S/$t.mp4 -vf "fps=2/3,scale=300:-2,tile=9x5" -frames:v 1 $S/fim_$n.jpg; echo PRONTO $t
