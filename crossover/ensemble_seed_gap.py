"""Error del ensamble por brecha de siembra (ola 41), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Campos
verificados en la cache: winner_seed/loser_seed (vacio =
sin semilla; en la cache completa hay semilla de ganador
en 13.466 partidos y de perdedor en 7.800). Distinto de
la brecha de ranking (ola 40): la siembra NO es un
componente del ensamble; es una etiqueta del cuadro que
resume ranking y tamano del torneo. Muestra comun
2018-2026 con ranking y >=10 partidos previos: 19.732.

Titular honesto: la siembra sola no ordena el error.
Favorito sembrado contra rival sin semilla: brecha test
+1,63 pp (n=5.028, Brier 0,194531), validacion +0,99 pp
(n=3.765): replica modesto. Ambos sembrados con el
favorito mejor sembrado: test +2,07 pp (n=1.142),
validacion +3,29 pp (n=725): replica; y con brecha de
siembra 13+ puestos, test +5,44 pp (n=277) y validacion
+6,41 pp (n=142), celdas chicas declaradas. Pero el
favorito sin semilla contra rival sembrado da -3,77 pp
en test (n=581) contra +0,88 pp en validacion (n=493):
no replica. Ambos sembrados con el favorito peor
sembrado tampoco replica (-3,36 test, +1,59 validacion).
Lectura: donde la siembra confirma al favorito, el
modelo se queda corto; donde lo contradice, el signo
cambia entre periodos. Diagnostico, no una variable
nueva validada. Regenerable: python3 -m crossover
--export-seed-gap docs/data/ensemble_seed_gap.json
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

# Categoria firmada segun siembra de favorito y rival.
CATEGORIES = ("favorito sembrado, rival sin semilla",
              "ambos sembrados, favorito mejor semilla",
              "ninguno sembrado",
              "favorito sin semilla, rival sembrado",
              "ambos sembrados, favorito peor semilla")
# Brecha de siembra (rival - favorito) si ambos sembrados.
GAP_BINS = ((-99, -1, "ambos sembrados, favorito peor"),
            (1, 4, "ambos sembrados, brecha 1-4"),
            (5, 12, "ambos sembrados, brecha 5-12"),
            (13, 99, "ambos sembrados, brecha 13+"))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-seed-gap (ver docstring).
REAL = {'cutoff': '2026-05-25',
 'gap_bins': [{'brier': 0.238237,
               'fav_win_rate': 0.5752,
               'gap': 0.0159,
               'label': 'ambos sembrados, favorito peor',
               'mean_p_fav': 0.5593,
               'n': 153,
               'period': 'validación 2018-2021'},
              {'brier': 0.219647,
               'fav_win_rate': 0.6869,
               'gap': 0.0602,
               'label': 'ambos sembrados, brecha 1-4',
               'mean_p_fav': 0.6267,
               'n': 297,
               'period': 'validación 2018-2021'},
              {'brier': 0.210855,
               'fav_win_rate': 0.6643,
               'gap': -0.0109,
               'label': 'ambos sembrados, brecha 5-12',
               'mean_p_fav': 0.6752,
               'n': 286,
               'period': 'validación 2018-2021'},
              {'brier': 0.16096,
               'fav_win_rate': 0.7958,
               'gap': 0.0641,
               'label': 'ambos sembrados, brecha 13+',
               'mean_p_fav': 0.7317,
               'n': 142,
               'period': 'validación 2018-2021'},
              {'brier': 0.236221,
               'fav_win_rate': 0.5369,
               'gap': -0.0336,
               'label': 'ambos sembrados, favorito peor',
               'mean_p_fav': 0.5705,
               'n': 244,
               'period': 'test 2022-2026'},
              {'brier': 0.228822,
               'fav_win_rate': 0.6111,
               'gap': -0.0048,
               'label': 'ambos sembrados, brecha 1-4',
               'mean_p_fav': 0.6159,
               'n': 432,
               'period': 'test 2022-2026'},
              {'brier': 0.200394,
               'fav_win_rate': 0.6882,
               'gap': 0.0246,
               'label': 'ambos sembrados, brecha 5-12',
               'mean_p_fav': 0.6636,
               'n': 433,
               'period': 'test 2022-2026'},
              {'brier': 0.166814,
               'fav_win_rate': 0.7798,
               'gap': 0.0544,
               'label': 'ambos sembrados, brecha 13+',
               'mean_p_fav': 0.7254,
               'n': 277,
               'period': 'test 2022-2026'}],
 'headline': [{'brier': 0.196988,
               'fav_win_rate': 0.693,
               'gap': 0.0099,
               'label': 'favorito sembrado, rival sin '
                        'semilla',
               'mean_p_fav': 0.6831,
               'n': 3765,
               'period': 'validación 2018-2021'},
              {'brier': 0.204684,
               'fav_win_rate': 0.6993,
               'gap': 0.0329,
               'label': 'ambos sembrados, favorito mejor '
                        'semilla',
               'mean_p_fav': 0.6664,
               'n': 725,
               'period': 'validación 2018-2021'},
              {'brier': 0.244469,
               'fav_win_rate': 0.5659,
               'gap': 0.0088,
               'label': 'favorito sin semilla, rival '
                        'sembrado',
               'mean_p_fav': 0.5571,
               'n': 493,
               'period': 'validación 2018-2021'},
              {'brier': 0.194531,
               'fav_win_rate': 0.7064,
               'gap': 0.0163,
               'label': 'favorito sembrado, rival sin '
                        'semilla',
               'mean_p_fav': 0.6901,
               'n': 5028,
               'period': 'test 2022-2026'},
              {'brier': 0.203003,
               'fav_win_rate': 0.6813,
               'gap': 0.0207,
               'label': 'ambos sembrados, favorito mejor '
                        'semilla',
               'mean_p_fav': 0.6606,
               'n': 1142,
               'period': 'test 2022-2026'},
              {'brier': 0.245832,
               'fav_win_rate': 0.525,
               'gap': -0.0377,
               'label': 'favorito sin semilla, rival '
                        'sembrado',
               'mean_p_fav': 0.5627,
               'n': 581,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'sample': 19732,
 'signed': [{'brier': 0.196988,
             'fav_win_rate': 0.693,
             'gap': 0.0099,
             'label': 'favorito sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6831,
             'n': 3765,
             'period': 'validación 2018-2021'},
            {'brier': 0.204684,
             'fav_win_rate': 0.6993,
             'gap': 0.0329,
             'label': 'ambos sembrados, favorito mejor '
                      'semilla',
             'mean_p_fav': 0.6664,
             'n': 725,
             'period': 'validación 2018-2021'},
            {'brier': 0.229776,
             'fav_win_rate': 0.6147,
             'gap': 0.0147,
             'label': 'ninguno sembrado',
             'mean_p_fav': 0.6,
             'n': 3309,
             'period': 'validación 2018-2021'},
            {'brier': 0.244469,
             'fav_win_rate': 0.5659,
             'gap': 0.0088,
             'label': 'favorito sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5571,
             'n': 493,
             'period': 'validación 2018-2021'},
            {'brier': 0.238237,
             'fav_win_rate': 0.5752,
             'gap': 0.0159,
             'label': 'ambos sembrados, favorito peor '
                      'semilla',
             'mean_p_fav': 0.5593,
             'n': 153,
             'period': 'validación 2018-2021'},
            {'brier': 0.194531,
             'fav_win_rate': 0.7064,
             'gap': 0.0163,
             'label': 'favorito sembrado, rival sin '
                      'semilla',
             'mean_p_fav': 0.6901,
             'n': 5028,
             'period': 'test 2022-2026'},
            {'brier': 0.203003,
             'fav_win_rate': 0.6813,
             'gap': 0.0207,
             'label': 'ambos sembrados, favorito mejor '
                      'semilla',
             'mean_p_fav': 0.6606,
             'n': 1142,
             'period': 'test 2022-2026'},
            {'brier': 0.233764,
             'fav_win_rate': 0.6046,
             'gap': 0.0055,
             'label': 'ninguno sembrado',
             'mean_p_fav': 0.5991,
             'n': 4292,
             'period': 'test 2022-2026'},
            {'brier': 0.245832,
             'fav_win_rate': 0.525,
             'gap': -0.0377,
             'label': 'favorito sin semilla, rival '
                      'sembrado',
             'mean_p_fav': 0.5627,
             'n': 581,
             'period': 'test 2022-2026'},
            {'brier': 0.236221,
             'fav_win_rate': 0.5369,
             'gap': -0.0336,
             'label': 'ambos sembrados, favorito peor '
                      'semilla',
             'mean_p_fav': 0.5705,
             'n': 244,
             'period': 'test 2022-2026'}],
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
    """Replay identico al gran ensamble; (ano, p, semilla_g,
    semilla_p) de la muestra comun con ranking."""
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
    signed, gap_bins, headline = [], [], []
    for period, years in PERIODS:
        recs = []
        for year, p, ws, ls in data:
            if year in years:
                fs, ds = (ws, ls) if p >= 0.5 else (ls, ws)
                recs.append((p, fs, ds))
        for label in CATEGORIES:
            ps = [p for p, fs, ds in recs
                  if _category(fs, ds) == label]
            if ps:
                signed.append(_cell(label, period, ps))
        for lo, hi, label in GAP_BINS:
            ps = [p for p, fs, ds in recs
                  if fs and ds and lo <= ds - fs <= hi]
            if ps:
                gap_bins.append(_cell(label, period, ps))
        for label, cond in (
                (CATEGORIES[0],
                 lambda fs, ds: bool(fs) and not ds),
                (CATEGORIES[1],
                 lambda fs, ds: bool(fs and ds and fs < ds)),
                (CATEGORIES[3],
                 lambda fs, ds: not fs and bool(ds))):
            ps = [p for p, fs, ds in recs if cond(fs, ds)]
            headline.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "gap_bins": gap_bins, "headline": headline}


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
        "gap_bins": data["gap_bins"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Categoria real (0 favorito sembrado contra rival sin
    semilla ... 4 ambos sembrados, favorito peor semilla)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(CATEGORIES):
        raise ValueError("categoria fuera de la tabla")
    label = CATEGORIES[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "gap_bins": REAL["gap_bins"],
            "headline": REAL["headline"]}
