# legenda do filme dos três de Chernobyl, nos tempos da voz do Paulo
N = 1602
def CY(t, n): return (1440 if n == 1 else 1467) + (110 if 33.6 <= t < 39.7 or 24.6 <= t < 30.6 else 0)
SEG = [
 (0.0, 1.38, 'Todo mundo diz / que esses *TRÊS* homens'), (1.42, 2.75, '*MORRERAM.*'), (2.84, 5.5, '*CHERNOBYL,* / mil novecentos e oitenta e seis.'), (5.62, 6.95, 'O reator *EXPLODIU…*'), (7.0, 8.0, 'e está *DERRETENDO!*'),
 (8.14, 10.0, 'E sabe o que tem / bem *EMBAIXO* dele?'), (10.2, 12.5, 'Uma piscina *GIGANTE,* / cheia de água!'), (12.62, 13.95, 'O *MEDO* / dos cientistas:'), (14.06, 15.5, 'se aquilo / cair na *ÁGUA…*'), (15.58, 16.8, 'vem *OUTRA* / explosão!'),
 (16.9, 17.98, 'Só tem *UM* jeito:'), (18.08, 19.9, 'alguém precisa entrar / no porão *ALAGADO…*'), (19.94, 21.35, 'e abrir / as *VÁLVULAS.*'), (21.48, 22.2, 'No *ESCURO!*'), (22.32, 23.7, 'Três homens / vestem a *ROUPA…*'), (23.76, 24.65, 'e *DESCEM!*'),
 (24.76, 25.65, 'Água no *JOELHO.*'), (25.74, 27.05, 'O medidor *APITANDO* / sem parar!'), (27.1, 28.15, 'E *CANOS…*'), (28.22, 29.25, 'canos pra / *TODO* lado!'), (29.34, 30.5, 'Qual é o *CERTO?!*'),
 (30.68, 32.55, 'A luz da lanterna / bate num *CANO.*'), (32.62, 33.55, 'Eles *SEGUEM…*'), (33.66, 34.42, '*SEGUEM…*'), (34.52, 35.2, '*ACHARAM!*'), (35.32, 35.8, '*GIRA!*'), (35.86, 36.45, '*FORÇA!*'), (36.56, 37.36, 'Escuta *SÓ…*'), (37.44, 38.7, 'é a água / indo *EMBORA!*'),
 (38.82, 39.68, 'Eles *CONSEGUIRAM!*'), (39.72, 41.3, 'E muita gente / contou que os *TRÊS*'), (41.38, 43.5, 'morreram poucas / *SEMANAS* depois.'), (43.66, 44.92, 'Só esqueceram / de *AVISAR…*'), (44.98, 45.7, 'os *TRÊS!*'),
 (45.84, 47.3, 'Eles saíram / de lá *ANDANDO!*'), (47.42, 48.92, 'Um viveu mais / *DEZENOVE* anos.'), (48.98, 49.9, 'E os outros *DOIS…*'), (49.96, 51.2, 'mais de *TRINTA!*'), (51.38, 53.35, 'Então não *ACREDITA,* / quando…'),
]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
