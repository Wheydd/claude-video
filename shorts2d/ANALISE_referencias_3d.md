# Análise das 4 referências de cenário e animação (02/01/2027)
Pedido do dono: "É possivel que cheguemos a esse nível de cenario e animações em nossos vídeos? Me diga oque podemos fazer para que os videos fiquem nessa qualidade de cenário, animações e nível de qualidade gráfica."
Referências (gravações de tela): trem que atravessa a estação, grades pintadas da cela, gota de vidro na prisão, rodas cônicas do trem. Copiar o ACABAMENTO, nunca as cenas. Continuam valendo as regras dele: sem animais, expressão contida, palito, personagem inédito.

## O que elas têm e o `fiscal` não tem
1. LUZ: uma luz principal forte com sombra dura desenhada no chão (grade, janela) + luz fria de um lado e quente do outro. O `fiscal` é todo vermelho/rosa, com véu de brilho e quase sem sombra.
2. CONTRASTE: rosto claro e traço preto sobre fundo mais escuro. No `fiscal` o banho de luz pinta o personagem da cor do fundo. (A regra CABEÇA SEMPRE BRANCA, fixada no chat 10, já resolve parte disso.)
3. CENÁRIO: peças modeladas uma a uma (pedra com lasca e espessura, viga, rebite, cascalho, mato), três planos de profundidade e objetos na frente da câmera. O nosso usa caixas lisas com desenho colado.
4. MOVIMENTO: corpo inteiro trabalha (inclina, freia com o pé, pano e chapéu atrasam); objetos têm peso, quicam, quebram; poeira, faísca, palha, fumaça.
5. CÂMERA: voa junto com a ação, gira em volta do objeto, com borrão de movimento.

## Caminho técnico
- Blender roda aqui de graça: `pip install bpy` (5.3.1, Python 3.13) em ambiente separado. Teste: cena simples, Cycles, 1080x1920, 24 amostras = ~35 s por quadro nos 4 núcleos. Filme inteiro quadro a quadro daria mais de 12 h: INVIÁVEL.
- Solução a provar: modelar o cenário no Blender, calcular a luz UMA vez por cenário (assar luz e sombra nas texturas), exportar GLB e tocar no motor atual (three.js), com personagens e câmera como hoje. Física (moeda, destroço, palha) também calculada uma vez e tocada no motor.
- AINDA NÃO PROVADO: exportar/assar no nosso motor. Fazer 1 cena-teste antes de prometer filme.
- Plano: cena-teste de 5 a 8 s -> ok dele -> virar padrão no ESTILO.md -> biblioteca de peças -> 1 filme curto com 3 ou 4 cenários bem feitos em vez de 8 simples.

## Defeito achado no `fiscal` já entregue
O visor de créditos mostra número com muitas casas ("530.2706...") enquanto sobe, na queda do prêmio (~0,5 s, perto dos quadros 150 a 169) e talvez na cena do parceiro. Correção: arredondar em `v.visor`, refazer só os quadros afetados e remontar. Aguarda o ok do dono.
