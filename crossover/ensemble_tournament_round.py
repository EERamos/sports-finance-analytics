"""Error del ensamble por ronda del torneo (ola 44), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Campo
verificado en la cache: round (R128 4.000, R64 4.599,
R32 9.691, R16 5.555, QF 2.779, SF 1.449, F 731,
RR 3.052, BR 4 en toda la cache). Distinto de cruce de
manos (ola 43) y tipo de entrada (ola 42): la ronda NO
es componente del ensamble, aunque los supervivientes
de rondas tardias ya ganaron partidos esa semana.
Muestra comun 2018-2026 con ranking y >=10 partidos
previos: 19.732. Titular honesto: la brecha mayor esta
temprano, no tarde. Ronda temprana (R128+R64): +2,53 pp
validacion (n=2.288) y +1,24 pp test (n=3.347, Brier
0,211420); tardia (QF+SF+F): +1,03/+0,74 pp. La final
sola engana: +6,35 pp validacion (n=227) colapsa a
+0,57 pp test (n=290). SF es negativa en ambos
(-1,48/-0,68 pp) y el resto RR/BR voltea de +4,47 a
-0,72 pp: no perseguir celdas chicas.
Diagnostico, no una variable nueva validada.
Regenerable: python3 -m crossover --export-round
docs/data/ensemble_tournament_round.json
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

# Ronda firmada tal como viene en la cache; BR (tercer
# puesto, 4 partidos) se agrupa con RR como resto.
CATEGORIES = ("R128", "R64", "R32", "R16", "QF", "SF",
              "F", "resto (RR o BR)")
# Tramos de ronda: temprana, media, tardia, resto.
ROUND_BINS = (("temprana (R128+R64)", ("R128", "R64")),
              ("media (R32+R16)", ("R32", "R16")),
              ("tardía (QF+SF+F)", ("QF", "SF", "F")),
              ("resto (RR o BR)", ("RR", "BR")))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-round (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'headline': [{'brier': 0.206126,
               'fav_win_rate': 0.6696,
               'gap': 0.0253,
               'label': 'temprana (R128+R64)',
               'mean_p_fav': 0.6443,
               'n': 2288,
               'period': 'validación 2018-2021'},
              {'brier': 0.218698,
               'fav_win_rate': 0.6459,
               'gap': 0.0103,
               'label': 'tardía (QF+SF+F)',
               'mean_p_fav': 0.6356,
               'n': 1511,
               'period': 'validación 2018-2021'},
              {'brier': 0.217949,
               'fav_win_rate': 0.643,
               'gap': 0.0056,
               'label': 'media (R32+R16)',
               'mean_p_fav': 0.6374,
               'n': 4213,
               'period': 'validación 2018-2021'},
              {'brier': 0.201091,
               'fav_win_rate': 0.6928,
               'gap': 0.0447,
               'label': 'resto (RR o BR)',
               'mean_p_fav': 0.6481,
               'n': 433,
               'period': 'validación 2018-2021'},
              {'brier': 0.21142,
               'fav_win_rate': 0.6588,
               'gap': 0.0124,
               'label': 'temprana (R128+R64)',
               'mean_p_fav': 0.6464,
               'n': 3347,
               'period': 'test 2022-2026'},
              {'brier': 0.214171,
               'fav_win_rate': 0.6487,
               'gap': 0.0074,
               'label': 'tardía (QF+SF+F)',
               'mean_p_fav': 0.6413,
               'n': 1916,
               'period': 'test 2022-2026'},
              {'brier': 0.214709,
               'fav_win_rate': 0.6509,
               'gap': 0.0089,
               'label': 'media (R32+R16)',
               'mean_p_fav': 0.642,
               'n': 5411,
               'period': 'test 2022-2026'},
              {'brier': 0.218512,
               'fav_win_rate': 0.6378,
               'gap': -0.0072,
               'label': 'resto (RR o BR)',
               'mean_p_fav': 0.645,
               'n': 613,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'round_bins': [{'brier': 0.206126,
                 'fav_win_rate': 0.6696,
                 'gap': 0.0253,
                 'label': 'temprana (R128+R64)',
                 'mean_p_fav': 0.6443,
                 'n': 2288,
                 'period': 'validación 2018-2021'},
                {'brier': 0.217949,
                 'fav_win_rate': 0.643,
                 'gap': 0.0056,
                 'label': 'media (R32+R16)',
                 'mean_p_fav': 0.6374,
                 'n': 4213,
                 'period': 'validación 2018-2021'},
                {'brier': 0.218698,
                 'fav_win_rate': 0.6459,
                 'gap': 0.0103,
                 'label': 'tardía (QF+SF+F)',
                 'mean_p_fav': 0.6356,
                 'n': 1511,
                 'period': 'validación 2018-2021'},
                {'brier': 0.201091,
                 'fav_win_rate': 0.6928,
                 'gap': 0.0447,
                 'label': 'resto (RR o BR)',
                 'mean_p_fav': 0.6481,
                 'n': 433,
                 'period': 'validación 2018-2021'},
                {'brier': 0.21142,
                 'fav_win_rate': 0.6588,
                 'gap': 0.0124,
                 'label': 'temprana (R128+R64)',
                 'mean_p_fav': 0.6464,
                 'n': 3347,
                 'period': 'test 2022-2026'},
                {'brier': 0.214709,
                 'fav_win_rate': 0.6509,
                 'gap': 0.0089,
                 'label': 'media (R32+R16)',
                 'mean_p_fav': 0.642,
                 'n': 5411,
                 'period': 'test 2022-2026'},
                {'brier': 0.214171,
                 'fav_win_rate': 0.6487,
                 'gap': 0.0074,
                 'label': 'tardía (QF+SF+F)',
                 'mean_p_fav': 0.6413,
                 'n': 1916,
                 'period': 'test 2022-2026'},
                {'brier': 0.218512,
                 'fav_win_rate': 0.6378,
                 'gap': -0.0072,
                 'label': 'resto (RR o BR)',
                 'mean_p_fav': 0.645,
                 'n': 613,
                 'period': 'test 2022-2026'}],
 'sample': 19732,
 'signed': [{'brier': 0.204469,
             'fav_win_rate': 0.6724,
             'gap': 0.0273,
             'label': 'R128',
             'mean_p_fav': 0.6451,
             'n': 986,
             'period': 'validación 2018-2021'},
            {'brier': 0.20738,
             'fav_win_rate': 0.6674,
             'gap': 0.0237,
             'label': 'R64',
             'mean_p_fav': 0.6437,
             'n': 1302,
             'period': 'validación 2018-2021'},
            {'brier': 0.216233,
             'fav_win_rate': 0.6526,
             'gap': 0.0204,
             'label': 'R32',
             'mean_p_fav': 0.6322,
             'n': 2614,
             'period': 'validación 2018-2021'},
            {'brier': 0.220754,
             'fav_win_rate': 0.6273,
             'gap': -0.0186,
             'label': 'R16',
             'mean_p_fav': 0.6459,
             'n': 1599,
             'period': 'validación 2018-2021'},
            {'brier': 0.219709,
             'fav_win_rate': 0.6464,
             'gap': 0.0093,
             'label': 'QF',
             'mean_p_fav': 0.6371,
             'n': 840,
             'period': 'validación 2018-2021'},
            {'brier': 0.22347,
             'fav_win_rate': 0.6194,
             'gap': -0.0148,
             'label': 'SF',
             'mean_p_fav': 0.6342,
             'n': 444,
             'period': 'validación 2018-2021'},
            {'brier': 0.205624,
             'fav_win_rate': 0.696,
             'gap': 0.0635,
             'label': 'F',
             'mean_p_fav': 0.6325,
             'n': 227,
             'period': 'validación 2018-2021'},
            {'brier': 0.201091,
             'fav_win_rate': 0.6928,
             'gap': 0.0447,
             'label': 'resto (RR o BR)',
             'mean_p_fav': 0.6481,
             'n': 433,
             'period': 'validación 2018-2021'},
            {'brier': 0.213034,
             'fav_win_rate': 0.6426,
             'gap': 0.0121,
             'label': 'R128',
             'mean_p_fav': 0.6305,
             'n': 1595,
             'period': 'test 2022-2026'},
            {'brier': 0.20995,
             'fav_win_rate': 0.6735,
             'gap': 0.0126,
             'label': 'R64',
             'mean_p_fav': 0.6609,
             'n': 1752,
             'period': 'test 2022-2026'},
            {'brier': 0.216551,
             'fav_win_rate': 0.6483,
             'gap': 0.0126,
             'label': 'R32',
             'mean_p_fav': 0.6357,
             'n': 3358,
             'period': 'test 2022-2026'},
            {'brier': 0.211696,
             'fav_win_rate': 0.6551,
             'gap': 0.0029,
             'label': 'R16',
             'mean_p_fav': 0.6522,
             'n': 2053,
             'period': 'test 2022-2026'},
            {'brier': 0.211931,
             'fav_win_rate': 0.6613,
             'gap': 0.0154,
             'label': 'QF',
             'mean_p_fav': 0.6459,
             'n': 1060,
             'period': 'test 2022-2026'},
            {'brier': 0.216224,
             'fav_win_rate': 0.6307,
             'gap': -0.0068,
             'label': 'SF',
             'mean_p_fav': 0.6375,
             'n': 566,
             'period': 'test 2022-2026'},
            {'brier': 0.218351,
             'fav_win_rate': 0.6379,
             'gap': 0.0057,
             'label': 'F',
             'mean_p_fav': 0.6322,
             'n': 290,
             'period': 'test 2022-2026'},
            {'brier': 0.218512,
             'fav_win_rate': 0.6378,
             'gap': -0.0072,
             'label': 'resto (RR o BR)',
             'mean_p_fav': 0.645,
             'n': 613,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (cache repo hermano)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _category(round_code):
    return round_code if round_code in CATEGORIES[:7] \
        else CATEGORIES[7]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, ronda)
    de la muestra comun con ranking."""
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
                             (r.get("round") or "").strip()))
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


def _cell(label, period, ps):
    m = _metrics(ps)
    return {"label": label, "period": period, "n": m["n"],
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
    signed, round_bins, headline = [], [], []
    for period, years in PERIODS:
        recs = [(p, rnd) for year, p, rnd in data
                if year in years]
        for label in CATEGORIES:
            ps = [p for p, rnd in recs
                  if _category(rnd) == label]
            if ps:
                signed.append(_cell(label, period, ps))
        for label, codes in ROUND_BINS:
            ps = [p for p, rnd in recs if rnd in codes]
            if ps:
                round_bins.append(_cell(label, period, ps))
        for label, codes in (ROUND_BINS[0], ROUND_BINS[2],
                             ROUND_BINS[1], ROUND_BINS[3]):
            ps = [p for p, rnd in recs if rnd in codes]
            headline.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "round_bins": round_bins, "headline": headline}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "weights": {"elo": FROZEN[0], "rank": FROZEN[1],
                    "serve_return": FROZEN[2]},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "sample": data["sample"], "signed": data["signed"],
        "round_bins": data["round_bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=6):
    """Ronda real (0 R128 ... 6 F, 7 resto RR o BR)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(CATEGORIES):
        raise ValueError("ronda fuera de la tabla")
    label = CATEGORIES[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "round_bins": REAL["round_bins"],
            "headline": REAL["headline"]}
