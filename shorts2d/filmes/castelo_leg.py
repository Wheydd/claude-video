# legenda do filme do castelo de uma noite, nos tempos da voz do Paulo
N = 1700
def CY(t, n): return (1440 if n == 1 else 1467) + (150 if 41.5 <= t < 43.79 else 0)  # close do susto: boca livre
SEG = [
 (0.0, 2.3, 'Ontem, esse morro / estava *VAZIO.*'), (2.44, 4.15, 'Hoje… tem / um *CASTELO!*'), (4.29, 6.3, 'Japão, / mil quinhentos e *NOVENTA.*'), (6.47, 9.2, 'Um general *CERCA* / a fortaleza mais *FORTE* do país.'),
 (9.39, 11.0, 'Lá de dentro, / o inimigo *RI:*'), (11.15, 12.25, '“Pode esperar / *SENTADO!*'), (12.36, 13.6, 'Aqui *NINGUÉM* / entra!”'), (13.77, 14.6, 'Passa um *DIA.*'), (14.7, 15.55, 'Passa um *MÊS.*'), (15.64, 16.15, 'Passam *DOIS!*'), (16.22, 17.9, 'E *NADA* / acontece…'),
 (18.12, 19.95, 'Só uma *FLORESTA* / no morro da frente.'), (20.04, 20.6, '*VERDE.*'), (20.68, 21.45, '*BONITA.*'), (21.58, 22.3, '*QUIETA…*'), (22.44, 23.9, 'quieta até *DEMAIS.*'), (24.06, 25.45, 'Porque, *ATRÁS* / daquelas árvores…'), (25.54, 27.75, '*MILHARES* de homens / trabalhavam *ESCONDIDOS!*'),
 (27.92, 28.8, '*PEDRA* por pedra.'), (28.87, 29.95, '*PAREDE* por parede.'), (30.07, 31.45, 'Por *OITENTA* dias!'), (31.61, 32.8, 'Até que, / numa *NOITE…*'), (32.9, 34.4, 'o general dá / uma *ORDEM* só:'), (34.56, 35.7, '“*CORTEM* / as árvores!”'),
 (35.83, 36.55, '*AMANHECE.*'), (36.64, 38.8, 'O inimigo abre a janela, / olha pro *MORRO…*'), (38.93, 41.4, 'e um castelo *GIGANTE* / está brilhando no sol!'), (41.58, 43.75, '“Ele construiu isso / em *UMA NOITE?!”*'), (43.92, 45.5, 'A *CORAGEM* deles / acabou ali.'),
 (45.69, 47.95, 'Poucos dias depois, / a fortaleza se *RENDEU.*'), (48.07, 49.85, 'O general não precisou / derrubar a *MURALHA…*'), (49.98, 51.9, 'Só precisou / derrubar as *ÁRVORES!*'), (52.07, 53.35, 'E até *HOJE,* / no Japão,'), (53.46, 56.3, 'aquele lugar é chamado de / “o castelo de *UMA NOITE”.*'),
]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
