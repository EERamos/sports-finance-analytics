"""Error del ensamble por brecha de siembra x entrada del
rival (ola 81), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
categoria firmada de siembra del favorito (favorito
sembrado rival sin semilla / ambos sembrados favorito
mejor semilla / ninguno sembrado / favorito sin semilla
rival sembrado / ambos sembrados favorito peor semilla,
campos reales winner_seed/loser_seed, sin proxy) x tipo
de entrada DEL RIVAL, el no favorito (directo/Q/WC/LL,
campos reales winner_entry/loser_entry). Distinto de
brecha de siembra sola (ola 41), superficie x siembra
(ola 63) y brecha de ranking x entrada del rival
(ola 80). La siembra NO es componente del ensamble: es
etiqueta del cuadro. Rivales con otro codigo fuera de
las celdas, declarado.

Titular honesto: el cruce se colapsa donde el rival esta
sembrado. Un rival sembrado siempre entra directo en la
muestra: las 9 celdas de rival sembrado con entrada
Q/WC/LL estan vacias por construccion en ambos periodos
(11 celdas con partidos de 20 por periodo), declarado.
Donde si hay cruce, la entrada ordena: favorito sembrado
rival sin semilla replica positivo contra rival directo
(+1,55 pp validacion n=2.728 a +2,29 pp test n=3.622,
Brier 0,193690) y replica negativo contra rival Q
(-3,16 a -2,51 pp, n=581/758); contra WC/LL replica
positivo (+2,35 pp test n=363; +3,89 pp n=166). Ninguno
sembrado contra rival Q pasa de -0,55 pp (n=593) a
-3,49 pp (n=771) y contra LL voltea (+2,66 a -2,04 pp),
declarado. Favorito sin semilla rival sembrado (solo
directo) voltea de +0,88 pp (n=493) a -3,77 pp (n=581),
como en la ola 41. Rivales con otro codigo fuera de las
celdas: 175 validacion / 205 test. Confusores: siembra
resume ranking y tamano del torneo, entrada del rival
correlacionada con su siembra por construccion, celdas
WC/LL chicas, sin intervalos; diagnostico, no
recalibracion validada ni prueba causal de la siembra.

Regenerable: python3 -m crossover
--export-seed-gap-opponent-entry
docs/data/ensemble_seed_gap_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_seed_gap import CATEGORIES, _category, _seed
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

SEED_CATS = (("sembrado_sin", CATEGORIES[0]),
             ("ambos_mejor", CATEGORIES[1]),
             ("ninguno", CATEGORIES[2]),
             ("sin_sembrado", CATEGORIES[3]),
             ("ambos_peor", CATEGORIES[4]))
# 11 celdas con partidos: un rival sembrado siempre
# entra directo, asi que solo hay rival Q/WC/LL cuando
# el rival no tiene semilla. Las otras 9 celdas del
# cruce 5x4 estan vacias por construccion, declarado.
LABELS = tuple(
    [f"{CATEGORIES[0]} rival {name}"
     for _e, name in ENTRY_BINS]
    + [f"{CATEGORIES[1]} rival directo"]
    + [f"{CATEGORIES[2]} rival {name}"
       for _e, name in ENTRY_BINS]
    + [f"{CATEGORIES[3]} rival directo",
       f"{CATEGORIES[4]} rival directo"])

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_seed/loser_seed y winner_entry/loser_entry del rival (no favorito) reales de la fuente, sin proxy; categoria firmada de siembra del favorito; rival sembrado siempre directo: 9 celdas Q/WC/LL vacias por construccion', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito sembrado, rival sin semilla rival directo', 'seed_cat': 'sembrado_sin', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 2728, 'brier': 0.19672, 'fav_win_rate': 0.691, 'mean_p_fav': 0.6755, 'gap': 0.0155}, {'label': 'favorito sembrado, rival sin semilla rival Q', 'seed_cat': 'sembrado_sin', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 581, 'brier': 0.205544, 'fav_win_rate': 0.6747, 'mean_p_fav': 0.7063, 'gap': -0.0316}, {'label': 'favorito sembrado, rival sin semilla rival WC', 'seed_cat': 'sembrado_sin', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 251, 'brier': 0.189345, 'fav_win_rate': 0.7211, 'mean_p_fav': 0.6993, 'gap': 0.0218}, {'label': 'favorito sembrado, rival sin semilla rival LL', 'seed_cat': 'sembrado_sin', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 108, 'brier': 0.162317, 'fav_win_rate': 0.8056, 'mean_p_fav': 0.7268, 'gap': 0.0788}, {'label': 'ambos sembrados, favorito mejor semilla rival directo', 'seed_cat': 'ambos_mejor', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 725, 'brier': 0.204684, 'fav_win_rate': 0.6993, 'mean_p_fav': 0.6664, 'gap': 0.0329}, {'label': 'ninguno sembrado rival directo', 'seed_cat': 'ninguno', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 2227, 'brier': 0.228951, 'fav_win_rate': 0.6188, 'mean_p_fav': 0.595, 'gap': 0.0238}, {'label': 'ninguno sembrado rival Q', 'seed_cat': 'ninguno', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 593, 'brier': 0.228588, 'fav_win_rate': 0.6037, 'mean_p_fav': 0.6092, 'gap': -0.0055}, {'label': 'ninguno sembrado rival WC', 'seed_cat': 'ninguno', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 246, 'brier': 0.234978, 'fav_win_rate': 0.5976, 'mean_p_fav': 0.6138, 'gap': -0.0162}, {'label': 'ninguno sembrado rival LL', 'seed_cat': 'ninguno', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 165, 'brier': 0.234339, 'fav_win_rate': 0.6424, 'mean_p_fav': 0.6158, 'gap': 0.0266}, {'label': 'favorito sin semilla, rival sembrado rival directo', 'seed_cat': 'sin_sembrado', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 493, 'brier': 0.244469, 'fav_win_rate': 0.5659, 'mean_p_fav': 0.5571, 'gap': 0.0088}, {'label': 'ambos sembrados, favorito peor semilla rival directo', 'seed_cat': 'ambos_peor', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 153, 'brier': 0.238237, 'fav_win_rate': 0.5752, 'mean_p_fav': 0.5593, 'gap': 0.0159}, {'label': 'favorito sembrado, rival sin semilla rival directo', 'seed_cat': 'sembrado_sin', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 3622, 'brier': 0.19369, 'fav_win_rate': 0.704, 'mean_p_fav': 0.6811, 'gap': 0.0229}, {'label': 'favorito sembrado, rival sin semilla rival Q', 'seed_cat': 'sembrado_sin', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 758, 'brier': 0.201621, 'fav_win_rate': 0.6966, 'mean_p_fav': 0.7217, 'gap': -0.0251}, {'label': 'favorito sembrado, rival sin semilla rival WC', 'seed_cat': 'sembrado_sin', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 363, 'brier': 0.193646, 'fav_win_rate': 0.7218, 'mean_p_fav': 0.6983, 'gap': 0.0235}, {'label': 'favorito sembrado, rival sin semilla rival LL', 'seed_cat': 'sembrado_sin', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 166, 'brier': 0.176506, 'fav_win_rate': 0.7771, 'mean_p_fav': 0.7382, 'gap': 0.0389}, {'label': 'ambos sembrados, favorito mejor semilla rival directo', 'seed_cat': 'ambos_mejor', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1142, 'brier': 0.203003, 'fav_win_rate': 0.6813, 'mean_p_fav': 0.6606, 'gap': 0.0207}, {'label': 'ninguno sembrado rival directo', 'seed_cat': 'ninguno', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2840, 'brier': 0.232019, 'fav_win_rate': 0.6134, 'mean_p_fav': 0.5954, 'gap': 0.018}, {'label': 'ninguno sembrado rival Q', 'seed_cat': 'ninguno', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 771, 'brier': 0.23812, 'fav_win_rate': 0.5759, 'mean_p_fav': 0.6108, 'gap': -0.0349}, {'label': 'ninguno sembrado rival WC', 'seed_cat': 'ninguno', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 368, 'brier': 0.230697, 'fav_win_rate': 0.6005, 'mean_p_fav': 0.6049, 'gap': -0.0044}, {'label': 'ninguno sembrado rival LL', 'seed_cat': 'ninguno', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 227, 'brier': 0.245239, 'fav_win_rate': 0.5859, 'mean_p_fav': 0.6063, 'gap': -0.0204}, {'label': 'favorito sin semilla, rival sembrado rival directo', 'seed_cat': 'sin_sembrado', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 581, 'brier': 0.245832, 'fav_win_rate': 0.525, 'mean_p_fav': 0.5627, 'gap': -0.0377}, {'label': 'ambos sembrados, favorito peor semilla rival directo', 'seed_cat': 'ambos_peor', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 244, 'brier': 0.236221, 'fav_win_rate': 0.5369, 'mean_p_fav': 0.5705, 'gap': -0.0336}], 'excluded_other': {'validación 2018-2021': 175, 'test 2022-2026': 205}, 'bins': [{'label': 'favorito sembrado, rival sin semilla rival directo', 'seed_cat': 'sembrado_sin', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 2728, 'brier': 0.19672, 'fav_win_rate': 0.691, 'mean_p_fav': 0.6755, 'gap': 0.0155}, {'label': 'favorito sembrado, rival sin semilla rival Q', 'seed_cat': 'sembrado_sin', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 581, 'brier': 0.205544, 'fav_win_rate': 0.6747, 'mean_p_fav': 0.7063, 'gap': -0.0316}, {'label': 'favorito sembrado, rival sin semilla rival WC', 'seed_cat': 'sembrado_sin', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 251, 'brier': 0.189345, 'fav_win_rate': 0.7211, 'mean_p_fav': 0.6993, 'gap': 0.0218}, {'label': 'favorito sembrado, rival sin semilla rival LL', 'seed_cat': 'sembrado_sin', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 108, 'brier': 0.162317, 'fav_win_rate': 0.8056, 'mean_p_fav': 0.7268, 'gap': 0.0788}, {'label': 'favorito sembrado, rival sin semilla rival directo', 'seed_cat': 'sembrado_sin', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 3622, 'brier': 0.19369, 'fav_win_rate': 0.704, 'mean_p_fav': 0.6811, 'gap': 0.0229}, {'label': 'favorito sembrado, rival sin semilla rival Q', 'seed_cat': 'sembrado_sin', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 758, 'brier': 0.201621, 'fav_win_rate': 0.6966, 'mean_p_fav': 0.7217, 'gap': -0.0251}, {'label': 'favorito sembrado, rival sin semilla rival WC', 'seed_cat': 'sembrado_sin', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 363, 'brier': 0.193646, 'fav_win_rate': 0.7218, 'mean_p_fav': 0.6983, 'gap': 0.0235}, {'label': 'favorito sembrado, rival sin semilla rival LL', 'seed_cat': 'sembrado_sin', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 166, 'brier': 0.176506, 'fav_win_rate': 0.7771, 'mean_p_fav': 0.7382, 'gap': 0.0389}], 'headline': [{'label': 'favorito sembrado, rival sin semilla rival directo', 'seed_cat': 'sembrado_sin', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 3622, 'brier': 0.19369, 'fav_win_rate': 0.704, 'mean_p_fav': 0.6811, 'gap': 0.0229}, {'label': 'favorito sembrado, rival sin semilla rival Q', 'seed_cat': 'sembrado_sin', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 758, 'brier': 0.201621, 'fav_win_rate': 0.6966, 'mean_p_fav': 0.7217, 'gap': -0.0251}, {'label': 'favorito sembrado, rival sin semilla rival WC', 'seed_cat': 'sembrado_sin', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 363, 'brier': 0.193646, 'fav_win_rate': 0.7218, 'mean_p_fav': 0.6983, 'gap': 0.0235}, {'label': 'favorito sembrado, rival sin semilla rival LL', 'seed_cat': 'sembrado_sin', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 166, 'brier': 0.176506, 'fav_win_rate': 0.7771, 'mean_p_fav': 0.7382, 'gap': 0.0389}, {'label': 'ambos sembrados, favorito mejor semilla rival directo', 'seed_cat': 'ambos_mejor', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1142, 'brier': 0.203003, 'fav_win_rate': 0.6813, 'mean_p_fav': 0.6606, 'gap': 0.0207}, {'label': 'ninguno sembrado rival directo', 'seed_cat': 'ninguno', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2840, 'brier': 0.232019, 'fav_win_rate': 0.6134, 'mean_p_fav': 0.5954, 'gap': 0.018}, {'label': 'ninguno sembrado rival Q', 'seed_cat': 'ninguno', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 771, 'brier': 0.23812, 'fav_win_rate': 0.5759, 'mean_p_fav': 0.6108, 'gap': -0.0349}, {'label': 'ninguno sembrado rival WC', 'seed_cat': 'ninguno', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 368, 'brier': 0.230697, 'fav_win_rate': 0.6005, 'mean_p_fav': 0.6049, 'gap': -0.0044}, {'label': 'ninguno sembrado rival LL', 'seed_cat': 'ninguno', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 227, 'brier': 0.245239, 'fav_win_rate': 0.5859, 'mean_p_fav': 0.6063, 'gap': -0.0204}, {'label': 'favorito sin semilla, rival sembrado rival directo', 'seed_cat': 'sin_sembrado', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 581, 'brier': 0.245832, 'fav_win_rate': 0.525, 'mean_p_fav': 0.5627, 'gap': -0.0377}, {'label': 'ambos sembrados, favorito peor semilla rival directo', 'seed_cat': 'ambos_peor', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 244, 'brier': 0.236221, 'fav_win_rate': 0.5369, 'mean_p_fav': 0.5705, 'gap': -0.0336}]}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, semilla_g,
    semilla_p, entrada_g, entrada_p), muestra comun."""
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
                             _seed(r.get("loser_seed")),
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


def _cell(label, seed_cat, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "seed_cat": seed_cat,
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
        for year, p, ws, ls, we, le in data:
            if year in years:
                fs, ds = (ws, ls) if p >= 0.5 else (ls, ws)
                oe = le if p >= 0.5 else we
                recs.append((p, _category(fs, ds), oe))
        excluded[period] = sum(
            1 for _p, _c, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for key, cl in SEED_CATS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, c, oe in recs
                      if c == cl and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{cl} rival {name}", key, name,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["seed_cat"] == "sembrado_sin"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "winner_seed/loser_seed y "
                 "winner_entry/loser_entry del rival "
                 "(no favorito) reales de la fuente, sin "
                 "proxy; categoria firmada de siembra del "
                 "favorito; rival sembrado siempre directo: "
                 "9 celdas Q/WC/LL vacias por construccion",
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
    """Celda real (siembra x rival directo/Q/WC/LL, 11
    celdas con partidos de 20; rival sembrado siempre
    directo, declarado)."""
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
