"""Error del ensamble por ronda x entrada del rival
(ola 73), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce tramo de
ronda real (round agrupado como ola 44: temprana
R128+R64, media R32+R16, tardia QF+SF+F, resto RR/BR)
x tipo de entrada DEL RIVAL, el no favorito
(directo/Q/WC/LL, campos reales winner_entry/
loser_entry), sin proxy. Distinto de nivel x entrada
del rival (ola 72), de transicion x entrada del rival
(ola 71) y de ronda sola (ola 44): aqui se pregunta en
que tramo vive la prima del rival Q. Muestra comun
19.732; rivales con otro codigo (175 validacion, 205
test) fuera de las celdas, declarado. Resto rival
Q/WC/LL estan vacias en ambos periodos (RR/BR no usan
codigos de entrada), declarado; la celda no vacia mas
chica es tardia rival LL en validacion (n=32).

Titular honesto: contra rival Q el favorito rinde por
debajo de lo declarado en test temprano y en el tramo
medio, y la brecha vive temprano: -0,49 pp validacion
(n=389) a -5,73 pp test (n=537, Brier 0,223474);
media rival Q -1,73 a -1,87 pp (n=637/854) y tardia
rival Q voltea de -5,86 pp (n=148) a +0,50 pp test
(n=138, celda chica: no perseguirla). Rival directo
replica positivo en los tres tramos principales en
test (+2,70/+1,49/+0,64 pp). Confusores: ronda
correlacionada con supervivencia esa semana, nivel,
formato y superficie; entrada del rival correlacionada
con la del favorito; sin intervalos; diagnostico, no
recalibracion validada.
Regenerable: python3 -m crossover
--export-round-opponent-entry
docs/data/ensemble_round_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_tournament_round import ROUND_BINS
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"{label} rival {name}"
               for label, _codes in ROUND_BINS
               for _e, name in ENTRY_BINS)

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-level-opponent-entry.
REAL = {'bins': [{'brier': 0.215593,
           'entry': 'Q',
           'fav_win_rate': 0.6504,
           'gap': -0.0049,
           'label': 'temprana (R128+R64) rival Q',
           'mean_p_fav': 0.6553,
           'n': 389,
           'period': 'validación 2018-2021',
           'round_bin': 'temprana (R128+R64)'},
          {'brier': 0.215799,
           'entry': 'Q',
           'fav_win_rate': 0.6421,
           'gap': -0.0173,
           'label': 'media (R32+R16) rival Q',
           'mean_p_fav': 0.6594,
           'n': 637,
           'period': 'validación 2018-2021',
           'round_bin': 'media (R32+R16)'},
          {'brier': 0.227324,
           'entry': 'Q',
           'fav_win_rate': 0.5946,
           'gap': -0.0586,
           'label': 'tardía (QF+SF+F) rival Q',
           'mean_p_fav': 0.6532,
           'n': 148,
           'period': 'validación 2018-2021',
           'round_bin': 'tardía (QF+SF+F)'},
          {'brier': 0.223474,
           'entry': 'Q',
           'fav_win_rate': 0.6089,
           'gap': -0.0573,
           'label': 'temprana (R128+R64) rival Q',
           'mean_p_fav': 0.6662,
           'n': 537,
           'period': 'test 2022-2026',
           'round_bin': 'temprana (R128+R64)'},
          {'brier': 0.2195,
           'entry': 'Q',
           'fav_win_rate': 0.644,
           'gap': -0.0187,
           'label': 'media (R32+R16) rival Q',
           'mean_p_fav': 0.6627,
           'n': 854,
           'period': 'test 2022-2026',
           'round_bin': 'media (R32+R16)'},
          {'brier': 0.209863,
           'entry': 'Q',
           'fav_win_rate': 0.6884,
           'gap': 0.005,
           'label': 'tardía (QF+SF+F) rival Q',
           'mean_p_fav': 0.6834,
           'n': 138,
           'period': 'test 2022-2026',
           'round_bin': 'tardía (QF+SF+F)'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 205,
                    'validación 2018-2021': 175},
 'headline': [{'brier': 0.20675,
               'entry': 'directo',
               'fav_win_rate': 0.6687,
               'gap': 0.027,
               'label': 'temprana (R128+R64) rival directo',
               'mean_p_fav': 0.6417,
               'n': 2433,
               'period': 'test 2022-2026',
               'round_bin': 'temprana (R128+R64)'},
              {'brier': 0.223474,
               'entry': 'Q',
               'fav_win_rate': 0.6089,
               'gap': -0.0573,
               'label': 'temprana (R128+R64) rival Q',
               'mean_p_fav': 0.6662,
               'n': 537,
               'period': 'test 2022-2026',
               'round_bin': 'temprana (R128+R64)'},
              {'brier': 0.228659,
               'entry': 'WC',
               'fav_win_rate': 0.6316,
               'gap': -0.0242,
               'label': 'temprana (R128+R64) rival WC',
               'mean_p_fav': 0.6558,
               'n': 209,
               'period': 'test 2022-2026',
               'round_bin': 'temprana (R128+R64)'},
              {'brier': 0.219246,
               'entry': 'LL',
               'fav_win_rate': 0.7094,
               'gap': 0.0552,
               'label': 'temprana (R128+R64) rival LL',
               'mean_p_fav': 0.6542,
               'n': 117,
               'period': 'test 2022-2026',
               'round_bin': 'temprana (R128+R64)'},
              {'brier': 0.21415,
               'entry': 'directo',
               'fav_win_rate': 0.6505,
               'gap': 0.0149,
               'label': 'media (R32+R16) rival directo',
               'mean_p_fav': 0.6356,
               'n': 3768,
               'period': 'test 2022-2026',
               'round_bin': 'media (R32+R16)'},
              {'brier': 0.2195,
               'entry': 'Q',
               'fav_win_rate': 0.644,
               'gap': -0.0187,
               'label': 'media (R32+R16) rival Q',
               'mean_p_fav': 0.6627,
               'n': 854,
               'period': 'test 2022-2026',
               'round_bin': 'media (R32+R16)'},
              {'brier': 0.204239,
               'entry': 'WC',
               'fav_win_rate': 0.6802,
               'gap': 0.0323,
               'label': 'media (R32+R16) rival WC',
               'mean_p_fav': 0.6479,
               'n': 444,
               'period': 'test 2022-2026',
               'round_bin': 'media (R32+R16)'},
              {'brier': 0.223257,
               'entry': 'LL',
               'fav_win_rate': 0.6234,
               'gap': -0.0409,
               'label': 'media (R32+R16) rival LL',
               'mean_p_fav': 0.6643,
               'n': 231,
               'period': 'test 2022-2026',
               'round_bin': 'media (R32+R16)'},
              {'brier': 0.21603,
               'entry': 'directo',
               'fav_win_rate': 0.6421,
               'gap': 0.0064,
               'label': 'tardía (QF+SF+F) rival directo',
               'mean_p_fav': 0.6357,
               'n': 1615,
               'period': 'test 2022-2026',
               'round_bin': 'tardía (QF+SF+F)'},
              {'brier': 0.209863,
               'entry': 'Q',
               'fav_win_rate': 0.6884,
               'gap': 0.005,
               'label': 'tardía (QF+SF+F) rival Q',
               'mean_p_fav': 0.6834,
               'n': 138,
               'period': 'test 2022-2026',
               'round_bin': 'tardía (QF+SF+F)'},
              {'brier': 0.214336,
               'entry': 'WC',
               'fav_win_rate': 0.6282,
               'gap': -0.0302,
               'label': 'tardía (QF+SF+F) rival WC',
               'mean_p_fav': 0.6584,
               'n': 78,
               'period': 'test 2022-2026',
               'round_bin': 'tardía (QF+SF+F)'},
              {'brier': 0.17211,
               'entry': 'LL',
               'fav_win_rate': 0.7778,
               'gap': 0.107,
               'label': 'tardía (QF+SF+F) rival LL',
               'mean_p_fav': 0.6708,
               'n': 45,
               'period': 'test 2022-2026',
               'round_bin': 'tardía (QF+SF+F)'},
              {'brier': 0.218512,
               'entry': 'directo',
               'fav_win_rate': 0.6378,
               'gap': -0.0072,
               'label': 'resto (RR o BR) rival directo',
               'mean_p_fav': 0.645,
               'n': 613,
               'period': 'test 2022-2026',
               'round_bin': 'resto (RR o BR)'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'sin proxy: round real agrupado en tramos '
          'temprana/media/tardia/resto como ola 44; '
          'winner_entry/loser_entry del rival (no '
          'favorito) reales de la fuente',
 'sample': 19732,
 'signed': [{'brier': 0.202834,
             'entry': 'directo',
             'fav_win_rate': 0.6785,
             'gap': 0.0382,
             'label': 'temprana (R128+R64) rival directo',
             'mean_p_fav': 0.6403,
             'n': 1686,
             'period': 'validación 2018-2021',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.215593,
             'entry': 'Q',
             'fav_win_rate': 0.6504,
             'gap': -0.0049,
             'label': 'temprana (R128+R64) rival Q',
             'mean_p_fav': 0.6553,
             'n': 389,
             'period': 'validación 2018-2021',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.218598,
             'entry': 'WC',
             'fav_win_rate': 0.6148,
             'gap': -0.04,
             'label': 'temprana (R128+R64) rival WC',
             'mean_p_fav': 0.6548,
             'n': 122,
             'period': 'validación 2018-2021',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.205779,
             'entry': 'LL',
             'fav_win_rate': 0.7083,
             'gap': 0.0493,
             'label': 'temprana (R128+R64) rival LL',
             'mean_p_fav': 0.659,
             'n': 72,
             'period': 'validación 2018-2021',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.22014,
             'entry': 'directo',
             'fav_win_rate': 0.6343,
             'gap': 0.005,
             'label': 'media (R32+R16) rival directo',
             'mean_p_fav': 0.6293,
             'n': 2967,
             'period': 'validación 2018-2021',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.215799,
             'entry': 'Q',
             'fav_win_rate': 0.6421,
             'gap': -0.0173,
             'label': 'media (R32+R16) rival Q',
             'mean_p_fav': 0.6594,
             'n': 637,
             'period': 'validación 2018-2021',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.206374,
             'entry': 'WC',
             'fav_win_rate': 0.6821,
             'gap': 0.0215,
             'label': 'media (R32+R16) rival WC',
             'mean_p_fav': 0.6606,
             'n': 324,
             'period': 'validación 2018-2021',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.204194,
             'entry': 'LL',
             'fav_win_rate': 0.7219,
             'gap': 0.0662,
             'label': 'media (R32+R16) rival LL',
             'mean_p_fav': 0.6557,
             'n': 169,
             'period': 'validación 2018-2021',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.21749,
             'entry': 'directo',
             'fav_win_rate': 0.654,
             'gap': 0.0219,
             'label': 'tardía (QF+SF+F) rival directo',
             'mean_p_fav': 0.6321,
             'n': 1240,
             'period': 'validación 2018-2021',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.227324,
             'entry': 'Q',
             'fav_win_rate': 0.5946,
             'gap': -0.0586,
             'label': 'tardía (QF+SF+F) rival Q',
             'mean_p_fav': 0.6532,
             'n': 148,
             'period': 'validación 2018-2021',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.2313,
             'entry': 'WC',
             'fav_win_rate': 0.6275,
             'gap': -0.0121,
             'label': 'tardía (QF+SF+F) rival WC',
             'mean_p_fav': 0.6396,
             'n': 51,
             'period': 'validación 2018-2021',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.214728,
             'entry': 'LL',
             'fav_win_rate': 0.625,
             'gap': -0.0575,
             'label': 'tardía (QF+SF+F) rival LL',
             'mean_p_fav': 0.6825,
             'n': 32,
             'period': 'validación 2018-2021',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.201091,
             'entry': 'directo',
             'fav_win_rate': 0.6928,
             'gap': 0.0447,
             'label': 'resto (RR o BR) rival directo',
             'mean_p_fav': 0.6481,
             'n': 433,
             'period': 'validación 2018-2021',
             'round_bin': 'resto (RR o BR)'},
            {'brier': 0.20675,
             'entry': 'directo',
             'fav_win_rate': 0.6687,
             'gap': 0.027,
             'label': 'temprana (R128+R64) rival directo',
             'mean_p_fav': 0.6417,
             'n': 2433,
             'period': 'test 2022-2026',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.223474,
             'entry': 'Q',
             'fav_win_rate': 0.6089,
             'gap': -0.0573,
             'label': 'temprana (R128+R64) rival Q',
             'mean_p_fav': 0.6662,
             'n': 537,
             'period': 'test 2022-2026',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.228659,
             'entry': 'WC',
             'fav_win_rate': 0.6316,
             'gap': -0.0242,
             'label': 'temprana (R128+R64) rival WC',
             'mean_p_fav': 0.6558,
             'n': 209,
             'period': 'test 2022-2026',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.219246,
             'entry': 'LL',
             'fav_win_rate': 0.7094,
             'gap': 0.0552,
             'label': 'temprana (R128+R64) rival LL',
             'mean_p_fav': 0.6542,
             'n': 117,
             'period': 'test 2022-2026',
             'round_bin': 'temprana (R128+R64)'},
            {'brier': 0.21415,
             'entry': 'directo',
             'fav_win_rate': 0.6505,
             'gap': 0.0149,
             'label': 'media (R32+R16) rival directo',
             'mean_p_fav': 0.6356,
             'n': 3768,
             'period': 'test 2022-2026',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.2195,
             'entry': 'Q',
             'fav_win_rate': 0.644,
             'gap': -0.0187,
             'label': 'media (R32+R16) rival Q',
             'mean_p_fav': 0.6627,
             'n': 854,
             'period': 'test 2022-2026',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.204239,
             'entry': 'WC',
             'fav_win_rate': 0.6802,
             'gap': 0.0323,
             'label': 'media (R32+R16) rival WC',
             'mean_p_fav': 0.6479,
             'n': 444,
             'period': 'test 2022-2026',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.223257,
             'entry': 'LL',
             'fav_win_rate': 0.6234,
             'gap': -0.0409,
             'label': 'media (R32+R16) rival LL',
             'mean_p_fav': 0.6643,
             'n': 231,
             'period': 'test 2022-2026',
             'round_bin': 'media (R32+R16)'},
            {'brier': 0.21603,
             'entry': 'directo',
             'fav_win_rate': 0.6421,
             'gap': 0.0064,
             'label': 'tardía (QF+SF+F) rival directo',
             'mean_p_fav': 0.6357,
             'n': 1615,
             'period': 'test 2022-2026',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.209863,
             'entry': 'Q',
             'fav_win_rate': 0.6884,
             'gap': 0.005,
             'label': 'tardía (QF+SF+F) rival Q',
             'mean_p_fav': 0.6834,
             'n': 138,
             'period': 'test 2022-2026',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.214336,
             'entry': 'WC',
             'fav_win_rate': 0.6282,
             'gap': -0.0302,
             'label': 'tardía (QF+SF+F) rival WC',
             'mean_p_fav': 0.6584,
             'n': 78,
             'period': 'test 2022-2026',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.17211,
             'entry': 'LL',
             'fav_win_rate': 0.7778,
             'gap': 0.107,
             'label': 'tardía (QF+SF+F) rival LL',
             'mean_p_fav': 0.6708,
             'n': 45,
             'period': 'test 2022-2026',
             'round_bin': 'tardía (QF+SF+F)'},
            {'brier': 0.218512,
             'entry': 'directo',
             'fav_win_rate': 0.6378,
             'gap': -0.0072,
             'label': 'resto (RR o BR) rival directo',
             'mean_p_fav': 0.645,
             'n': 613,
             'period': 'test 2022-2026',
             'round_bin': 'resto (RR o BR)'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, nivel,
    entrada_g, entrada_p) de la muestra comun."""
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
                month = (r.get("round") or "").strip()
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, month,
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



def _round_bin(code):
    for label, codes in ROUND_BINS:
        if code in codes:
            return label
    return "resto (RR o BR)"


def _cell(label, round_bin, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "round_bin": round_bin,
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
        for year, p, level, we, le in data:
            if year in years:
                oe = le if p >= 0.5 else we
                recs.append((p, _round_bin(level), oe))
        excluded[period] = sum(
            1 for _p, _l, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for label, _codes in ROUND_BINS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, lv, oe in recs
                      if lv == label and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{label} rival {name}", label,
                        name, period, ps))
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
        "proxy": "sin proxy: round real agrupado en tramos "
                 "temprana/media/tardia/resto como ola 44; "
                 "winner_entry/loser_entry del rival (no "
                 "favorito) reales de la fuente",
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
    """Celda real (0-3 temprana rival directo/Q/WC/LL,
    4-7 media, 8-11 tardia, 12-15 resto; filas
    ausentes = celda vacia, declarado)."""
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
