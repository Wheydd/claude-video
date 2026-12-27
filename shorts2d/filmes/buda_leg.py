# legenda do filme da estátua de ouro, nos tempos da voz do Paulo
N = 1743
# legenda abaixo dos rostos: linha única acima da marca (1530), linha dupla terminando nela; no templo a primeira linha fica em 1530
def CY(t, n): return 1590 if 17.44 <= t < 19.46 else 1530+(n-1)*53 if 1422/30 <= t < 1572/30 else 1450 if n == 1 else 1477
SEG = [
 (0.0, 1.55, 'Essa estátua *FEIA*'), (1.55, 3.72, 'passou *VINTE ANOS* / debaixo de um telhado…'), (3.80, 5.35, 'e valia uma *FORTUNA!*'),
 (5.59, 6.4, '*TAILÂNDIA.*'), (6.58, 8.45, 'Um buda enorme, / de *GESSO…*'), (8.54, 9.25, '*PESADÃO…*'), (9.40, 10.55, 'e *NINGUÉM* / dava bola.'),
 (10.77, 13.2, 'Até que, / em *1955…*'), (13.30, 14.75, 'chega o dia da *MUDANÇA!*'), (15.03, 16.05, 'Os homens *PUXAM…*'), (16.23, 17.35, 'a estátua *SOBE…*'), (17.50, 18.35, '*BALANÇA…*'), (18.53, 19.3, 'e *CAI!*'),
 (19.52, 20.5, 'O gesso *RACHA.*'), (20.66, 21.4, 'E lá dentro…'), (21.45, 22.95, 'tem alguma coisa / *BRILHANDO!*'), (23.13, 24.3, 'Eles tiram / um *PEDAÇO…*'), (24.45, 25.05, 'mais *UM…*'), (25.22, 26.08, 'É *OURO!*'), (26.19, 27.55, 'Da cabeça / aos *PÉS!*'), (27.63, 29.3, '*CINCO* toneladas / e *MEIA!*'),
 (29.52, 30.75, 'É tipo derrubar / o *COFRINHO…*'), (30.75, 32.2, 'e achar um *BANCO* / dentro!'), (32.46, 34.5, 'Mas quem *ESCONDERIA* / uma coisa dessas?'), (34.77, 35.78, 'Séculos antes,'), (35.84, 37.8, 'um *EXÉRCITO* invasor / estava chegando.'),
 (38.07, 39.2, 'E o mais provável'), (39.2, 40.6, 'é que cobriram / o ouro de *GESSO…*'), (40.68, 42.25, 'pra parecer que / não valia *NADA!*'), (42.43, 43.9, 'O disfarce / foi tão *BOM…*'), (44.01, 45.35, 'que todo mundo / *ESQUECEU!*'),
 (45.56, 47.38, 'E no gesso ainda / tinha uma *CHAVE…*'), (47.48, 48.65, 'que *DESMONTA* / a estátua,'), (48.75, 49.75, 'peça por *PEÇA!*'), (50.02, 52.3, 'Hoje, ela *BRILHA* / num templo só dela.'), (52.53, 52.95, 'E aí:'),
 (53.06, 55.25, 'tem alguma coisa / *VELHA* na sua casa?'), (55.43, 56.12, 'Olha *DE NOVO!*'), (56.24, 57.1, '*COMENTA* / o que é!'), (57.21, 58.0, 'E se *INSCREVE!*'),
]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
