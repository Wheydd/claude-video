# legenda do filme do caixa (tempos estimados; ajustar à voz do Paulo)
N = 1860
CY = 1345
q = lambda a, b, t: (a / 30, b / 30, t)
SEG = [q(3, 40, "O saldo dele / era de *TRÊS* dólares."), q(42, 76, "Ele pediu cem…"), q(118, 172, "e o caixa *DEU!*"),
 q(178, 268, "Austrália, / dois mil e onze."), q(272, 306, "É madrugada, e um garçom"), q(307, 352, "olha praquela nota / sem *ENTENDER* nada."),
 q(357, 388, "“Será que *BUGOU?*”"), q(389, 408, "Ele pede de novo…"), q(411, 463, "e sai *MAIS!*"),
 q(467, 518, "É tipo achar / uma torneira aberta…"), q(520, 566, "só que de *DINHEIRO!*"), q(570, 594, "Aí ele se solta:"), q(595, 630, "*HOTEL* de luxo,"),
 q(634, 694, "*JANTAR* / pra turma toda,"), q(698, 748, "*FACULDADE* / dos amigos…"), q(752, 805, "e um *JATINHO* lotado,"), q(806, 856, "rumo a uma *ILHA!*"),
 q(860, 890, "E o banco?"), q(892, 930, "Nem *PERCEBE!*"), q(934, 978, "Quatro meses depois, / dizem que a conta"), q(980, 1046, "passou de um *MILHÃO* / e meio de dólares."),
 q(1050, 1106, "E ele já / *NÃO DORME:*"), q(1110, 1132, "qualquer batida na porta…"), q(1134, 1159, "é a *POLÍCIA?*"),
 q(1162, 1190, "Então ele para…"), q(1191, 1227, "e conta tudo / pro *BANCO!*"), q(1231, 1270, "Só que *NINGUÉM* / vem prender!"), q(1273, 1310, "Passa um ano…"), q(1312, 1354, "passam *DOIS!*"),
 q(1359, 1392, "Ele cansa de esperar…"), q(1393, 1440, "e confessa / na *TELEVISÃO!*"), q(1444, 1492, "Aí, sim: / *CENTO E ONZE* acusações…"), q(1496, 1536, "e um ano / de *CADEIA.*"),
 q(1541, 1596, "Hoje, ele voltou / a *SERVIR MESA.*"), q(1601, 1636, "Agora, sem mentir:"), q(1637, 1666, "o caixa te dá *MIL REAIS*"), q(1667, 1698, "que *NÃO SÃO* seus."),
 q(1702, 1732, "Você *DEVOLVE…*"), q(1734, 1768, "ou fica / *QUIETINHO?*"), q(1772, 1798, "*COMENTA AÍ!*"), q(1799, 1822, "E se *INSCREVE…*"), q(1823, 1857, "quero ver quem é / *HONESTO* nesse canal!")]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
