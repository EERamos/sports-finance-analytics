"""Error del ensamble por formato x ronda (ola 50), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Cruce completo
best_of (Bo3/Bo5) x tramo de ronda (temprana R128+R64,
media R32+R16, tardia QF+SF+F, resto RR o BR), ambos
campos reales de la fuente, sin proxy. Distinto de formato
x superficie (ola 49) y de ronda sola (ola 44): aqui se
pregunta si la brecha temprana de la ola 44 era de la
ronda o del formato que vive en ella. Muestra comun
2018-2026 con ranking y >=10 partidos previos: 19.732.
Titular honesto: era el FORMATO. En Bo5 la brecha es
grande en los cuatro tramos y en ambos periodos:
validacion +5,64 pp temprana (n=1.246), +6,23 media,
+4,88 tardia, +3,57 resto (n=37); test +4,11 temprana
(n=1.458, Brier 0,190521), +10,08 media (n=418, Brier
0,161888), +6,54 tardia (n=134), +3,71 resto (n=32). En
Bo3 es chica o negativa: test -0,97 temprana (n=1.889),
+0,12 media, +0,31 tardia, -0,96 resto; el resto Bo3 de
validacion (+4,55 pp) voltea en test. Confusores
declarados: Bo5 vive casi todo en Grand Slam y sus
celdas media/tardia/resto son chicas, sin intervalos por
celda; es diagnostico, no una recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-round
docs/data/ensemble_bestof_round.json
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

ROUND_BINS = (("temprana", ("R128", "R64")),
              ("media", ("R32", "R16")),
              ("tardía", ("QF", "SF", "F")),
              ("resto", ("RR", "BR")))
LABELS = tuple(f"Bo{fmt} {name}" for fmt in (3, 5)
               for name, _ in ROUND_BINS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-round.
REAL = {'bins': [{'brier': 0.187711,
           'fav_win_rate': 0.7191,
           'format': 5,
           'gap': 0.0564,
           'label': 'Bo5 temprana',
           'mean_p_fav': 0.6627,
           'n': 1246,
           'period': 'validación 2018-2021',
           'round_bin': 'temprana'},
          {'brier': 0.172269,
           'fav_win_rate': 0.7514,
           'format': 5,
           'gap': 0.0623,
           'label': 'Bo5 media',
           'mean_p_fav': 0.6891,
           'n': 346,
           'period': 'validación 2018-2021',
           'round_bin': 'media'},
          {'brier': 0.175366,
           'fav_win_rate': 0.7333,
           'format': 5,
           'gap': 0.0488,
           'label': 'Bo5 tardía',
           'mean_p_fav': 0.6845,
           'n': 105,
           'period': 'validación 2018-2021',
           'round_bin': 'tardía'},
          {'brier': 0.186748,
           'fav_win_rate': 0.7027,
           'format': 5,
           'gap': 0.0357,
           'label': 'Bo5 resto',
           'mean_p_fav': 0.667,
           'n': 37,
           'period': 'validación 2018-2021',
           'round_bin': 'resto'},
          {'brier': 0.190521,
           'fav_win_rate': 0.7058,
           'format': 5,
           'gap': 0.0411,
           'label': 'Bo5 temprana',
           'mean_p_fav': 0.6647,
           'n': 1458,
           'period': 'test 2022-2026',
           'round_bin': 'temprana'},
          {'brier': 0.161888,
           'fav_win_rate': 0.7823,
           'format': 5,
           'gap': 0.1008,
           'label': 'Bo5 media',
           'mean_p_fav': 0.6815,
           'n': 418,
           'period': 'test 2022-2026',
           'round_bin': 'media'},
          {'brier': 0.173933,
           'fav_win_rate': 0.7239,
           'format': 5,
           'gap': 0.0654,
           'label': 'Bo5 tardía',
           'mean_p_fav': 0.6585,
           'n': 134,
           'period': 'test 2022-2026',
           'round_bin': 'tardía'},
          {'brier': 0.22679,
           'fav_win_rate': 0.6562,
           'format': 5,
           'gap': 0.0371,
           'label': 'Bo5 resto',
           'mean_p_fav': 0.6191,
           'n': 32,
           'period': 'test 2022-2026',
           'round_bin': 'resto'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.22755,
               'fav_win_rate': 0.6226,
               'format': 3,
               'gap': -0.0097,
               'label': 'Bo3 temprana',
               'mean_p_fav': 0.6323,
               'n': 1889,
               'period': 'test 2022-2026',
               'round_bin': 'temprana'},
              {'brier': 0.219131,
               'fav_win_rate': 0.6399,
               'format': 3,
               'gap': 0.0012,
               'label': 'Bo3 media',
               'mean_p_fav': 0.6387,
               'n': 4993,
               'period': 'test 2022-2026',
               'round_bin': 'media'},
              {'brier': 0.217197,
               'fav_win_rate': 0.6431,
               'format': 3,
               'gap': 0.0031,
               'label': 'Bo3 tardía',
               'mean_p_fav': 0.64,
               'n': 1782,
               'period': 'test 2022-2026',
               'round_bin': 'tardía'},
              {'brier': 0.218056,
               'fav_win_rate': 0.6368,
               'format': 3,
               'gap': -0.0096,
               'label': 'Bo3 resto',
               'mean_p_fav': 0.6464,
               'n': 581,
               'period': 'test 2022-2026',
               'round_bin': 'resto'},
              {'brier': 0.190521,
               'fav_win_rate': 0.7058,
               'format': 5,
               'gap': 0.0411,
               'label': 'Bo5 temprana',
               'mean_p_fav': 0.6647,
               'n': 1458,
               'period': 'test 2022-2026',
               'round_bin': 'temprana'},
              {'brier': 0.161888,
               'fav_win_rate': 0.7823,
               'format': 5,
               'gap': 0.1008,
               'label': 'Bo5 media',
               'mean_p_fav': 0.6815,
               'n': 418,
               'period': 'test 2022-2026',
               'round_bin': 'media'},
              {'brier': 0.173933,
               'fav_win_rate': 0.7239,
               'format': 5,
               'gap': 0.0654,
               'label': 'Bo5 tardía',
               'mean_p_fav': 0.6585,
               'n': 134,
               'period': 'test 2022-2026',
               'round_bin': 'tardía'},
              {'brier': 0.22679,
               'fav_win_rate': 0.6562,
               'format': 5,
               'gap': 0.0371,
               'label': 'Bo5 resto',
               'mean_p_fav': 0.6191,
               'n': 32,
               'period': 'test 2022-2026',
               'round_bin': 'resto'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y round reales de la fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.228145,
             'fav_win_rate': 0.6104,
             'format': 3,
             'gap': -0.0118,
             'label': 'Bo3 temprana',
             'mean_p_fav': 0.6222,
             'n': 1042,
             'period': 'validación 2018-2021',
             'round_bin': 'temprana'},
            {'brier': 0.222036,
             'fav_win_rate': 0.6333,
             'format': 3,
             'gap': 0.0005,
             'label': 'Bo3 media',
             'mean_p_fav': 0.6328,
             'n': 3867,
             'period': 'validación 2018-2021',
             'round_bin': 'media'},
            {'brier': 0.221934,
             'fav_win_rate': 0.6394,
             'format': 3,
             'gap': 0.0075,
             'label': 'Bo3 tardía',
             'mean_p_fav': 0.6319,
             'n': 1406,
             'period': 'validación 2018-2021',
             'round_bin': 'tardía'},
            {'brier': 0.202431,
             'fav_win_rate': 0.6919,
             'format': 3,
             'gap': 0.0455,
             'label': 'Bo3 resto',
             'mean_p_fav': 0.6464,
             'n': 396,
             'period': 'validación 2018-2021',
             'round_bin': 'resto'},
            {'brier': 0.187711,
             'fav_win_rate': 0.7191,
             'format': 5,
             'gap': 0.0564,
             'label': 'Bo5 temprana',
             'mean_p_fav': 0.6627,
             'n': 1246,
             'period': 'validación 2018-2021',
             'round_bin': 'temprana'},
            {'brier': 0.172269,
             'fav_win_rate': 0.7514,
             'format': 5,
             'gap': 0.0623,
             'label': 'Bo5 media',
             'mean_p_fav': 0.6891,
             'n': 346,
             'period': 'validación 2018-2021',
             'round_bin': 'media'},
            {'brier': 0.175366,
             'fav_win_rate': 0.7333,
             'format': 5,
             'gap': 0.0488,
             'label': 'Bo5 tardía',
             'mean_p_fav': 0.6845,
             'n': 105,
             'period': 'validación 2018-2021',
             'round_bin': 'tardía'},
            {'brier': 0.186748,
             'fav_win_rate': 0.7027,
             'format': 5,
             'gap': 0.0357,
             'label': 'Bo5 resto',
             'mean_p_fav': 0.667,
             'n': 37,
             'period': 'validación 2018-2021',
             'round_bin': 'resto'},
            {'brier': 0.22755,
             'fav_win_rate': 0.6226,
             'format': 3,
             'gap': -0.0097,
             'label': 'Bo3 temprana',
             'mean_p_fav': 0.6323,
             'n': 1889,
             'period': 'test 2022-2026',
             'round_bin': 'temprana'},
            {'brier': 0.219131,
             'fav_win_rate': 0.6399,
             'format': 3,
             'gap': 0.0012,
             'label': 'Bo3 media',
             'mean_p_fav': 0.6387,
             'n': 4993,
             'period': 'test 2022-2026',
             'round_bin': 'media'},
            {'brier': 0.217197,
             'fav_win_rate': 0.6431,
             'format': 3,
             'gap': 0.0031,
             'label': 'Bo3 tardía',
             'mean_p_fav': 0.64,
             'n': 1782,
             'period': 'test 2022-2026',
             'round_bin': 'tardía'},
            {'brier': 0.218056,
             'fav_win_rate': 0.6368,
             'format': 3,
             'gap': -0.0096,
             'label': 'Bo3 resto',
             'mean_p_fav': 0.6464,
             'n': 581,
             'period': 'test 2022-2026',
             'round_bin': 'resto'},
            {'brier': 0.190521,
             'fav_win_rate': 0.7058,
             'format': 5,
             'gap': 0.0411,
             'label': 'Bo5 temprana',
             'mean_p_fav': 0.6647,
             'n': 1458,
             'period': 'test 2022-2026',
             'round_bin': 'temprana'},
            {'brier': 0.161888,
             'fav_win_rate': 0.7823,
             'format': 5,
             'gap': 0.1008,
             'label': 'Bo5 media',
             'mean_p_fav': 0.6815,
             'n': 418,
             'period': 'test 2022-2026',
             'round_bin': 'media'},
            {'brier': 0.173933,
             'fav_win_rate': 0.7239,
             'format': 5,
             'gap': 0.0654,
             'label': 'Bo5 tardía',
             'mean_p_fav': 0.6585,
             'n': 134,
             'period': 'test 2022-2026',
             'round_bin': 'tardía'},
            {'brier': 0.22679,
             'fav_win_rate': 0.6562,
             'format': 5,
             'gap': 0.0371,
             'label': 'Bo5 resto',
             'mean_p_fav': 0.6191,
             'n': 32,
             'period': 'test 2022-2026',
             'round_bin': 'resto'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
    ronda) de la muestra comun con ranking."""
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


def _cell(label, fmt, round_bin, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "round_bin": round_bin, "period": period,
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
        for fmt in (3, 5):
            for name, codes in ROUND_BINS:
                ps = [p for year, p, bo, rnd in data
                      if year in years and bo == fmt
                      and rnd in codes]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {name}", fmt, name,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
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
        "proxy": "best_of y round reales de la fuente; "
                 "sin proxy",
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


def analyze(index=5):
    """Celda real (0-3 Bo3, 4-7 Bo5; temprana/media/
    tardia/resto)."""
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
