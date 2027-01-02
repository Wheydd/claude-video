# "O homem que pulou e sumiu" (EUA, 1971). Paleta: azul-tempestade e âmbar da cabine à noite; laranja anos 70 no começo da tarde; verde-musgo na floresta; dourado no rio.
O homem (`homem`): calmíssimo sempre. Gesto-assinatura: AJEITAR O NÓ DA GRAVATA com a mão direita (em A3, B3 e C4, igual). Nunca vemos os olhos dele: óculos sempre. É ficção estilizada, ninguém real.
**voo_a.js** PORT_OFF 31
- A1 0-90 GANCHO: noite, tempestade, nuvens em camadas correndo, chuva; o jato (`K.jato`) com a escada traseira aberta e luz âmbar saindo; ele parado na escada, terno ao vento (sway), saco de dinheiro amarrado na cintura e paraquedas nas costas. Quadro 0 já é impactante (jato grande, homem legível, s≥1.2 no jato). Ele inclina e PULA em ~f 52: cai com elegância para baixo, terno abrindo. EXPORTE `export function tempestade(g, F, cam)` (céu, nuvens, chuva) para B e C reutilizarem. Leg.: "Este homem pulou com 200 mil dólares…"
- A2 90-180: contínuo: a câmera desce com ele, ele fica cada vez menor, as nuvens o engolem; um clarão distante mostra a silhueta pequena uma última vez, e não há mais nada. Só chuva e nuvens. Leg.: "…e nunca foi encontrado."
- 180: emenda cor #cfd6e6 (nuvem clara vira tarde).
- A3 180-330: horas antes, cabine (`K.cabine`, `K.poltrona`), tarde laranja; ele sentado, copo na mesinha, outros passageiros desfocados; o sol da janela atravessa os óculos (`brilho`), ele ajeita a gravata. Leg.: "1971. Um passageiro comum."
- 330: corte.
- A4 330-480: a aeromoça passa; ele estende um bilhete dobrado; ela pega sorrindo, abre, lê: o sorriso some devagar, olha para ele; ele só inclina a cabeça. Close do bilhete: "TENHO UMA\nBOMBA." (texto só isso). Leg.: "O bilhete dizia: tenho uma bomba."
- 480: emenda cor #f3e6c8 (o papel do bilhete cobre a lente).
**voo_b.js** PORT_OFF 32
- B1 480-630: ela sentada ao lado dele; a maleta (`K.maleta`) no colo abre só uma fresta: luz vermelha sobe no rosto dela (worry contido); não mostrar o que há dentro. Ele fecha com calma. Balões/ícones limpos com o pedido surgem no ar em 2.5D: saco de dinheiro e paraquedas (desenho simples). Leg.: "Ele pediu dinheiro e paraquedas."
- 630: emenda cor #17131c.
- B2 630-780: pista à noite, chão molhado com reflexos, o jato pousado ao fundo, holofotes; passageiros descem em fila enquanto o saco e os paraquedas sobem; depois as luzes da pista correm e o jato decola. Leg.: "Soltou os passageiros…" / "…e mandou decolar de novo."
- 780: emenda cor #0f1430.
- B3 780-990 MOMENTO MARCANTE 2.5D, a melhor cena do filme. Dentro da cauda, escuro: a escada desce e abre para a noite, o vento entra, papéis e notas voam em camadas; ele de costas, depois de frente, no último degrau, ajeita a gravata; silêncio (câmera quase para); ele dá um passo e se solta para trás/para baixo (~f 140); câmera segue por cima: ele cai no abismo de nuvens, terno abrindo, notas girando atrás dele, órbita lenta da câmera; some no branco/azul. Use `tempestade` de voo_a.js quando existir. Leg.: "No meio da noite… ele saltou."
- 990: emenda cor #0f1430.
**voo_c.js** PORT_OFF 33
- C1 990-1110: floresta de pinheiros à noite com neblina, camadas profundas; fachos de lanterna de agentes (`agente`) e holofote de helicóptero varrendo; o facho passa por uma gravata preta... não: por NADA, só uma coruja que pisca. Leg.: "Nenhum corpo. Nenhuma pista."
- 1110: emenda cor #ffe3a0 (holofote vira sol).
- C2 1110-1290: beira de rio dourada, água com reflexos; o menino (`menino`) ajoelhado cava a areia com as mãos; encontra um maço de notas velhas, desbotadas e roídas; ergue contra o sol, admirado (awe); a câmera se aproxima das notas. Leg.: "9 anos depois, um menino achou 5.800 dólares."
- 1290: corte.
- C3 1290-1410: mesa de investigação à meia-luz: mapa com linhas vermelhas, fotos (silhueta de óculos), a pasta "CASO ABERTO"… as mãos do agente fecham a pasta; carimbo "SEM SOLUÇÃO"; a luz do abajur apaga devagar, poeira. Leg.: "O resto? Sumiu com ele."
- 1410: emenda cor #17131c.
- C4 1410-1500: bar aconchegante, chuva na janela; um velho (`velho`) de óculos escuros, copo, rádio; um agente jovem desfocado passa atrás; o velho ajeita a gravata DO MESMO JEITO e quase sorri. A câmera entra na lente direita dos óculos (de 1455): no reflexo está a tempestade com o jato e o homem na escada, que cresce até encher a tela: 1499 = quadro 0 de A1 exatamente (importe o plano A1 de voo_a.js quando existir e desenhe dentro da lente com clip/escala). Leg.: "Ele morreu… ou escapou?"
