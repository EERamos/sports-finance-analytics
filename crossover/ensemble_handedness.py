"""Error del ensamble por cruce de manos (ola 43), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Campos
verificados en la cache: winner_hand/loser_hand (R diestro,
L zurdo, U desconocido; ganador R 27.543, L 4.195, U 122;
perdedor R 27.086, L 4.490, U 280, vacio 4). Distinto de
tipo de entrada (ola 42) y siembra (ola 41): la mano NO es
componente del ensamble. Muestra comun 2018-2026 con
ranking y >=10 partidos previos: 19.732.
Titular honesto: la ventaja zurda contra diestro ya esta
en el precio; el hueco esta entre zurdos. Favorito L
contra rival R: brecha +0,57 pp validacion (n=902) y
+0,45 pp test (n=1.196, Brier 0,224627). Favorito R
contra rival L: +2,02/+1,02 pp. Pero favorito L contra
rival L da -3,65 pp validacion (n=174) y -3,76 pp test
(n=171, Brier 0,224095): replica, celdas chicas
declaradas. R contra R: +1,52/+0,97 pp. El resto U/vacio
solo aparece en test (n=32, +11,64 pp: no interpretar).
Diagnostico, no una variable nueva validada.
Regenerable: python3 -m crossover --export-handedness
docs/data/ensemble_handedness.json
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

# Categoria firmada segun mano de favorito y rival.
CATEGORIES = ("favorito R, rival R",
              "favorito R, rival L",
              "favorito L, rival R",
              "favorito L, rival L",
              "resto (U o vacío)")
# Mano del rival (no favorito).
RIVAL_BINS = (("R", "rival R"), ("L", "rival L"),
              ("OTRO", "rival otro"))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-handedness (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'hand_bins': [{'brier': 0.213852,
                'fav_win_rate': 0.6535,
                'gap': 0.014,
                'label': 'rival R',
                'mean_p_fav': 0.6395,
                'n': 7160,
                'period': 'validación 2018-2021'},
               {'brier': 0.214928,
                'fav_win_rate': 0.6521,
                'gap': 0.0125,
                'label': 'rival L',
                'mean_p_fav': 0.6396,
                'n': 1285,
                'period': 'validación 2018-2021'},
               {'brier': 0.213356,
                'fav_win_rate': 0.6526,
                'gap': 0.0094,
                'label': 'rival R',
                'mean_p_fav': 0.6432,
                'n': 9719,
                'period': 'test 2022-2026'},
               {'brier': 0.216899,
                'fav_win_rate': 0.6499,
                'gap': 0.0052,
                'label': 'rival L',
                'mean_p_fav': 0.6447,
                'n': 1551,
                'period': 'test 2022-2026'},
               {'brier': 0.217241,
                'fav_win_rate': 0.5882,
                'gap': -0.0182,
                'label': 'rival otro',
                'mean_p_fav': 0.6064,
                'n': 17,
                'period': 'test 2022-2026'}],
 'headline': [{'brier': 0.211603,
               'fav_win_rate': 0.6375,
               'gap': 0.0057,
               'label': 'favorito L, rival R',
               'mean_p_fav': 0.6318,
               'n': 902,
               'period': 'validación 2018-2021'},
              {'brier': 0.2132,
               'fav_win_rate': 0.6616,
               'gap': 0.0202,
               'label': 'favorito R, rival L',
               'mean_p_fav': 0.6414,
               'n': 1111,
               'period': 'validación 2018-2021'},
              {'brier': 0.225958,
               'fav_win_rate': 0.592,
               'gap': -0.0365,
               'label': 'favorito L, rival L',
               'mean_p_fav': 0.6285,
               'n': 174,
               'period': 'validación 2018-2021'},
              {'brier': 0.214176,
               'fav_win_rate': 0.6558,
               'gap': 0.0152,
               'label': 'favorito R, rival R',
               'mean_p_fav': 0.6406,
               'n': 6258,
               'period': 'validación 2018-2021'},
              {'brier': 0.224627,
               'fav_win_rate': 0.6263,
               'gap': 0.0045,
               'label': 'favorito L, rival R',
               'mean_p_fav': 0.6218,
               'n': 1196,
               'period': 'test 2022-2026'},
              {'brier': 0.216057,
               'fav_win_rate': 0.657,
               'gap': 0.0102,
               'label': 'favorito R, rival L',
               'mean_p_fav': 0.6468,
               'n': 1379,
               'period': 'test 2022-2026'},
              {'brier': 0.224095,
               'fav_win_rate': 0.5906,
               'gap': -0.0376,
               'label': 'favorito L, rival L',
               'mean_p_fav': 0.6282,
               'n': 171,
               'period': 'test 2022-2026'},
              {'brier': 0.211916,
               'fav_win_rate': 0.6559,
               'gap': 0.0097,
               'label': 'favorito R, rival R',
               'mean_p_fav': 0.6462,
               'n': 8509,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'sample': 19732,
 'signed': [{'brier': 0.214176,
             'fav_win_rate': 0.6558,
             'gap': 0.0152,
             'label': 'favorito R, rival R',
             'mean_p_fav': 0.6406,
             'n': 6258,
             'period': 'validación 2018-2021'},
            {'brier': 0.2132,
             'fav_win_rate': 0.6616,
             'gap': 0.0202,
             'label': 'favorito R, rival L',
             'mean_p_fav': 0.6414,
             'n': 1111,
             'period': 'validación 2018-2021'},
            {'brier': 0.211603,
             'fav_win_rate': 0.6375,
             'gap': 0.0057,
             'label': 'favorito L, rival R',
             'mean_p_fav': 0.6318,
             'n': 902,
             'period': 'validación 2018-2021'},
            {'brier': 0.225958,
             'fav_win_rate': 0.592,
             'gap': -0.0365,
             'label': 'favorito L, rival L',
             'mean_p_fav': 0.6285,
             'n': 174,
             'period': 'validación 2018-2021'},
            {'brier': 0.211916,
             'fav_win_rate': 0.6559,
             'gap': 0.0097,
             'label': 'favorito R, rival R',
             'mean_p_fav': 0.6462,
             'n': 8509,
             'period': 'test 2022-2026'},
            {'brier': 0.216057,
             'fav_win_rate': 0.657,
             'gap': 0.0102,
             'label': 'favorito R, rival L',
             'mean_p_fav': 0.6468,
             'n': 1379,
             'period': 'test 2022-2026'},
            {'brier': 0.224627,
             'fav_win_rate': 0.6263,
             'gap': 0.0045,
             'label': 'favorito L, rival R',
             'mean_p_fav': 0.6218,
             'n': 1196,
             'period': 'test 2022-2026'},
            {'brier': 0.224095,
             'fav_win_rate': 0.5906,
             'gap': -0.0376,
             'label': 'favorito L, rival L',
             'mean_p_fav': 0.6282,
             'n': 171,
             'period': 'test 2022-2026'},
            {'brier': 0.175122,
             'fav_win_rate': 0.75,
             'gap': 0.1164,
             'label': 'resto (U o vacío)',
             'mean_p_fav': 0.6336,
             'n': 32,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _norm(hand):
    hand = (hand or "").strip()
    return hand if hand in ("R", "L") else "OTRO"


def _category(fav_hand, dog_hand):
    pair = (fav_hand, dog_hand)
    for i, cat in enumerate((("R", "R"), ("R", "L"),
                             ("L", "R"), ("L", "L"))):
        if pair == cat:
            return CATEGORIES[i]
    return CATEGORIES[4]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mano_g,
    mano_p) de la muestra comun con ranking."""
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
                             _norm(r.get("winner_hand")),
                             _norm(r.get("loser_hand"))))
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
    signed, hand_bins, headline = [], [], []
    for period, years in PERIODS:
        recs = []
        for year, p, we, le in data:
            if year in years:
                fe, de = (we, le) if p >= 0.5 else (le, we)
                recs.append((p, fe, de))
        for label in CATEGORIES:
            ps = [p for p, fe, de in recs
                  if _category(fe, de) == label]
            if ps:
                signed.append(_cell(label, period, ps))
        for code, label in RIVAL_BINS:
            ps = [p for p, fe, de in recs if de == code]
            if ps:
                hand_bins.append(_cell(label, period, ps))
        for label in (CATEGORIES[2], CATEGORIES[1],
                      CATEGORIES[3], CATEGORIES[0]):
            ps = [p for p, fe, de in recs
                  if _category(fe, de) == label]
            headline.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "hand_bins": hand_bins, "headline": headline}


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
        "hand_bins": data["hand_bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=3):
    """Categoria real (0 favorito R rival R ... 3 favorito L
    rival L ... 4 resto U o vacío)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(CATEGORIES):
        raise ValueError("categoria fuera de la tabla")
    label = CATEGORIES[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "hand_bins": REAL["hand_bins"],
            "headline": REAL["headline"]}
