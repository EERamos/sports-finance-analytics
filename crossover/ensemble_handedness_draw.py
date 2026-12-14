"""Error del ensamble por cruce de manos x tamano del
cuadro (ola 86), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
completo: mano del favorito y del rival (R/L, campos
reales winner_hand/loser_hand) x tramo de cuadro real
(draw_size: grande 96+128, mediano 48-64, chico 28+32,
resto 24 o menos, agrupacion de la ola 45), sin proxy.
Revisado antes de construir: no existia manos x cuadro
(manos solo ola 43, cuadro solo ola 45, superficie x
cuadro ola 66, cuadro x entrada del rival ola 74, manos
x ronda ola 85), asi que no hizo falta pivotar. La mano
y el cuadro NO son componentes del ensamble, aunque un
cuadro grande mezcla mas rondas tempranas y campos mas
profundos. Fuera de las celdas, declarado: mano U o
vacia. Las 16 celdas tienen partidos en ambos periodos,
pero favorito L rival L es chico (minimo n=7 en resto
validacion): ruido declarado, no titular.

Titular honesto: en cuadro grande el modelo se queda
corto entre diestros y declara de mas entre zurdos, y
replica. Favorito R contra rival R grande: +3,01 pp
validacion (n=1.651) a +2,43 pp test (n=3.056, Brier
0,199920); favorito L contra rival L grande replica
negativo (-2,66 pp n=32 a -5,45 pp n=59) y en cuadro
chico tambien (-3,78 pp n=106 a -1,95 pp n=91). El
mediano L-L voltea chico (+3,84 pp n=29 a -16,13 pp
n=12) y el resto L-R voltea (+5,02 a -8,12 pp,
n=43/77): ruido declarado.
Confusores: cuadro correlacionado con nivel, formato
Bo5 y ronda, mano con superficie, celdas L-L chicas sin
intervalos; diagnostico, no recalibracion validada ni
prueba causal de la mano.

Regenerable: python3 -m crossover
--export-handedness-draw
docs/data/ensemble_handedness_draw.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_draw_size import DRAW_BINS, _in_bin
from .ensemble_surface_entry import PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

HAND_PAIRS = (("R", "R"), ("R", "L"), ("L", "R"),
              ("L", "L"))
# Tramos de cuadro de la ola 45: grande/mediano/
# chico/resto (24 o menos).
DRAWS = tuple(label for label, _sizes in DRAW_BINS)
LABELS = tuple(f"favorito {fh}, rival {oh} {label}"
               for fh, oh in HAND_PAIRS
               for label in DRAWS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_hand/loser_hand y draw_size reales de la fuente, sin proxy; mano U/vacia fuera, declarado; tramos de cuadro como en la ola 45 (resto 24 o menos)', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito R, rival R grande (96+128)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'grande (96+128)', 'period': 'validación 2018-2021', 'n': 1651, 'brier': 0.197481, 'fav_win_rate': 0.6959, 'mean_p_fav': 0.6658, 'gap': 0.0301}, {'label': 'favorito R, rival R mediano (48-64)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'mediano (48-64)', 'period': 'validación 2018-2021', 'n': 1322, 'brier': 0.21568, 'fav_win_rate': 0.6505, 'mean_p_fav': 0.6418, 'gap': 0.0087}, {'label': 'favorito R, rival R chico (28+32)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'chico (28+32)', 'period': 'validación 2018-2021', 'n': 2915, 'brier': 0.224546, 'fav_win_rate': 0.6309, 'mean_p_fav': 0.6249, 'gap': 0.006}, {'label': 'favorito R, rival R resto (24 o menos)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'resto (24 o menos)', 'period': 'validación 2018-2021', 'n': 370, 'brier': 0.201592, 'fav_win_rate': 0.6919, 'mean_p_fav': 0.647, 'gap': 0.0449}, {'label': 'favorito R, rival L grande (96+128)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'validación 2018-2021', 'n': 308, 'brier': 0.192005, 'fav_win_rate': 0.7175, 'mean_p_fav': 0.6653, 'gap': 0.0522}, {'label': 'favorito R, rival L mediano (48-64)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'validación 2018-2021', 'n': 228, 'brier': 0.218529, 'fav_win_rate': 0.6404, 'mean_p_fav': 0.6456, 'gap': -0.0052}, {'label': 'favorito R, rival L chico (28+32)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'validación 2018-2021', 'n': 523, 'brier': 0.22429, 'fav_win_rate': 0.6367, 'mean_p_fav': 0.6247, 'gap': 0.012}, {'label': 'favorito R, rival L resto (24 o menos)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'validación 2018-2021', 'n': 52, 'brier': 0.203846, 'fav_win_rate': 0.6731, 'mean_p_fav': 0.6482, 'gap': 0.0249}, {'label': 'favorito L, rival R grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'grande (96+128)', 'period': 'validación 2018-2021', 'n': 236, 'brier': 0.181574, 'fav_win_rate': 0.678, 'mean_p_fav': 0.6639, 'gap': 0.0141}, {'label': 'favorito L, rival R mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'mediano (48-64)', 'period': 'validación 2018-2021', 'n': 174, 'brier': 0.202445, 'fav_win_rate': 0.6839, 'mean_p_fav': 0.6672, 'gap': 0.0167}, {'label': 'favorito L, rival R chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'chico (28+32)', 'period': 'validación 2018-2021', 'n': 449, 'brier': 0.230823, 'fav_win_rate': 0.5902, 'mean_p_fav': 0.5975, 'gap': -0.0073}, {'label': 'favorito L, rival R resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'resto (24 o menos)', 'period': 'validación 2018-2021', 'n': 43, 'brier': 0.212782, 'fav_win_rate': 0.7209, 'mean_p_fav': 0.6707, 'gap': 0.0502}, {'label': 'favorito L, rival L grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'validación 2018-2021', 'n': 32, 'brier': 0.209443, 'fav_win_rate': 0.6562, 'mean_p_fav': 0.6828, 'gap': -0.0266}, {'label': 'favorito L, rival L mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'validación 2018-2021', 'n': 29, 'brier': 0.155763, 'fav_win_rate': 0.7241, 'mean_p_fav': 0.6857, 'gap': 0.0384}, {'label': 'favorito L, rival L chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'validación 2018-2021', 'n': 106, 'brier': 0.24838, 'fav_win_rate': 0.5566, 'mean_p_fav': 0.5944, 'gap': -0.0378}, {'label': 'favorito L, rival L resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'validación 2018-2021', 'n': 7, 'brier': 0.252716, 'fav_win_rate': 0.2857, 'mean_p_fav': 0.6586, 'gap': -0.3729}, {'label': 'favorito R, rival R grande (96+128)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 3056, 'brier': 0.19992, 'fav_win_rate': 0.6878, 'mean_p_fav': 0.6635, 'gap': 0.0243}, {'label': 'favorito R, rival R mediano (48-64)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 1099, 'brier': 0.214022, 'fav_win_rate': 0.6442, 'mean_p_fav': 0.6422, 'gap': 0.002}, {'label': 'favorito R, rival R chico (28+32)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 3849, 'brier': 0.220905, 'fav_win_rate': 0.6347, 'mean_p_fav': 0.6333, 'gap': 0.0014}, {'label': 'favorito R, rival R resto (24 o menos)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 505, 'brier': 0.211402, 'fav_win_rate': 0.6495, 'mean_p_fav': 0.6477, 'gap': 0.0018}, {'label': 'favorito R, rival L grande (96+128)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 494, 'brier': 0.202161, 'fav_win_rate': 0.6842, 'mean_p_fav': 0.6636, 'gap': 0.0206}, {'label': 'favorito R, rival L mediano (48-64)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 163, 'brier': 0.218883, 'fav_win_rate': 0.681, 'mean_p_fav': 0.6491, 'gap': 0.0319}, {'label': 'favorito R, rival L chico (28+32)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 651, 'brier': 0.225876, 'fav_win_rate': 0.6298, 'mean_p_fav': 0.6323, 'gap': -0.0025}, {'label': 'favorito R, rival L resto (24 o menos)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 71, 'brier': 0.216222, 'fav_win_rate': 0.662, 'mean_p_fav': 0.6572, 'gap': 0.0048}, {'label': 'favorito L, rival R grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 399, 'brier': 0.217932, 'fav_win_rate': 0.6416, 'mean_p_fav': 0.635, 'gap': 0.0066}, {'label': 'favorito L, rival R mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 143, 'brier': 0.222708, 'fav_win_rate': 0.6364, 'mean_p_fav': 0.6115, 'gap': 0.0249}, {'label': 'favorito L, rival R chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 577, 'brier': 0.226148, 'fav_win_rate': 0.6239, 'mean_p_fav': 0.6145, 'gap': 0.0094}, {'label': 'favorito L, rival R resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 77, 'brier': 0.251494, 'fav_win_rate': 0.5455, 'mean_p_fav': 0.6267, 'gap': -0.0812}, {'label': 'favorito L, rival L grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 59, 'brier': 0.221179, 'fav_win_rate': 0.5763, 'mean_p_fav': 0.6308, 'gap': -0.0545}, {'label': 'favorito L, rival L mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 12, 'brier': 0.291844, 'fav_win_rate': 0.5, 'mean_p_fav': 0.6613, 'gap': -0.1613}, {'label': 'favorito L, rival L chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 91, 'brier': 0.216602, 'fav_win_rate': 0.6044, 'mean_p_fav': 0.6239, 'gap': -0.0195}, {'label': 'favorito L, rival L resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.228641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6092, 'gap': 0.0575}], 'excluded_other': {'validación 2018-2021': 0, 'test 2022-2026': 32}, 'bins': [{'label': 'favorito L, rival L grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'validación 2018-2021', 'n': 32, 'brier': 0.209443, 'fav_win_rate': 0.6562, 'mean_p_fav': 0.6828, 'gap': -0.0266}, {'label': 'favorito L, rival L mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'validación 2018-2021', 'n': 29, 'brier': 0.155763, 'fav_win_rate': 0.7241, 'mean_p_fav': 0.6857, 'gap': 0.0384}, {'label': 'favorito L, rival L chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'validación 2018-2021', 'n': 106, 'brier': 0.24838, 'fav_win_rate': 0.5566, 'mean_p_fav': 0.5944, 'gap': -0.0378}, {'label': 'favorito L, rival L resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'validación 2018-2021', 'n': 7, 'brier': 0.252716, 'fav_win_rate': 0.2857, 'mean_p_fav': 0.6586, 'gap': -0.3729}, {'label': 'favorito L, rival L grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 59, 'brier': 0.221179, 'fav_win_rate': 0.5763, 'mean_p_fav': 0.6308, 'gap': -0.0545}, {'label': 'favorito L, rival L mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 12, 'brier': 0.291844, 'fav_win_rate': 0.5, 'mean_p_fav': 0.6613, 'gap': -0.1613}, {'label': 'favorito L, rival L chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 91, 'brier': 0.216602, 'fav_win_rate': 0.6044, 'mean_p_fav': 0.6239, 'gap': -0.0195}, {'label': 'favorito L, rival L resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.228641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6092, 'gap': 0.0575}], 'headline': [{'label': 'favorito R, rival R grande (96+128)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 3056, 'brier': 0.19992, 'fav_win_rate': 0.6878, 'mean_p_fav': 0.6635, 'gap': 0.0243}, {'label': 'favorito R, rival R mediano (48-64)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 1099, 'brier': 0.214022, 'fav_win_rate': 0.6442, 'mean_p_fav': 0.6422, 'gap': 0.002}, {'label': 'favorito R, rival R chico (28+32)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 3849, 'brier': 0.220905, 'fav_win_rate': 0.6347, 'mean_p_fav': 0.6333, 'gap': 0.0014}, {'label': 'favorito R, rival R resto (24 o menos)', 'fav_hand': 'R', 'rival_hand': 'R', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 505, 'brier': 0.211402, 'fav_win_rate': 0.6495, 'mean_p_fav': 0.6477, 'gap': 0.0018}, {'label': 'favorito R, rival L grande (96+128)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 494, 'brier': 0.202161, 'fav_win_rate': 0.6842, 'mean_p_fav': 0.6636, 'gap': 0.0206}, {'label': 'favorito R, rival L mediano (48-64)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 163, 'brier': 0.218883, 'fav_win_rate': 0.681, 'mean_p_fav': 0.6491, 'gap': 0.0319}, {'label': 'favorito R, rival L chico (28+32)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 651, 'brier': 0.225876, 'fav_win_rate': 0.6298, 'mean_p_fav': 0.6323, 'gap': -0.0025}, {'label': 'favorito R, rival L resto (24 o menos)', 'fav_hand': 'R', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 71, 'brier': 0.216222, 'fav_win_rate': 0.662, 'mean_p_fav': 0.6572, 'gap': 0.0048}, {'label': 'favorito L, rival R grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 399, 'brier': 0.217932, 'fav_win_rate': 0.6416, 'mean_p_fav': 0.635, 'gap': 0.0066}, {'label': 'favorito L, rival R mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 143, 'brier': 0.222708, 'fav_win_rate': 0.6364, 'mean_p_fav': 0.6115, 'gap': 0.0249}, {'label': 'favorito L, rival R chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 577, 'brier': 0.226148, 'fav_win_rate': 0.6239, 'mean_p_fav': 0.6145, 'gap': 0.0094}, {'label': 'favorito L, rival R resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'R', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 77, 'brier': 0.251494, 'fav_win_rate': 0.5455, 'mean_p_fav': 0.6267, 'gap': -0.0812}, {'label': 'favorito L, rival L grande (96+128)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'grande (96+128)', 'period': 'test 2022-2026', 'n': 59, 'brier': 0.221179, 'fav_win_rate': 0.5763, 'mean_p_fav': 0.6308, 'gap': -0.0545}, {'label': 'favorito L, rival L mediano (48-64)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'mediano (48-64)', 'period': 'test 2022-2026', 'n': 12, 'brier': 0.291844, 'fav_win_rate': 0.5, 'mean_p_fav': 0.6613, 'gap': -0.1613}, {'label': 'favorito L, rival L chico (28+32)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'chico (28+32)', 'period': 'test 2022-2026', 'n': 91, 'brier': 0.216602, 'fav_win_rate': 0.6044, 'mean_p_fav': 0.6239, 'gap': -0.0195}, {'label': 'favorito L, rival L resto (24 o menos)', 'fav_hand': 'L', 'rival_hand': 'L', 'draw_bin': 'resto (24 o menos)', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.228641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6092, 'gap': 0.0575}]}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mano_g,
    mano_p, cuadro), muestra comun."""
    elo, surf, last = {}, {}, {}
    serve, ret = {}, {}
    played = collections.Counter()
    data = []
    for r in rows:
        t = _ordinal(r["tourney_date"])
        for pid in (r["winner_id"], r["loser_id"]):
            if pid in elo:
                f = 0.5 ** (max(0, t - last[pid])
                            / (365.25 * HALF_LIFE))
                elo[pid] = 1500.0 + (elo[pid] - 1500.0) * f
                for s in surf.get(pid, {}):
                    surf[pid][s] = 1500.0 + (surf[pid][s]
                                             - 1500.0) * f
            last[pid] = t
        wn, ln = r["winner_id"], r["loser_id"]
        s = r["surface"] if r["surface"] in ("Hard", "Clay",
                                             "Grass") else "Hard"
        ew, el = elo.get(wn, 1500.0), elo.get(ln, 1500.0)
        sw = surf.get(wn, {}).get(s, 1500.0)
        sl = surf.get(ln, {}).get(s, 1500.0)
        diff = (1 - W_SURFACE) * (ew - el) \
            + W_SURFACE * (sw - sl)
        p_elo = 1.0 / (1.0 + 10.0 ** (-diff / 400.0))
        p_w = serve_point_prob(serve.get(wn, 0.0),
                               ret.get(ln, 0.0))
        p_l = serve_point_prob(serve.get(ln, 0.0),
                               ret.get(wn, 0.0))
        p_sr = match_prob(0.5 * (p_w + (1.0 - p_l)), BETA_SR)
        year = int(r["tourney_date"][:4])
        if year >= 2018 and played[wn] >= 10 \
                and played[ln] >= 10:
            try:
                wr = int(r["winner_rank"])
                lr = int(r["loser_rank"])
                draw = int(r["draw_size"])
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p,
                             (r.get("winner_hand")
                              or "").strip(),
                             (r.get("loser_hand")
                              or "").strip(),
                             draw))
        m = multiplier(ALPHA, r["_margin"])
        elo[wn] = ew + K_FIXED * m * (1.0 - p_elo)
        elo[ln] = el - K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(wn, {})[s] = sw + K_FIXED * m * (1.0 - p_elo)
        surf.setdefault(ln, {})[s] = sl - K_FIXED * m * (1.0 - p_elo)
        played[wn] += 1
        played[ln] += 1
        for pid, opp, pre, expected in (
                (wn, ln, "w", p_w), (ln, wn, "l", p_l)):
            sv = _num(r.get(pre + "_svpt"))
            w1 = _num(r.get(pre + "_1stWon"))
            w2 = _num(r.get(pre + "_2ndWon"))
            if sv and w1 is not None and w2 is not None:
                err = (w1 + w2) / sv - expected
                serve[pid] = serve.get(pid, 0.0) + K_SR * err
                ret[opp] = ret.get(opp, 0.0) - K_SR * err
    return data


def _draw_bin(draw):
    for label, sizes in DRAW_BINS:
        if _in_bin(draw, sizes):
            return label
    return None


def _cell(label, fav_hand, rival_hand, draw_bin, period, ps):
    m = _metrics(ps)
    return {"label": label, "fav_hand": fav_hand,
            "rival_hand": rival_hand, "draw_bin": draw_bin,
            "period": period, "n": m["n"],
            "brier": m["brier"],
            "fav_win_rate": m["fav_win_rate"],
            "mean_p_fav": m["mean_p_fav"],
            "gap": round(m["fav_win_rate"]
                         - m["mean_p_fav"], 6)}


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data = _collect(rows)
    signed, excluded = [], {}
    for period, years in PERIODS:
        recs = []
        for year, p, wh, lh, draw in data:
            if year in years:
                fh, oh = (wh, lh) if p >= 0.5 else (lh, wh)
                recs.append((p, fh, oh, _draw_bin(draw)))
        excluded[period] = sum(
            1 for _p, fh, oh, _db in recs
            if fh not in ("R", "L") or oh not in ("R", "L")
            or _db is None)
        for fh, oh in HAND_PAIRS:
            for label in DRAWS:
                ps = [p for p, a, b, rb in recs
                      if a == fh and b == oh and rb == label]
                if ps:
                    signed.append(_cell(
                        f"favorito {fh}, rival {oh} {label}",
                        fh, oh, label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["fav_hand"] == "L"
                     and r["rival_hand"] == "L"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "winner_hand/loser_hand y draw_size reales "
                 "de la fuente, sin proxy; mano U/vacia "
                 "fuera, declarado; tramos de cuadro como "
                 "en la ola 45 (resto 24 o menos)",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "sample": data["sample"], "signed": data["signed"],
        "excluded_other": data["excluded_other"],
        "bins": data["bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Celda real del cruce manos x cuadro (16 celdas;
    indice 0 = favorito R, rival R grande, el
    titular)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(LABELS):
        raise ValueError("celda fuera de la tabla")
    label = LABELS[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "excluded_other": REAL["excluded_other"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
