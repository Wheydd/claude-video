# Canal de Shorts 2D: contexto completo (leia inteiro antes de responder)

## Quem é e como trabalhamos
- O dono do canal fala português do Brasil: responda SEMPRE em português, simples e direto. Ele aprova por mensagens curtas, no celular. Entregue o vídeo no chat assim que ficar pronto.
- Canal de YouTube de curiosidades. Existe também o kit de vídeos 3D (skill `canal-shorts-cartoon`); ESTE projeto é a linha nova, 2D, 9:16.
- Ele gosta de: direção de cinema, movimento suave, expressões contidas, 2.5D, luz viva, transições que contam a história, ganchos de copywriter, momentos marcantes, final irônico ou agridoce (sem final feliz forçado) e loop perfeito.
- Ele autorizou usar agentes nas tarefas pesadas de animação destes filmes.

## Regras fixas
1. ANTES de roteiro: mandar 10 histórias REAIS com resumo rápido, em ordem de aposta. Ele escolhe. Depois: roteiro em tabela (tempo, tela, legenda), com o que é real e o que é dramatização, fontes e título. Só produzir depois da aprovação.
2. Não repetir as histórias da lista abaixo. Checar os fatos em busca antes de escrever; se um detalhe real contradiz a legenda, trocar a legenda.
3. MÃO DE BOLINHA, SEM DEDOS. Mesmo assim os personagens seguram, puxam e ajeitam objetos.
4. ÁUDIO LIBERADO (23/12/2026): narração (`eleven_v4`) e música no ElevenLabs. VOZ FIXA de todos os vídeos: Paulo (`o1OFbwdvCgUIEgO4HfqF`), decidido em 23/12/2026; nunca o Davi. NUNCA gastar sem permissão: antes de cada geração, dizer quantos créditos vai gastar (`estimate_only`), o saldo, e perguntar se pode. Narração fluida, envolvente e alegre, que prenda até o fim.
5. Sem nome próprio de personagem (na legenda: "ele", "o ladrão", "a vítima"). Obras e lugares famosos podem.
6. Legenda sempre, palavra a palavra, com a palavra-chave em dourado, na faixa y 1240-1440.
7. Entrega: MP4 em 2K, 1440x2560, 30 fps, ~50 s (a duração segue a voz) + Título com emoji + Descrição com "Comenta aí! 👇" + ~10 hashtags.
8. Violência só sugerida, sem sangue. Personagens originais nossos, nada copiado do canal de referência.
9. Dizer com honestidade o que não foi conferido (som não dá para ouvir; o visual é revisado por amostras).

10. PADRÃO VISUAL OBRIGATÓRIO DE TODOS OS VÍDEOS (regra reforçada pelo dono ao aprovar a Torre 2K: "lembre-se sempre que todos os vídeos devem ser assim, deixe como regra"; o filme da Torre 2K, em `filmes/torre2k/`, também é modelo) (ordem do dono em 23/12/2026: "tenha como base esse vídeo, todos têm que ser assim"). Referência: `referencia/PADRAO_torre_v3.mp4` e a folha `referencia/PADRAO_folha.jpg`: ABRIR A FOLHA antes de desenhar qualquer filme e comparar com ela antes de entregar. igual ao filme da Torre Eiffel v3. Túnel e Interlagos ficaram chapados e ele reclamou (câmera de lado, luz plana de dia, cortes secos). Todo filme precisa ter: (a) câmera que VIRA em volta da cena em várias cenas, com `filmes/mundo.js` (perspectiva real: sala, mesa, objetos que mostram outra face) ou `project`/`tower`; (b) objetos 2.5D sólidos; (c) `lit` com fio de luz e `mul`, paleta de entardecer/noite, sombra no rosto; (d) `dof` com troca de foco e primeiro plano desfocado; (e) emendas que transformam uma cena na outra (entrar no olho, papel que cobre a tela), quase sem corte seco. O 2K fica: a resolução não era a causa.

## Já feitos
Ilha viva (tartaruga); duelo no velho oeste; trilho e moeda; Torre Eiffel (v1 48 s e v2 50 s, com trilha; "ficou perfeito"); Mona Lisa 1911 (mudo); homem do avião 1971 (mudo). Reação aos dois últimos: "Vídeos incríveis".
## Já oferecidos e não produzidos (só retomar se ele pedir)
Natal, oferecidas em 24/12/2026 (fatos já buscados, em ordem de aposta; aguardando escolha): telefone do Papai Noel no quartel (1955); árvore iluminada na selva para guerrilheiros (Colômbia, 2010); Papai Noel visto do espaço, Gemini 6 (1965); trégua de Natal (1914); primeiro pisca-pisca (1882); falso ajudante do Papai Noel (Nova York, 1913-1927); criador do Rudolph (1939); bode de palha de Gävle; "Papai Noel existe?" (1897); homem dos flocos de neve (1885).
Natal, ESCOLHIDAS pelo dono em 24/12/2026: as 3 primeiras (telefone, árvore na selva, espaço), cada uma com música de Natal própria e mágica. Roteiros em `filmes/audio/natal/{noel,selva,espaco}.txt`, APROVADOS em 24/12/2026 (2.447 créditos gastos nas 3 vozes e 3 músicas; saldo 19.430; nada mais autorizado). Cuidados: a criança DISCOU errado (não foi erro do jornal) e foi uma ligação só; na Colômbia foram 9 ou 10 árvores e um estudo de 2021 não achou efeito nas deserções; no espaço, o controle riu, não se assustou. Jingle Bells é antiga (1857): tocar a gaita por código, sem custo.
Natal, PRODUÇÃO (24/12/2026): os 3 filmes 2K entregues, aguardando aprovação. Arquivos: `filmes/natal/{kit,noel,selva,espaco}.js` (kit.js = trenó, neve, pisca-pisca, pinheiro, telefone, radar, globo, sala, figurinos), `filmes/{noel,selva,espaco}_{leg,som}.py`, `filmes/natal_som.py` (motor de som: guizos, telefone, helicóptero, rádio, foguete, gaita), `filmes/natal_voz.py` (pausas na voz). Quadros: noel 1500, selva 1569, espaco 1540. Refazer: natal_voz.py (noel 16.30:.4,46.25:.9 | selva 3.25:.35,28.56:.4 | espaco 33.14:2.5), <nome>_som.py, render de `natal/<nome>` em 1440 para `f_<nome>/frames`, filme2k.py <nome>. Solo de Jingle Bells do espaço é feito por código.
Natal, V2 (24/12/2026): o dono pediu "Refaça os videos,deixe eles com mais coisas,com mais vida,transforme o video em uma coisa única. Tem personagens atravessando o chão,reveja isso refaça as animações e deixe mais bonito". Só o desenho foi refeito (voz, música e efeitos iguais, zero crédito). Kit novo `filmes/natal/vida.js`: `gente`/`anda` (pés sempre no chão, passo ligado à distância), bichos, objetos e `hub` (portal: a próxima cena nasce dentro de um objeto da atual; uma faísca atravessa o filme inteiro). Regras: NUNCA usar `dy` positivo em personagem; quem fica atrás de móvel precisa de móvel com frente fechada; nada atravessa o chão, nem fogo; toda cena tem primeiro plano, meio, fundo e pelo menos dois bichos ou figurantes se mexendo; conferir o alinhamento do portal um quadro antes de abrir. Os 3 MP4 v2 entregues e APROVADOS pelo dono em 24/12/2026.
Oferecidas em 24/12/2026 à noite (fatos buscados, em ordem de aposta; aguardando escolha): voo que saiu em 2018 e pousou em 2017 (Hawaiian 446; ideal para postar até 31/12); Cacareco, a rinoceronte votada em São Paulo (1959, cerca de 100 mil votos, anulados); ladrão do suco de limão (Pittsburgh, 1995; eram dois assaltantes); caça da Pepsi (1996; 700 mil dólares, perdeu na justiça); baleia explodida com dinamite (Oregon, 1970); homem que comprou quase todos os bilhetes da loteria (Virgínia, 1992; 5,6 de 7,1 milhões); oficial que não apertou o alarme nuclear (1983); praga da dança (Estrasburgo, 1518; mortes NÃO confirmadas); homem que comeu um avião (França, 1978-80; o avião inteiro é duvidoso); epidemia de riso (Tanganica, 1962).
Oferecidas em 23/12/2026: navio roubado pelo escravizado (1862); falso Vermeer; diamantes de Antuérpia; garoto que pousou em Moscou (1987); homem que se enviou pelo correio; cadeira com balões; país que não existia; maratona de 1904; homem das duas bombas.
Batida de trens de 1896; melaço de Boston; lago que sumiu; fuga de Alcatraz; garota que caiu de 3 mil m (1971); soldado que lutou 29 anos; mulher dos três navios; urso soldado; guerra dos emus; 133 dias no mar; galo sem cabeça.
## Em andamento
Túnel do Banco Central de Fortaleza: PRONTO e aprovado em 23/12/2026 (`filmes/tunel*.js`, `tunel_leg.py`, `tunel_som.py`, áudio em `filmes/audio/`). Voz 461 + música 390 créditos. REFEITO no padrão 2.5D a pedido do dono (hub `filmes/tunel3.js`, cenas `tunel3_a/_b.js`, cenários em `tunel3_kit.js`), mesma voz, música, efeitos e tempos: zero crédito. Aguarda aprovação da versão nova.
Senna em Interlagos 1991: PRONTO e aprovado em 23/12/2026 (`filmes/senna*.js`, `senna_leg.py`, `senna_som.py`). Voz 479,5 + música 405 créditos. Kit de corrida reaproveitável em `senna_kit.js`: carro, pista com paralaxe, torcida, bandeira, troféu, capacete, retrovisor, confete. REFEITO no padrão 2.5D (hub `filmes/senna3.js`, `senna3_a/_b.js`, `senna3_kit.js` com carro sólido, pista, arquibancada, bandeira e placas de marcha em 3D), mesmo áudio: zero crédito. Aguarda aprovação da versão nova.
Torre Eiffel 2K: ENTREGUE em 23/12/2026 (56,0 s, 1680 quadros, 911,5 créditos: voz 491,5 + música 420), APROVADO pelo dono. Roteiro em `filmes/audio/torre2k.txt`; hub `filmes/torre2k/filme.js` (MAPA encaixa cada cena antiga no tempo da voz), cenas novas N1 a N5 em `torre_n.js` (esposa, torre velha com pintor, mesa do hotel, "só podia ser do governo", delegacia dormindo; `sala()` é uma sala em perspectiva reutilizável), `filmes/torre2k_leg.py`, `filmes/torre2k_som.py`. Render: `render.mjs torre2k/filme f_torre2k/frames 0-1679 1440`. Título: Ele vendeu a Torre Eiffel… e quase vendeu DE NOVO 🗼💰. Oferecido e sem resposta: refazer o visual do túnel e de Interlagos neste padrão, sem gastar créditos.
Homem do avião 2K (1971): APROVADO pelo dono em 24/12/2026 (49,0 s, 1470 quadros, 401,5 créditos, só voz; ele preferiu não pagar música nova). Mesmas cenas de `voo_a/_b/_c`, redesenhadas em 2K por `filmes/voo2k/` (cópia das cenas + `cine.js` da Torre 2K, com a escala dentro da canvas) e encaixadas na voz pelo MAPA de `filme.js`. Legenda `filmes/voo2k_leg.py`; som `filmes/voo2k_som.py` (trecho não usado da música da Torre). Render: `render.mjs voo2k/filme f_voo2k/frames 0-1469 1440`. Título: Ele pulou do avião com o dinheiro… e SUMIU ✈️💰. A legenda antiga dizia "9 anos depois": o certo é pouco mais de 8.
Mona Lisa 2K (1911): APROVADA pelo dono em 24/12/2026 ("ficaram perfeitos") (49,3 s, 1478 quadros, 802,5 créditos: voz 412,5 + música nova 390). Cenas de `mona_a/_b/_c` redesenhadas em 2K por `filmes/mona2k/` (mesmo método do voo2k), `mona2k_leg.py`, `mona2k_som.py`. Render: `render.mjs mona2k/filme f_mona2k/frames 0-1477 1440`. Título: Roubaram a Mona Lisa… e a parede VAZIA virou atração 🖼️😱. O avental é duvidoso (por isso "dizem") e "milhares" virou "uma multidão".
Preço da música: a estimativa do ElevenLabs vem maior que o cobrado (52 s: estimou 650, cobrou 390 = 7,5 por segundo). Dizer os dois números ao dono.
## Recusado
Exército de palha (China, 756).

## O motor (tudo neste repositório, pasta shorts2d/)
- Instalar numa máquina nova: `bash shorts2d/motor/instalar.sh` (monta `~/canal`).
- `filmes/cine.js`: motor Canvas 2D: câmera multiplano (`plane`, `dof`), luz (`lit`, `glow`, `beam`), personagem (`actor`, com ganchos `under`/`over`/`deco` para cabelo, óculos e roupa), expressões contínuas (`EX`), torre em perspectiva.
- `filmes/mona_kit.js`, `voo_kit.js`: exemplo de kit por filme (figurinos, cenários, objetos). `mona.js`/`voo.js`: hub que junta as cenas.
- `filmes/REGRAS_FILMES.md`: direção comum para quem anima. `MONA.md` e `VOO.md`: modelos de decupagem quadro a quadro, com cor de cada emenda.
- `filmes/filme_pos.py`: montagem muda (legendas, cor por ato, brilho, granulação). Filme novo = nova entrada em `FILMES`.
- `filmes/filme2k.py`: montagem ATUAL, em 2K, com voz, música, efeitos e legenda palavra por palavra presa à voz. Filme novo = `<n>.js` (hub), `<n>_a/_b.js` (cenas), `<n>_kit.js`, `<n>_leg.py` (tempos e texto) e `<n>_som.py` (mixagem). Modelo: `tunel`.
- `filmes/kit3d.js`: peças sólidas para TODO filme novo (em cima de `mundo.js`): `cena()` com `caixa`, `extruda`, `cil`, `solido`, `letras`, `plano`, `gente`; `sub()` objeto girado; `ceu3`, `chao3`, `pessoa` (com luz e sombra), `emendas` (transição de cor nos cortes). Modelos: `tunel3` e `senna3`. Ao refazer um filme, o `mix.wav` da pasta antiga (`f_tunel`, `f_senna`) é copiado para `f_tunel3`, `f_senna3`.
- `torre/`: filme da torre; `torre_som.py` é a trilha sintetizada, para quando ele quiser áudio de novo.

## Fluxo que funcionou
1. Kit e hub do filme novo + folha de teste para aprovar o visual dos personagens.
2. Direção escrita (NOME.md) com ~11 cenas em 1500 quadros, gesto-assinatura, piada recorrente, cor das emendas e loop 1499→0.
3. Três agentes por filme (cenas A, B, C), um arquivo cada, com PORT_OFF diferente. Se o limite de uso cair, as cenas já gravadas ficam no disco: renderizar e revisar antes de reacionar alguém.
4. Renderizar em 4 partes: `cd ~/canal/web3 && for k in 0 1 2 3; do PORT_OFF=60 node render.mjs voo f_voo/frames 0-1499 1080 $k/4 & done; wait` (~1 min por filme).
5. Conferir: `python3 ~/canal/work/filme_pos.py voo --quadros 0,50,... folha.jpg` e `python3 ~/canal/work/saltos.py voo` (só pode haver picos nos cortes planejados; loop perto de 0).
6. Montar: `python3 filme_pos.py voo saida.mp4`. Enviar no chat, salvar no GitHub.

## Fluxo 2K com voz (túnel, 23/12/2026)
1. Voz no ElevenLabs, depois `voz_viva.sh` da skill com 1.07 e 0.24; achar as pausas com `silencedetect` (-32 dB) e escrever `SEG` à mão. As cenas mudam nas pausas da voz. Depois conferir cada palavra com `motor/transcreve.py` (só pausas dava até 0,5 s de atraso).
2. Música: uma geração de `eleven_music_v2_5` trouxe 169 s de trechos (mais que os 52 s pedidos); colar em saltos múltiplos da batida.
3. Quadros: `node render.mjs tunel f_tunel/frames 0-1559 1440 $k/4` (4 partes, ~1 min). Montagem: `python3 filmes/filme2k.py tunel saida.mp4` (--palavras e --quadros para conferir; `filmes/saltos2k.py` para saltos).
4. Nas cenas nunca usar `setTransform(1,0,0,1,0,0)`: usar `SC` do cine.js. Mona e Voo continuam só em 1080.

## Lições
- Capa forte no quadro 0; primeira frase é a contradição da história ("Milhares foram ao Louvre ver NADA").
- Um objeto ou gesto que volta no fim (gravata, piscada da Mona Lisa, certidão) é o que faz comentar.
- Cotovelo: quando a mão sobe ao ombro, inverter `bL`/`bR` para o braço não cruzar o rosto. Nada pode passar na frente do rosto na hora da emoção.
- Nuvem com brilho radial parece bola de vidro: usar degradê plano com arco fino.
- Piso grande vazio precisa de faixa, friso, sombra ou objeto. Passageiros e multidões precisam de cabelo e chapéu variados.
- Cor por ato deve se fundir na emenda (a montagem já faz). Tela cheia de cor: no máximo 3 quadros.
