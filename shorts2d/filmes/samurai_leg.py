# legenda da prévia do samurai (sem voz: tempos de leitura)
N = 900
def CY(t, n): return 1440 if n == 1 else 1467
SEG = [
 (0.15, 1.35, 'Ele tinha que cortar'), (1.40, 2.75, '*MIL* bambus…'), (2.85, 4.90, 'com *UM* só golpe.'),
 (5.10, 7.75, 'O *RIVAL* riu / na cara dele.'), (7.95, 9.30, 'O *MESTRE* só disse:'), (9.35, 10.95, '“Escuta a *CHUVA…*”'),
 (11.20, 13.10, 'Uma gota caiu…'), (13.20, 14.05, 'e se *PARTIU* / no fio da espada.'), (14.25, 16.25, 'Ele *RESPIROU…*'),
 (18.65, 20.60, 'E *NADA* caiu.'), (20.80, 22.45, 'O rival *GARGALHOU…*'), (22.60, 24.15, 'até ele *GUARDAR* / a espada.'),
 (27.85, 29.90, 'E não foi *SÓ* / o bambu…'),
]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
RITMO = .4  # sem voz: as palavras entram mais rápido que a duração da cartela
