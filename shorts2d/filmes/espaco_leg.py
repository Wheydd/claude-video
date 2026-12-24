# Tem alguém voando aqui em cima: legenda palavra por palavra. s() soma a pausa inserida em 33,14 s da voz crua (onde a gaitinha toca).
N = 1540; CY = 1345
s = lambda t: round(t + (2.5 if t > 33.14 else 0), 3)
SEG = [(.08, 1.68, "Dois *astronautas* / avisaram:"), (1.84, 3.56, "tem *ALGUÉM* voando / aqui em cima!"), (3.84, 4.6, "*Dezembro* de"), (4.64, 6.8, "*1965.|mil-novecentos-e-sessenta-e-cinco*"), (6.84, 7.6, "Dias *antes,*"), (7.68, 9.12, "o *foguete* deles / ligou…"), (9.2, 10.0, "e *APAGOU,*"), (10.1, 11.28, "com os *dois* / lá dentro!"),
 (11.67, 13.2, "Eles *respiraram* / fundo…"), (13.32, 14.88, "e, *três* *dias* / depois,"), (15.0, 15.52, "*subiram!*"), (16.08, 16.56, "Lá no *alto,*"), (16.64, 17.8, "duas *naves* / chegaram"), (17.86, 19.68, "a *30|trinta* *centímetros* / uma da outra!"), (19.92, 21.12, "*Missão* / cumprida!"), (21.35, 23.04, "Só faltava / voltar pra *casa.*"),
 (23.28, 24.88, "Foi aí que / o *rádio* chiou:"), (24.92, 26.16, "“Temos um / *objeto…*"), (26.24, 27.28, "vindo do / *norte…*"), (27.36, 28.64, "voando bem / *baixo!”*"), (28.99, 29.68, "“*Espera…*"), (29.76, 31.12, "ele tá tentando / fazer um *SINAL!”*"), (31.43, 32.08, "E aí…"), (32.12, 33.13, "*JINGLE* / *BELLS!*"),
 (33.36, 34.1, "Com uma / *gaitinha*"), (34.12, 35.1, "e uns *sininhos* / que eles"), (35.16, 36.96, "levaram *sem* *contar* / pro controle!"), (37.25, 38.48, "E a *resposta* / da Terra?"), (38.64, 40.16, "“Vocês são / *DEMAIS!”*"), (40.53, 42.0, "Foram os primeiros / *instrumentos*"), (42.08, 43.4, "tocados no / *espaço.*"),
 (43.6, 44.56, "E o tal / *objeto*"), (44.64, 45.68, "vindo lá do / *norte?*"), (45.92, 46.56, "*Bom…*"), (46.68, 48.64, "isso eles *nunca* / explicaram.")]
SEG = [(s(a), s(b), t) for a, b, t in SEG]
_n = ((.99, 1.0, 1.03), (6, 6, 20), 1.04); _q = ((1.03, 1.0, .96), (12, 5, 14), 1.05)
ACT = [(0, *_n), (112, *_q), (482, *_n), (942, *_q), (1070, *_n), (1188, *_q), (1381, *_n)]
