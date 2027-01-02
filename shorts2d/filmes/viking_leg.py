# legenda do filme do viking, nos tempos da voz do Paulo
N = 1650
def CY(t, n): return (1440 if n == 1 else 1467) + (150 if 47.8 <= t < 49.95 else 0)  # no close do susto a boca fica na altura da legenda
SEG = [
 (0.0, 1.95, 'Esse viking / está *MORTO.*'), (2.03, 3.05, 'Ou pelo *MENOS…*'), (3.12, 5.2, 'é isso que ele quer / que *TODO MUNDO* pense.'),
 (5.4, 7.75, 'O sonho dele era conquistar / a cidade mais *RICA*'), (7.8, 9.1, 'do mundo: *ROMA!*'), (9.28, 10.8, 'Ele cruzou / o *MAR* inteiro…'), (10.86, 12.85, 'até ver, no alto / da colina *VERDE,*'), (12.96, 15.3, 'uma cidade de *MÁRMORE* / brilhando no sol.'), (15.45, 16.3, '“É *ELA!”*'),
 (16.41, 18.3, 'Só que a muralha / era *ALTA* demais.'), (18.38, 19.75, '*IMPOSSÍVEL* invadir.'), (19.9, 21.65, 'Aí ele teve / uma ideia *MALUCA.*'), (21.82, 24.1, 'Os homens bateram / no portão, *CHORANDO:*'), (24.18, 25.25, '“Nosso chefe *MORREU!*'),
 (25.4, 28.15, 'E o último desejo dele era / ser *ENTERRADO* aí dentro.”'), (28.33, 29.4, 'A cidade / ficou com *PENA…*'), (29.44, 30.8, 'e *ABRIU* o portão.'), (30.97, 33.1, 'Lá vai o *CAIXÃO,* / subindo a rua.'), (33.26, 34.35, 'Os *SINOS* tocam.'), (34.47, 35.8, 'Todo mundo / em *SILÊNCIO…*'),
 (36.01, 37.05, 'E o morto *LEVANTA!*'), (37.16, 38.3, 'De *ESPADA* na mão!'), (38.42, 39.9, 'A cidade inteira / se *RENDE!*'), (40.03, 42.1, 'Ele sobe na torre / mais *ALTA* e grita:'), (42.22, 43.45, '“ROMA / É *MINHA!”*'), (43.61, 44.8, 'E um *VELHINHO* / responde:'),
 (44.92, 47.75, '“Moço… Roma fica a / *TREZENTOS* quilômetros daqui.”'), (47.91, 49.85, 'Ele tinha invadido / a cidade *ERRADA!*'), (49.99, 51.45, 'A *LENDA* conta / que foi assim:'), (51.61, 53.2, 'o morto mais *ESPERTO* / do mundo…'), (53.3, 54.95, 'só esqueceu / de olhar o *MAPA.*'),
]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
