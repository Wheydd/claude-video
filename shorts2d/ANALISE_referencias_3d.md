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
- **PROVADO na cena-teste `torre_p` (02/01/2027)**. REGRA DO DONO: o render tem de continuar no tempo de hoje ("tem que permanecer da mesma maneira atual"). O Blender roda UMA vez por cenário, nunca por quadro.
- Receita: `filmes/blender/torre.py 90` (cenário peça a peça + luz rebatida assada por VÉRTICE, ~6 min a 90 amostras, 1 min a 16 para testar) -> `palco/torre.bin`. `filmes/blender/torre_fis.py` (física Bullet, 219 corpos, segundos) -> `palco/torre_fis.bin`. `palco/torre.js` carrega os dois. Só o sol e a sombra dura são calculados por quadro.
- Tempo medido em 2K: 204 quadros em 7 min 41 s (8,2 s por quadro em cada um dos 4 trabalhadores) = ~49 min para 1308 quadros, igual ao `fiscal` (~50 min).
- Instalar: `python3 -m venv bl; bl/bin/pip install bpy` (Python 3.13). `prova.sh` e `render2k.sh` já copiam `*.bin`.
- Lições: chapa escura atrás da parede e do forro tapa a luz das frestas; pedra e tábua não fazem sombra (`_f _e _d _p` no nome da malha), só chapa, arco e grades; peça que se mexe precisa de `clara()`, senão fica preta; no céu da `ceu()` o horizonte fica em y ~.95 da textura; borrão com `faixa` 1.2 e `corre` = passo da câmera deixa o rosto nítido na corrida; tábua solta usa `TABUA()`.
- Som da cena: `filmes/roda_som.py` (não chamar de torre_som.py: colide com módulo antigo).

## Defeito achado no `fiscal` já entregue
O visor de créditos mostra número com muitas casas ("530.2706...") enquanto sobe, na queda do prêmio (~0,5 s, perto dos quadros 150 a 169) e talvez na cena do parceiro. Correção: arredondar em `v.visor`, refazer só os quadros afetados e remontar. CORRIGIDO em 02/01/2027 com o ok do dono: também nos quadros 548 a 606; 78 quadros trocados e vídeo remontado (`fiscal_corrigido.mp4`).

## Referência do avião (02/01/2027) e cena-teste `palco/aviao_p.js`
O dono mandou um Reels de 43 s (plano quase contínuo, palitos em mundo 3D, feito em Three.js) e pediu "uma cena do personagem pilotando um avião, da mesma maneira". Feito no nosso motor, 8 s sem corte, sem voz, sem custo, carteiro aéreo inédito (`elenco_aviao.js`).
- **Veículo parado, mundo andando:** o avião fica na origem e o grupo `W` (relevo, pinheiros, vila) recebe a inversa da posição de voo. Céu, sol e lua giram junto.
- **Borrão de veículo:** `L.borra = { antes, perto: 7, mv, k: .5 }` em `palco.js`: o que está a menos de `perto` metros não borra com o voo; 15 amostras só nesse modo (filmes antigos não mudam).
- **Personagem de costas:** `costas()` em `elenco_aviao.js`. A troca costas → frente fica escondida numa nuvem de neve que cruza a lente (linha e sombra de contato somem junto, senão aparece contorno fantasma).
- **Relevo:** `alt(x,z)` + `neveM()` (rocha no íngreme, neve no plano) + 5 mil pinheiros numa malha só. Fechar o fundo com montanhas, senão aparece faixa preta no horizonte.
- **Evitar:** nuvem com contorno em céu realista, risco comprido de neve (vira losango quadriculado), olho arregalado com dentes.
- **Ainda não feito da referência:** fogo grande, grama e flores, linhas azuis que viram cenário, neve virando primavera.
- **Tempo medido em 2K:** 240 quadros em 330 s (5,4 s/quadro por trabalhador, 4 em paralelo), abaixo dos ~9 dos filmes atuais. Montagem: quadros de `~/canal/web3/p_aviao_p` + `filmes/aviao_som.py`.

### Versão 2 do avião (pedido: "mais parecido com o da referência, mais perto da câmera e com muito mais detalhes")
- **Câmera DENTRO da cabine** (0,26; 0,66; 1,02; fov 70): o arco do vidro ocupa ~80% da largura, sem hélice nem asa na frente (bimotor, motores nas asas).
- **Cabine em camadas:** painel com placas parafusadas, aros e vidros em 3D, chaves, botões, luzes, capuz de couro costurado, console com alavanca listrada, costelas, fios, piso de metal, pedais, encosto de couro, alarme canelado. Cena escura + contorno fino de luz no personagem (`beira()`), que fica rosa quando o alarme acende.
- **`camuf()`**: pintura camuflada gasta (manchas, placas, rebites, lascas, óleo), sem símbolos.
- **`neveM()` com relevo no shader** (`pedra()`), rio congelado, pinheiros com galhos (`pinho(saias, n)`), céu com nuvem de ruído (`ceuT()`), lua com crateras.
- Mão = bolinha clara de couro com contorno, sem dedos. Piloto de costas até 124 e de novo a partir de 208.
