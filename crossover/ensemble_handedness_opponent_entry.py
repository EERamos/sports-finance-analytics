"""Error del ensamble por cruce de manos x entrada del
rival (ola 83), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
completo: mano del favorito y del rival (R/L, campos
reales winner_hand/loser_hand) x tipo de entrada DEL
RIVAL, el no favorito (directo/Q/WC/LL, campos reales
winner_entry/loser_entry), sin proxy. Distinto del cruce
de manos solo (ola 43), de superficie x manos (ola 61),
de formato x manos (ola 52) y de entrada x entrada del
rival (ola 82). La mano y la entrada NO son componentes
del ensamble. Fuera de las celdas, declarado: mano U o
vacia u otro codigo de entrada del rival (175 validacion
/ 237 test). Las 16 celdas tienen partidos en ambos
periodos, pero favorito L rival L contra WC/LL es chico
(n=10/2 en validacion): ruido declarado, no titular.

Titular honesto: entre zurdos el modelo declara de mas,
y replica donde hay muestra. Favorito L contra rival L
directo: -2,30 pp validacion (n=124) a -5,15 pp test
(n=102, Brier 0,231344); contra rival L Q: -6,22 pp
(n=33) a -5,41 pp (n=42). Contra rival L WC/LL voltea
con celdas chicas (+11,82 pp test n=15; +4,65 pp n=7),
declarado. Favorito R contra rival R replica el patron
de la entrada: directo positivo (+2,24 a +1,56 pp) y
rival Q negativo (-2,41 a -2,11 pp, n=855/1.092).
Favorito R contra rival L Q voltea fuerte (+1,70 pp
n=154 a -7,44 pp n=228) y favorito L contra rival R
directo queda chico y positivo (+0,51 a +0,64 pp).
Confusores: mano correlacionada con superficie y nivel,
entrada del rival con forma reciente, celdas L-L chicas
sin intervalos; diagnostico, no recalibracion validada
ni prueba causal de la mano.

Regenerable: python3 -m crossover
--export-handedness-opponent-entry
docs/data/ensemble_handedness_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

HAND_PAIRS = (("R", "R"), ("R", "L"), ("L", "R"),
              ("L", "L"))
LABELS = tuple(f"favorito {fh}, rival {oh} rival {name}"
               for fh, oh in HAND_PAIRS
               for _code, name in ENTRY_BINS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_hand/loser_hand y winner_entry/loser_entry del rival (no favorito) reales de la fuente, sin proxy; mano U/vacia u otro codigo fuera, declarado', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito R, rival R rival directo', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 4695, 'brier': 0.214035, 'fav_win_rate': 0.6569, 'mean_p_fav': 0.6345, 'gap': 0.0224}, {'label': 'favorito R, rival R rival Q', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 855, 'brier': 0.218479, 'fav_win_rate': 0.6363, 'mean_p_fav': 0.6604, 'gap': -0.0241}, {'label': 'favorito R, rival R rival WC', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 376, 'brier': 0.208122, 'fav_win_rate': 0.6702, 'mean_p_fav': 0.6602, 'gap': 0.01}, {'label': 'favorito R, rival R rival LL', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 201, 'brier': 0.203636, 'fav_win_rate': 0.7114, 'mean_p_fav': 0.6632, 'gap': 0.0482}, {'label': 'favorito R, rival L rival directo', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 849, 'brier': 0.2108, 'fav_win_rate': 0.6608, 'mean_p_fav': 0.6368, 'gap': 0.024}, {'label': 'favorito R, rival L rival Q', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 154, 'brier': 0.215597, 'fav_win_rate': 0.6753, 'mean_p_fav': 0.6583, 'gap': 0.017}, {'label': 'favorito R, rival L rival WC', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 59, 'brier': 0.2489, 'fav_win_rate': 0.6102, 'mean_p_fav': 0.652, 'gap': -0.0418}, {'label': 'favorito R, rival L rival LL', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 29, 'brier': 0.194733, 'fav_win_rate': 0.7241, 'mean_p_fav': 0.6658, 'gap': 0.0583}, {'label': 'favorito L, rival R rival directo', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 658, 'brier': 0.213194, 'fav_win_rate': 0.6353, 'mean_p_fav': 0.6302, 'gap': 0.0051}, {'label': 'favorito L, rival R rival Q', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 132, 'brier': 0.208042, 'fav_win_rate': 0.6288, 'mean_p_fav': 0.6407, 'gap': -0.0119}, {'label': 'favorito L, rival R rival WC', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 52, 'brier': 0.188933, 'fav_win_rate': 0.6538, 'mean_p_fav': 0.6352, 'gap': 0.0186}, {'label': 'favorito L, rival R rival LL', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 41, 'brier': 0.221884, 'fav_win_rate': 0.6829, 'mean_p_fav': 0.636, 'gap': 0.0469}, {'label': 'favorito L, rival L rival directo', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 124, 'brier': 0.223806, 'fav_win_rate': 0.5968, 'mean_p_fav': 0.6198, 'gap': -0.023}, {'label': 'favorito L, rival L rival Q', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 33, 'brier': 0.227591, 'fav_win_rate': 0.5758, 'mean_p_fav': 0.638, 'gap': -0.0622}, {'label': 'favorito L, rival L rival WC', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 10, 'brier': 0.256659, 'fav_win_rate': 0.6, 'mean_p_fav': 0.6807, 'gap': -0.0807}, {'label': 'favorito L, rival L rival LL', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 2, 'brier': 0.260374, 'fav_win_rate': 0.5, 'mean_p_fav': 0.7034, 'gap': -0.2034}, {'label': 'favorito R, rival R rival directo', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 6441, 'brier': 0.210658, 'fav_win_rate': 0.6566, 'mean_p_fav': 0.641, 'gap': 0.0156}, {'label': 'favorito R, rival R rival Q', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 1092, 'brier': 0.216975, 'fav_win_rate': 0.6474, 'mean_p_fav': 0.6685, 'gap': -0.0211}, {'label': 'favorito R, rival R rival WC', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 519, 'brier': 0.213425, 'fav_win_rate': 0.6513, 'mean_p_fav': 0.6564, 'gap': -0.0051}, {'label': 'favorito R, rival R rival LL', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 313, 'brier': 0.216251, 'fav_win_rate': 0.6709, 'mean_p_fav': 0.6655, 'gap': 0.0054}, {'label': 'favorito R, rival L rival directo', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 974, 'brier': 0.210304, 'fav_win_rate': 0.6653, 'mean_p_fav': 0.6409, 'gap': 0.0244}, {'label': 'favorito R, rival L rival Q', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 228, 'brier': 0.24275, 'fav_win_rate': 0.5965, 'mean_p_fav': 0.6709, 'gap': -0.0744}, {'label': 'favorito R, rival L rival WC', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 112, 'brier': 0.218346, 'fav_win_rate': 0.6607, 'mean_p_fav': 0.6467, 'gap': 0.014}, {'label': 'favorito R, rival L rival LL', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 32, 'brier': 0.198788, 'fav_win_rate': 0.75, 'mean_p_fav': 0.6616, 'gap': 0.0884}, {'label': 'favorito L, rival R rival directo', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 895, 'brier': 0.228852, 'fav_win_rate': 0.6212, 'mean_p_fav': 0.6148, 'gap': 0.0064}, {'label': 'favorito L, rival R rival Q', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 163, 'brier': 0.20827, 'fav_win_rate': 0.6258, 'mean_p_fav': 0.6517, 'gap': -0.0259}, {'label': 'favorito L, rival R rival WC', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 75, 'brier': 0.20463, 'fav_win_rate': 0.72, 'mean_p_fav': 0.6327, 'gap': 0.0873}, {'label': 'favorito L, rival R rival LL', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 40, 'brier': 0.230742, 'fav_win_rate': 0.55, 'mean_p_fav': 0.636, 'gap': -0.086}, {'label': 'favorito L, rival L rival directo', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 102, 'brier': 0.231344, 'fav_win_rate': 0.5784, 'mean_p_fav': 0.6299, 'gap': -0.0515}, {'label': 'favorito L, rival L rival Q', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 42, 'brier': 0.22035, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6255, 'gap': -0.0541}, {'label': 'favorito L, rival L rival WC', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 15, 'brier': 0.186521, 'fav_win_rate': 0.7333, 'mean_p_fav': 0.6151, 'gap': 0.1182}, {'label': 'favorito L, rival L rival LL', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 7, 'brier': 0.216579, 'fav_win_rate': 0.7143, 'mean_p_fav': 0.6678, 'gap': 0.0465}], 'excluded_other': {'validación 2018-2021': 175, 'test 2022-2026': 237}, 'bins': [{'label': 'favorito L, rival L rival directo', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 124, 'brier': 0.223806, 'fav_win_rate': 0.5968, 'mean_p_fav': 0.6198, 'gap': -0.023}, {'label': 'favorito L, rival L rival Q', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 33, 'brier': 0.227591, 'fav_win_rate': 0.5758, 'mean_p_fav': 0.638, 'gap': -0.0622}, {'label': 'favorito L, rival L rival WC', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 10, 'brier': 0.256659, 'fav_win_rate': 0.6, 'mean_p_fav': 0.6807, 'gap': -0.0807}, {'label': 'favorito L, rival L rival LL', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 2, 'brier': 0.260374, 'fav_win_rate': 0.5, 'mean_p_fav': 0.7034, 'gap': -0.2034}, {'label': 'favorito L, rival L rival directo', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 102, 'brier': 0.231344, 'fav_win_rate': 0.5784, 'mean_p_fav': 0.6299, 'gap': -0.0515}, {'label': 'favorito L, rival L rival Q', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 42, 'brier': 0.22035, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6255, 'gap': -0.0541}, {'label': 'favorito L, rival L rival WC', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 15, 'brier': 0.186521, 'fav_win_rate': 0.7333, 'mean_p_fav': 0.6151, 'gap': 0.1182}, {'label': 'favorito L, rival L rival LL', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 7, 'brier': 0.216579, 'fav_win_rate': 0.7143, 'mean_p_fav': 0.6678, 'gap': 0.0465}], 'headline': [{'label': 'favorito R, rival R rival directo', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 6441, 'brier': 0.210658, 'fav_win_rate': 0.6566, 'mean_p_fav': 0.641, 'gap': 0.0156}, {'label': 'favorito R, rival R rival Q', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 1092, 'brier': 0.216975, 'fav_win_rate': 0.6474, 'mean_p_fav': 0.6685, 'gap': -0.0211}, {'label': 'favorito R, rival R rival WC', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 519, 'brier': 0.213425, 'fav_win_rate': 0.6513, 'mean_p_fav': 0.6564, 'gap': -0.0051}, {'label': 'favorito R, rival R rival LL', 'fav_hand': 'R', 'rival_hand': 'R', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 313, 'brier': 0.216251, 'fav_win_rate': 0.6709, 'mean_p_fav': 0.6655, 'gap': 0.0054}, {'label': 'favorito R, rival L rival directo', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 974, 'brier': 0.210304, 'fav_win_rate': 0.6653, 'mean_p_fav': 0.6409, 'gap': 0.0244}, {'label': 'favorito R, rival L rival Q', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 228, 'brier': 0.24275, 'fav_win_rate': 0.5965, 'mean_p_fav': 0.6709, 'gap': -0.0744}, {'label': 'favorito R, rival L rival WC', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 112, 'brier': 0.218346, 'fav_win_rate': 0.6607, 'mean_p_fav': 0.6467, 'gap': 0.014}, {'label': 'favorito R, rival L rival LL', 'fav_hand': 'R', 'rival_hand': 'L', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 32, 'brier': 0.198788, 'fav_win_rate': 0.75, 'mean_p_fav': 0.6616, 'gap': 0.0884}, {'label': 'favorito L, rival R rival directo', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 895, 'brier': 0.228852, 'fav_win_rate': 0.6212, 'mean_p_fav': 0.6148, 'gap': 0.0064}, {'label': 'favorito L, rival R rival Q', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 163, 'brier': 0.20827, 'fav_win_rate': 0.6258, 'mean_p_fav': 0.6517, 'gap': -0.0259}, {'label': 'favorito L, rival R rival WC', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 75, 'brier': 0.20463, 'fav_win_rate': 0.72, 'mean_p_fav': 0.6327, 'gap': 0.0873}, {'label': 'favorito L, rival R rival LL', 'fav_hand': 'L', 'rival_hand': 'R', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 40, 'brier': 0.230742, 'fav_win_rate': 0.55, 'mean_p_fav': 0.636, 'gap': -0.086}, {'label': 'favorito L, rival L rival directo', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 102, 'brier': 0.231344, 'fav_win_rate': 0.5784, 'mean_p_fav': 0.6299, 'gap': -0.0515}, {'label': 'favorito L, rival L rival Q', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 42, 'brier': 0.22035, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6255, 'gap': -0.0541}, {'label': 'favorito L, rival L rival WC', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 15, 'brier': 0.186521, 'fav_win_rate': 0.7333, 'mean_p_fav': 0.6151, 'gap': 0.1182}, {'label': 'favorito L, rival L rival LL', 'fav_hand': 'L', 'rival_hand': 'L', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 7, 'brier': 0.216579, 'fav_win_rate': 0.7143, 'mean_p_fav': 0.6678, 'gap': 0.0465}]}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mano_g,
    mano_p, entrada_g, entrada_p), muestra comun."""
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


def _cell(label, fav_hand, rival_hand, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "fav_hand": fav_hand,
            "rival_hand": rival_hand, "entry": entry,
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
        for year, p, wh, lh, we, le in data:
            if year in years:
                fh, oh, oe = (wh, lh, le) if p >= 0.5 \
                    else (lh, wh, we)
                recs.append((p, fh, oh, oe))
        excluded[period] = sum(
            1 for _p, fh, oh, oe in recs
            if fh not in ("R", "L") or oh not in ("R", "L")
            or oe not in ("", "Q", "WC", "LL"))
        for fh, oh in HAND_PAIRS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, a, b, oe in recs
                      if a == fh and b == oh and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"favorito {fh}, rival {oh} "
                        f"rival {name}",
                        fh, oh, name, period, ps))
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
        "proxy": "winner_hand/loser_hand y winner_entry/"
                 "loser_entry del rival (no favorito) "
                 "reales de la fuente, sin proxy; mano "
                 "U/vacia u otro codigo fuera, declarado",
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


def analyze(index=12):
    """Celda real del cruce manos x entrada del rival
    (16 celdas; indice 12 = favorito L, rival L rival
    directo, el titular)."""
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
