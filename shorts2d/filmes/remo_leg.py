# legenda do filme do remo (tempos estimados; ajustar à voz do Paulo)
N = 1688
CY = 1400
q = lambda a, b, t: (a / 30, b / 30, t)
SEG = [q(3, 50, "Esse samurai foi / pro duelo da vida dele…"), q(52, 98, "com um *REMO!*"),
 q(107, 132, "O rival tinha a espada"), q(133, 162, "mais *COMPRIDA* / do Japão!"),
 q(170, 212, "O duelo era / numa *ILHA*,"), q(214, 258, "de manhã *CEDINHO.*"),
 q(265, 294, "O rival chega / na hora."), q(297, 326, "E *ESPERA.*"), q(329, 363, "Espera… *ESPERA…*"),
 q(369, 400, "E o samurai?"), q(402, 435, "Tava *DORMINDO!*"), q(441, 484, "Ele acorda *TARDE,*"),
 q(489, 530, "entra no barquinho…"), q(532, 579, "e talha uma *ARMA* / num *REMO* velho!"),
 q(585, 634, "É tipo chegar *ATRASADO* / na prova…"), q(637, 691, "com uma *BANANA* / na mão!"),
 q(697, 738, "O rival fica *FURIOSO,*"), q(740, 781, "e joga a *BAINHA* / da espada…"), q(787, 829, "no *MAR!*"),
 q(835, 878, "“Você já *PERDEU.*”"), q(880, 926, "“Quem vai vencer / não joga a bainha *FORA.*”"), q(931, 969, "Aí ele *EXPLODE!*"),
 q(975, 1028, "Os dois *CORREM…*"), q(1036, 1069, "*UM* golpe só."), q(1080, 1141, "E o rival / vai pro *CHÃO!*"),
 q(1147, 1176, "O atraso?"), q(1178, 1212, "Era o *PLANO!*"), q(1214, 1251, "Cansar e *IRRITAR* o rival."),
 q(1258, 1300, "E contam que o remo…"), q(1302, 1343, "era *MAIS COMPRIDO* / que a espada!"),
 q(1350, 1400, "Dizem que foram / mais de *SESSENTA* duelos…"), q(1402, 1461, "e *NENHUMA* derrota."),
 q(1468, 1490, "E aí:"), q(1491, 1538, "ele foi *GENIAL…*"), q(1540, 1585, "ou *TRAPACEIRO?*"),
 q(1591, 1628, "*COMENTA AÍ!*"), q(1630, 1685, "E se *INSCREVE!*")]
_d = ((1.0, 1.0, 1.0), (4, 3, 10), 1.06)
ACT = [(0, *_d), (N, *_d)]
