"""Error del ensamble por tipo de entrada (ola 42), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Campos
verificados en la cache: winner_entry/loser_entry (vacio =
entrada directa; Q = qualifier, WC = wildcard, y otros
codigos LL/PR/SE/Alt agrupados como "otro"). En la cache
completa: ganador Q en 2.501 partidos y WC en 1.272;
perdedor Q en 3.756 y WC en 2.139. Distinto de la brecha
de siembra (ola 41) y de ranking (ola 40): el tipo de
entrada NO es un componente del ensamble; resume como
entro cada jugador al cuadro. Muestra comun 2018-2026 con
ranking y >=10 partidos previos: 19.732.

Titular honesto: el qualifier viene en forma y el modelo
no lo ve. Favorito Q contra rival directo: brecha test
+9,78 pp (n=226, Brier 0,238915), validacion +6,35 pp
(n=167): replica, celdas chicas declaradas. El espejo
tambien replica: favorito directo contra rival Q da
-3,02 pp en test (n=1.365) y -2,10 pp en validacion
(n=1.052), el modelo sobrevalora al favorito porque el
qualifier ya gano partidos esa semana. El wildcard es lo
contrario: favorito WC contra rival directo da -3,83 pp
en test (n=193) y -1,63 pp en validacion (n=134), y
favorito directo contra rival WC apenas +0,68/+0,51 pp.
Ambos directos: +1,48 pp test, +1,94 pp validacion.
Diagnostico, no una variable nueva validada.
Regenerable: python3 -m crossover --export-entry-type
docs/data/ensemble_entry_type.json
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

# Categoria firmada segun entrada de favorito y rival.
CATEGORIES = ("ambos directos",
              "favorito directo, rival Q",
              "favorito directo, rival WC",
              "favorito Q, rival directo",
              "favorito WC, rival directo",
              "resto de combinaciones")
# Tipo de entrada del rival (no favorito).
RIVAL_BINS = (("", "rival directo"), ("Q", "rival Q"),
              ("WC", "rival WC"), ("OTRO", "rival otro"))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-entry-type (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'entry_bins': [{'brier': 0.213705,
                 'fav_win_rate': 0.654,
                 'gap': 0.0199,
                 'label': 'rival directo',
                 'mean_p_fav': 0.6341,
                 'n': 6326,
                 'period': 'validación 2018-2021'},
                {'brier': 0.217184,
                 'fav_win_rate': 0.6388,
                 'gap': -0.0185,
                 'label': 'rival Q',
                 'mean_p_fav': 0.6573,
                 'n': 1174,
                 'period': 'validación 2018-2021'},
                {'brier': 0.211932,
                 'fav_win_rate': 0.66,
                 'gap': 0.003,
                 'label': 'rival WC',
                 'mean_p_fav': 0.657,
                 'n': 497,
                 'period': 'validación 2018-2021'},
                {'brier': 0.212412,
                 'fav_win_rate': 0.6741,
                 'gap': 0.024,
                 'label': 'rival otro',
                 'mean_p_fav': 0.6501,
                 'n': 448,
                 'period': 'validación 2018-2021'},
                {'brier': 0.212691,
                 'fav_win_rate': 0.6532,
                 'gap': 0.0151,
                 'label': 'rival directo',
                 'mean_p_fav': 0.6381,
                 'n': 8429,
                 'period': 'test 2022-2026'},
                {'brier': 0.220026,
                 'fav_win_rate': 0.6357,
                 'gap': -0.0301,
                 'label': 'rival Q',
                 'mean_p_fav': 0.6658,
                 'n': 1529,
                 'period': 'test 2022-2026'},
                {'brier': 0.212298,
                 'fav_win_rate': 0.6607,
                 'gap': 0.0094,
                 'label': 'rival WC',
                 'mean_p_fav': 0.6513,
                 'n': 731,
                 'period': 'test 2022-2026'},
                {'brier': 0.216265,
                 'fav_win_rate': 0.6689,
                 'gap': 0.0183,
                 'label': 'rival otro',
                 'mean_p_fav': 0.6506,
                 'n': 598,
                 'period': 'test 2022-2026'}],
 'headline': [{'brier': 0.231247,
               'fav_win_rate': 0.6228,
               'gap': 0.0635,
               'label': 'favorito Q, rival directo',
               'mean_p_fav': 0.5593,
               'n': 167,
               'period': 'validación 2018-2021'},
              {'brier': 0.215266,
               'fav_win_rate': 0.6445,
               'gap': -0.021,
               'label': 'favorito directo, rival Q',
               'mean_p_fav': 0.6655,
               'n': 1052,
               'period': 'validación 2018-2021'},
              {'brier': 0.239434,
               'fav_win_rate': 0.5597,
               'gap': -0.0163,
               'label': 'favorito WC, rival directo',
               'mean_p_fav': 0.576,
               'n': 134,
               'period': 'validación 2018-2021'},
              {'brier': 0.211157,
               'fav_win_rate': 0.6682,
               'gap': 0.0051,
               'label': 'favorito directo, rival WC',
               'mean_p_fav': 0.6631,
               'n': 446,
               'period': 'validación 2018-2021'},
              {'brier': 0.238915,
               'fav_win_rate': 0.6504,
               'gap': 0.0978,
               'label': 'favorito Q, rival directo',
               'mean_p_fav': 0.5526,
               'n': 226,
               'period': 'test 2022-2026'},
              {'brier': 0.21785,
               'fav_win_rate': 0.6425,
               'gap': -0.0302,
               'label': 'favorito directo, rival Q',
               'mean_p_fav': 0.6727,
               'n': 1365,
               'period': 'test 2022-2026'},
              {'brier': 0.244722,
               'fav_win_rate': 0.5492,
               'gap': -0.0383,
               'label': 'favorito WC, rival directo',
               'mean_p_fav': 0.5875,
               'n': 193,
               'period': 'test 2022-2026'},
              {'brier': 0.209903,
               'fav_win_rate': 0.6682,
               'gap': 0.0068,
               'label': 'favorito directo, rival WC',
               'mean_p_fav': 0.6614,
               'n': 642,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'sample': 19732,
 'signed': [{'brier': 0.212174,
             'fav_win_rate': 0.6578,
             'gap': 0.0194,
             'label': 'ambos directos',
             'mean_p_fav': 0.6384,
             'n': 5944,
             'period': 'validación 2018-2021'},
            {'brier': 0.215266,
             'fav_win_rate': 0.6445,
             'gap': -0.021,
             'label': 'favorito directo, rival Q',
             'mean_p_fav': 0.6655,
             'n': 1052,
             'period': 'validación 2018-2021'},
            {'brier': 0.211157,
             'fav_win_rate': 0.6682,
             'gap': 0.0051,
             'label': 'favorito directo, rival WC',
             'mean_p_fav': 0.6631,
             'n': 446,
             'period': 'validación 2018-2021'},
            {'brier': 0.231247,
             'fav_win_rate': 0.6228,
             'gap': 0.0635,
             'label': 'favorito Q, rival directo',
             'mean_p_fav': 0.5593,
             'n': 167,
             'period': 'validación 2018-2021'},
            {'brier': 0.239434,
             'fav_win_rate': 0.5597,
             'gap': -0.0163,
             'label': 'favorito WC, rival directo',
             'mean_p_fav': 0.576,
             'n': 134,
             'period': 'validación 2018-2021'},
            {'brier': 0.220594,
             'fav_win_rate': 0.6439,
             'gap': 0.0176,
             'label': 'resto de combinaciones',
             'mean_p_fav': 0.6263,
             'n': 702,
             'period': 'validación 2018-2021'},
            {'brier': 0.210528,
             'fav_win_rate': 0.6576,
             'gap': 0.0148,
             'label': 'ambos directos',
             'mean_p_fav': 0.6428,
             'n': 7839,
             'period': 'test 2022-2026'},
            {'brier': 0.21785,
             'fav_win_rate': 0.6425,
             'gap': -0.0302,
             'label': 'favorito directo, rival Q',
             'mean_p_fav': 0.6727,
             'n': 1365,
             'period': 'test 2022-2026'},
            {'brier': 0.209903,
             'fav_win_rate': 0.6682,
             'gap': 0.0068,
             'label': 'favorito directo, rival WC',
             'mean_p_fav': 0.6614,
             'n': 642,
             'period': 'test 2022-2026'},
            {'brier': 0.238915,
             'fav_win_rate': 0.6504,
             'gap': 0.0978,
             'label': 'favorito Q, rival directo',
             'mean_p_fav': 0.5526,
             'n': 226,
             'period': 'test 2022-2026'},
            {'brier': 0.244722,
             'fav_win_rate': 0.5492,
             'gap': -0.0383,
             'label': 'favorito WC, rival directo',
             'mean_p_fav': 0.5875,
             'n': 193,
             'period': 'test 2022-2026'},
            {'brier': 0.225077,
             'fav_win_rate': 0.6331,
             'gap': 0.0057,
             'label': 'resto de combinaciones',
             'mean_p_fav': 0.6274,
             'n': 1022,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _norm(entry):
    entry = (entry or "").strip()
    return entry if entry in ("", "Q", "WC") else "OTRO"


def _category(fav_entry, dog_entry):
    pair = (fav_entry, dog_entry)
    if pair == ("", ""):
        return CATEGORIES[0]
    if pair == ("", "Q"):
        return CATEGORIES[1]
    if pair == ("", "WC"):
        return CATEGORIES[2]
    if pair == ("Q", ""):
        return CATEGORIES[3]
    if pair == ("WC", ""):
        return CATEGORIES[4]
    return CATEGORIES[5]


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, entrada_g,
    entrada_p) de la muestra comun con ranking."""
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
                             _norm(r.get("winner_entry")),
                             _norm(r.get("loser_entry"))))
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
    signed, entry_bins, headline = [], [], []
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
                entry_bins.append(_cell(label, period, ps))
        for label in (CATEGORIES[3], CATEGORIES[1],
                      CATEGORIES[4], CATEGORIES[2]):
            ps = [p for p, fe, de in recs
                  if _category(fe, de) == label]
            headline.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "entry_bins": entry_bins, "headline": headline}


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
        "entry_bins": data["entry_bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=3):
    """Categoria real (0 ambos directos ... 3 favorito Q
    contra rival directo ... 5 resto de combinaciones)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(CATEGORIES):
        raise ValueError("categoria fuera de la tabla")
    label = CATEGORIES[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "entry_bins": REAL["entry_bins"],
            "headline": REAL["headline"]}
