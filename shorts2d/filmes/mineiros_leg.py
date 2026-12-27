# legenda do filme dos 33 mineiros, nos tempos da voz do Paulo
N = 1722
def CY(t, n): return (330 if n == 1 else 357) if t < 2.7 or t >= 55.15 else (1440 if n == 1 else 1467) + (90 if 36.0 <= t < 38.4 else 210 if 21.1 <= t < 22.4 else 0) # no bilhete a legenda fica no céu, longe do rosto
SEG = [
 (0.0, 1.16, 'Esse pedacinho / de *PAPEL…*'), (1.2, 2.68, 'fez um país / *INTEIRO…*'), (2.72, 3.8, '*CHORAR!*'), (3.96, 5.55, '*CHILE,* / dois mil e dez.'), (5.68, 6.4, 'A mina *DESABA…*'), (6.44, 8.62, 'e trinta e três homens / ficam *PRESOS…*'), (8.68, 10.5, 'a *SETECENTOS* metros / de fundo!'),
 (10.7, 12.6, 'Eles correm pra saída / de *EMERGÊNCIA…*'), (12.74, 14.1, 'e a *ESCADA* / não está lá!'), (14.28, 16.52, 'No abrigo, a comida / dá pra uns *DOIS* dias.'), (16.58, 17.1, '*SÓ!*'), (17.24, 19.62, 'Então eles dividem: / duas *COLHERINHAS* de atum…'), (19.7, 21.0, 'a cada / *DOIS* dias!'),
 (21.18, 22.3, 'Lá em cima, / as *MÁQUINAS* furam…'), (22.36, 22.4, ''), (23.22, 23.85, 'e *ERRAM.*'), (23.9, 24.9, 'Furam de *NOVO…*'), (24.94, 25.6, 'e *ERRAM!*'), (25.7, 26.9, 'O mapa da mina / era *VELHO!*'), (26.96, 28.05, '*DEZ* dias.'), (28.14, 29.35, '*QUINZE* dias.'), (29.42, 30.1, 'E *NADA…*'),
 (30.24, 32.1, 'Até que, / no dia *DEZESSETE…*'), (32.16, 33.35, 'a broca *SOBE…*'), (33.4, 34.9, 'com uma *COISA* / presa na ponta.'), (35.0, 35.9, 'Um *BILHETE!*'), (36.0, 37.4, 'Estamos bem, / no *REFÚGIO…*'), (37.46, 38.35, 'os *TRINTA E TRÊS!*'), (38.44, 39.45, 'Todos *VIVOS!*'),
 (39.54, 41.05, 'Mas faltava *TIRAR* / eles de lá.'), (41.14, 43.3, 'Uma cápsula, quase / da largura dos *OMBROS…*'), (43.36, 44.45, 'desce até / o *FUNDO…*'), (44.5, 46.1, 'e *SOBE!* / Um por um!'), (46.2, 47.0, 'De óculos *ESCUROS…*'), (47.08, 49.3, 'porque fazia / sessenta e nove *DIAS…*'), (49.36, 50.5, 'que eles não / viam o *SOL!*'),
 (50.62, 52.6, 'O último a sair / foi o *CHEFE* do turno.'), (52.7, 54.0, 'Trinta e três *PRESOS…*'), (54.04, 55.1, 'trinta e três *SALVOS!*'), (55.22, 57.35, 'E a *ESPERANÇA* / voltou com…'),
]
SEG = [s for s in SEG if s[2]]; SEG = [(a, 23.15 if 'MÁQUINAS' in t else b, t) for a, b, t in SEG]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
