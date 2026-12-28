# amostra do cenário desenhado: legenda do começo da pepita (0 a 10,43 s) + "é ouro!" (24,07 a 26,17 s puxado para 10,43 s)
import pepita_leg as P
N = 376; CY = P.CY; D = 409/30
SEG = [s for s in P.SEG if s[1] <= 10.4]+[(a-D, min(b-D, N/30), t) for a, b, t in P.SEG if 24 < a < 26]
ACT = [(0, *P.ACT[0][1:]), (N, *P.ACT[0][1:])]
