"""Error del ensamble por cruce de manos x ronda del
torneo (ola 85), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
completo: mano del favorito y del rival (R/L, campos
reales winner_hand/loser_hand) x tramo de ronda real
(round: temprana R128+R64, media R32+R16, tardia
QF+SF+F, resto RR/BR, agrupacion de la ola 44), sin
proxy. Revisado antes de construir: no existia manos x
ronda (manos solo ola 43, ronda sola ola 44, formato x
ronda ola 52, ronda x entrada del rival ola 73, manos x
nivel ola 84), asi que no hizo falta pivotar. La mano y
la ronda NO son componentes del ensamble, aunque quien
llega a rondas tardias ya gano partidos esa semana.
Fuera de las celdas, declarado: mano U o vacia.
Las 16 celdas tienen partidos en ambos periodos, pero
favorito L rival L es chico (minimo n=7 en resto
validacion): ruido declarado, no titular.

Titular honesto: temprano el modelo se queda corto entre
diestros y declara de mas entre zurdos, y replica.
Favorito R contra rival R en ronda temprana: +2,59 pp
validacion (n=1.671) a +1,45 pp test (n=2.508, Brier
0,209373); favorito L contra rival L temprana replica
negativo (-4,97 pp n=41 a -5,28 pp n=49) y en ronda
media tambien (-2,04 pp n=98 a -10,14 pp n=86, Brier
0,236166). Tarde todo se mueve: R contra L tardia voltea
(+2,53 a -4,20 pp), L contra R tardia voltea al reves
(-2,07 a +3,78 pp) y L contra L tardia se dispara chico
(+1,02 pp n=28 a +16,19 pp n=27): ruido declarado. El
resto RR/BR de L contra R voltea chico (+9,76 a -6,96
pp, n=39/70).
Confusores: ronda correlacionada con nivel, formato Bo5
y supervivencia dentro de la semana, mano con superficie,
celdas L-L chicas sin intervalos; diagnostico, no
recalibracion validada ni prueba causal de la mano.

Regenerable: python3 -m crossover
--export-handedness-round
docs/data/ensemble_handedness_round.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_tournament_round import ROUND_BINS
from .ensemble_surface_entry import PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

HAND_PAIRS = (("R", "R"), ("R", "L"), ("L", "R"),
              ("L", "L"))
# Tramos de ronda de la ola 44: temprana/media/tardia/
# resto (RR o BR).
ROUNDS = tuple(label for label, _codes in ROUND_BINS)
LABELS = tuple(f"favorito {fh}, rival {oh} {label}"
               for fh, oh in HAND_PAIRS
               for label in ROUNDS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_hand/loser_hand y round reales de la fuente, sin proxy; mano U/vacia fuera, declarado; tramos de ronda como en la ola 44 (resto agrupa RR/BR)', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito R, rival R temprana (R128+R64)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'temprana (R128+R64)', 'period': 'validación 2018-2021', 'n': 1671, 'brier': 0.205355, 'fav_win_rate': 0.6721, 'mean_p_fav': 0.6462, 'gap': 0.0259}, {'label': 'favorito R, rival R media (R32+R16)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'media (R32+R16)', 'period': 'validación 2018-2021', 'n': 3102, 'brier': 0.218701, 'fav_win_rate': 0.6451, 'mean_p_fav': 0.6388, 'gap': 0.0063}, {'label': 'favorito R, rival R tardía (QF+SF+F)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'tardía (QF+SF+F)', 'period': 'validación 2018-2021', 'n': 1147, 'brier': 0.219375, 'fav_win_rate': 0.6486, 'mean_p_fav': 0.6359, 'gap': 0.0127}, {'label': 'favorito R, rival R resto (RR o BR)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'resto (RR o BR)', 'period': 'validación 2018-2021', 'n': 338, 'brier': 0.198613, 'fav_win_rate': 0.6982, 'mean_p_fav': 0.6456, 'gap': 0.0526}, {'label': 'favorito R, rival L temprana (R128+R64)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'validación 2018-2021', 'n': 350, 'brier': 0.207954, 'fav_win_rate': 0.68, 'mean_p_fav': 0.6469, 'gap': 0.0331}, {'label': 'favorito R, rival L media (R32+R16)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'validación 2018-2021', 'n': 545, 'brier': 0.21629, 'fav_win_rate': 0.6532, 'mean_p_fav': 0.6418, 'gap': 0.0114}, {'label': 'favorito R, rival L tardía (QF+SF+F)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'validación 2018-2021', 'n': 167, 'brier': 0.214843, 'fav_win_rate': 0.6527, 'mean_p_fav': 0.6274, 'gap': 0.0253}, {'label': 'favorito R, rival L resto (RR o BR)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'validación 2018-2021', 'n': 49, 'brier': 0.21071, 'fav_win_rate': 0.6531, 'mean_p_fav': 0.645, 'gap': 0.0081}, {'label': 'favorito L, rival R temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'temprana (R128+R64)', 'period': 'validación 2018-2021', 'n': 226, 'brier': 0.204612, 'fav_win_rate': 0.6504, 'mean_p_fav': 0.6277, 'gap': 0.0227}, {'label': 'favorito L, rival R media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'media (R32+R16)', 'period': 'validación 2018-2021', 'n': 468, 'brier': 0.213716, 'fav_win_rate': 0.6261, 'mean_p_fav': 0.6268, 'gap': -0.0007}, {'label': 'favorito L, rival R tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'tardía (QF+SF+F)', 'period': 'validación 2018-2021', 'n': 169, 'brier': 0.217498, 'fav_win_rate': 0.6213, 'mean_p_fav': 0.642, 'gap': -0.0207}, {'label': 'favorito L, rival R resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'resto (RR o BR)', 'period': 'validación 2018-2021', 'n': 39, 'brier': 0.20122, 'fav_win_rate': 0.7692, 'mean_p_fav': 0.6716, 'gap': 0.0976}, {'label': 'favorito L, rival L temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'validación 2018-2021', 'n': 41, 'brier': 0.230282, 'fav_win_rate': 0.5854, 'mean_p_fav': 0.6351, 'gap': -0.0497}, {'label': 'favorito L, rival L media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'validación 2018-2021', 'n': 98, 'brier': 0.22359, 'fav_win_rate': 0.602, 'mean_p_fav': 0.6224, 'gap': -0.0204}, {'label': 'favorito L, rival L tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'validación 2018-2021', 'n': 28, 'brier': 0.221221, 'fav_win_rate': 0.6429, 'mean_p_fav': 0.6327, 'gap': 0.0102}, {'label': 'favorito L, rival L resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'validación 2018-2021', 'n': 7, 'brier': 0.252716, 'fav_win_rate': 0.2857, 'mean_p_fav': 0.6586, 'gap': -0.3729}, {'label': 'favorito R, rival R temprana (R128+R64)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 2508, 'brier': 0.209373, 'fav_win_rate': 0.6639, 'mean_p_fav': 0.6494, 'gap': 0.0145}, {'label': 'favorito R, rival R media (R32+R16)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 4063, 'brier': 0.212598, 'fav_win_rate': 0.6542, 'mean_p_fav': 0.6449, 'gap': 0.0093}, {'label': 'favorito R, rival R tardía (QF+SF+F)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 1474, 'brier': 0.213726, 'fav_win_rate': 0.6513, 'mean_p_fav': 0.6438, 'gap': 0.0075}, {'label': 'favorito R, rival R resto (RR o BR)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 464, 'brier': 0.213928, 'fav_win_rate': 0.6422, 'mean_p_fav': 0.647, 'gap': -0.0048}, {'label': 'favorito R, rival L temprana (R128+R64)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 408, 'brier': 0.215804, 'fav_win_rate': 0.6569, 'mean_p_fav': 0.6461, 'gap': 0.0108}, {'label': 'favorito R, rival L media (R32+R16)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 697, 'brier': 0.216207, 'fav_win_rate': 0.67, 'mean_p_fav': 0.6448, 'gap': 0.0252}, {'label': 'favorito R, rival L tardía (QF+SF+F)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 207, 'brier': 0.21727, 'fav_win_rate': 0.6087, 'mean_p_fav': 0.6507, 'gap': -0.042}, {'label': 'favorito R, rival L resto (RR o BR)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 67, 'brier': 0.212292, 'fav_win_rate': 0.6716, 'mean_p_fav': 0.6593, 'gap': 0.0123}, {'label': 'favorito L, rival R temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 374, 'brier': 0.220421, 'fav_win_rate': 0.6364, 'mean_p_fav': 0.629, 'gap': 0.0074}, {'label': 'favorito L, rival R media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 552, 'brier': 0.22615, 'fav_win_rate': 0.6178, 'mean_p_fav': 0.6179, 'gap': -0.0001}, {'label': 'favorito L, rival R tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 200, 'brier': 0.217971, 'fav_win_rate': 0.655, 'mean_p_fav': 0.6172, 'gap': 0.0378}, {'label': 'favorito L, rival R resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 70, 'brier': 0.254116, 'fav_win_rate': 0.5571, 'mean_p_fav': 0.6267, 'gap': -0.0696}, {'label': 'favorito L, rival L temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 49, 'brier': 0.216754, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6242, 'gap': -0.0528}, {'label': 'favorito L, rival L media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 86, 'brier': 0.236166, 'fav_win_rate': 0.5349, 'mean_p_fav': 0.6363, 'gap': -0.1014}, {'label': 'favorito L, rival L tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 27, 'brier': 0.197452, 'fav_win_rate': 0.7778, 'mean_p_fav': 0.6159, 'gap': 0.1619}, {'label': 'favorito L, rival L resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.228641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6092, 'gap': 0.0575}], 'excluded_other': {'validación 2018-2021': 0, 'test 2022-2026': 32}, 'bins': [{'label': 'favorito L, rival L temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'validación 2018-2021', 'n': 41, 'brier': 0.230282, 'fav_win_rate': 0.5854, 'mean_p_fav': 0.6351, 'gap': -0.0497}, {'label': 'favorito L, rival L media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'validación 2018-2021', 'n': 98, 'brier': 0.22359, 'fav_win_rate': 0.602, 'mean_p_fav': 0.6224, 'gap': -0.0204}, {'label': 'favorito L, rival L tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'validación 2018-2021', 'n': 28, 'brier': 0.221221, 'fav_win_rate': 0.6429, 'mean_p_fav': 0.6327, 'gap': 0.0102}, {'label': 'favorito L, rival L resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'validación 2018-2021', 'n': 7, 'brier': 0.252716, 'fav_win_rate': 0.2857, 'mean_p_fav': 0.6586, 'gap': -0.3729}, {'label': 'favorito L, rival L temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 49, 'brier': 0.216754, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6242, 'gap': -0.0528}, {'label': 'favorito L, rival L media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 86, 'brier': 0.236166, 'fav_win_rate': 0.5349, 'mean_p_fav': 0.6363, 'gap': -0.1014}, {'label': 'favorito L, rival L tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 27, 'brier': 0.197452, 'fav_win_rate': 0.7778, 'mean_p_fav': 0.6159, 'gap': 0.1619}, {'label': 'favorito L, rival L resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.228641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6092, 'gap': 0.0575}], 'headline': [{'label': 'favorito R, rival R temprana (R128+R64)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 2508, 'brier': 0.209373, 'fav_win_rate': 0.6639, 'mean_p_fav': 0.6494, 'gap': 0.0145}, {'label': 'favorito R, rival R media (R32+R16)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 4063, 'brier': 0.212598, 'fav_win_rate': 0.6542, 'mean_p_fav': 0.6449, 'gap': 0.0093}, {'label': 'favorito R, rival R tardía (QF+SF+F)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 1474, 'brier': 0.213726, 'fav_win_rate': 0.6513, 'mean_p_fav': 0.6438, 'gap': 0.0075}, {'label': 'favorito R, rival R resto (RR o BR)', 'fav_hand': 'R', 'rival_hand': 'R', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 464, 'brier': 0.213928, 'fav_win_rate': 0.6422, 'mean_p_fav': 0.647, 'gap': -0.0048}, {'label': 'favorito R, rival L temprana (R128+R64)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 408, 'brier': 0.215804, 'fav_win_rate': 0.6569, 'mean_p_fav': 0.6461, 'gap': 0.0108}, {'label': 'favorito R, rival L media (R32+R16)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 697, 'brier': 0.216207, 'fav_win_rate': 0.67, 'mean_p_fav': 0.6448, 'gap': 0.0252}, {'label': 'favorito R, rival L tardía (QF+SF+F)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 207, 'brier': 0.21727, 'fav_win_rate': 0.6087, 'mean_p_fav': 0.6507, 'gap': -0.042}, {'label': 'favorito R, rival L resto (RR o BR)', 'fav_hand': 'R', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 67, 'brier': 0.212292, 'fav_win_rate': 0.6716, 'mean_p_fav': 0.6593, 'gap': 0.0123}, {'label': 'favorito L, rival R temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 374, 'brier': 0.220421, 'fav_win_rate': 0.6364, 'mean_p_fav': 0.629, 'gap': 0.0074}, {'label': 'favorito L, rival R media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 552, 'brier': 0.22615, 'fav_win_rate': 0.6178, 'mean_p_fav': 0.6179, 'gap': -0.0001}, {'label': 'favorito L, rival R tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 200, 'brier': 0.217971, 'fav_win_rate': 0.655, 'mean_p_fav': 0.6172, 'gap': 0.0378}, {'label': 'favorito L, rival R resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'R', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 70, 'brier': 0.254116, 'fav_win_rate': 0.5571, 'mean_p_fav': 0.6267, 'gap': -0.0696}, {'label': 'favorito L, rival L temprana (R128+R64)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'temprana (R128+R64)', 'period': 'test 2022-2026', 'n': 49, 'brier': 0.216754, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6242, 'gap': -0.0528}, {'label': 'favorito L, rival L media (R32+R16)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'media (R32+R16)', 'period': 'test 2022-2026', 'n': 86, 'brier': 0.236166, 'fav_win_rate': 0.5349, 'mean_p_fav': 0.6363, 'gap': -0.1014}, {'label': 'favorito L, rival L tardía (QF+SF+F)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'tardía (QF+SF+F)', 'period': 'test 2022-2026', 'n': 27, 'brier': 0.197452, 'fav_win_rate': 0.7778, 'mean_p_fav': 0.6159, 'gap': 0.1619}, {'label': 'favorito L, rival L resto (RR o BR)', 'fav_hand': 'L', 'rival_hand': 'L', 'round_bin': 'resto (RR o BR)', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.228641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6092, 'gap': 0.0575}]}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mano_g,
    mano_p, ronda), muestra comun."""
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
                             (r.get("round")
                              or "").strip()))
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


def _round_bin(code):
    for label, codes in ROUND_BINS:
        if code in codes:
            return label
    return None


def _cell(label, fav_hand, rival_hand, round_bin, period, ps):
    m = _metrics(ps)
    return {"label": label, "fav_hand": fav_hand,
            "rival_hand": rival_hand, "round_bin": round_bin,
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
        for year, p, wh, lh, rd in data:
            if year in years:
                fh, oh = (wh, lh) if p >= 0.5 else (lh, wh)
                recs.append((p, fh, oh, _round_bin(rd)))
        excluded[period] = sum(
            1 for _p, fh, oh, _rb in recs
            if fh not in ("R", "L") or oh not in ("R", "L")
            or _rb is None)
        for fh, oh in HAND_PAIRS:
            for label in ROUNDS:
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
        "proxy": "winner_hand/loser_hand y round reales "
                 "de la fuente, sin proxy; mano U/vacia "
                 "fuera, declarado; tramos de ronda como "
                 "en la ola 44 (resto agrupa RR/BR)",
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
    """Celda real del cruce manos x ronda (16 celdas;
    indice 0 = favorito R, rival R temprana, el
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
