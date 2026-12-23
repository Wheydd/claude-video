# Regras comuns (Mona Lisa = `mona`, Voo = `voo`) | 30 fps, 1080x1920, 1500 quadros = 50 s, filme MUDO (sem som, sem voz)
Pasta ~/canal/web3. Leia INTEIROS: `web/cine.js` (motor), o kit do seu filme (`web/mona_kit.js` ou `web/voo_kit.js`) e, como referência de qualidade e técnica, `web/torre_c.js` e `web/torre_d.js` (aprovados pelo usuário). NÃO edite cine.js, kits, hubs nem arquivos de outros. Falta algo? Crie no seu arquivo.
Seu arquivo exporta `export const shots = [{ a, b, draw(g, f, F, n) }]` (a,b = quadros globais [a,b); f local; F global). Função pura do quadro: sem estado, sem Math.random/Date (use C.hs).
Folhas saem em $SAIDA (padrão /tmp/folhas). Ver: `cd ~/canal/web3 && PORT_OFF=<n> bash sh.sh <mona|voo> "0,40,80" <nome_unico> 4` gera /tmp/folhas/<nome_unico>.jpg (abra com Read). 404 de cenas ainda inexistentes é normal; [err]/ERR não é. 4 núcleos divididos entre 6: um processo por vez, folhas de no máx. 16 quadros, não renderize o filme todo.
## Direção
- Animação 2D profissional, limpa, elegante. Movimento SUAVE e contido (`ss`, `keys`, `settle`), nada de tremedeira, piscadas de tela ou caretas. Olhos antes da cabeça, cabeça antes do corpo, mão por último; roupa atrasada (`sway`). Sempre algo vivo se movendo.
- MÃO DE BOLINHA, SEM DEDOS (regra do usuário): a mão do `actor`/`C.hand` já é assim. Mesmo assim ela toca, segura, puxa e ajeita objetos: o objeto encosta na bolinha.
- 2.5D: vários `plane` (fundo 6-10, meio 2-3, personagem 1, primeiro plano .4-.6 com `dof`), câmera sempre com movimento intencional + `breathe`. Fundos passam das bordas. Piso/chão sempre desenhado (os kits não desenham chão).
- LUZ QUE ATUA: em cada plano, uma mudança de luz lenta com motivo. Alto contraste elegante, rostos legíveis (`key`, `keyA`, `lit`, `glow`, `beam`).
- Composição 9:16: ação entre y 380 e 1200. FAIXA DA LEGENDA livre de rostos, textos e ação: y 1240-1440 (não desenhe a legenda). Rostos grandes quando a emoção importa. Sem áreas mortas.
- Texto na arte só em português correto, poucas palavras, sem nome próprio de pessoa nem marca. Sem sangue, sem nada sexual.
- Emendas: a cor cheia indicada toma a tela TODA nos dois quadros da emenda (último de um plano, primeiro do outro), ~8 quadros de cada lado, no máximo 3 quadros de cor cheia. Quem está de cada lado cumpre a sua metade. "Corte" = corte seco, e o 1º quadro já é bonito.
- Quadros vizinhos dentro do plano sem saltos (confira ex. 40,41,42). Granulação, bloom, cor e legenda entram na montagem.
## Autocrítica
Olhe no mínimo 8 quadros por plano e refaça até parecer estúdio: membros torcidos, mão longe do objeto, coisa flutuando, cabeça cortada, texto vazando, borda vazia, faixa da legenda ocupada, plano sem graça, ordem de profundidade errada. No fim responda em até 10 linhas: o que fez e os defeitos restantes, com honestidade.
