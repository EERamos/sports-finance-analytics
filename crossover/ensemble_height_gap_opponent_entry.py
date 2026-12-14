"""Error del ensamble por brecha de altura x entrada del
rival (ola 79), real.

Misma muestra comun ATP con altura plausible (Sackmann
CC BY-NC-SA 4.0, cache hermana, corte 2026-05-25,
31.860 partidos, muestra comun 19.695), pesos congelados
0,50/0,05/0,45, sin recalibrar, validacion 2018-2021 /
test 2022-2026 declarados. Cruce brecha de altura
firmada del favorito (7+ cm mas alto / brecha menor de
7 cm / 7+ cm mas bajo, campos reales winner_ht/loser_ht
en cm, plausible 150-220, sin proxy) x tipo de entrada
DEL RIVAL, el no favorito (directo/Q/WC/LL, campos
reales winner_entry/loser_entry). Distinto de altura
sola (ola 39), superficie x altura (ola 63), formato x
altura (ola 54) y edad x entrada del rival (ola 78).
Rivales con otro codigo fuera de las celdas: 175
validacion / 205 test, declarado.

Titular honesto: la prima del alto solo aparece contra
rival directo. Favorito 7+ cm mas alto rival directo
replica positivo (+4,33 pp validacion n=1.889 a
+3,06 pp test n=2.576, Brier 0,203339); contra rival Q
queda cerca de cero negativo en ambos periodos
(-1,07 a -0,15 pp, n=358/505) y contra WC/LL voltea a
negativo en test (-3,73 pp n=221; -2,29 pp n=118).
Contra rival Q, las 3 brechas de altura quedan
negativas en test, y la peor es favorito 7+ cm mas bajo
rival Q, que replica negativo (-5,31 pp n=220 a
-6,21 pp test n=263, Brier 0,231158). Ninguna celda
vacia; la mas chica es favorito 7+ cm mas bajo rival LL
en validacion (n=43), declarado. Confusores: altura
correlacionada con saque y superficie, entrada del
rival correlacionada con la del favorito, celdas LL/WC
chicas, sin intervalos; diagnostico, no recalibracion
validada ni prueba causal de la altura.

Regenerable: python3 -m crossover
--export-height-gap-opponent-entry
docs/data/ensemble_height_gap_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_surface_height_gap import HEIGHT_CATS
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"{cl} rival {name}"
               for _k, cl, _c in HEIGHT_CATS
               for _e, name in ENTRY_BINS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_ht/loser_ht (cm, plausible 150-220) y winner_entry/loser_entry del rival (no favorito) reales de la fuente, sin proxy; brecha de altura firmada del favorito', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19695, 'signed': [{'label': 'favorito 7+ cm más alto rival directo', 'height_cat': 'alto7', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1889, 'brier': 0.201106, 'fav_win_rate': 0.6924, 'mean_p_fav': 0.6491, 'gap': 0.0433}, {'label': 'favorito 7+ cm más alto rival Q', 'height_cat': 'alto7', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 358, 'brier': 0.213689, 'fav_win_rate': 0.662, 'mean_p_fav': 0.6727, 'gap': -0.0107}, {'label': 'favorito 7+ cm más alto rival WC', 'height_cat': 'alto7', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 145, 'brier': 0.19958, 'fav_win_rate': 0.6897, 'mean_p_fav': 0.6772, 'gap': 0.0125}, {'label': 'favorito 7+ cm más alto rival LL', 'height_cat': 'alto7', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 89, 'brier': 0.17478, 'fav_win_rate': 0.7753, 'mean_p_fav': 0.6828, 'gap': 0.0925}, {'label': 'brecha menor de 7 cm rival directo', 'height_cat': 'media', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 3093, 'brier': 0.217271, 'fav_win_rate': 0.6469, 'mean_p_fav': 0.6295, 'gap': 0.0174}, {'label': 'brecha menor de 7 cm rival Q', 'height_cat': 'media', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 596, 'brier': 0.214305, 'fav_win_rate': 0.6426, 'mean_p_fav': 0.6529, 'gap': -0.0103}, {'label': 'brecha menor de 7 cm rival WC', 'height_cat': 'media', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 257, 'brier': 0.206146, 'fav_win_rate': 0.6732, 'mean_p_fav': 0.6576, 'gap': 0.0156}, {'label': 'brecha menor de 7 cm rival LL', 'height_cat': 'media', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 141, 'brier': 0.221297, 'fav_win_rate': 0.6738, 'mean_p_fav': 0.6549, 'gap': 0.0189}, {'label': 'favorito 7+ cm más bajo rival directo', 'height_cat': 'bajo7', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1341, 'brier': 0.223413, 'fav_win_rate': 0.6152, 'mean_p_fav': 0.6235, 'gap': -0.0083}, {'label': 'favorito 7+ cm más bajo rival Q', 'height_cat': 'bajo7', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 220, 'brier': 0.230668, 'fav_win_rate': 0.5909, 'mean_p_fav': 0.644, 'gap': -0.0531}, {'label': 'favorito 7+ cm más bajo rival WC', 'height_cat': 'bajo7', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 95, 'brier': 0.246438, 'fav_win_rate': 0.5789, 'mean_p_fav': 0.6245, 'gap': -0.0456}, {'label': 'favorito 7+ cm más bajo rival LL', 'height_cat': 'bajo7', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 43, 'brier': 0.219483, 'fav_win_rate': 0.6744, 'mean_p_fav': 0.6276, 'gap': 0.0468}, {'label': 'favorito 7+ cm más alto rival directo', 'height_cat': 'alto7', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2576, 'brier': 0.203339, 'fav_win_rate': 0.6844, 'mean_p_fav': 0.6538, 'gap': 0.0306}, {'label': 'favorito 7+ cm más alto rival Q', 'height_cat': 'alto7', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 505, 'brier': 0.207401, 'fav_win_rate': 0.6812, 'mean_p_fav': 0.6827, 'gap': -0.0015}, {'label': 'favorito 7+ cm más alto rival WC', 'height_cat': 'alto7', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 221, 'brier': 0.210555, 'fav_win_rate': 0.6516, 'mean_p_fav': 0.6889, 'gap': -0.0373}, {'label': 'favorito 7+ cm más alto rival LL', 'height_cat': 'alto7', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 118, 'brier': 0.222276, 'fav_win_rate': 0.661, 'mean_p_fav': 0.6839, 'gap': -0.0229}, {'label': 'brecha menor de 7 cm rival directo', 'height_cat': 'media', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 4361, 'brier': 0.215778, 'fav_win_rate': 0.6391, 'mean_p_fav': 0.6353, 'gap': 0.0038}, {'label': 'brecha menor de 7 cm rival Q', 'height_cat': 'media', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 757, 'brier': 0.224511, 'fav_win_rate': 0.6248, 'mean_p_fav': 0.6636, 'gap': -0.0388}, {'label': 'brecha menor de 7 cm rival WC', 'height_cat': 'media', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 396, 'brier': 0.209744, 'fav_win_rate': 0.6818, 'mean_p_fav': 0.6431, 'gap': 0.0387}, {'label': 'brecha menor de 7 cm rival LL', 'height_cat': 'media', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 208, 'brier': 0.211233, 'fav_win_rate': 0.6875, 'mean_p_fav': 0.6592, 'gap': 0.0283}, {'label': 'favorito 7+ cm más bajo rival directo', 'height_cat': 'bajo7', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1473, 'brier': 0.220689, 'fav_win_rate': 0.6382, 'mean_p_fav': 0.6187, 'gap': 0.0195}, {'label': 'favorito 7+ cm más bajo rival Q', 'height_cat': 'bajo7', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 263, 'brier': 0.231158, 'fav_win_rate': 0.5779, 'mean_p_fav': 0.64, 'gap': -0.0621}, {'label': 'favorito 7+ cm más bajo rival WC', 'height_cat': 'bajo7', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 104, 'brier': 0.228616, 'fav_win_rate': 0.6058, 'mean_p_fav': 0.6045, 'gap': 0.0013}, {'label': 'favorito 7+ cm más bajo rival LL', 'height_cat': 'bajo7', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 66, 'brier': 0.221646, 'fav_win_rate': 0.6061, 'mean_p_fav': 0.6329, 'gap': -0.0268}], 'excluded_other': {'validación 2018-2021': 175, 'test 2022-2026': 205}, 'bins': [{'label': 'favorito 7+ cm más alto rival directo', 'height_cat': 'alto7', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1889, 'brier': 0.201106, 'fav_win_rate': 0.6924, 'mean_p_fav': 0.6491, 'gap': 0.0433}, {'label': 'favorito 7+ cm más alto rival Q', 'height_cat': 'alto7', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 358, 'brier': 0.213689, 'fav_win_rate': 0.662, 'mean_p_fav': 0.6727, 'gap': -0.0107}, {'label': 'favorito 7+ cm más alto rival WC', 'height_cat': 'alto7', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 145, 'brier': 0.19958, 'fav_win_rate': 0.6897, 'mean_p_fav': 0.6772, 'gap': 0.0125}, {'label': 'favorito 7+ cm más alto rival LL', 'height_cat': 'alto7', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 89, 'brier': 0.17478, 'fav_win_rate': 0.7753, 'mean_p_fav': 0.6828, 'gap': 0.0925}, {'label': 'favorito 7+ cm más alto rival directo', 'height_cat': 'alto7', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2576, 'brier': 0.203339, 'fav_win_rate': 0.6844, 'mean_p_fav': 0.6538, 'gap': 0.0306}, {'label': 'favorito 7+ cm más alto rival Q', 'height_cat': 'alto7', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 505, 'brier': 0.207401, 'fav_win_rate': 0.6812, 'mean_p_fav': 0.6827, 'gap': -0.0015}, {'label': 'favorito 7+ cm más alto rival WC', 'height_cat': 'alto7', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 221, 'brier': 0.210555, 'fav_win_rate': 0.6516, 'mean_p_fav': 0.6889, 'gap': -0.0373}, {'label': 'favorito 7+ cm más alto rival LL', 'height_cat': 'alto7', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 118, 'brier': 0.222276, 'fav_win_rate': 0.661, 'mean_p_fav': 0.6839, 'gap': -0.0229}], 'headline': [{'label': 'favorito 7+ cm más alto rival directo', 'height_cat': 'alto7', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2576, 'brier': 0.203339, 'fav_win_rate': 0.6844, 'mean_p_fav': 0.6538, 'gap': 0.0306}, {'label': 'favorito 7+ cm más alto rival Q', 'height_cat': 'alto7', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 505, 'brier': 0.207401, 'fav_win_rate': 0.6812, 'mean_p_fav': 0.6827, 'gap': -0.0015}, {'label': 'favorito 7+ cm más alto rival WC', 'height_cat': 'alto7', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 221, 'brier': 0.210555, 'fav_win_rate': 0.6516, 'mean_p_fav': 0.6889, 'gap': -0.0373}, {'label': 'favorito 7+ cm más alto rival LL', 'height_cat': 'alto7', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 118, 'brier': 0.222276, 'fav_win_rate': 0.661, 'mean_p_fav': 0.6839, 'gap': -0.0229}, {'label': 'brecha menor de 7 cm rival directo', 'height_cat': 'media', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 4361, 'brier': 0.215778, 'fav_win_rate': 0.6391, 'mean_p_fav': 0.6353, 'gap': 0.0038}, {'label': 'brecha menor de 7 cm rival Q', 'height_cat': 'media', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 757, 'brier': 0.224511, 'fav_win_rate': 0.6248, 'mean_p_fav': 0.6636, 'gap': -0.0388}, {'label': 'brecha menor de 7 cm rival WC', 'height_cat': 'media', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 396, 'brier': 0.209744, 'fav_win_rate': 0.6818, 'mean_p_fav': 0.6431, 'gap': 0.0387}, {'label': 'brecha menor de 7 cm rival LL', 'height_cat': 'media', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 208, 'brier': 0.211233, 'fav_win_rate': 0.6875, 'mean_p_fav': 0.6592, 'gap': 0.0283}, {'label': 'favorito 7+ cm más bajo rival directo', 'height_cat': 'bajo7', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1473, 'brier': 0.220689, 'fav_win_rate': 0.6382, 'mean_p_fav': 0.6187, 'gap': 0.0195}, {'label': 'favorito 7+ cm más bajo rival Q', 'height_cat': 'bajo7', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 263, 'brier': 0.231158, 'fav_win_rate': 0.5779, 'mean_p_fav': 0.64, 'gap': -0.0621}, {'label': 'favorito 7+ cm más bajo rival WC', 'height_cat': 'bajo7', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 104, 'brier': 0.228616, 'fav_win_rate': 0.6058, 'mean_p_fav': 0.6045, 'gap': 0.0013}, {'label': 'favorito 7+ cm más bajo rival LL', 'height_cat': 'bajo7', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 66, 'brier': 0.221646, 'fav_win_rate': 0.6061, 'mean_p_fav': 0.6329, 'gap': -0.0268}]}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, altura_g,
    altura_p, entrada_g, entrada_p), muestra comun."""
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
                wa = float(r["winner_ht"])
                la = float(r["loser_ht"])
                if not (150.0 <= wa <= 220.0
                        and 150.0 <= la <= 220.0):
                    raise ValueError("altura implausible")
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, wa, la,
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


def _cell(label, height_cat, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "height_cat": height_cat,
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
        for year, p, wa, la, we, le in data:
            if year in years:
                d = (wa - la) if p >= 0.5 else (la - wa)
                oe = le if p >= 0.5 else we
                recs.append((p, d, oe))
        excluded[period] = sum(
            1 for _p, _d, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for key, cl, cond in HEIGHT_CATS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, d, oe in recs
                      if cond(d) and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{cl} rival {name}", key, name,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["height_cat"] == "alto7"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "winner_ht/loser_ht (cm, plausible "
                 "150-220) y winner_entry/loser_entry del "
                 "rival (no favorito) reales de la fuente, "
                 "sin proxy; brecha de altura firmada del "
                 "favorito",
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


def analyze(index=0):
    """Celda real (brecha de altura x rival directo/Q/WC/LL,
    12 celdas; filas ausentes = celda vacia, declarado)."""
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
