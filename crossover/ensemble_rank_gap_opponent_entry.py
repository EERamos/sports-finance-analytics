"""Error del ensamble por brecha de ranking x entrada del
rival (ola 80), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
brecha de ranking firmada del favorito, s = log2(ranking
del no favorito / ranking del favorito): favorito ranking
4x+ mejor (s>=2) / brecha menor de 4x (0<=s<2) / favorito
peor ranking (s<0), campos reales winner_rank/loser_rank,
sin proxy, x tipo de entrada DEL RIVAL, el no favorito
(directo/Q/WC/LL, campos reales winner_entry/loser_entry).
Distinto de brecha de ranking sola (ola 40), superficie x
ranking (ola 64), formato x ranking (ola 55) y altura x
entrada del rival (ola 79). El ranking ya es componente
del ensamble con peso 0,05: aqui se pregunta si su error
en brechas grandes depende de como entro el rival.
Rivales con otro codigo fuera de las celdas, declarado.

Titular honesto: la prima de la brecha grande de
ranking vive contra rival directo, no contra qualy.
Favorito ranking 4x+ mejor rival directo replica
positivo (+4,10 pp validacion n=1.630 a +5,16 pp test
n=2.266, Brier 0,159917); contra rival Q queda en cero
en ambos periodos (-0,23 a -0,08 pp, n=446/653) y
contra WC/LL replica positivo mas chico (+2,67 pp test
n=336; +3,68 pp n=129). Con brecha menor de 4x contra
rival Q replica negativo (-3,10 a -4,22 pp, n=670/778).
El favorito con peor ranking queda negativo contra las
4 entradas en test; peor rival Q es -12,81 pp (n=98)
tras +0,33 pp en validacion (n=58): celda chica que
voltea, declarado. Ninguna celda vacia; la mas chica es
favorito peor ranking rival WC en validacion (n=19),
declarado. Rivales con otro codigo fuera de las celdas:
175 validacion / 205 test. Confusores: ranking ya es
componente del ensamble con peso 0,05, entrada del
rival correlacionada con su ranking y con la del
favorito, celdas de peor ranking Q/WC/LL chicas, sin
intervalos; diagnostico, no recalibracion validada ni
prueba causal del ranking.

Regenerable: python3 -m crossover
--export-rank-gap-opponent-entry
docs/data/ensemble_rank_gap_opponent_entry.json
"""
import collections
import json
import math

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

RANK_CATS = (("grande4", "favorito ranking 4x+ mejor",
              lambda s: s >= 2.0),
             ("media", "brecha de ranking menor de 4x",
              lambda s: 0.0 <= s < 2.0),
             ("peor", "favorito peor ranking",
              lambda s: s < 0.0))
LABELS = tuple(f"{cl} rival {name}"
               for _k, cl, _c in RANK_CATS
               for _e, name in ENTRY_BINS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_rank/loser_rank y winner_entry/loser_entry del rival (no favorito) reales de la fuente, sin proxy; brecha de ranking firmada del favorito s=log2(ranking rival / ranking favorito)', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito ranking 4x+ mejor rival directo', 'rank_cat': 'grande4', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1630, 'brier': 0.160607, 'fav_win_rate': 0.7834, 'mean_p_fav': 0.7424, 'gap': 0.041}, {'label': 'favorito ranking 4x+ mejor rival Q', 'rank_cat': 'grande4', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 446, 'brier': 0.186054, 'fav_win_rate': 0.7309, 'mean_p_fav': 0.7332, 'gap': -0.0023}, {'label': 'favorito ranking 4x+ mejor rival WC', 'rank_cat': 'grande4', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 227, 'brier': 0.175137, 'fav_win_rate': 0.7621, 'mean_p_fav': 0.7197, 'gap': 0.0424}, {'label': 'favorito ranking 4x+ mejor rival LL', 'rank_cat': 'grande4', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 76, 'brier': 0.145456, 'fav_win_rate': 0.8289, 'mean_p_fav': 0.7615, 'gap': 0.0674}, {'label': 'brecha de ranking menor de 4x rival directo', 'rank_cat': 'media', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 3229, 'brier': 0.227466, 'fav_win_rate': 0.6268, 'mean_p_fav': 0.613, 'gap': 0.0138}, {'label': 'brecha de ranking menor de 4x rival Q', 'rank_cat': 'media', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 670, 'brier': 0.23607, 'fav_win_rate': 0.5836, 'mean_p_fav': 0.6146, 'gap': -0.031}, {'label': 'brecha de ranking menor de 4x rival WC', 'rank_cat': 'media', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 251, 'brier': 0.245705, 'fav_win_rate': 0.5697, 'mean_p_fav': 0.6053, 'gap': -0.0356}, {'label': 'brecha de ranking menor de 4x rival LL', 'rank_cat': 'media', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 174, 'brier': 0.230348, 'fav_win_rate': 0.6609, 'mean_p_fav': 0.6238, 'gap': 0.0371}, {'label': 'favorito peor ranking rival directo', 'rank_cat': 'peor', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1467, 'brier': 0.242412, 'fav_win_rate': 0.5699, 'mean_p_fav': 0.5601, 'gap': 0.0098}, {'label': 'favorito peor ranking rival Q', 'rank_cat': 'peor', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 58, 'brier': 0.238392, 'fav_win_rate': 0.569, 'mean_p_fav': 0.5657, 'gap': 0.0033}, {'label': 'favorito peor ranking rival WC', 'rank_cat': 'peor', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 19, 'brier': 0.205378, 'fav_win_rate': 0.6316, 'mean_p_fav': 0.5903, 'gap': 0.0413}, {'label': 'favorito peor ranking rival LL', 'rank_cat': 'peor', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 23, 'brier': 0.220043, 'fav_win_rate': 0.6522, 'mean_p_fav': 0.5947, 'gap': 0.0575}, {'label': 'favorito ranking 4x+ mejor rival directo', 'rank_cat': 'grande4', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2266, 'brier': 0.159917, 'fav_win_rate': 0.7926, 'mean_p_fav': 0.741, 'gap': 0.0516}, {'label': 'favorito ranking 4x+ mejor rival Q', 'rank_cat': 'grande4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 653, 'brier': 0.188263, 'fav_win_rate': 0.7366, 'mean_p_fav': 0.7374, 'gap': -0.0008}, {'label': 'favorito ranking 4x+ mejor rival WC', 'rank_cat': 'grande4', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 336, 'brier': 0.186549, 'fav_win_rate': 0.7381, 'mean_p_fav': 0.7114, 'gap': 0.0267}, {'label': 'favorito ranking 4x+ mejor rival LL', 'rank_cat': 'grande4', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 129, 'brier': 0.163756, 'fav_win_rate': 0.7984, 'mean_p_fav': 0.7616, 'gap': 0.0368}, {'label': 'brecha de ranking menor de 4x rival directo', 'rank_cat': 'media', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 4204, 'brier': 0.226272, 'fav_win_rate': 0.6258, 'mean_p_fav': 0.6162, 'gap': 0.0096}, {'label': 'brecha de ranking menor de 4x rival Q', 'rank_cat': 'media', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 778, 'brier': 0.242954, 'fav_win_rate': 0.5733, 'mean_p_fav': 0.6155, 'gap': -0.0422}, {'label': 'brecha de ranking menor de 4x rival WC', 'rank_cat': 'media', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 357, 'brier': 0.232797, 'fav_win_rate': 0.6022, 'mean_p_fav': 0.603, 'gap': -0.0008}, {'label': 'brecha de ranking menor de 4x rival LL', 'rank_cat': 'media', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 209, 'brier': 0.239728, 'fav_win_rate': 0.622, 'mean_p_fav': 0.6223, 'gap': -0.0003}, {'label': 'favorito peor ranking rival directo', 'rank_cat': 'peor', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1959, 'brier': 0.244592, 'fav_win_rate': 0.5508, 'mean_p_fav': 0.5659, 'gap': -0.0151}, {'label': 'favorito peor ranking rival Q', 'rank_cat': 'peor', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 98, 'brier': 0.249645, 'fav_win_rate': 0.4592, 'mean_p_fav': 0.5873, 'gap': -0.1281}, {'label': 'favorito peor ranking rival WC', 'rank_cat': 'peor', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 38, 'brier': 0.247401, 'fav_win_rate': 0.5263, 'mean_p_fav': 0.5736, 'gap': -0.0473}, {'label': 'favorito peor ranking rival LL', 'rank_cat': 'peor', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 55, 'brier': 0.249846, 'fav_win_rate': 0.5273, 'mean_p_fav': 0.5793, 'gap': -0.052}], 'excluded_other': {'validación 2018-2021': 175, 'test 2022-2026': 205}, 'bins': [{'label': 'favorito ranking 4x+ mejor rival directo', 'rank_cat': 'grande4', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1630, 'brier': 0.160607, 'fav_win_rate': 0.7834, 'mean_p_fav': 0.7424, 'gap': 0.041}, {'label': 'favorito ranking 4x+ mejor rival Q', 'rank_cat': 'grande4', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 446, 'brier': 0.186054, 'fav_win_rate': 0.7309, 'mean_p_fav': 0.7332, 'gap': -0.0023}, {'label': 'favorito ranking 4x+ mejor rival WC', 'rank_cat': 'grande4', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 227, 'brier': 0.175137, 'fav_win_rate': 0.7621, 'mean_p_fav': 0.7197, 'gap': 0.0424}, {'label': 'favorito ranking 4x+ mejor rival LL', 'rank_cat': 'grande4', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 76, 'brier': 0.145456, 'fav_win_rate': 0.8289, 'mean_p_fav': 0.7615, 'gap': 0.0674}, {'label': 'favorito ranking 4x+ mejor rival directo', 'rank_cat': 'grande4', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2266, 'brier': 0.159917, 'fav_win_rate': 0.7926, 'mean_p_fav': 0.741, 'gap': 0.0516}, {'label': 'favorito ranking 4x+ mejor rival Q', 'rank_cat': 'grande4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 653, 'brier': 0.188263, 'fav_win_rate': 0.7366, 'mean_p_fav': 0.7374, 'gap': -0.0008}, {'label': 'favorito ranking 4x+ mejor rival WC', 'rank_cat': 'grande4', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 336, 'brier': 0.186549, 'fav_win_rate': 0.7381, 'mean_p_fav': 0.7114, 'gap': 0.0267}, {'label': 'favorito ranking 4x+ mejor rival LL', 'rank_cat': 'grande4', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 129, 'brier': 0.163756, 'fav_win_rate': 0.7984, 'mean_p_fav': 0.7616, 'gap': 0.0368}], 'headline': [{'label': 'favorito ranking 4x+ mejor rival directo', 'rank_cat': 'grande4', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2266, 'brier': 0.159917, 'fav_win_rate': 0.7926, 'mean_p_fav': 0.741, 'gap': 0.0516}, {'label': 'favorito ranking 4x+ mejor rival Q', 'rank_cat': 'grande4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 653, 'brier': 0.188263, 'fav_win_rate': 0.7366, 'mean_p_fav': 0.7374, 'gap': -0.0008}, {'label': 'favorito ranking 4x+ mejor rival WC', 'rank_cat': 'grande4', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 336, 'brier': 0.186549, 'fav_win_rate': 0.7381, 'mean_p_fav': 0.7114, 'gap': 0.0267}, {'label': 'favorito ranking 4x+ mejor rival LL', 'rank_cat': 'grande4', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 129, 'brier': 0.163756, 'fav_win_rate': 0.7984, 'mean_p_fav': 0.7616, 'gap': 0.0368}, {'label': 'brecha de ranking menor de 4x rival directo', 'rank_cat': 'media', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 4204, 'brier': 0.226272, 'fav_win_rate': 0.6258, 'mean_p_fav': 0.6162, 'gap': 0.0096}, {'label': 'brecha de ranking menor de 4x rival Q', 'rank_cat': 'media', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 778, 'brier': 0.242954, 'fav_win_rate': 0.5733, 'mean_p_fav': 0.6155, 'gap': -0.0422}, {'label': 'brecha de ranking menor de 4x rival WC', 'rank_cat': 'media', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 357, 'brier': 0.232797, 'fav_win_rate': 0.6022, 'mean_p_fav': 0.603, 'gap': -0.0008}, {'label': 'brecha de ranking menor de 4x rival LL', 'rank_cat': 'media', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 209, 'brier': 0.239728, 'fav_win_rate': 0.622, 'mean_p_fav': 0.6223, 'gap': -0.0003}, {'label': 'favorito peor ranking rival directo', 'rank_cat': 'peor', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1959, 'brier': 0.244592, 'fav_win_rate': 0.5508, 'mean_p_fav': 0.5659, 'gap': -0.0151}, {'label': 'favorito peor ranking rival Q', 'rank_cat': 'peor', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 98, 'brier': 0.249645, 'fav_win_rate': 0.4592, 'mean_p_fav': 0.5873, 'gap': -0.1281}, {'label': 'favorito peor ranking rival WC', 'rank_cat': 'peor', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 38, 'brier': 0.247401, 'fav_win_rate': 0.5263, 'mean_p_fav': 0.5736, 'gap': -0.0473}, {'label': 'favorito peor ranking rival LL', 'rank_cat': 'peor', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 55, 'brier': 0.249846, 'fav_win_rate': 0.5273, 'mean_p_fav': 0.5793, 'gap': -0.052}]}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, ranking_g,
    ranking_p, entrada_g, entrada_p), muestra comun."""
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
                data.append((year, p, wr, lr,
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


def _cell(label, rank_cat, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "rank_cat": rank_cat,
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
        for year, p, wr, lr, we, le in data:
            if year in years:
                fr, dr = (wr, lr) if p >= 0.5 else (lr, wr)
                oe = le if p >= 0.5 else we
                recs.append((p, math.log2(dr / fr), oe))
        excluded[period] = sum(
            1 for _p, _s, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for key, cl, cond in RANK_CATS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, s, oe in recs
                      if cond(s) and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{cl} rival {name}", key, name,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["rank_cat"] == "grande4"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "winner_rank/loser_rank y "
                 "winner_entry/loser_entry del rival "
                 "(no favorito) reales de la fuente, sin "
                 "proxy; brecha de ranking firmada del "
                 "favorito s=log2(ranking rival / "
                 "ranking favorito)",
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
    """Celda real (brecha de ranking x rival directo/Q/WC/LL,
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
