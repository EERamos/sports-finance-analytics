"""Error del ensamble por superficie x siembra (ola 65), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
superficie (dura/arcilla/hierba, campo real) x categoria
de siembra firmada del favorito (sembrado contra rival
sin semilla; ambos sembrados, favorito mejor; ninguno
sembrado; favorito sin semilla contra rival sembrado;
ambos sembrados, favorito peor), campos reales surface y
winner_seed/loser_seed (vacio = sin semilla), sin proxy.
La siembra NO es componente del ensamble: es etiqueta del
cuadro. Distinto de siembra sola (ola 41), formato x
siembra (ola 56) y superficie x ranking (ola 64): aqui
se pregunta si la prima de siembra vive en alguna
superficie. Titular honesto: la prima de
siembra vive sobre todo en hierba. Favorito sembrado
contra rival sin semilla: hierba +1,12 pp en validacion
(n=417) y +3,74 pp en test (n=563, Brier 0,191120),
dura +1,56 a +1,40 pp (test n=2.834) y arcilla -0,25
a +1,32 pp (test n=1.631). Ambos sembrados con el
favorito mejor: hierba +13,53 pp en validacion (n=53)
y +9,02 pp en test (n=80), celdas chicas declaradas;
dura +2,68 a +2,19 pp y arcilla +1,88 a +0,25 pp.
Favorito sin semilla contra rival sembrado en test
castiga en arcilla (-6,47 pp, n=187) y dura (-4,33 pp,
n=344), pero en hierba da +10,09 pp (n=50): no replica
en la celda chica.
Confusores: siembra correlaciona con ranking, tamano de
cuadro y superficie; celdas de hierba chicas, sin
intervalos por celda; diagnostico, no recalibracion
validada.
Regenerable: python3 -m crossover
--export-surface-seed-gap
docs/data/ensemble_surface_seed_gap.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
CATEGORIES = ("fav sembrado, rival sin semilla",
              "ambos sembrados, fav mejor",
              "ninguno sembrado",
              "fav sin semilla, rival sembrado",
              "ambos sembrados, fav peor")
LABELS = tuple(f"{sl} {c}" for _s, sl in SURFACES
               for c in CATEGORIES)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-seed-gap.
REAL = {'bins': [{'brier': 0.194757,
           'category': 'fav sembrado, rival sin semilla',
           'fav_win_rate': 0.7042,
           'gap': 0.0156,
           'label': 'dura fav sembrado, rival sin semilla',
           'mean_p_fav': 0.6886,
           'n': 2248,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.200032,
           'category': 'fav sembrado, rival sin semilla',
           'fav_win_rate': 0.6718,
           'gap': -0.0025,
           'label': 'arcilla fav sembrado, rival sin '
                    'semilla',
           'mean_p_fav': 0.6743,
           'n': 1100,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.200986,
           'category': 'fav sembrado, rival sin semilla',
           'fav_win_rate': 0.6882,
           'gap': 0.0112,
           'label': 'hierba fav sembrado, rival sin '
                    'semilla',
           'mean_p_fav': 0.677,
           'n': 417,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'brier': 0.193925,
           'category': 'fav sembrado, rival sin semilla',
           'fav_win_rate': 0.7103,
           'gap': 0.014,
           'label': 'dura fav sembrado, rival sin semilla',
           'mean_p_fav': 0.6963,
           'n': 2834,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'brier': 0.19676,
           'category': 'fav sembrado, rival sin semilla',
           'fav_win_rate': 0.6959,
           'gap': 0.0132,
           'label': 'arcilla fav sembrado, rival sin '
                    'semilla',
           'mean_p_fav': 0.6827,
           'n': 1631,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'brier': 0.19112,
           'category': 'fav sembrado, rival sin semilla',
           'fav_win_rate': 0.7176,
           'gap': 0.0374,
           'label': 'hierba fav sembrado, rival sin '
                    'semilla',
           'mean_p_fav': 0.6802,
           'n': 563,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.193925,
               'category': 'fav sembrado, rival sin '
                           'semilla',
               'fav_win_rate': 0.7103,
               'gap': 0.014,
               'label': 'dura fav sembrado, rival sin '
                        'semilla',
               'mean_p_fav': 0.6963,
               'n': 2834,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.203068,
               'category': 'ambos sembrados, fav mejor',
               'fav_win_rate': 0.6887,
               'gap': 0.0219,
               'label': 'dura ambos sembrados, fav mejor',
               'mean_p_fav': 0.6668,
               'n': 710,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.230889,
               'category': 'ninguno sembrado',
               'fav_win_rate': 0.6105,
               'gap': 0.0041,
               'label': 'dura ninguno sembrado',
               'mean_p_fav': 0.6064,
               'n': 2593,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.245037,
               'category': 'fav sin semilla, rival '
                           'sembrado',
               'fav_win_rate': 0.5203,
               'gap': -0.0433,
               'label': 'dura fav sin semilla, rival '
                        'sembrado',
               'mean_p_fav': 0.5636,
               'n': 344,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.228243,
               'category': 'ambos sembrados, fav peor',
               'fav_win_rate': 0.5644,
               'gap': -0.0095,
               'label': 'dura ambos sembrados, fav peor',
               'mean_p_fav': 0.5739,
               'n': 163,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.19676,
               'category': 'fav sembrado, rival sin '
                           'semilla',
               'fav_win_rate': 0.6959,
               'gap': 0.0132,
               'label': 'arcilla fav sembrado, rival sin '
                        'semilla',
               'mean_p_fav': 0.6827,
               'n': 1631,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.208541,
               'category': 'ambos sembrados, fav mejor',
               'fav_win_rate': 0.6534,
               'gap': 0.0025,
               'label': 'arcilla ambos sembrados, fav '
                        'mejor',
               'mean_p_fav': 0.6509,
               'n': 352,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.239465,
               'category': 'ninguno sembrado',
               'fav_win_rate': 0.5898,
               'gap': -0.0005,
               'label': 'arcilla ninguno sembrado',
               'mean_p_fav': 0.5903,
               'n': 1292,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.250232,
               'category': 'fav sin semilla, rival '
                           'sembrado',
               'fav_win_rate': 0.4973,
               'gap': -0.0647,
               'label': 'arcilla fav sin semilla, rival '
                        'sembrado',
               'mean_p_fav': 0.562,
               'n': 187,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.247347,
               'category': 'ambos sembrados, fav peor',
               'fav_win_rate': 0.5,
               'gap': -0.0657,
               'label': 'arcilla ambos sembrados, fav peor',
               'mean_p_fav': 0.5657,
               'n': 68,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.19112,
               'category': 'fav sembrado, rival sin '
                           'semilla',
               'fav_win_rate': 0.7176,
               'gap': 0.0374,
               'label': 'hierba fav sembrado, rival sin '
                        'semilla',
               'mean_p_fav': 0.6802,
               'n': 563,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.178058,
               'category': 'ambos sembrados, fav mejor',
               'fav_win_rate': 0.7375,
               'gap': 0.0902,
               'label': 'hierba ambos sembrados, fav mejor',
               'mean_p_fav': 0.6473,
               'n': 80,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.233981,
               'category': 'ninguno sembrado',
               'fav_win_rate': 0.6143,
               'gap': 0.0337,
               'label': 'hierba ninguno sembrado',
               'mean_p_fav': 0.5806,
               'n': 407,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.234847,
               'category': 'fav sin semilla, rival '
                           'sembrado',
               'fav_win_rate': 0.66,
               'gap': 0.1009,
               'label': 'hierba fav sin semilla, rival '
                        'sembrado',
               'mean_p_fav': 0.5591,
               'n': 50,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.278054,
               'category': 'ambos sembrados, fav peor',
               'fav_win_rate': 0.3846,
               'gap': -0.1687,
               'label': 'hierba ambos sembrados, fav peor',
               'mean_p_fav': 0.5533,
               'n': 13,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y winner_seed/loser_seed reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.194757,
             'category': 'fav sembrado, rival sin semilla',
             'fav_win_rate': 0.7042,
             'gap': 0.0156,
             'label': 'dura fav sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6886,
             'n': 2248,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.205623,
             'category': 'ambos sembrados, fav mejor',
             'fav_win_rate': 0.6923,
             'gap': 0.0268,
             'label': 'dura ambos sembrados, fav mejor',
             'mean_p_fav': 0.6655,
             'n': 507,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.227557,
             'category': 'ninguno sembrado',
             'fav_win_rate': 0.6155,
             'gap': 0.0103,
             'label': 'dura ninguno sembrado',
             'mean_p_fav': 0.6052,
             'n': 2026,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.250056,
             'category': 'fav sin semilla, rival sembrado',
             'fav_win_rate': 0.5402,
             'gap': -0.0191,
             'label': 'dura fav sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5593,
             'n': 261,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.235276,
             'category': 'ambos sembrados, fav peor',
             'fav_win_rate': 0.5909,
             'gap': 0.0283,
             'label': 'dura ambos sembrados, fav peor',
             'mean_p_fav': 0.5626,
             'n': 110,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.200032,
             'category': 'fav sembrado, rival sin semilla',
             'fav_win_rate': 0.6718,
             'gap': -0.0025,
             'label': 'arcilla fav sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6743,
             'n': 1100,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.212133,
             'category': 'ambos sembrados, fav mejor',
             'fav_win_rate': 0.6848,
             'gap': 0.0188,
             'label': 'arcilla ambos sembrados, fav mejor',
             'mean_p_fav': 0.666,
             'n': 165,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.235396,
             'category': 'ninguno sembrado',
             'fav_win_rate': 0.6079,
             'gap': 0.0154,
             'label': 'arcilla ninguno sembrado',
             'mean_p_fav': 0.5925,
             'n': 964,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.237441,
             'category': 'fav sin semilla, rival sembrado',
             'fav_win_rate': 0.6045,
             'gap': 0.0493,
             'label': 'arcilla fav sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5552,
             'n': 177,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.252663,
             'category': 'ambos sembrados, fav peor',
             'fav_win_rate': 0.5161,
             'gap': -0.0289,
             'label': 'arcilla ambos sembrados, fav peor',
             'mean_p_fav': 0.545,
             'n': 31,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.200986,
             'category': 'fav sembrado, rival sin semilla',
             'fav_win_rate': 0.6882,
             'gap': 0.0112,
             'label': 'hierba fav sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.677,
             'n': 417,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.172509,
             'category': 'ambos sembrados, fav mejor',
             'fav_win_rate': 0.8113,
             'gap': 0.1353,
             'label': 'hierba ambos sembrados, fav mejor',
             'mean_p_fav': 0.676,
             'n': 53,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.226892,
             'category': 'ninguno sembrado',
             'fav_win_rate': 0.6301,
             'gap': 0.0407,
             'label': 'hierba ninguno sembrado',
             'mean_p_fav': 0.5894,
             'n': 319,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.240572,
             'category': 'fav sin semilla, rival sembrado',
             'fav_win_rate': 0.5636,
             'gap': 0.0113,
             'label': 'hierba fav sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5523,
             'n': 55,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.228116,
             'category': 'ambos sembrados, fav peor',
             'fav_win_rate': 0.5833,
             'gap': 0.0177,
             'label': 'hierba ambos sembrados, fav peor',
             'mean_p_fav': 0.5656,
             'n': 12,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.193925,
             'category': 'fav sembrado, rival sin semilla',
             'fav_win_rate': 0.7103,
             'gap': 0.014,
             'label': 'dura fav sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6963,
             'n': 2834,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.203068,
             'category': 'ambos sembrados, fav mejor',
             'fav_win_rate': 0.6887,
             'gap': 0.0219,
             'label': 'dura ambos sembrados, fav mejor',
             'mean_p_fav': 0.6668,
             'n': 710,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.230889,
             'category': 'ninguno sembrado',
             'fav_win_rate': 0.6105,
             'gap': 0.0041,
             'label': 'dura ninguno sembrado',
             'mean_p_fav': 0.6064,
             'n': 2593,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.245037,
             'category': 'fav sin semilla, rival sembrado',
             'fav_win_rate': 0.5203,
             'gap': -0.0433,
             'label': 'dura fav sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5636,
             'n': 344,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.228243,
             'category': 'ambos sembrados, fav peor',
             'fav_win_rate': 0.5644,
             'gap': -0.0095,
             'label': 'dura ambos sembrados, fav peor',
             'mean_p_fav': 0.5739,
             'n': 163,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.19676,
             'category': 'fav sembrado, rival sin semilla',
             'fav_win_rate': 0.6959,
             'gap': 0.0132,
             'label': 'arcilla fav sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6827,
             'n': 1631,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.208541,
             'category': 'ambos sembrados, fav mejor',
             'fav_win_rate': 0.6534,
             'gap': 0.0025,
             'label': 'arcilla ambos sembrados, fav mejor',
             'mean_p_fav': 0.6509,
             'n': 352,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.239465,
             'category': 'ninguno sembrado',
             'fav_win_rate': 0.5898,
             'gap': -0.0005,
             'label': 'arcilla ninguno sembrado',
             'mean_p_fav': 0.5903,
             'n': 1292,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.250232,
             'category': 'fav sin semilla, rival sembrado',
             'fav_win_rate': 0.4973,
             'gap': -0.0647,
             'label': 'arcilla fav sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.562,
             'n': 187,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.247347,
             'category': 'ambos sembrados, fav peor',
             'fav_win_rate': 0.5,
             'gap': -0.0657,
             'label': 'arcilla ambos sembrados, fav peor',
             'mean_p_fav': 0.5657,
             'n': 68,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.19112,
             'category': 'fav sembrado, rival sin semilla',
             'fav_win_rate': 0.7176,
             'gap': 0.0374,
             'label': 'hierba fav sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6802,
             'n': 563,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.178058,
             'category': 'ambos sembrados, fav mejor',
             'fav_win_rate': 0.7375,
             'gap': 0.0902,
             'label': 'hierba ambos sembrados, fav mejor',
             'mean_p_fav': 0.6473,
             'n': 80,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.233981,
             'category': 'ninguno sembrado',
             'fav_win_rate': 0.6143,
             'gap': 0.0337,
             'label': 'hierba ninguno sembrado',
             'mean_p_fav': 0.5806,
             'n': 407,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.234847,
             'category': 'fav sin semilla, rival sembrado',
             'fav_win_rate': 0.66,
             'gap': 0.1009,
             'label': 'hierba fav sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5591,
             'n': 50,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.278054,
             'category': 'ambos sembrados, fav peor',
             'fav_win_rate': 0.3846,
             'gap': -0.1687,
             'label': 'hierba ambos sembrados, fav peor',
             'mean_p_fav': 0.5533,
             'n': 13,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _seed(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _category(fav_seed, dog_seed):
    if fav_seed and dog_seed:
        if fav_seed < dog_seed:
            return CATEGORIES[1]
        if fav_seed > dog_seed:
            return CATEGORIES[4]
        return CATEGORIES[2]
    if fav_seed:
        return CATEGORIES[0]
    if dog_seed:
        return CATEGORIES[3]
    return CATEGORIES[2]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, superficie,
    semilla_g, semilla_p) de la muestra comun con ranking."""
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
                if wr <= 0 or lr <= 0:
                    raise ValueError("ranking no positivo")
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, r["surface"],
                             _seed(r.get("winner_seed")),
                             _seed(r.get("loser_seed"))))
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


def _cell(label, surface, category, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
            "category": category, "period": period,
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
    signed = []
    for period, years in PERIODS:
        recs = []
        for year, p, surface, ws, ls in data:
            if year in years:
                fs, ds = (ws, ls) if p >= 0.5 else (ls, ws)
                recs.append((p, surface, _category(fs, ds)))
        for surface, sl in SURFACES:
            for category in CATEGORIES:
                ps = [p for p, s, c in recs
                      if s == surface and c == category]
                if ps:
                    signed.append(_cell(
                        f"{sl} {category}", surface,
                        category, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": [r for r in signed
                     if r["category"] == CATEGORIES[0]],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "surface y winner_seed/loser_seed reales "
                 "de la fuente; sin proxy",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "sample": data["sample"], "signed": data["signed"],
        "bins": data["bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=10):
    """Celda real (0-4 dura, 5-9 arcilla, 10-14 hierba;
    sembrado contra sin semilla primero en cada superficie)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(LABELS):
        raise ValueError("celda fuera de la tabla")
    label = LABELS[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
