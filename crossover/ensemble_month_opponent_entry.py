"""Error del ensamble por mes x entrada del rival
(ola 76), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce mes de
inicio del torneo (tourney_date, declarado: un torneo
que cruza de mes atribuye todos sus partidos al mes de
inicio, no al dia real) x tipo de entrada DEL RIVAL, el
no favorito (directo/Q/WC/LL, campos reales
winner_entry/loser_entry). Distinto de mes/temporada
solo (ola 47), de superficie x mes (ola 68) y de indoor
proxy x entrada del rival (ola 75). Muestra comun
19.732; rivales con otro codigo fuera de las celdas
(175 validacion, 205 test), declarado. Ninguna celda
vacia de las 48 por periodo, pero diciembre y noviembre
son chicos: la mas chica es dic rival LL en test (n=2),
declarado y sin titular.

Titular honesto: contra rival Q el favorito rinde por
debajo de lo declarado en 10 de los 12 meses de test.
Ene rival Q -7,61 pp test (n=170, Brier 0,232149) y ago
rival Q -7,58 pp (n=130) son las brechas grandes con n
decente, pero ambas voltean desde validacion (+0,08 y
+2,04 pp): no replican. Sep rival Q si replica
negativo (-12,43 pp validacion n=104 a -6,22 pp test
n=77) y mar rival Q tambien (-7,07 a -1,40 pp). Solo
jun (+2,11 pp, n=113) y dic (+7,35 pp, n=9, chica)
quedan positivos en test. Rival directo es positivo en
9 de 12 meses de test. Confusores: mes de inicio (no
dia del partido), composicion de torneos y superficies
por mes, entrada del rival correlacionada con la del
favorito, celdas chicas en nov/dic, sin intervalos;
diagnostico, no recalibracion validada ni prueba causal
del mes.
Regenerable: python3 -m crossover
--export-month-opponent-entry
docs/data/ensemble_month_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_month_season import MONTHS
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"{mo} rival {name}"
               for mo in MONTHS
               for _e, name in ENTRY_BINS)

REAL = {
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)',
 'license': 'CC BY-NC-SA 4.0',
 'proxy': 'mes = mes de inicio del torneo (tourney_date, declarado: un torneo que cruza de mes atribuye todos sus partidos al mes de inicio); winner_entry/loser_entry del rival (no favorito) reales de la fuente',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45},
 'matches': 31860,
 'cutoff': '2026-05-25',
 'sample': 19732,
 'signed': [
  {'label': 'ene rival directo', 'month': 1, 'month_name': 'ene', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 548, 'brier': 0.20354, 'fav_win_rate': 0.6606, 'mean_p_fav': 0.6517, 'gap': 0.0089},
  {'label': 'ene rival Q', 'month': 1, 'month_name': 'ene', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 78, 'brier': 0.204582, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6659, 'gap': 0.0008},
  {'label': 'ene rival WC', 'month': 1, 'month_name': 'ene', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 38, 'brier': 0.199908, 'fav_win_rate': 0.6842, 'mean_p_fav': 0.6938, 'gap': -0.0096},
  {'label': 'ene rival LL', 'month': 1, 'month_name': 'ene', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 15, 'brier': 0.156865, 'fav_win_rate': 0.8667, 'mean_p_fav': 0.6517, 'gap': 0.215},
  {'label': 'feb rival directo', 'month': 2, 'month_name': 'feb', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 902, 'brier': 0.217761, 'fav_win_rate': 0.6452, 'mean_p_fav': 0.627, 'gap': 0.0182},
  {'label': 'feb rival Q', 'month': 2, 'month_name': 'feb', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 150, 'brier': 0.212429, 'fav_win_rate': 0.66, 'mean_p_fav': 0.6527, 'gap': 0.0073},
  {'label': 'feb rival WC', 'month': 2, 'month_name': 'feb', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 72, 'brier': 0.240872, 'fav_win_rate': 0.5972, 'mean_p_fav': 0.6444, 'gap': -0.0472},
  {'label': 'feb rival LL', 'month': 2, 'month_name': 'feb', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 38, 'brier': 0.160248, 'fav_win_rate': 0.8158, 'mean_p_fav': 0.6617, 'gap': 0.1541},
  {'label': 'mar rival directo', 'month': 3, 'month_name': 'mar', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 485, 'brier': 0.230412, 'fav_win_rate': 0.6082, 'mean_p_fav': 0.6459, 'gap': -0.0377},
  {'label': 'mar rival Q', 'month': 3, 'month_name': 'mar', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 104, 'brier': 0.244143, 'fav_win_rate': 0.5865, 'mean_p_fav': 0.6572, 'gap': -0.0707},
  {'label': 'mar rival WC', 'month': 3, 'month_name': 'mar', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 34, 'brier': 0.242873, 'fav_win_rate': 0.6176, 'mean_p_fav': 0.6509, 'gap': -0.0333},
  {'label': 'mar rival LL', 'month': 3, 'month_name': 'mar', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 13, 'brier': 0.221106, 'fav_win_rate': 0.7692, 'mean_p_fav': 0.6481, 'gap': 0.1211},
  {'label': 'abr rival directo', 'month': 4, 'month_name': 'abr', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 512, 'brier': 0.227506, 'fav_win_rate': 0.5996, 'mean_p_fav': 0.6197, 'gap': -0.0201},
  {'label': 'abr rival Q', 'month': 4, 'month_name': 'abr', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 92, 'brier': 0.215888, 'fav_win_rate': 0.6848, 'mean_p_fav': 0.6414, 'gap': 0.0434},
  {'label': 'abr rival WC', 'month': 4, 'month_name': 'abr', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 48, 'brier': 0.208207, 'fav_win_rate': 0.6875, 'mean_p_fav': 0.6325, 'gap': 0.055},
  {'label': 'abr rival LL', 'month': 4, 'month_name': 'abr', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 36, 'brier': 0.228915, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6608, 'gap': 0.0059},
  {'label': 'may rival directo', 'month': 5, 'month_name': 'may', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 633, 'brier': 0.196141, 'fav_win_rate': 0.7014, 'mean_p_fav': 0.646, 'gap': 0.0554},
  {'label': 'may rival Q', 'month': 5, 'month_name': 'may', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 122, 'brier': 0.20555, 'fav_win_rate': 0.6721, 'mean_p_fav': 0.6713, 'gap': 0.0008},
  {'label': 'may rival WC', 'month': 5, 'month_name': 'may', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 43, 'brier': 0.200508, 'fav_win_rate': 0.6744, 'mean_p_fav': 0.6634, 'gap': 0.011},
  {'label': 'may rival LL', 'month': 5, 'month_name': 'may', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 22, 'brier': 0.209846, 'fav_win_rate': 0.7273, 'mean_p_fav': 0.6462, 'gap': 0.0811},
  {'label': 'jun rival directo', 'month': 6, 'month_name': 'jun', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 400, 'brier': 0.218372, 'fav_win_rate': 0.6475, 'mean_p_fav': 0.6158, 'gap': 0.0317},
  {'label': 'jun rival Q', 'month': 6, 'month_name': 'jun', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 85, 'brier': 0.211099, 'fav_win_rate': 0.6706, 'mean_p_fav': 0.6627, 'gap': 0.0079},
  {'label': 'jun rival WC', 'month': 6, 'month_name': 'jun', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 42, 'brier': 0.222094, 'fav_win_rate': 0.6429, 'mean_p_fav': 0.6463, 'gap': -0.0034},
  {'label': 'jun rival LL', 'month': 6, 'month_name': 'jun', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 17, 'brier': 0.178167, 'fav_win_rate': 0.7647, 'mean_p_fav': 0.6173, 'gap': 0.1474},
  {'label': 'jul rival directo', 'month': 7, 'month_name': 'jul', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 682, 'brier': 0.220633, 'fav_win_rate': 0.6349, 'mean_p_fav': 0.6306, 'gap': 0.0043},
  {'label': 'jul rival Q', 'month': 7, 'month_name': 'jul', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 123, 'brier': 0.250753, 'fav_win_rate': 0.561, 'mean_p_fav': 0.6454, 'gap': -0.0844},
  {'label': 'jul rival WC', 'month': 7, 'month_name': 'jul', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 54, 'brier': 0.201967, 'fav_win_rate': 0.7222, 'mean_p_fav': 0.6321, 'gap': 0.0901},
  {'label': 'jul rival LL', 'month': 7, 'month_name': 'jul', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 26, 'brier': 0.277332, 'fav_win_rate': 0.5769, 'mean_p_fav': 0.6507, 'gap': -0.0738},
  {'label': 'ago rival directo', 'month': 8, 'month_name': 'ago', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 771, 'brier': 0.206705, 'fav_win_rate': 0.6783, 'mean_p_fav': 0.6408, 'gap': 0.0375},
  {'label': 'ago rival Q', 'month': 8, 'month_name': 'ago', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 134, 'brier': 0.191187, 'fav_win_rate': 0.694, 'mean_p_fav': 0.6736, 'gap': 0.0204},
  {'label': 'ago rival WC', 'month': 8, 'month_name': 'ago', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 44, 'brier': 0.197016, 'fav_win_rate': 0.6136, 'mean_p_fav': 0.6758, 'gap': -0.0622},
  {'label': 'ago rival LL', 'month': 8, 'month_name': 'ago', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 34, 'brier': 0.181438, 'fav_win_rate': 0.7059, 'mean_p_fav': 0.6724, 'gap': 0.0335},
  {'label': 'sep rival directo', 'month': 9, 'month_name': 'sep', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 446, 'brier': 0.216601, 'fav_win_rate': 0.6457, 'mean_p_fav': 0.6204, 'gap': 0.0253},
  {'label': 'sep rival Q', 'month': 9, 'month_name': 'sep', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 104, 'brier': 0.232095, 'fav_win_rate': 0.5288, 'mean_p_fav': 0.6531, 'gap': -0.1243},
  {'label': 'sep rival WC', 'month': 9, 'month_name': 'sep', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 50, 'brier': 0.216502, 'fav_win_rate': 0.64, 'mean_p_fav': 0.6653, 'gap': -0.0253},
  {'label': 'sep rival LL', 'month': 9, 'month_name': 'sep', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 19, 'brier': 0.262171, 'fav_win_rate': 0.5263, 'mean_p_fav': 0.6327, 'gap': -0.1064},
  {'label': 'oct rival directo', 'month': 10, 'month_name': 'oct', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 607, 'brier': 0.211819, 'fav_win_rate': 0.6738, 'mean_p_fav': 0.6281, 'gap': 0.0457},
  {'label': 'oct rival Q', 'month': 10, 'month_name': 'oct', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 150, 'brier': 0.208797, 'fav_win_rate': 0.66, 'mean_p_fav': 0.6454, 'gap': 0.0146},
  {'label': 'oct rival WC', 'month': 10, 'month_name': 'oct', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 61, 'brier': 0.196021, 'fav_win_rate': 0.7049, 'mean_p_fav': 0.6746, 'gap': 0.0303},
  {'label': 'oct rival LL', 'month': 10, 'month_name': 'oct', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 35, 'brier': 0.193937, 'fav_win_rate': 0.7143, 'mean_p_fav': 0.676, 'gap': 0.0383},
  {'label': 'nov rival directo', 'month': 11, 'month_name': 'nov', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 279, 'brier': 0.206932, 'fav_win_rate': 0.6882, 'mean_p_fav': 0.6463, 'gap': 0.0419},
  {'label': 'nov rival Q', 'month': 11, 'month_name': 'nov', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 26, 'brier': 0.213677, 'fav_win_rate': 0.6154, 'mean_p_fav': 0.6812, 'gap': -0.0658},
  {'label': 'nov rival WC', 'month': 11, 'month_name': 'nov', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 6, 'brier': 0.175241, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6934, 'gap': -0.0267},
  {'label': 'nov rival LL', 'month': 11, 'month_name': 'nov', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 15, 'brier': 0.239387, 'fav_win_rate': 0.6, 'mean_p_fav': 0.7089, 'gap': -0.1089},
  {'label': 'dic rival directo', 'month': 12, 'month_name': 'dic', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 61, 'brier': 0.187574, 'fav_win_rate': 0.7049, 'mean_p_fav': 0.6623, 'gap': 0.0426},
  {'label': 'dic rival Q', 'month': 12, 'month_name': 'dic', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 6, 'brier': 0.234008, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.686, 'gap': -0.0193},
  {'label': 'dic rival WC', 'month': 12, 'month_name': 'dic', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 5, 'brier': 0.156176, 'fav_win_rate': 0.8, 'mean_p_fav': 0.6307, 'gap': 0.1693},
  {'label': 'dic rival LL', 'month': 12, 'month_name': 'dic', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 3, 'brier': 0.084534, 'fav_win_rate': 1.0, 'mean_p_fav': 0.72, 'gap': 0.28},
  {'label': 'ene rival directo', 'month': 1, 'month_name': 'ene', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 966, 'brier': 0.20105, 'fav_win_rate': 0.6749, 'mean_p_fav': 0.6481, 'gap': 0.0268},
  {'label': 'ene rival Q', 'month': 1, 'month_name': 'ene', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 170, 'brier': 0.232149, 'fav_win_rate': 0.5824, 'mean_p_fav': 0.6585, 'gap': -0.0761},
  {'label': 'ene rival WC', 'month': 1, 'month_name': 'ene', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 89, 'brier': 0.23078, 'fav_win_rate': 0.5843, 'mean_p_fav': 0.6445, 'gap': -0.0602},
  {'label': 'ene rival LL', 'month': 1, 'month_name': 'ene', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 46, 'brier': 0.236762, 'fav_win_rate': 0.6522, 'mean_p_fav': 0.675, 'gap': -0.0228},
  {'label': 'feb rival directo', 'month': 2, 'month_name': 'feb', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1014, 'brier': 0.216642, 'fav_win_rate': 0.6578, 'mean_p_fav': 0.633, 'gap': 0.0248},
  {'label': 'feb rival Q', 'month': 2, 'month_name': 'feb', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 210, 'brier': 0.21651, 'fav_win_rate': 0.6571, 'mean_p_fav': 0.6822, 'gap': -0.0251},
  {'label': 'feb rival WC', 'month': 2, 'month_name': 'feb', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 119, 'brier': 0.185354, 'fav_win_rate': 0.7563, 'mean_p_fav': 0.6481, 'gap': 0.1082},
  {'label': 'feb rival LL', 'month': 2, 'month_name': 'feb', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 70, 'brier': 0.203897, 'fav_win_rate': 0.6857, 'mean_p_fav': 0.6685, 'gap': 0.0172},
  {'label': 'mar rival directo', 'month': 3, 'month_name': 'mar', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 794, 'brier': 0.213309, 'fav_win_rate': 0.6474, 'mean_p_fav': 0.6443, 'gap': 0.0031},
  {'label': 'mar rival Q', 'month': 3, 'month_name': 'mar', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 151, 'brier': 0.224658, 'fav_win_rate': 0.6556, 'mean_p_fav': 0.6696, 'gap': -0.014},
  {'label': 'mar rival WC', 'month': 3, 'month_name': 'mar', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 45, 'brier': 0.21322, 'fav_win_rate': 0.7111, 'mean_p_fav': 0.6431, 'gap': 0.068},
  {'label': 'mar rival LL', 'month': 3, 'month_name': 'mar', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 29, 'brier': 0.235533, 'fav_win_rate': 0.6552, 'mean_p_fav': 0.6959, 'gap': -0.0407},
  {'label': 'abr rival directo', 'month': 4, 'month_name': 'abr', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 865, 'brier': 0.221531, 'fav_win_rate': 0.6243, 'mean_p_fav': 0.6294, 'gap': -0.0051},
  {'label': 'abr rival Q', 'month': 4, 'month_name': 'abr', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 180, 'brier': 0.213434, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6674, 'gap': -0.0007},
  {'label': 'abr rival WC', 'month': 4, 'month_name': 'abr', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 77, 'brier': 0.195927, 'fav_win_rate': 0.6883, 'mean_p_fav': 0.6526, 'gap': 0.0357},
  {'label': 'abr rival LL', 'month': 4, 'month_name': 'abr', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 57, 'brier': 0.206754, 'fav_win_rate': 0.7193, 'mean_p_fav': 0.6243, 'gap': 0.095},
  {'label': 'may rival directo', 'month': 5, 'month_name': 'may', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 956, 'brier': 0.201516, 'fav_win_rate': 0.6799, 'mean_p_fav': 0.6461, 'gap': 0.0338},
  {'label': 'may rival Q', 'month': 5, 'month_name': 'may', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 166, 'brier': 0.221069, 'fav_win_rate': 0.6205, 'mean_p_fav': 0.6719, 'gap': -0.0514},
  {'label': 'may rival WC', 'month': 5, 'month_name': 'may', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 68, 'brier': 0.226961, 'fav_win_rate': 0.6471, 'mean_p_fav': 0.6699, 'gap': -0.0228},
  {'label': 'may rival LL', 'month': 5, 'month_name': 'may', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 46, 'brier': 0.216128, 'fav_win_rate': 0.6522, 'mean_p_fav': 0.6702, 'gap': -0.018},
  {'label': 'jun rival directo', 'month': 6, 'month_name': 'jun', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 620, 'brier': 0.214758, 'fav_win_rate': 0.6629, 'mean_p_fav': 0.6282, 'gap': 0.0347},
  {'label': 'jun rival Q', 'month': 6, 'month_name': 'jun', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 113, 'brier': 0.20868, 'fav_win_rate': 0.6726, 'mean_p_fav': 0.6515, 'gap': 0.0211},
  {'label': 'jun rival WC', 'month': 6, 'month_name': 'jun', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 49, 'brier': 0.208016, 'fav_win_rate': 0.7143, 'mean_p_fav': 0.6278, 'gap': 0.0865},
  {'label': 'jun rival LL', 'month': 6, 'month_name': 'jun', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.232141, 'fav_win_rate': 0.5294, 'mean_p_fav': 0.6585, 'gap': -0.1291},
  {'label': 'jul rival directo', 'month': 7, 'month_name': 'jul', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 812, 'brier': 0.215537, 'fav_win_rate': 0.6379, 'mean_p_fav': 0.6282, 'gap': 0.0097},
  {'label': 'jul rival Q', 'month': 7, 'month_name': 'jul', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 148, 'brier': 0.228988, 'fav_win_rate': 0.6284, 'mean_p_fav': 0.649, 'gap': -0.0206},
  {'label': 'jul rival WC', 'month': 7, 'month_name': 'jul', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 52, 'brier': 0.183065, 'fav_win_rate': 0.7692, 'mean_p_fav': 0.631, 'gap': 0.1382},
  {'label': 'jul rival LL', 'month': 7, 'month_name': 'jul', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 31, 'brier': 0.206016, 'fav_win_rate': 0.6774, 'mean_p_fav': 0.6533, 'gap': 0.0241},
  {'label': 'ago rival directo', 'month': 8, 'month_name': 'ago', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 835, 'brier': 0.208368, 'fav_win_rate': 0.6635, 'mean_p_fav': 0.6429, 'gap': 0.0206},
  {'label': 'ago rival Q', 'month': 8, 'month_name': 'ago', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 130, 'brier': 0.212145, 'fav_win_rate': 0.6154, 'mean_p_fav': 0.6912, 'gap': -0.0758},
  {'label': 'ago rival WC', 'month': 8, 'month_name': 'ago', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 62, 'brier': 0.205462, 'fav_win_rate': 0.5968, 'mean_p_fav': 0.6539, 'gap': -0.0571},
  {'label': 'ago rival LL', 'month': 8, 'month_name': 'ago', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 25, 'brier': 0.234035, 'fav_win_rate': 0.6, 'mean_p_fav': 0.6786, 'gap': -0.0786},
  {'label': 'sep rival directo', 'month': 9, 'month_name': 'sep', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 489, 'brier': 0.226235, 'fav_win_rate': 0.6094, 'mean_p_fav': 0.6337, 'gap': -0.0243},
  {'label': 'sep rival Q', 'month': 9, 'month_name': 'sep', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 77, 'brier': 0.233539, 'fav_win_rate': 0.5844, 'mean_p_fav': 0.6466, 'gap': -0.0622},
  {'label': 'sep rival WC', 'month': 9, 'month_name': 'sep', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 41, 'brier': 0.265917, 'fav_win_rate': 0.5366, 'mean_p_fav': 0.6372, 'gap': -0.1006},
  {'label': 'sep rival LL', 'month': 9, 'month_name': 'sep', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 10, 'brier': 0.153298, 'fav_win_rate': 0.8, 'mean_p_fav': 0.6627, 'gap': 0.1373},
  {'label': 'oct rival directo', 'month': 10, 'month_name': 'oct', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 781, 'brier': 0.215816, 'fav_win_rate': 0.653, 'mean_p_fav': 0.6411, 'gap': 0.0119},
  {'label': 'oct rival Q', 'month': 10, 'month_name': 'oct', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 161, 'brier': 0.210717, 'fav_win_rate': 0.6584, 'mean_p_fav': 0.6618, 'gap': -0.0034},
  {'label': 'oct rival WC', 'month': 10, 'month_name': 'oct', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 99, 'brier': 0.224341, 'fav_win_rate': 0.6364, 'mean_p_fav': 0.6771, 'gap': -0.0407},
  {'label': 'oct rival LL', 'month': 10, 'month_name': 'oct', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.200877, 'fav_win_rate': 0.7353, 'mean_p_fav': 0.6594, 'gap': 0.0759},
  {'label': 'nov rival directo', 'month': 11, 'month_name': 'nov', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 221, 'brier': 0.207835, 'fav_win_rate': 0.6652, 'mean_p_fav': 0.6391, 'gap': 0.0261},
  {'label': 'nov rival Q', 'month': 11, 'month_name': 'nov', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 14, 'brier': 0.271163, 'fav_win_rate': 0.5, 'mean_p_fav': 0.6292, 'gap': -0.1292},
  {'label': 'nov rival WC', 'month': 11, 'month_name': 'nov', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 22, 'brier': 0.243532, 'fav_win_rate': 0.4545, 'mean_p_fav': 0.6394, 'gap': -0.1849},
  {'label': 'nov rival LL', 'month': 11, 'month_name': 'nov', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.257268, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6611, 'gap': 0.0056},
  {'label': 'dic rival directo', 'month': 12, 'month_name': 'dic', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 76, 'brier': 0.236573, 'fav_win_rate': 0.5921, 'mean_p_fav': 0.6383, 'gap': -0.0462},
  {'label': 'dic rival Q', 'month': 12, 'month_name': 'dic', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.188215, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.5932, 'gap': 0.0735},
  {'label': 'dic rival WC', 'month': 12, 'month_name': 'dic', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 8, 'brier': 0.194728, 'fav_win_rate': 0.625, 'mean_p_fav': 0.6918, 'gap': -0.0668},
  {'label': 'dic rival LL', 'month': 12, 'month_name': 'dic', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 2, 'brier': 0.219842, 'fav_win_rate': 0.5, 'mean_p_fav': 0.5616, 'gap': -0.0616},
 ],
 'excluded_other': {'validación 2018-2021': 175, 'test 2022-2026': 205},
 'bins': [
  {'label': 'ene rival Q', 'month': 1, 'month_name': 'ene', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 78, 'brier': 0.204582, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6659, 'gap': 0.0008},
  {'label': 'feb rival Q', 'month': 2, 'month_name': 'feb', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 150, 'brier': 0.212429, 'fav_win_rate': 0.66, 'mean_p_fav': 0.6527, 'gap': 0.0073},
  {'label': 'mar rival Q', 'month': 3, 'month_name': 'mar', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 104, 'brier': 0.244143, 'fav_win_rate': 0.5865, 'mean_p_fav': 0.6572, 'gap': -0.0707},
  {'label': 'abr rival Q', 'month': 4, 'month_name': 'abr', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 92, 'brier': 0.215888, 'fav_win_rate': 0.6848, 'mean_p_fav': 0.6414, 'gap': 0.0434},
  {'label': 'may rival Q', 'month': 5, 'month_name': 'may', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 122, 'brier': 0.20555, 'fav_win_rate': 0.6721, 'mean_p_fav': 0.6713, 'gap': 0.0008},
  {'label': 'jun rival Q', 'month': 6, 'month_name': 'jun', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 85, 'brier': 0.211099, 'fav_win_rate': 0.6706, 'mean_p_fav': 0.6627, 'gap': 0.0079},
  {'label': 'jul rival Q', 'month': 7, 'month_name': 'jul', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 123, 'brier': 0.250753, 'fav_win_rate': 0.561, 'mean_p_fav': 0.6454, 'gap': -0.0844},
  {'label': 'ago rival Q', 'month': 8, 'month_name': 'ago', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 134, 'brier': 0.191187, 'fav_win_rate': 0.694, 'mean_p_fav': 0.6736, 'gap': 0.0204},
  {'label': 'sep rival Q', 'month': 9, 'month_name': 'sep', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 104, 'brier': 0.232095, 'fav_win_rate': 0.5288, 'mean_p_fav': 0.6531, 'gap': -0.1243},
  {'label': 'oct rival Q', 'month': 10, 'month_name': 'oct', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 150, 'brier': 0.208797, 'fav_win_rate': 0.66, 'mean_p_fav': 0.6454, 'gap': 0.0146},
  {'label': 'nov rival Q', 'month': 11, 'month_name': 'nov', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 26, 'brier': 0.213677, 'fav_win_rate': 0.6154, 'mean_p_fav': 0.6812, 'gap': -0.0658},
  {'label': 'dic rival Q', 'month': 12, 'month_name': 'dic', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 6, 'brier': 0.234008, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.686, 'gap': -0.0193},
  {'label': 'ene rival Q', 'month': 1, 'month_name': 'ene', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 170, 'brier': 0.232149, 'fav_win_rate': 0.5824, 'mean_p_fav': 0.6585, 'gap': -0.0761},
  {'label': 'feb rival Q', 'month': 2, 'month_name': 'feb', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 210, 'brier': 0.21651, 'fav_win_rate': 0.6571, 'mean_p_fav': 0.6822, 'gap': -0.0251},
  {'label': 'mar rival Q', 'month': 3, 'month_name': 'mar', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 151, 'brier': 0.224658, 'fav_win_rate': 0.6556, 'mean_p_fav': 0.6696, 'gap': -0.014},
  {'label': 'abr rival Q', 'month': 4, 'month_name': 'abr', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 180, 'brier': 0.213434, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6674, 'gap': -0.0007},
  {'label': 'may rival Q', 'month': 5, 'month_name': 'may', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 166, 'brier': 0.221069, 'fav_win_rate': 0.6205, 'mean_p_fav': 0.6719, 'gap': -0.0514},
  {'label': 'jun rival Q', 'month': 6, 'month_name': 'jun', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 113, 'brier': 0.20868, 'fav_win_rate': 0.6726, 'mean_p_fav': 0.6515, 'gap': 0.0211},
  {'label': 'jul rival Q', 'month': 7, 'month_name': 'jul', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 148, 'brier': 0.228988, 'fav_win_rate': 0.6284, 'mean_p_fav': 0.649, 'gap': -0.0206},
  {'label': 'ago rival Q', 'month': 8, 'month_name': 'ago', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 130, 'brier': 0.212145, 'fav_win_rate': 0.6154, 'mean_p_fav': 0.6912, 'gap': -0.0758},
  {'label': 'sep rival Q', 'month': 9, 'month_name': 'sep', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 77, 'brier': 0.233539, 'fav_win_rate': 0.5844, 'mean_p_fav': 0.6466, 'gap': -0.0622},
  {'label': 'oct rival Q', 'month': 10, 'month_name': 'oct', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 161, 'brier': 0.210717, 'fav_win_rate': 0.6584, 'mean_p_fav': 0.6618, 'gap': -0.0034},
  {'label': 'nov rival Q', 'month': 11, 'month_name': 'nov', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 14, 'brier': 0.271163, 'fav_win_rate': 0.5, 'mean_p_fav': 0.6292, 'gap': -0.1292},
  {'label': 'dic rival Q', 'month': 12, 'month_name': 'dic', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.188215, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.5932, 'gap': 0.0735},
 ],
 'headline': [
  {'label': 'ene rival directo', 'month': 1, 'month_name': 'ene', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 966, 'brier': 0.20105, 'fav_win_rate': 0.6749, 'mean_p_fav': 0.6481, 'gap': 0.0268},
  {'label': 'ene rival Q', 'month': 1, 'month_name': 'ene', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 170, 'brier': 0.232149, 'fav_win_rate': 0.5824, 'mean_p_fav': 0.6585, 'gap': -0.0761},
  {'label': 'ene rival WC', 'month': 1, 'month_name': 'ene', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 89, 'brier': 0.23078, 'fav_win_rate': 0.5843, 'mean_p_fav': 0.6445, 'gap': -0.0602},
  {'label': 'ene rival LL', 'month': 1, 'month_name': 'ene', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 46, 'brier': 0.236762, 'fav_win_rate': 0.6522, 'mean_p_fav': 0.675, 'gap': -0.0228},
  {'label': 'feb rival directo', 'month': 2, 'month_name': 'feb', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1014, 'brier': 0.216642, 'fav_win_rate': 0.6578, 'mean_p_fav': 0.633, 'gap': 0.0248},
  {'label': 'feb rival Q', 'month': 2, 'month_name': 'feb', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 210, 'brier': 0.21651, 'fav_win_rate': 0.6571, 'mean_p_fav': 0.6822, 'gap': -0.0251},
  {'label': 'feb rival WC', 'month': 2, 'month_name': 'feb', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 119, 'brier': 0.185354, 'fav_win_rate': 0.7563, 'mean_p_fav': 0.6481, 'gap': 0.1082},
  {'label': 'feb rival LL', 'month': 2, 'month_name': 'feb', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 70, 'brier': 0.203897, 'fav_win_rate': 0.6857, 'mean_p_fav': 0.6685, 'gap': 0.0172},
  {'label': 'mar rival directo', 'month': 3, 'month_name': 'mar', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 794, 'brier': 0.213309, 'fav_win_rate': 0.6474, 'mean_p_fav': 0.6443, 'gap': 0.0031},
  {'label': 'mar rival Q', 'month': 3, 'month_name': 'mar', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 151, 'brier': 0.224658, 'fav_win_rate': 0.6556, 'mean_p_fav': 0.6696, 'gap': -0.014},
  {'label': 'mar rival WC', 'month': 3, 'month_name': 'mar', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 45, 'brier': 0.21322, 'fav_win_rate': 0.7111, 'mean_p_fav': 0.6431, 'gap': 0.068},
  {'label': 'mar rival LL', 'month': 3, 'month_name': 'mar', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 29, 'brier': 0.235533, 'fav_win_rate': 0.6552, 'mean_p_fav': 0.6959, 'gap': -0.0407},
  {'label': 'abr rival directo', 'month': 4, 'month_name': 'abr', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 865, 'brier': 0.221531, 'fav_win_rate': 0.6243, 'mean_p_fav': 0.6294, 'gap': -0.0051},
  {'label': 'abr rival Q', 'month': 4, 'month_name': 'abr', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 180, 'brier': 0.213434, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6674, 'gap': -0.0007},
  {'label': 'abr rival WC', 'month': 4, 'month_name': 'abr', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 77, 'brier': 0.195927, 'fav_win_rate': 0.6883, 'mean_p_fav': 0.6526, 'gap': 0.0357},
  {'label': 'abr rival LL', 'month': 4, 'month_name': 'abr', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 57, 'brier': 0.206754, 'fav_win_rate': 0.7193, 'mean_p_fav': 0.6243, 'gap': 0.095},
  {'label': 'may rival directo', 'month': 5, 'month_name': 'may', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 956, 'brier': 0.201516, 'fav_win_rate': 0.6799, 'mean_p_fav': 0.6461, 'gap': 0.0338},
  {'label': 'may rival Q', 'month': 5, 'month_name': 'may', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 166, 'brier': 0.221069, 'fav_win_rate': 0.6205, 'mean_p_fav': 0.6719, 'gap': -0.0514},
  {'label': 'may rival WC', 'month': 5, 'month_name': 'may', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 68, 'brier': 0.226961, 'fav_win_rate': 0.6471, 'mean_p_fav': 0.6699, 'gap': -0.0228},
  {'label': 'may rival LL', 'month': 5, 'month_name': 'may', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 46, 'brier': 0.216128, 'fav_win_rate': 0.6522, 'mean_p_fav': 0.6702, 'gap': -0.018},
  {'label': 'jun rival directo', 'month': 6, 'month_name': 'jun', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 620, 'brier': 0.214758, 'fav_win_rate': 0.6629, 'mean_p_fav': 0.6282, 'gap': 0.0347},
  {'label': 'jun rival Q', 'month': 6, 'month_name': 'jun', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 113, 'brier': 0.20868, 'fav_win_rate': 0.6726, 'mean_p_fav': 0.6515, 'gap': 0.0211},
  {'label': 'jun rival WC', 'month': 6, 'month_name': 'jun', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 49, 'brier': 0.208016, 'fav_win_rate': 0.7143, 'mean_p_fav': 0.6278, 'gap': 0.0865},
  {'label': 'jun rival LL', 'month': 6, 'month_name': 'jun', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.232141, 'fav_win_rate': 0.5294, 'mean_p_fav': 0.6585, 'gap': -0.1291},
  {'label': 'jul rival directo', 'month': 7, 'month_name': 'jul', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 812, 'brier': 0.215537, 'fav_win_rate': 0.6379, 'mean_p_fav': 0.6282, 'gap': 0.0097},
  {'label': 'jul rival Q', 'month': 7, 'month_name': 'jul', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 148, 'brier': 0.228988, 'fav_win_rate': 0.6284, 'mean_p_fav': 0.649, 'gap': -0.0206},
  {'label': 'jul rival WC', 'month': 7, 'month_name': 'jul', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 52, 'brier': 0.183065, 'fav_win_rate': 0.7692, 'mean_p_fav': 0.631, 'gap': 0.1382},
  {'label': 'jul rival LL', 'month': 7, 'month_name': 'jul', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 31, 'brier': 0.206016, 'fav_win_rate': 0.6774, 'mean_p_fav': 0.6533, 'gap': 0.0241},
  {'label': 'ago rival directo', 'month': 8, 'month_name': 'ago', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 835, 'brier': 0.208368, 'fav_win_rate': 0.6635, 'mean_p_fav': 0.6429, 'gap': 0.0206},
  {'label': 'ago rival Q', 'month': 8, 'month_name': 'ago', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 130, 'brier': 0.212145, 'fav_win_rate': 0.6154, 'mean_p_fav': 0.6912, 'gap': -0.0758},
  {'label': 'ago rival WC', 'month': 8, 'month_name': 'ago', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 62, 'brier': 0.205462, 'fav_win_rate': 0.5968, 'mean_p_fav': 0.6539, 'gap': -0.0571},
  {'label': 'ago rival LL', 'month': 8, 'month_name': 'ago', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 25, 'brier': 0.234035, 'fav_win_rate': 0.6, 'mean_p_fav': 0.6786, 'gap': -0.0786},
  {'label': 'sep rival directo', 'month': 9, 'month_name': 'sep', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 489, 'brier': 0.226235, 'fav_win_rate': 0.6094, 'mean_p_fav': 0.6337, 'gap': -0.0243},
  {'label': 'sep rival Q', 'month': 9, 'month_name': 'sep', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 77, 'brier': 0.233539, 'fav_win_rate': 0.5844, 'mean_p_fav': 0.6466, 'gap': -0.0622},
  {'label': 'sep rival WC', 'month': 9, 'month_name': 'sep', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 41, 'brier': 0.265917, 'fav_win_rate': 0.5366, 'mean_p_fav': 0.6372, 'gap': -0.1006},
  {'label': 'sep rival LL', 'month': 9, 'month_name': 'sep', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 10, 'brier': 0.153298, 'fav_win_rate': 0.8, 'mean_p_fav': 0.6627, 'gap': 0.1373},
  {'label': 'oct rival directo', 'month': 10, 'month_name': 'oct', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 781, 'brier': 0.215816, 'fav_win_rate': 0.653, 'mean_p_fav': 0.6411, 'gap': 0.0119},
  {'label': 'oct rival Q', 'month': 10, 'month_name': 'oct', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 161, 'brier': 0.210717, 'fav_win_rate': 0.6584, 'mean_p_fav': 0.6618, 'gap': -0.0034},
  {'label': 'oct rival WC', 'month': 10, 'month_name': 'oct', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 99, 'brier': 0.224341, 'fav_win_rate': 0.6364, 'mean_p_fav': 0.6771, 'gap': -0.0407},
  {'label': 'oct rival LL', 'month': 10, 'month_name': 'oct', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.200877, 'fav_win_rate': 0.7353, 'mean_p_fav': 0.6594, 'gap': 0.0759},
  {'label': 'nov rival directo', 'month': 11, 'month_name': 'nov', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 221, 'brier': 0.207835, 'fav_win_rate': 0.6652, 'mean_p_fav': 0.6391, 'gap': 0.0261},
  {'label': 'nov rival Q', 'month': 11, 'month_name': 'nov', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 14, 'brier': 0.271163, 'fav_win_rate': 0.5, 'mean_p_fav': 0.6292, 'gap': -0.1292},
  {'label': 'nov rival WC', 'month': 11, 'month_name': 'nov', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 22, 'brier': 0.243532, 'fav_win_rate': 0.4545, 'mean_p_fav': 0.6394, 'gap': -0.1849},
  {'label': 'nov rival LL', 'month': 11, 'month_name': 'nov', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.257268, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6611, 'gap': 0.0056},
  {'label': 'dic rival directo', 'month': 12, 'month_name': 'dic', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 76, 'brier': 0.236573, 'fav_win_rate': 0.5921, 'mean_p_fav': 0.6383, 'gap': -0.0462},
  {'label': 'dic rival Q', 'month': 12, 'month_name': 'dic', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 9, 'brier': 0.188215, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.5932, 'gap': 0.0735},
  {'label': 'dic rival WC', 'month': 12, 'month_name': 'dic', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 8, 'brier': 0.194728, 'fav_win_rate': 0.625, 'mean_p_fav': 0.6918, 'gap': -0.0668},
  {'label': 'dic rival LL', 'month': 12, 'month_name': 'dic', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 2, 'brier': 0.219842, 'fav_win_rate': 0.5, 'mean_p_fav': 0.5616, 'gap': -0.0616},
 ],
}
def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mes de
    inicio, entrada_g, entrada_p), muestra comun."""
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
                draw = int(r["tourney_date"][4:6])
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, draw,
                             (r.get("winner_entry")
                              or "").strip(),
                             (r.get("loser_entry")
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


def _cell(label, month, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "month": month,
            "month_name": MONTHS[month - 1],
            "entry": entry, "period": period,
            "n": m["n"], "brier": m["brier"],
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
        for year, p, month, we, le in data:
            if year in years:
                oe = le if p >= 0.5 else we
                recs.append((p, month, oe))
        excluded[period] = sum(
            1 for _p, _l, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for month in range(1, 13):
            for ecode, name in ENTRY_BINS:
                ps = [p for p, lv, oe in recs
                      if lv == month and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{MONTHS[month - 1]} rival {name}",
                        month, name, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["entry"] == "Q"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "mes = mes de inicio del torneo "
                 "(tourney_date, declarado: un torneo que "
                 "cruza de mes atribuye todos sus partidos "
                 "al mes de inicio); winner_entry/"
                 "loser_entry del rival (no favorito) "
                 "reales de la fuente",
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


def analyze(index=1):
    """Celda real (mes ene-dic x rival directo/Q/WC/LL,
    48 celdas; filas ausentes = celda vacia, declarado)."""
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
