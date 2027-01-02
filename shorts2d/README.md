# Shorts 2D quadro a quadro + 3D nos momentos grandiosos

Complemento do kit `canal-shorts-cartoon` (instale o kit antes com o `setup.sh` em `~/canal`; precisa de `scipy`).

- `a2d.js`: motor 2D. Tudo é redesenhado a cada 2 quadros (15 desenhos/s); `man()` é o personagem com pose livre.
- `short2d.js`: planos 2D da prévia "A Ilha Viva" (quadros 0-574 e 800-899).
- `short3d.js`: plano 3D (quadros 575-799): sai da pupila, volta de 360° e zoom aberto.
- `short_pos.py`: legendas, fusões, música, efeitos e MP4 final.

Uso: copie os `.js` para `~/canal/web3/web` e o `.py` para `~/canal/work`. Em `~/canal/web3`:

    node render.mjs short2d short/frames "0-574,800-899" 1080
    node render.mjs short3d short/frames "575-799" 1080
    cd ~/canal/work && python3 short_pos.py saida.mp4

Contexto completo do canal: `CONTEXTO.md`. Motor atual: `motor/instalar.sh`.
