# A árvore que acendia sozinha: legenda palavra por palavra. s() soma as pausas inseridas em 3,25 e 28,56 s da voz crua.
N = 1569; CY = 1345
s = lambda t: round(t + (.35 if t > 3.25 else 0) + (.4 if t > 28.56 else 0), 3)
SEG = [(.08, 1.52, "No *escuro* / da selva,"), (1.68, 3.2, "uma árvore / *gigante…*"), (3.56, 4.92, "*ACENDEU* / sozinha!"), (5.39, 5.8, "*Colômbia,*"), (5.92, 6.92, "*2010.|dois-mil-e-dez*"), (7.28, 8.45, "O país vivia / uma *guerra*"), (8.52, 9.96, "de mais de / *quarenta* anos."),
 (10.32, 12.16, "E o exército teve / uma ideia *maluca:*"), (12.32, 13.28, "em vez de / *bomba…*"), (13.44, 14.4, "luz de / *NATAL!*"), (14.63, 15.66, "*Helicópteros* / levaram"), (15.68, 17.55, "soldados pra dentro / da *selva,*"), (17.64, 19.05, "e eles cobriram / uma *árvore*"), (19.12, 20.24, "de *23|vinte-e-três* *metros*"), (20.4, 22.3, "com *DUAS* *MIL* / luzinhas!"),
 (22.53, 24.28, "Depois, *apagaram* / tudo…"), (24.48, 25.45, "e foram / *embora.*"), (25.52, 26.6, "Aí, um / *guerrilheiro*"), (26.64, 27.85, "passava pela / *trilha…*"), (28.08, 30.0, "e a árvore inteira / *ACENDIA!*"), (30.2, 31.6, "Do lado, uma / *faixa:*"),
 (31.84, 33.5, "“Se o *Natal* pode / chegar à *selva,*"), (33.57, 35.89, "você também pode / *voltar* pra *casa.”*"), (35.95, 36.77, "Naquele *ano,*"), (36.91, 38.6, "*centenas* / largaram as armas."), (38.64, 39.96, "Foi por causa / da *luz?*"), (40.0, 42.09, "Até hoje, *ninguém* / tem certeza."),
 (42.16, 43.64, "Mas, no Natal / *seguinte,*"), (43.8, 45.28, "as famílias / mandaram *cartas…*"), (45.52, 46.43, "em bolas / de *luz,*"), (46.53, 47.6, "descendo / o *RIO!*"), (47.76, 49.16, "E alguém, / lá *longe,*"), (49.2, 50.19, "*abriu* uma…"), (50.32, 51.36, "e olhou pro / *escuro.*")]
SEG = [(s(a), s(b), t) for a, b, t in SEG]
_n = ((.98, 1.0, 1.04), (5, 7, 20), 1.05); _q = ((1.04, 1.0, .94), (14, 6, 10), 1.05)
ACT = [(0, *_n), (117, *_q), (172, *_n), (406, *_q), (442, *_n), (631, *_q), (703, *_n), (892, *_q), (1287, *_q), (1367, *_n)]
