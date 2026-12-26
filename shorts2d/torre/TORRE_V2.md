# Versão 2 (o usuário achou a v1 PERFEITA: melhore sem descaracterizar; nada pode piorar)
Edite o SEU `web/torre_<letra>.js` no lugar (v1 está salva no git em /home/user/claude-video/shorts2d/torre, só leitura). Mesmas regras do TORRE_BRIEF.md (faixa da legenda, suavidade, limpeza, PORT_OFF, folhas de quadros). Não edite cine.js/torre.js nem arquivos alheios.
O kit ganhou (já vale para todo `actor`): mãos de 3 dedos + polegar (`poseL/poseR`: relax fist open point pinch hold; `C.hand(g,x,y,r,pose,angulo,lado)`; dá para interpolar com mix(C.HANDS.a, C.HANDS.b, k)), abas do paletó e gravata com `sway` (-1..1, atrasado em relação ao movimento), sombra do chapéu (`hatSh` 0-.5, `hatDrop` ~10-60 px) e lado escuro do rosto (`key` -1..1 = de que lado vem a luz, `keyA` 0-.4). Se seu arquivo desenha mãos próprias, unifique com este visual.
## Nova duração: 1500 quadros (50 s). Mudou só D: D3 1170-1290, D4 1290-1430, D5 1430-1500. A, B, C e D1/D2 iguais.
## 1. LUZ QUE ATUA: em cada plano, uma mudança de luz com motivo, visível e lenta (não piscar): sombra da aba subindo/descendo no rosto conforme ele inclina a cabeça, luz de janela/abajur/poste/farol que atravessa a cena, metade do quadro em sombra. Alto contraste elegante; rosto sempre legível.
## 2. ATUAÇÃO: uso real das mãos com dedos (segurar, soltar, ajeitar, apontar, tamborilar), roupa com atraso, micro-ações com antecipação e assentamento. Contido.
## 3. TRANSIÇÕES QUE CONTAM (movimento/forma/luz contínuos entre planos; cada lado cumpre a sua metade; nos 2 quadros da emenda a tela está tomada pelo MESMO elemento, cor e posição; ~8-10 quadros de cada lado; o tom escuro/claro cheio não dura mais que 3 quadros)
- 168 A2→A3: página de jornal (papel #f3e6c8) passa varrendo da direita p/ a esquerda, cobre a tela em 167/168, e segue saindo, revelando o café. (A faz os dois lados)
- 300 A3→B1: a câmera mergulha no papel do jornal: em 299 tela toda #f3e6c8; em 300 tela toda #f3e6c8 e a câmera recua do papel oficial. (A sai, B entra)
- 390 B1→B2: avança até o vermelho do carimbo: em 389/390 tela toda #d43f4b; B2 recua do carimbo do contrato sobre a mesa e sobe até o grupo. (B)
- 520 B2→B3: corte seco (mantém).
- 640 B3→C1: o brilho dourado da torre estoura suave: 639/640 tela toda #ffdf9a; C1 recua da lâmpada acesa. (B sai, C entra)
- 760 C1→C2: ele puxa o envelope para a câmera/sombra cobre: 759/760 tela toda #120d1c; C2 sai do túnel do trem, luz entra varrendo. (C)
- 850 C2→C3: vapor da locomotiva cobre a janela: 849/850 tela toda #8f9bb0; o vapor vira a neblina da chuva e se abre. (C)
- 985 C3→D1: a câmera sobe para o céu nublado: 984/985 tela toda #b9c6d6; as nuvens se abrem em céu azul e a câmera desce para o café. (C sai, D entra)
- 1095 D1→D2: a placa balança para a câmera: 1094/1095 tela toda #d43f4b; a placa se afasta e já está encostada no muro da rua à noite. (D)
- 1170 D2→D3: o facho da lanterna varre a lente: 1169/1170 tela toda #ffeebb; o clarão vira o facho do farol. (D)
- 1290 D3→D4: o luar retangular da cela cresce e vira a folha da certidão: 1289/1290 tela toda #f3e6c8. (D)
- 1430 D4→D5: fusão suave feita na montagem (12 quadros): não precisa fazer nada além de manter movimento.
- 1499→0: loop com o quadro 0 de A1 (placa0). A NÃO muda o quadro 0.
As cores acima são exatas (a vinheta do torre.js cobre as duas pontas igualmente).
## 4. RITMO: D3 com respiro (chegada à cela mais lenta e um olhar segurado, ele quase sorri para a torre de giz). D4: digitação começa em 1326 ("APRENDIZ DE" 1326-1346, retorno do carro 1348-1353, "VENDEDOR" 1354-1370) e depois a piada SEGURA ~2 s com o papel subindo de leve, título inteiro no quadro sempre que aparecer.
## 5. ACABAMENTO: granulação, bloom e cor por ato entram na montagem; não faça nas cenas.
Confira cada emenda olhando 4 quadros antes e 4 depois. No fim responda em até 10 linhas: o que mudou, batidas de som novas (quadros) e defeitos restantes.
