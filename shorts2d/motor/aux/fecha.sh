# fecha.sh NOME N TITULO: depois do r2k.sh, refaz o quadro da capa, grava a capa JPG e monta o MP4 2K em ~/canal/pronto [QUADRO_DA_CAPA]
cd "$(dirname "$0")/../.."; R=$PWD; N=$2; mkdir -p ~/canal/pronto; cp filmes/metodo/*.js ~/canal/web3/web/metodo/; cp filmes/oriente/*.js ~/canal/web3/web/oriente/
D=$(mktemp -d); (cd ~/canal/web3; PORT_OFF=77 node render.mjs metodo/$1 $D ${4:-$N} 1440 0/1); cp $D/*.jpg ~/canal/web3/f_$1/capa.jpg
cd filmes; PY=${PY:-python3}; $PY filme2k.py $1 ~/canal/pronto/$3.mp4
$PY -c "
import sys; sys.argv=['x','$1','x']; import filme2k as f, os; from PIL import Image
f.film(Image.open(f.B+'capa.jpg').convert('RGB'), $N-1).save(os.path.expanduser('~/canal/pronto/$3_capa.jpg'), quality=92, subsampling=0)"
ls -la ~/canal/pronto/$3*; ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration,codec_name -of csv=p=0 ~/canal/pronto/$3.mp4
