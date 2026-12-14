"""Error del ensamble por cruce de manos x nivel de
torneo (ola 84), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
completo: mano del favorito y del rival (R/L, campos
reales winner_hand/loser_hand) x nivel de torneo real
(tourney_level: G Grand Slam, M Masters 1000, A ATP
250/500, Otros D/F/O, agrupacion de la ola 31), sin
proxy. Revisado antes de construir: no existia
manos x nivel (manos solo ola 43, superficie x manos
ola 61, formato x manos ola 52, manos x entrada del
rival ola 83, nivel x brecha ola 31, nivel x entrada
del rival ola 72), asi que no hizo falta pivotar a
manos x ronda. La mano y el nivel NO son componentes
del ensamble. Fuera de las celdas, declarado: mano U o
vacia (0 validacion / 32 test). Las 16 celdas tienen
partidos en ambos periodos, pero favorito L rival L es
chico fuera de ATP 250/500 (minimo n=5 en Otros
validacion): ruido declarado, no titular.

Titular honesto: la timidez del ensamble en Grand Slam
aparece con las cuatro manos en test. Favorito R
contra rival R en Grand Slam: +5,42 pp validacion
(n=1.261) a +5,86 pp test (n=1.506, Brier 0,181047);
R contra L +8,99 a +4,06 pp, L contra R +4,82 a
+4,27 pp y L contra L voltea chico (-2,45 pp n=25 a
+3,42 pp n=31). El hueco entre zurdos vive en ATP
250/500: favorito L rival L -4,52 pp validacion
(n=119) a -3,45 pp test (n=100, Brier 0,220751),
replica. En Masters 1000, R-R y L-R replican negativos
chicos (-0,53 a -0,57 pp; -2,23 a -1,26 pp) mientras
R-L voltea (-3,93 a +2,67 pp) y L-L se desploma chico
(+6,96 pp n=25 a -16,47 pp n=34): ruido declarado.
Confusores: nivel correlacionado con formato Bo5,
superficie y calendario, mano con superficie, celdas
L-L chicas sin intervalos; diagnostico, no
recalibracion validada ni prueba causal de la mano.

Regenerable: python3 -m crossover
--export-handedness-level
docs/data/ensemble_handedness_level.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_level_gap import LEVELS
from .ensemble_surface_entry import PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

HAND_PAIRS = (("R", "R"), ("R", "L"), ("L", "R"),
              ("L", "L"))
LABELS = tuple(f"favorito {fh}, rival {oh} {label}"
               for fh, oh in HAND_PAIRS
               for _code, label in LEVELS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_hand/loser_hand y tourney_level reales de la fuente, sin proxy; mano U/vacia fuera, declarado; Otros agrupa D/F/O como en la ola 31', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito R, rival R Grand Slam (G)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'G', 'period': 'validación 2018-2021', 'n': 1261, 'brier': 0.186192, 'fav_win_rate': 0.7216, 'mean_p_fav': 0.6674, 'gap': 0.0542}, {'label': 'favorito R, rival R Masters 1000 (M)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'M', 'period': 'validación 2018-2021', 'n': 1295, 'brier': 0.219424, 'fav_win_rate': 0.6471, 'mean_p_fav': 0.6524, 'gap': -0.0053}, {'label': 'favorito R, rival R ATP 250/500 (A)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'A', 'period': 'validación 2018-2021', 'n': 3432, 'brier': 0.223412, 'fav_win_rate': 0.6326, 'mean_p_fav': 0.6262, 'gap': 0.0064}, {'label': 'favorito R, rival R Otros (D/F/O)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'X', 'period': 'validación 2018-2021', 'n': 270, 'brier': 0.202295, 'fav_win_rate': 0.6852, 'mean_p_fav': 0.6416, 'gap': 0.0436}, {'label': 'favorito R, rival L Grand Slam (G)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'G', 'period': 'validación 2018-2021', 'n': 224, 'brier': 0.18116, 'fav_win_rate': 0.7634, 'mean_p_fav': 0.6735, 'gap': 0.0899}, {'label': 'favorito R, rival L Masters 1000 (M)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'M', 'period': 'validación 2018-2021', 'n': 239, 'brier': 0.217991, 'fav_win_rate': 0.6109, 'mean_p_fav': 0.6502, 'gap': -0.0393}, {'label': 'favorito R, rival L ATP 250/500 (A)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'A', 'period': 'validación 2018-2021', 'n': 612, 'brier': 0.221857, 'fav_win_rate': 0.6471, 'mean_p_fav': 0.6271, 'gap': 0.02}, {'label': 'favorito R, rival L Otros (D/F/O)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'X', 'period': 'validación 2018-2021', 'n': 36, 'brier': 0.233598, 'fav_win_rate': 0.6111, 'mean_p_fav': 0.6257, 'gap': -0.0146}, {'label': 'favorito L, rival R Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'G', 'period': 'validación 2018-2021', 'n': 187, 'brier': 0.168646, 'fav_win_rate': 0.7219, 'mean_p_fav': 0.6737, 'gap': 0.0482}, {'label': 'favorito L, rival R Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'M', 'period': 'validación 2018-2021', 'n': 166, 'brier': 0.208493, 'fav_win_rate': 0.6386, 'mean_p_fav': 0.6609, 'gap': -0.0223}, {'label': 'favorito L, rival R ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'A', 'period': 'validación 2018-2021', 'n': 519, 'brier': 0.228235, 'fav_win_rate': 0.5992, 'mean_p_fav': 0.6059, 'gap': -0.0067}, {'label': 'favorito L, rival R Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'X', 'period': 'validación 2018-2021', 'n': 30, 'brier': 0.20885, 'fav_win_rate': 0.7667, 'mean_p_fav': 0.6584, 'gap': 0.1083}, {'label': 'favorito L, rival L Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'G', 'period': 'validación 2018-2021', 'n': 25, 'brier': 0.200041, 'fav_win_rate': 0.68, 'mean_p_fav': 0.7045, 'gap': -0.0245}, {'label': 'favorito L, rival L Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'M', 'period': 'validación 2018-2021', 'n': 25, 'brier': 0.158309, 'fav_win_rate': 0.76, 'mean_p_fav': 0.6904, 'gap': 0.0696}, {'label': 'favorito L, rival L ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'A', 'period': 'validación 2018-2021', 'n': 119, 'brier': 0.243527, 'fav_win_rate': 0.5546, 'mean_p_fav': 0.5998, 'gap': -0.0452}, {'label': 'favorito L, rival L Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'X', 'period': 'validación 2018-2021', 'n': 5, 'brier': 0.275629, 'fav_win_rate': 0.2, 'mean_p_fav': 0.6226, 'gap': -0.4226}, {'label': 'favorito R, rival R Grand Slam (G)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'G', 'period': 'test 2022-2026', 'n': 1506, 'brier': 0.181047, 'fav_win_rate': 0.7304, 'mean_p_fav': 0.6718, 'gap': 0.0586}, {'label': 'favorito R, rival R Masters 1000 (M)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'M', 'period': 'test 2022-2026', 'n': 2267, 'brier': 0.217263, 'fav_win_rate': 0.6484, 'mean_p_fav': 0.6541, 'gap': -0.0057}, {'label': 'favorito R, rival R ATP 250/500 (A)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'A', 'period': 'test 2022-2026', 'n': 4347, 'brier': 0.220294, 'fav_win_rate': 0.6342, 'mean_p_fav': 0.6332, 'gap': 0.001}, {'label': 'favorito R, rival R Otros (D/F/O)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'X', 'period': 'test 2022-2026', 'n': 389, 'brier': 0.206638, 'fav_win_rate': 0.653, 'mean_p_fav': 0.6455, 'gap': 0.0075}, {'label': 'favorito R, rival L Grand Slam (G)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'G', 'period': 'test 2022-2026', 'n': 259, 'brier': 0.189356, 'fav_win_rate': 0.7104, 'mean_p_fav': 0.6698, 'gap': 0.0406}, {'label': 'favorito R, rival L Masters 1000 (M)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'M', 'period': 'test 2022-2026', 'n': 325, 'brier': 0.211878, 'fav_win_rate': 0.6831, 'mean_p_fav': 0.6564, 'gap': 0.0267}, {'label': 'favorito R, rival L ATP 250/500 (A)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'A', 'period': 'test 2022-2026', 'n': 739, 'brier': 0.227034, 'fav_win_rate': 0.6265, 'mean_p_fav': 0.6339, 'gap': -0.0074}, {'label': 'favorito R, rival L Otros (D/F/O)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'X', 'period': 'test 2022-2026', 'n': 56, 'brier': 0.218946, 'fav_win_rate': 0.6607, 'mean_p_fav': 0.6543, 'gap': 0.0064}, {'label': 'favorito L, rival R Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'G', 'period': 'test 2022-2026', 'n': 201, 'brier': 0.197405, 'fav_win_rate': 0.6816, 'mean_p_fav': 0.6389, 'gap': 0.0427}, {'label': 'favorito L, rival R Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'M', 'period': 'test 2022-2026', 'n': 286, 'brier': 0.236246, 'fav_win_rate': 0.6119, 'mean_p_fav': 0.6245, 'gap': -0.0126}, {'label': 'favorito L, rival R ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'A', 'period': 'test 2022-2026', 'n': 645, 'brier': 0.226116, 'fav_win_rate': 0.6171, 'mean_p_fav': 0.6142, 'gap': 0.0029}, {'label': 'favorito L, rival R Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'X', 'period': 'test 2022-2026', 'n': 64, 'brier': 0.2432, 'fav_win_rate': 0.6094, 'mean_p_fav': 0.6318, 'gap': -0.0224}, {'label': 'favorito L, rival L Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'G', 'period': 'test 2022-2026', 'n': 31, 'brier': 0.181022, 'fav_win_rate': 0.6774, 'mean_p_fav': 0.6432, 'gap': 0.0342}, {'label': 'favorito L, rival L Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'M', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.279125, 'fav_win_rate': 0.4706, 'mean_p_fav': 0.6353, 'gap': -0.1647}, {'label': 'favorito L, rival L ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'A', 'period': 'test 2022-2026', 'n': 100, 'brier': 0.220751, 'fav_win_rate': 0.59, 'mean_p_fav': 0.6245, 'gap': -0.0345}, {'label': 'favorito L, rival L Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'X', 'period': 'test 2022-2026', 'n': 6, 'brier': 0.19054, 'fav_win_rate': 0.8333, 'mean_p_fav': 0.5706, 'gap': 0.2627}], 'excluded_other': {'validación 2018-2021': 0, 'test 2022-2026': 32}, 'bins': [{'label': 'favorito L, rival L Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'G', 'period': 'validación 2018-2021', 'n': 25, 'brier': 0.200041, 'fav_win_rate': 0.68, 'mean_p_fav': 0.7045, 'gap': -0.0245}, {'label': 'favorito L, rival L Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'M', 'period': 'validación 2018-2021', 'n': 25, 'brier': 0.158309, 'fav_win_rate': 0.76, 'mean_p_fav': 0.6904, 'gap': 0.0696}, {'label': 'favorito L, rival L ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'A', 'period': 'validación 2018-2021', 'n': 119, 'brier': 0.243527, 'fav_win_rate': 0.5546, 'mean_p_fav': 0.5998, 'gap': -0.0452}, {'label': 'favorito L, rival L Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'X', 'period': 'validación 2018-2021', 'n': 5, 'brier': 0.275629, 'fav_win_rate': 0.2, 'mean_p_fav': 0.6226, 'gap': -0.4226}, {'label': 'favorito L, rival L Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'G', 'period': 'test 2022-2026', 'n': 31, 'brier': 0.181022, 'fav_win_rate': 0.6774, 'mean_p_fav': 0.6432, 'gap': 0.0342}, {'label': 'favorito L, rival L Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'M', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.279125, 'fav_win_rate': 0.4706, 'mean_p_fav': 0.6353, 'gap': -0.1647}, {'label': 'favorito L, rival L ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'A', 'period': 'test 2022-2026', 'n': 100, 'brier': 0.220751, 'fav_win_rate': 0.59, 'mean_p_fav': 0.6245, 'gap': -0.0345}, {'label': 'favorito L, rival L Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'X', 'period': 'test 2022-2026', 'n': 6, 'brier': 0.19054, 'fav_win_rate': 0.8333, 'mean_p_fav': 0.5706, 'gap': 0.2627}], 'headline': [{'label': 'favorito R, rival R Grand Slam (G)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'G', 'period': 'test 2022-2026', 'n': 1506, 'brier': 0.181047, 'fav_win_rate': 0.7304, 'mean_p_fav': 0.6718, 'gap': 0.0586}, {'label': 'favorito R, rival R Masters 1000 (M)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'M', 'period': 'test 2022-2026', 'n': 2267, 'brier': 0.217263, 'fav_win_rate': 0.6484, 'mean_p_fav': 0.6541, 'gap': -0.0057}, {'label': 'favorito R, rival R ATP 250/500 (A)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'A', 'period': 'test 2022-2026', 'n': 4347, 'brier': 0.220294, 'fav_win_rate': 0.6342, 'mean_p_fav': 0.6332, 'gap': 0.001}, {'label': 'favorito R, rival R Otros (D/F/O)', 'fav_hand': 'R', 'rival_hand': 'R', 'level': 'X', 'period': 'test 2022-2026', 'n': 389, 'brier': 0.206638, 'fav_win_rate': 0.653, 'mean_p_fav': 0.6455, 'gap': 0.0075}, {'label': 'favorito R, rival L Grand Slam (G)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'G', 'period': 'test 2022-2026', 'n': 259, 'brier': 0.189356, 'fav_win_rate': 0.7104, 'mean_p_fav': 0.6698, 'gap': 0.0406}, {'label': 'favorito R, rival L Masters 1000 (M)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'M', 'period': 'test 2022-2026', 'n': 325, 'brier': 0.211878, 'fav_win_rate': 0.6831, 'mean_p_fav': 0.6564, 'gap': 0.0267}, {'label': 'favorito R, rival L ATP 250/500 (A)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'A', 'period': 'test 2022-2026', 'n': 739, 'brier': 0.227034, 'fav_win_rate': 0.6265, 'mean_p_fav': 0.6339, 'gap': -0.0074}, {'label': 'favorito R, rival L Otros (D/F/O)', 'fav_hand': 'R', 'rival_hand': 'L', 'level': 'X', 'period': 'test 2022-2026', 'n': 56, 'brier': 0.218946, 'fav_win_rate': 0.6607, 'mean_p_fav': 0.6543, 'gap': 0.0064}, {'label': 'favorito L, rival R Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'G', 'period': 'test 2022-2026', 'n': 201, 'brier': 0.197405, 'fav_win_rate': 0.6816, 'mean_p_fav': 0.6389, 'gap': 0.0427}, {'label': 'favorito L, rival R Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'M', 'period': 'test 2022-2026', 'n': 286, 'brier': 0.236246, 'fav_win_rate': 0.6119, 'mean_p_fav': 0.6245, 'gap': -0.0126}, {'label': 'favorito L, rival R ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'A', 'period': 'test 2022-2026', 'n': 645, 'brier': 0.226116, 'fav_win_rate': 0.6171, 'mean_p_fav': 0.6142, 'gap': 0.0029}, {'label': 'favorito L, rival R Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'R', 'level': 'X', 'period': 'test 2022-2026', 'n': 64, 'brier': 0.2432, 'fav_win_rate': 0.6094, 'mean_p_fav': 0.6318, 'gap': -0.0224}, {'label': 'favorito L, rival L Grand Slam (G)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'G', 'period': 'test 2022-2026', 'n': 31, 'brier': 0.181022, 'fav_win_rate': 0.6774, 'mean_p_fav': 0.6432, 'gap': 0.0342}, {'label': 'favorito L, rival L Masters 1000 (M)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'M', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.279125, 'fav_win_rate': 0.4706, 'mean_p_fav': 0.6353, 'gap': -0.1647}, {'label': 'favorito L, rival L ATP 250/500 (A)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'A', 'period': 'test 2022-2026', 'n': 100, 'brier': 0.220751, 'fav_win_rate': 0.59, 'mean_p_fav': 0.6245, 'gap': -0.0345}, {'label': 'favorito L, rival L Otros (D/F/O)', 'fav_hand': 'L', 'rival_hand': 'L', 'level': 'X', 'period': 'test 2022-2026', 'n': 6, 'brier': 0.19054, 'fav_win_rate': 0.8333, 'mean_p_fav': 0.5706, 'gap': 0.2627}]}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mano_g,
    mano_p, nivel), muestra comun."""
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
                             (r.get("tourney_level")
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


def _level(code):
    return code if code in ("G", "M", "A") else "X"


def _cell(label, fav_hand, rival_hand, level, period, ps):
    m = _metrics(ps)
    return {"label": label, "fav_hand": fav_hand,
            "rival_hand": rival_hand, "level": level,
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
        for year, p, wh, lh, lv in data:
            if year in years:
                fh, oh = (wh, lh) if p >= 0.5 else (lh, wh)
                recs.append((p, fh, oh, _level(lv)))
        excluded[period] = sum(
            1 for _p, fh, oh, _lv in recs
            if fh not in ("R", "L") or oh not in ("R", "L"))
        for fh, oh in HAND_PAIRS:
            for code, label in LEVELS:
                ps = [p for p, a, b, lv in recs
                      if a == fh and b == oh and lv == code]
                if ps:
                    signed.append(_cell(
                        f"favorito {fh}, rival {oh} {label}",
                        fh, oh, code, period, ps))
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
        "proxy": "winner_hand/loser_hand y tourney_level "
                 "reales de la fuente, sin proxy; mano "
                 "U/vacia fuera, declarado; Otros agrupa "
                 "D/F/O como en la ola 31",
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
    """Celda real del cruce manos x nivel (16 celdas;
    indice 0 = favorito R, rival R Grand Slam (G), el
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
