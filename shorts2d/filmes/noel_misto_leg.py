# O telefone do Papai Noel: legenda palavra por palavra e cor por cena. s() soma as pausas inseridas em 16,30 e 46,25 s da voz crua.
N = 1500; CY = 1345
s = lambda t: round(t + (.4 if t > 16.3 else 0) + (.9 if t > 46.25 else 0), 3)
SEG = [(.07, 1.0, "O *telefone* / de um quartel"), (1.24, 1.8, "*tocou…*"), (2.0, 3.8, "e era pro / *PAPAI* *NOEL!*"), (4.2, 5.08, "Estados *Unidos,*"), (5.2, 7.16, "*1955.|mil-novecentos-e-cinquenta-e-cinco*"), (7.44, 8.84, "Uma *loja* pôs / no jornal:"), (9.04, 9.72, "“*Crianças,*"), (9.84, 11.16, "liguem pro / *Papai* *Noel!”*"),
 (11.44, 13.32, "Só que uma criança / *errou* o número…"), (13.59, 14.82, "e a *ligação* / caiu na base"), (14.88, 16.28, "que *vigiava* / o céu…"), (16.4, 17.56, "contra / *ATAQUES!*"), (18.0, 19.4, "O *coronel* achou / que era *trote,*"), (19.6, 20.97, "e atendeu / *BRAVO!*"), (21.04, 22.4, "Até *perceber* / que a criança"), (22.48, 23.5, "falava / *sério.*"),
 (23.6, 25.32, "Aí, na *véspera* / de Natal,"), (25.36, 26.5, "alguém da *equipe* / pôs um"), (26.6, 28.36, "*Papai* *Noel* no / mapa do radar…"), (28.4, 29.5, "só de / *brincadeira!*"), (29.76, 30.52, "E o *coronel?*"), (30.56, 32.08, "Mandou *avisar* / os jornais:"), (32.16, 33.69, "“Estamos seguindo / o *TRENÓ!”*"),
 (33.76, 35.48, "Era pra ser / só *uma* *vez.*"), (35.52, 36.99, "Mas, no ano / *seguinte,*"), (37.09, 38.48, "*todo* *mundo* / queria saber:"), (38.56, 39.37, "cadê *ele?*"), (39.44, 39.95, "*Hoje,*"), (40.05, 41.04, "uns *mil* / voluntários"), (41.2, 42.1, "atendem / *crianças*"), (42.16, 43.6, "do mundo / *INTEIRO!*"),
 (43.97, 44.82, "E, *nesta* / *noite…*"), (44.88, 46.2, "o radar *apitou* / de novo."), (46.56, 47.28, "*Alô?*"), (47.32, 48.4, "É do / *Papai* *Noel?*")]
SEG = [(s(a), s(b), t) for a, b, t in SEG]
_n = ((1.0, 1.0, 1.02), (8, 6, 22), 1.04); _q = ((1.04, 1.0, .95), (14, 5, 14), 1.05)
ACT = [(0, *_n), (342, *_q), (407, *_n), (1025, *_q), (1083, *_n)]
