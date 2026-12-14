"""Error del ensamble por formato x cruce de manos (ola 52), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce completo
best_of (Bo3/Bo5) x cruce de manos favorito-rival
(L-R/R-L/L-L/R-R), campos reales winner_hand/loser_hand,
sin proxy. Favoritos con otra mano (U/vacio: 0 en
validacion, 32 en test) quedan fuera de las ocho celdas,
declarado. Distinto de cruce de manos solo (ola 43) y de
formato x entrada (ola 51): aqui se pregunta si el hueco
entre zurdos de la ola 43 vive en un formato.

Titular honesto: el hueco L-L es de Bo3. Favorito zurdo
contra rival zurdo en Bo3: brecha -3,85 pp validacion
(n=149) y -4,93 pp test (n=139, Brier 0,232482), el
favorito esta sobrevalorado entre zurdos y replica. En
Bo5 la celda L-L es minuscula (n=25 validacion -2,45 pp,
n=32 test +1,35 pp) y no se lee nada de ella. La timidez
de formato aparece en los otros tres cruces Bo5 en ambos
periodos: test L-R +3,73 pp (n=212), R-L +3,79 pp
(n=265), R-R +5,96 pp (n=1.525); validacion +5,43/+8,64/
+5,33 pp. En Bo3, L-R/R-L/R-R son planos en test
(-0,26/+0,36/-0,12 pp). Confusores declarados: Bo5 vive
casi todo en Grand Slam, L-L en Bo5 es celda chica sin
intervalos por celda; es diagnostico, no una
recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-handedness
docs/data/ensemble_bestof_handedness.json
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

# Cruce favorito-rival: L-R, R-L, L-L, R-R (orden tarea).
MATCHUPS = ("L-R", "R-L", "L-L", "R-R")
LABELS = tuple(f"Bo{fmt} {m}" for fmt in (3, 5)
               for m in MATCHUPS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-handedness.
REAL = {'bins': [{'brier': 0.167746,
           'fav_win_rate': 0.7277,
           'format': 5,
           'gap': 0.0543,
           'label': 'Bo5 L-R',
           'matchup': 'L-R',
           'mean_p_fav': 0.6734,
           'n': 191,
           'period': 'validación 2018-2021'},
          {'brier': 0.182698,
           'fav_win_rate': 0.7588,
           'format': 5,
           'gap': 0.0864,
           'label': 'Bo5 R-L',
           'matchup': 'R-L',
           'mean_p_fav': 0.6724,
           'n': 228,
           'period': 'validación 2018-2021'},
          {'brier': 0.200041,
           'fav_win_rate': 0.68,
           'format': 5,
           'gap': -0.0245,
           'label': 'Bo5 L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.7045,
           'n': 25,
           'period': 'validación 2018-2021'},
          {'brier': 0.18614,
           'fav_win_rate': 0.7209,
           'format': 5,
           'gap': 0.0533,
           'label': 'Bo5 R-R',
           'matchup': 'R-R',
           'mean_p_fav': 0.6676,
           'n': 1290,
           'period': 'validación 2018-2021'},
          {'brier': 0.197246,
           'fav_win_rate': 0.6792,
           'format': 5,
           'gap': 0.0373,
           'label': 'Bo5 L-R',
           'matchup': 'L-R',
           'mean_p_fav': 0.6419,
           'n': 212,
           'period': 'test 2022-2026'},
          {'brier': 0.191735,
           'fav_win_rate': 0.7057,
           'format': 5,
           'gap': 0.0379,
           'label': 'Bo5 R-L',
           'matchup': 'R-L',
           'mean_p_fav': 0.6678,
           'n': 265,
           'period': 'test 2022-2026'},
          {'brier': 0.187663,
           'fav_win_rate': 0.6562,
           'format': 5,
           'gap': 0.0135,
           'label': 'Bo5 L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.6427,
           'n': 32,
           'period': 'test 2022-2026'},
          {'brier': 0.181217,
           'fav_win_rate': 0.7305,
           'format': 5,
           'gap': 0.0596,
           'label': 'Bo5 R-R',
           'matchup': 'R-R',
           'mean_p_fav': 0.6709,
           'n': 1525,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 32,
                    'validación 2018-2021': 0},
 'headline': [{'brier': 0.230527,
               'fav_win_rate': 0.6148,
               'format': 3,
               'gap': -0.0026,
               'label': 'Bo3 L-R',
               'matchup': 'L-R',
               'mean_p_fav': 0.6174,
               'n': 984,
               'period': 'test 2022-2026'},
              {'brier': 0.221843,
               'fav_win_rate': 0.6454,
               'format': 3,
               'gap': 0.0036,
               'label': 'Bo3 R-L',
               'matchup': 'R-L',
               'mean_p_fav': 0.6418,
               'n': 1114,
               'period': 'test 2022-2026'},
              {'brier': 0.232482,
               'fav_win_rate': 0.5755,
               'format': 3,
               'gap': -0.0493,
               'label': 'Bo3 L-L',
               'matchup': 'L-L',
               'mean_p_fav': 0.6248,
               'n': 139,
               'period': 'test 2022-2026'},
              {'brier': 0.218619,
               'fav_win_rate': 0.6396,
               'format': 3,
               'gap': -0.0012,
               'label': 'Bo3 R-R',
               'matchup': 'R-R',
               'mean_p_fav': 0.6408,
               'n': 6984,
               'period': 'test 2022-2026'},
              {'brier': 0.197246,
               'fav_win_rate': 0.6792,
               'format': 5,
               'gap': 0.0373,
               'label': 'Bo5 L-R',
               'matchup': 'L-R',
               'mean_p_fav': 0.6419,
               'n': 212,
               'period': 'test 2022-2026'},
              {'brier': 0.191735,
               'fav_win_rate': 0.7057,
               'format': 5,
               'gap': 0.0379,
               'label': 'Bo5 R-L',
               'matchup': 'R-L',
               'mean_p_fav': 0.6678,
               'n': 265,
               'period': 'test 2022-2026'},
              {'brier': 0.187663,
               'fav_win_rate': 0.6562,
               'format': 5,
               'gap': 0.0135,
               'label': 'Bo5 L-L',
               'matchup': 'L-L',
               'mean_p_fav': 0.6427,
               'n': 32,
               'period': 'test 2022-2026'},
              {'brier': 0.181217,
               'fav_win_rate': 0.7305,
               'format': 5,
               'gap': 0.0596,
               'label': 'Bo5 R-R',
               'matchup': 'R-R',
               'mean_p_fav': 0.6709,
               'n': 1525,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y winner_hand/loser_hand reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.223385,
             'fav_win_rate': 0.6132,
             'format': 3,
             'gap': -0.0074,
             'label': 'Bo3 L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6206,
             'n': 711,
             'period': 'validación 2018-2021'},
            {'brier': 0.221076,
             'fav_win_rate': 0.6365,
             'format': 3,
             'gap': 0.0032,
             'label': 'Bo3 R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6333,
             'n': 883,
             'period': 'validación 2018-2021'},
            {'brier': 0.230306,
             'fav_win_rate': 0.5772,
             'format': 3,
             'gap': -0.0385,
             'label': 'Bo3 L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6157,
             'n': 149,
             'period': 'validación 2018-2021'},
            {'brier': 0.221455,
             'fav_win_rate': 0.6389,
             'format': 3,
             'gap': 0.0053,
             'label': 'Bo3 R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.6336,
             'n': 4968,
             'period': 'validación 2018-2021'},
            {'brier': 0.167746,
             'fav_win_rate': 0.7277,
             'format': 5,
             'gap': 0.0543,
             'label': 'Bo5 L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6734,
             'n': 191,
             'period': 'validación 2018-2021'},
            {'brier': 0.182698,
             'fav_win_rate': 0.7588,
             'format': 5,
             'gap': 0.0864,
             'label': 'Bo5 R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6724,
             'n': 228,
             'period': 'validación 2018-2021'},
            {'brier': 0.200041,
             'fav_win_rate': 0.68,
             'format': 5,
             'gap': -0.0245,
             'label': 'Bo5 L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.7045,
             'n': 25,
             'period': 'validación 2018-2021'},
            {'brier': 0.18614,
             'fav_win_rate': 0.7209,
             'format': 5,
             'gap': 0.0533,
             'label': 'Bo5 R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.6676,
             'n': 1290,
             'period': 'validación 2018-2021'},
            {'brier': 0.230527,
             'fav_win_rate': 0.6148,
             'format': 3,
             'gap': -0.0026,
             'label': 'Bo3 L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6174,
             'n': 984,
             'period': 'test 2022-2026'},
            {'brier': 0.221843,
             'fav_win_rate': 0.6454,
             'format': 3,
             'gap': 0.0036,
             'label': 'Bo3 R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6418,
             'n': 1114,
             'period': 'test 2022-2026'},
            {'brier': 0.232482,
             'fav_win_rate': 0.5755,
             'format': 3,
             'gap': -0.0493,
             'label': 'Bo3 L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6248,
             'n': 139,
             'period': 'test 2022-2026'},
            {'brier': 0.218619,
             'fav_win_rate': 0.6396,
             'format': 3,
             'gap': -0.0012,
             'label': 'Bo3 R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.6408,
             'n': 6984,
             'period': 'test 2022-2026'},
            {'brier': 0.197246,
             'fav_win_rate': 0.6792,
             'format': 5,
             'gap': 0.0373,
             'label': 'Bo5 L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6419,
             'n': 212,
             'period': 'test 2022-2026'},
            {'brier': 0.191735,
             'fav_win_rate': 0.7057,
             'format': 5,
             'gap': 0.0379,
             'label': 'Bo5 R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6678,
             'n': 265,
             'period': 'test 2022-2026'},
            {'brier': 0.187663,
             'fav_win_rate': 0.6562,
             'format': 5,
             'gap': 0.0135,
             'label': 'Bo5 L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6427,
             'n': 32,
             'period': 'test 2022-2026'},
            {'brier': 0.181217,
             'fav_win_rate': 0.7305,
             'format': 5,
             'gap': 0.0596,
             'label': 'Bo5 R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.6709,
             'n': 1525,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
    mano_g, mano_p) de la muestra comun con ranking."""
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
                try:
                    best_of = int(r.get("best_of") or 3)
                except (TypeError, ValueError):
                    best_of = 3
                data.append((year, p, best_of,
                             (r.get("winner_hand")
                              or "").strip(),
                             (r.get("loser_hand")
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


def _cell(label, fmt, matchup, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "matchup": matchup, "period": period,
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
        for year, p, bo, wh, lh in data:
            if year in years:
                fav, dog = (wh, lh) if p >= 0.5 else (lh, wh)
                recs.append((p, bo, f"{fav}-{dog}"))
        excluded[period] = sum(
            1 for p, bo, m in recs if m not in MATCHUPS)
        for fmt in (3, 5):
            for matchup in MATCHUPS:
                ps = [p for p, bo, m in recs
                      if bo == fmt and m == matchup]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {matchup}", fmt, matchup,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["format"] == 5],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "best_of y winner_hand/loser_hand reales "
                 "de la fuente; sin proxy",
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


def analyze(index=2):
    """Celda real (0-3 Bo3, 4-7 Bo5; L-R/R-L/L-L/R-R)."""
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
