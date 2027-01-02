# O roubo que criou a Mona Lisa, 2K com narração: legenda palavra por palavra e cor por cena.
# Tempos do alinhamento do ElevenLabs na voz crua; s() soma as pausas de suspense que foram inseridas em 19,75 / 33,70 / 39,04 s.
N = 1478; CY = 1345
s = lambda t: round(t + (.4 if t > 19.75 else 0) + (.4 if t > 33.7 else 0) + (.3 if t > 39.04 else 0), 3)
SEG = [(0, 1.04, "Uma *multidão*"), (1.12, 2.63, "foi ao *Louvre* / só pra ver…"), (2.88, 4.2, "uma parede / *VAZIA!*"), (4.6, 5.44, "Porque alguém"), (5.5, 6.57, "tinha levado a / *Mona* *Lisa!*"),
 (6.98, 7.64, "*Paris,*"), (7.7, 8.9, "*1911.|mil-novecentos-e-onze*"), (9.32, 10.24, "O *ladrão* / já tinha"), (10.28, 11.3, "*trabalhado* / no museu,"), (11.44, 12.94, "e entrou como / quem *não* *quer* *nada.*"),
 (13.4, 14.9, "Ele tira o *quadro* / da parede,"), (15.08, 15.98, "larga a / *moldura…*"), (16.3, 17.06, "e, *dizem,*"), (17.25, 18.44, "*esconde* ela / no avental."), (18.75, 19.69, "Só que a / *saída…*"), (19.81, 20.74, "tá / *TRANCADA!*"),
 (21.03, 22.62, "Aí, aparece um / *encanador,*"), (22.78, 24.0, "acha que ele é / *funcionário,*"), (24.05, 25.47, "e *ABRE* a porta / pra ele!"), (25.79, 26.3, "E o *museu?*"), (26.55, 28.23, "Só notou no / dia *SEGUINTE!*"),
 (28.58, 29.32, "A *polícia* foi"), (29.34, 30.2, "até a / casa dele,"), (30.36, 31.44, "fez umas / *perguntas…*"), (31.64, 32.23, "e *foi* *embora!*"), (32.6, 33.5, "E ela ali / do *lado…*"), (33.88, 34.55, "dentro do / *baú.*"), (34.9, 36.64, "Ficou lá por / *dois* *anos!*"),
 (36.9, 38.04, "Até que ele / tentou *vender.*"), (38.3, 38.93, "*Resultado?*"), (39.15, 39.83, "*CADEIA!*"), (40.12, 41.6, "Ele tentou / *sumir* com ela…"), (41.7, 43.04, "e ajudou a criar / o quadro"), (43.1, 44.5, "mais *FAMOSO* / do mundo!"),
 (44.79, 45.22, "E *ela?*"), (45.46, 46.36, "Até hoje,"), (46.4, 47.37, "*rindo* da / cara dele.")]
SEG = [(s(a), s(b), t) for a, b, t in SEG]
_d = ((1.03, 1.0, .97), (12, 3, 16), 1.05)
ACT = [(0, *_d), (150, (.96, .99, 1.06), (4, 6, 28), 1.02), (560, (1.0, 1.0, 1.0), (8, 6, 20), 1.03), (784, (1.03, 1.0, .96), (14, 4, 12), 1.05), (985, (1.04, 1.0, .94), (16, 6, 10), 1.05), (1237, *_d)]
