# ESTILO OFICIAL DO CANAL (30/12/2026): LER ANTES DE QUALQUER VÍDEO
Palavras do dono: "Faça todas as melhorias que achar necessárias, e depois deixe como regra sempre fazer vídeos exatamente dessa maneira, igual. Use como exemplo esse vídeo que criamos para as nossas próximas criações."
**VÍDEO-EXEMPLO ATUAL (31/12/2026): `filmes/palco/bola_p.js`** + `pecas_bola.js` + `fina.js`. Palavras do dono: "a partir de agora use como exemplo esse video para que eu nao precise ficar falando para voce melhorar as texturas". A PRIMEIRA prévia de todo filme já sai com esse nível de textura, luz e atuação contida: comparar lado a lado com a `bola` e só mostrar se estiver igual ou melhor (lista em "Padrão da bola", no fim). O exemplo antigo abaixo continua valendo para traço, câmera e legenda.
Exemplo antigo: `filmes/palco/provarod_p.js` (rodovia, 13,3 s). Todo filme novo copia o ACABAMENTO dele. Vale por cima dos padrões visuais antigos (cadeira, duelo, mosca, guarda-chuva); o método de história está em `ANALISE_rodovia.md`.
O exemplo é um ESTUDO: a encenação veio do vídeo de outro canal, então NÃO se publica. "Igual" = mesmo estilo e nível, sempre com história, cena, personagem e objetos NOSSOS.

## REGRA FIXA DO DONO (02/01/2027): MÃO DE BOLINHA SEM DEDOS, E MOVIMENTO MACIO
"Não quero dedos nas mãos, isso é uma regra. Tem que continuar da mesma maneira, só que mais caprichado." Depois, sobre braço em curva e mão com brilho: "Ficou estranho, volte como era antes, porém faça as animações bem feitas". NUNCA redesenhar o boneco: usar o `ator2` original. Mão = bolinha preta lisa de sempre, sem dedo, polegar nem brilho, ENCOSTADA no objeto e na FRENTE dele (nunca sumindo atrás do balde, do tubo ou da ferramenta).
Movimento: nada de pose que troca em 5 quadros e congela. Usar `palco/ator_macio.js`: `novoMacio` (ator), `suave` (poses com atraso por parte do corpo), `cv` (curva contínua por pontos-chave), `pega` (mão no cabo), `a.bf = 1` (braço na frente da mesa). Toda ação tem recuo, peso do corpo, ação e volta.

## REGRA FIXA DO DONO (01/01/2027): CABEÇA SEMPRE BRANCA
"Sim, refaça a prévia com todos de cabeça branca. É a marca do canal e nao mude novamente, deixe como regra". Cabeça e orelhas brancas com contorno preto em TODO personagem de TODO filme, figurante também (`pele: BRANCA`, ver `elenco_vidro.js`). NUNCA usar os tons `PL.*` de `elenco_guerra.js` nem outra cor de pele. Cada pessoa se distingue por cabelo, barba, óculos, chapéu, sobrancelha e roupa. A luz da cena não pode tingir o rosto: banho de cor fraco na cabeça (.30) e cor do ator quase branca. Conferir o branco na folha de quadros. Vale por cima de qualquer texto antigo sobre `pele`.

## O que não muda (regras do dono que continuam)
Sem animais; mão de bolinha sem dedos; ferramenta sempre encostada na mão; nada na frente do rosto; andar de perfil, com corpo, pernas e OLHAR para o lado em que se move (nunca de costas: conferir contra o fundo); sem nome próprio; não pedir inscrição; ficção não é chamada de história real; voz do Paulo sem sussurro; nada pago sem custo, saldo e ok; laço no fim; entrega em 2K com capa, título, descrição e hashtags.
MUDOU: cabeça inclinada agora PODE (10 a 20 graus, rápido, e volta). Parada torta o tempo todo, não.

## Receita
1. **Personagem** (`ator_rod.js`, `novo2` + `ator2`): 2D dentro do 3D, cabeça grande com contorno marrom grosso, sombra lilás na borda, cabelo em mechas que ATRASA (`v`, `vy`), roupa com faixas e dobras, um item de cor por pessoa. Personagem novo = cabelo novo em `CABELOS` + roupa nova em `RP`. No plano médio a cabeça ocupa ~metade da largura.
2. **Atuação** (`atua2`): cara troca SECA a cada 0,3 a 0,5 s, na palavra; cabeça, corpo e braço vão macios; piscada antes de mudar de emoção; olho, depois cabeça, depois braço; um gesto por frase; antes do susto, olho fechado e dente travado.
3. **Objetos 3D de verdade**: proporção real, muitas peças. Veículos em `carros.js` (`picape2`, `seda2`): montar reto e entortar tudo com `curva(G, fn)`, para farol, grade e friso seguirem a lataria. Serve para barco, máquina, eletrodoméstico.
4. **Destruição**: `dobra` + `vinco` (chapa em facetas, nunca bolha), `lascas` (painéis curvos e cacos), poeira clara, riscos de faísca e UMA peça voando até a câmera.
5. **Traço**: 3D quase sem contorno (`linha: .32`); contorno grosso só no personagem.
6. **Pintura**: `pincel: 0` (a pincelada de antes fazia a textura piscar; mudou em 01/01/2027), cor quase lisa com aguada larga. Nada de grão forte, nada de massinha.
7. **Luz**: dia = sol quente + céu azul vivo + sombra azulada; noite = azul-royal com estrelas e SEMPRE uma luz quente com motivo (farol, lâmpada, giroflex). Blocos `HORA` e `VIS` do exemplo.
8. **Câmera** (`camara`): nunca parada, baixa e perto; plano que liga dois assuntos sem corte; planos de ~2,5 s; tremida só na batida.
9. **Legenda**: 1 a 3 palavras, `capAlt: 1478, capEsc: .84`, palavra-chave em dourado, trocando no instante exato da ação.
10. **Roteiro**: 2ª pessoa, presente, frases ligadas (~8 palavras por fôlego), ~55 s, promessa absurda nos 3 primeiros segundos, o PORQUÊ só no fim.

## Conferência antes de entregar
Folha de quadros a cada ~0,5 s e dos impactos a cada 2 quadros; comparar lado a lado com o vídeo-exemplo; checar peça atravessando peça, objeto tapando rosto, carro/pessoa fora do quadro e legenda no tempo; vídeo decodifica sem erro; som em -14 LUFS.
Custo de tempo: bem mais pesado que o estilo antigo por quadro. Prévia em 540 ou 720; 2K só depois do ok dele.

## Peças prontas para filme novo
`filmes/palco/estilo.js` exporta `camara, atua2, HORA, luzes, VIS`: importar daí, não copiar. `ator_rod.js` agora tem pernas (`a.pernas`, `passo(fase, dir)`, `a.perfil`). Modelo de filme completo no estilo: `cela_p.js`; paredes de pedra: `parede()` em `pecas_cela.js`.

## REGRA DO DONO (30/12/2026): personagem tem PROPORÇÃO DE ADULTO
"Os personagens parecem crianças, estão muito baixos." Todo personagem usa `ad: 1` no elenco (`ator_rod.js`: cabeça .72, tronco 1.22 mais alto, pernas compridas, cerca de 1,80 m). `at(..., m = .568)`; em pé o centro da cabeça fica a 1,43 m; passo de .31 m. Conferir sempre com porta, cama e balcão ao lado. Cabeça gigante com corpo curto só se for criança na história.
Corpo SEMPRE inteiro: todo plano em que o fim do tronco aparece tem pernas (em pé `EMPE`, ajoelhado `JOE`, sentado `SENTA`, com o pé no chão). Sentado: ator NA FRENTE da beirada do móvel, nunca com a perna entrando nele. Mão segurando placa/objeto: cor do objeto diferente da mão, para a mão aparecer.

## Regras pedidas em 31/12/2026 (filme `freio`)
- **Música BEM baixa**: ele achou alta nos últimos vídeos. Padrão novo em `dubla_som.py`: 21 dB abaixo da voz (era 11); na prévia sem voz, `gm=.09`. Não subir.
- **Personagem nunca sem perna**: tronco inteiro à vista = pernas à vista. Subindo escada ou borda: corpo escondido até o peito -> agacha com os joelhos dobrados -> fica de pé. Em plano aberto, câmera alta o bastante para ver os pés no chão.
- **Acabamento de cenário ao ar livre** (modelo: `pecas_trem.js`): chão com textura pintada, capim e flores densos, cerca e cabanas ao fundo, montanha com facetas e névoa na base, nuvem de barriga reta, pinheiro com ponta clara e miolo escuro, fumaça que some ENCOLHENDO (nunca disco transparente). Peça muito comprida (trilho) precisa de segmentos, senão risca por cima do resto.
- **Efeitos sonoros GRAVADOS e baixos**: usar `filmes/reais.py` (gravações CC0 em `audio/reais/`), nunca bipes, "plins", arpejos ou zumbidos feitos por código. `fecha(..., gm=-22, gf=.48)`. Só som com licença clara (CC0), por causa da monetização.

## REGRA DO DONO (31/12/2026, filme `bola`): personagem CONTIDO
"Deixe como regra,os personagens não podem ter essa expressão exagerada,não faz sentido,eles darem pulinhos de alegria,nem ficar sorrindo o tempo todo"
- Nunca: pulinho, braço sacudindo de alegria, boca aberta rindo, sorriso parado em cena após cena. Alegria = alívio: suspiro, aceno curto, polegar parado, no máximo UM meio sorriso breve no filme.
- Use `atuaC` (`fina.js`) no lugar de `atua2`: troca cara de festa por cara discreta e reduz o balanço. `livre: 1` libera a cara só no momento do meio sorriso.

## TEXTURA E LUZ RICAS (31/12/2026): ele achou "rasas" as chapas lisas e a luz simples
- Padrão novo em `filmes/palco/fina.js`: `lataria` (relevo, rebite, tinta gasta, metal à mostra), `couro`, `asfalto`, `campo`, `nuvemM`, `vidroM`, `ceuF`, `solAceso`, `amb2` (reflexo), `contra` (contraluz), `volume` (tecido e sombra no personagem). Coisa nova no enredo leva `gasta` baixo.
- Luz: sol forte de um lado, ambiente baixo e azulado, contraluz, facho de sol e poeira no interior, lâmpada com sombra.

## Padrão da `bola`: conferir ANTES de mostrar a primeira prévia (o dono não deve precisar pedir)
1. Nenhuma superfície grande com cor lisa: metal, madeira, couro, pano, pedra, chão e parede têm textura pintada + relevo + desgaste. Peça pequena usa `mt` de `fina.js` (já leva grão).
2. Nuvem com volume e borda macia (`nuvemM`), vidro com reflexo (`vidroM`), fumaça macia (`bafoT`, função `fum` de `bola_p.js`), nunca bolinha com contorno nem disco transparente.
3. Sol de um lado com sombra visível, ambiente baixo e azulado, contraluz, reflexo do ambiente (`amb2`). Interior: luz quente com motivo, facho e poeira. Faísca ou fogo ilumina o que está perto.
4. Personagem com `volume` (tecido e sombra) e `atuaC` (contido, sem sorriso constante, sem pulinho).
5. Textura sem exagero: nuvem não pode parecer pedra, asfalto não pode parecer couro, objeto NOVO na história não pode estar descascado.

## LUZ RICA (prova de 31/12/2026 na chegada do trem; PADRÃO desde 01/01/2027)
Pedido: luz mais bonita sem atrapalhar o tempo de render. Medido em 2K, 58 quadros, 4 trabalhadores: 93,7 s antes, 100,1 s depois (+7%). Bloodshot (anomalyco) foi testado e descartado: 77 s por quadro 2K nesta máquina, sem placa de vídeo.
- `L.lux` em `palco.js` (sem ele o quadro sai idêntico ao de antes) + `palco/luz_rica.js`: `MANHA`, `luxDia(sol)`, `ceuMetal(v)`, `sombraLarga(S)`, `coluna` e `fumoMacio`. Exemplo de uso: cena `S2a` de `freio_p.js`; ver com `prova.sh "freio_p&lux=1" 110,135,160 saida.jpg`.
- Maior ganho: sol de LADO, nunca atrás da câmera. Depois: metal refletindo o céu, fumaça macia nascendo colada na chaminé, cor que rebate, sombra larga.
- Névoa e desfoque só bem leves (`kar` .42, `abre` 1): mais que isso lava a cor viva do canal. `raio` (fachos) só com o sol dentro do quadro.

## CÂMERA VIVA (prova de 31/12/2026, trem de 4 s; PADRÃO desde 01/01/2027)
- `palco/camera_viva.js`: `camaraViva(f, F, K, duração)`: curva sem frear nos pontos do meio, arranca devagar e assenta, foco que troca de assunto (`foco: [x,y,z]`, `abre`). Exemplo: `CV2` em `freio_p.js`; ver com `prova.sh "freio_p&lux=1&prova=b" 0,40,80,119 saida.jpg` (`prova=a` = câmera antiga).
- `L.borra` em `palco.js`: borrão de movimento pelo mapa de distância (`antes` = câmera do quadro anterior, `corre` = metros do cenário por quadro, `faixa` = o que não anda). Sem ele nada muda.
- Tempo por quadro 2K, alternando no mesmo processo (6 quadros): antiga 5,81 s; nova sem borrão 6,25 s (+8%, por filmar de perto); nova com borrão 6,71 s (+16%). Na cena inteira: 205 s x 242 s (+18%).
- Regra: todo movimento REVELA algo; 1 ou 2 por filme, em planos de 3 a 4 s. Nas outras cenas, câmera calma. Borrão só onde o cenário corre ou a câmera voa. Com fala: rosto sempre nítido e legenda legível. Testada com personagem em `descarga_p.js` (S1b e S8).

## REGRAS DO DONO (31/12/2026, depois da `bola`)
Pedido: "Uma coisa que estou percebendo é que o video esta sempre começando com "o trabalho dele" mude isso,fica muito repetitivo. Faça uma dublagem mais humana,com mais entonaçao,parecendo que existe realmente um dublador ali por traz,assim como aquelas referências que te mandei,utilize também agora a nova ferramenta que mandei no chat 8 para o proximo video,vamos fazer de teste,e depois vemos se iremos mudar para esse novo estilo."
- **ABERTURA (permanente):** PROIBIDO começar com "Seu trabalho é…" ou parecido. Cada filme abre de um jeito diferente do anterior: fala de personagem, pergunta, ordem para quem assiste, número absurdo ou ação já acontecendo.
- **VOZ MAIS HUMANA (PADRÃO desde 01/01/2027; voz continua a do Paulo, só em português):** escrever para ser FALADO, com o narrador reagindo ("espera aí", "e olha isso"); cada trecho com uma emoção clara (curiosidade, dúvida, medo, ironia, alívio); fala do personagem imitada pelo narrador; frase longa seguida de frase curta; pausa só antes da revelação. Continua proibido: imitar som, sussurro, pedir inscrição. A receita das 4 etiquetas (CONTEXTO, filme `cela`) é o ponto de partida, não o limite.
- **ESTILO NOVO (era teste na `descarga`; virou PADRÃO):** todo filme usa LUZ RICA + CÂMERA VIVA (seções acima), a câmera em 1 ou 2 momentos fortes. "Nova ferramenta do chat 8" = o que foi aproveitado do Bloodshot (o programa em si é pesado demais: 77 s por quadro). Testar a câmera com personagem logo no começo da prévia.

## ESTILO PADRÃO DO CANAL (decisão do dono em 01/01/2027, depois da `descarga`)
Dono: "Aprovado, pode deixar esse estilo como padrão". Vale para TODO filme novo, sem perguntar de novo:
1. LUZ RICA (seção acima). 2. CÂMERA VIVA em 1 ou 2 momentos fortes (seção acima). 3. VOZ MAIS HUMANA do Paulo, só em português. 4. Abertura diferente a cada filme, nunca "Seu trabalho é…".
Exemplos: `descarga` para luz, câmera, voz e abertura; `bola` para textura. Continuam valendo todas as outras regras (sem pulinho nem sorriso constante, cabelo e rosto próprios).

## GANCHO E RETENÇÃO (regra PERMANENTE do dono, 01/01/2027)
Dono: "apartir de agora quero que todos os videos tenham um hook muito forte nos 2 primeiros segundos de video […] Faça também com que os videos nao fiquem massantes,pois quando chega próximo ao meio,se ficar chato o video e parado as pessoas saem do video mesmo assim,trabalhe para que nossa retenção seja forte do início ao fim".
1. 0 a 2 s: a frase do absurdo inteira E a imagem dele já acontecendo. Quadro 0 entendível sem som. Sem apresentação, data ou lugar antes.
2. Algo novo na tela a cada 2 a 3 s (plano, ação, informação); nenhum plano parado.
3. Virada grande no MEIO (40 a 60% do tempo): problema novo, não continuação do antigo. Pergunta aberta até o fim.
4. Cortar toda frase que não muda a história. Sem lição no final: a última frase emenda na primeira (laço).
5. Antes da prévia, conferir no roteiro: gancho até 2 s, virada no meio, maior trecho sem novidade.

## Textura firme e rua bonita (pedido do dono, 01/01/2027, filme `barreira`)
- **`pincel: 0` em todo filme novo** (nos VIS do `_p.js`). O filtro de pincelada corta a textura em degraus e troca de escolha a cada quadro: com câmera andando, a textura pisca. Foi o "glitch" que o dono viu.
- Peças de mesmo raio ou no mesmo plano nunca se sobrepõem (listras da cancela brigavam na emenda).
- Chão de pedra: aspereza .65 ou mais; o molhado vem de `reflexo` e `poca`, senão o relevo cintila.
- Banco e estofado: `napa` (fina.js), porque `couro` esticado parece madeira. Parede de tijolo: `tijolo` (materia.js).
- Cidade: `beleza_rua.js` (vitrine com mercadoria, toldo, peitoril, floreira, lua, estrelas, árvore, varal de luz, reflexo, poça). Janela e loja nunca são retângulo liso amarelo.
- **Interior de veículo sempre inteiro** (dono, 01/01/2027: "faça o interior inteiro, de um carro mesmo"): nada de close só de pedais ou alavanca em parede lisa. Mostrar painel, relógios, volante, rádio, câmbio, portas, pernas, braços e a rua em quadro. Modelo: `filmes/palco/cabine.js`, cena S4a de `barreira_p.js`. **Braços e pernas são SEMPRE de palito** preto, com mão de bolinha, também em close e na visão do personagem (dono: "tem que ser de palito igual ao visual inteiro dos personagens"): nunca manga, calça, luva com dedos ou sapato realista. Chão claro atrás do palito para ele aparecer.
