"""Error del ensamble por brecha de edad x entrada del
rival (ola 78), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce brecha de
edad firmada del favorito (4+ mas joven / brecha menor
de 4 / 4+ mas viejo, campos reales winner_age/loser_age,
sin proxy) x tipo de entrada DEL RIVAL, el no favorito
(directo/Q/WC/LL, campos reales winner_entry/
loser_entry). Distinto de edad sola (ola 38), superficie
x edad (ola 62), formato x edad (ola 53) y temporada x
entrada del rival (ola 77). Muestra comun 19.732;
rivales con otro codigo fuera de las celdas, declarado.

Titular honesto: el favorito 4+ mas viejo queda por
debajo de lo declarado contra las 4 entradas del rival
en test, y el 4+ mas joven queda por encima contra las
4. Viejo rival Q replica negativo (-3,16 pp validacion
n=334 a -6,40 pp test n=370, Brier 0,231948) y viejo
rival directo tambien (-4,29 a -3,81 pp, n=1.764/1.856);
viejo rival WC (-6,97 pp test, n=182) y viejo rival LL
(-4,82 pp, n=104) voltean desde positivo chico. Joven
rival directo replica positivo (+5,69 a +5,38 pp) y
joven rival Q tambien, chico (+0,50 a +2,05 pp). La
brecha menor de 4 contra rival Q replica negativa
(-2,35 a -4,32 pp, n=536/723). La edad firmada ordena
el signo; la entrada del rival mueve el tamano.
Confusores: edad correlacionada con nivel y superficie,
entrada del rival correlacionada con la del favorito,
celdas LL/WC chicas, sin intervalos; diagnostico, no
recalibracion validada ni prueba causal de la edad.

Regenerable: python3 -m crossover
--export-age-gap-opponent-entry
docs/data/ensemble_age_gap_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_surface_age_gap import AGE_CATS
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"{cl} rival {name}"
               for _k, cl, _c in AGE_CATS
               for _e, name in ENTRY_BINS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_age/loser_age y winner_entry/loser_entry del rival (no favorito) reales de la fuente, sin proxy; brecha de edad firmada del favorito', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito 4+ más joven rival directo', 'age_cat': 'joven4', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1747, 'brier': 0.210539, 'fav_win_rate': 0.6863, 'mean_p_fav': 0.6294, 'gap': 0.0569}, {'label': 'favorito 4+ más joven rival Q', 'age_cat': 'joven4', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 304, 'brier': 0.219666, 'fav_win_rate': 0.6546, 'mean_p_fav': 0.6496, 'gap': 0.005}, {'label': 'favorito 4+ más joven rival WC', 'age_cat': 'joven4', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 121, 'brier': 0.230316, 'fav_win_rate': 0.6116, 'mean_p_fav': 0.6525, 'gap': -0.0409}, {'label': 'favorito 4+ más joven rival LL', 'age_cat': 'joven4', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 76, 'brier': 0.178626, 'fav_win_rate': 0.7763, 'mean_p_fav': 0.6838, 'gap': 0.0925}, {'label': 'brecha menor de 4 años rival directo', 'age_cat': 'media', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 2815, 'brier': 0.211873, 'fav_win_rate': 0.6664, 'mean_p_fav': 0.6302, 'gap': 0.0362}, {'label': 'brecha menor de 4 años rival Q', 'age_cat': 'media', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 536, 'brier': 0.216554, 'fav_win_rate': 0.6343, 'mean_p_fav': 0.6578, 'gap': -0.0235}, {'label': 'brecha menor de 4 años rival WC', 'age_cat': 'media', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 210, 'brier': 0.201592, 'fav_win_rate': 0.6857, 'mean_p_fav': 0.6609, 'gap': 0.0248}, {'label': 'brecha menor de 4 años rival LL', 'age_cat': 'media', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 131, 'brier': 0.212689, 'fav_win_rate': 0.6947, 'mean_p_fav': 0.653, 'gap': 0.0417}, {'label': 'favorito 4+ más viejo rival directo', 'age_cat': 'viejo4', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1764, 'brier': 0.219763, 'fav_win_rate': 0.602, 'mean_p_fav': 0.6449, 'gap': -0.0429}, {'label': 'favorito 4+ más viejo rival Q', 'age_cat': 'viejo4', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 334, 'brier': 0.215934, 'fav_win_rate': 0.6317, 'mean_p_fav': 0.6633, 'gap': -0.0316}, {'label': 'favorito 4+ más viejo rival WC', 'age_cat': 'viejo4', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 166, 'brier': 0.211613, 'fav_win_rate': 0.6627, 'mean_p_fav': 0.6554, 'gap': 0.0073}, {'label': 'favorito 4+ más viejo rival LL', 'age_cat': 'viejo4', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 66, 'brier': 0.22361, 'fav_win_rate': 0.6515, 'mean_p_fav': 0.6452, 'gap': 0.0063}, {'label': 'favorito 4+ más joven rival directo', 'age_cat': 'joven4', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2132, 'brier': 0.196692, 'fav_win_rate': 0.7012, 'mean_p_fav': 0.6474, 'gap': 0.0538}, {'label': 'favorito 4+ más joven rival Q', 'age_cat': 'joven4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 436, 'brier': 0.203829, 'fav_win_rate': 0.695, 'mean_p_fav': 0.6745, 'gap': 0.0205}, {'label': 'favorito 4+ más joven rival WC', 'age_cat': 'joven4', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 282, 'brier': 0.192508, 'fav_win_rate': 0.7305, 'mean_p_fav': 0.6584, 'gap': 0.0721}, {'label': 'favorito 4+ más joven rival LL', 'age_cat': 'joven4', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 108, 'brier': 0.18998, 'fav_win_rate': 0.7315, 'mean_p_fav': 0.6712, 'gap': 0.0603}, {'label': 'brecha menor de 4 años rival directo', 'age_cat': 'media', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 4441, 'brier': 0.214973, 'fav_win_rate': 0.6546, 'mean_p_fav': 0.6357, 'gap': 0.0189}, {'label': 'brecha menor de 4 años rival Q', 'age_cat': 'media', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 723, 'brier': 0.223692, 'fav_win_rate': 0.6169, 'mean_p_fav': 0.6601, 'gap': -0.0432}, {'label': 'brecha menor de 4 años rival WC', 'age_cat': 'media', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 267, 'brier': 0.220342, 'fav_win_rate': 0.6479, 'mean_p_fav': 0.6508, 'gap': -0.0029}, {'label': 'brecha menor de 4 años rival LL', 'age_cat': 'media', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 181, 'brier': 0.207943, 'fav_win_rate': 0.6685, 'mean_p_fav': 0.6667, 'gap': 0.0018}, {'label': 'favorito 4+ más viejo rival directo', 'age_cat': 'viejo4', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1856, 'brier': 0.22561, 'fav_win_rate': 0.5948, 'mean_p_fav': 0.6329, 'gap': -0.0381}, {'label': 'favorito 4+ más viejo rival Q', 'age_cat': 'viejo4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 370, 'brier': 0.231948, 'fav_win_rate': 0.6027, 'mean_p_fav': 0.6667, 'gap': -0.064}, {'label': 'favorito 4+ más viejo rival WC', 'age_cat': 'viejo4', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 182, 'brier': 0.231162, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6411, 'gap': -0.0697}, {'label': 'favorito 4+ más viejo rival LL', 'age_cat': 'viejo4', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 104, 'brier': 0.257823, 'fav_win_rate': 0.5962, 'mean_p_fav': 0.6444, 'gap': -0.0482}], 'excluded_other': {'validación 2018-2021': 175, 'test 2022-2026': 205}, 'bins': [{'label': 'favorito 4+ más joven rival Q', 'age_cat': 'joven4', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 304, 'brier': 0.219666, 'fav_win_rate': 0.6546, 'mean_p_fav': 0.6496, 'gap': 0.005}, {'label': 'brecha menor de 4 años rival Q', 'age_cat': 'media', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 536, 'brier': 0.216554, 'fav_win_rate': 0.6343, 'mean_p_fav': 0.6578, 'gap': -0.0235}, {'label': 'favorito 4+ más viejo rival Q', 'age_cat': 'viejo4', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 334, 'brier': 0.215934, 'fav_win_rate': 0.6317, 'mean_p_fav': 0.6633, 'gap': -0.0316}, {'label': 'favorito 4+ más joven rival Q', 'age_cat': 'joven4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 436, 'brier': 0.203829, 'fav_win_rate': 0.695, 'mean_p_fav': 0.6745, 'gap': 0.0205}, {'label': 'brecha menor de 4 años rival Q', 'age_cat': 'media', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 723, 'brier': 0.223692, 'fav_win_rate': 0.6169, 'mean_p_fav': 0.6601, 'gap': -0.0432}, {'label': 'favorito 4+ más viejo rival Q', 'age_cat': 'viejo4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 370, 'brier': 0.231948, 'fav_win_rate': 0.6027, 'mean_p_fav': 0.6667, 'gap': -0.064}], 'headline': [{'label': 'favorito 4+ más joven rival directo', 'age_cat': 'joven4', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2132, 'brier': 0.196692, 'fav_win_rate': 0.7012, 'mean_p_fav': 0.6474, 'gap': 0.0538}, {'label': 'favorito 4+ más joven rival Q', 'age_cat': 'joven4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 436, 'brier': 0.203829, 'fav_win_rate': 0.695, 'mean_p_fav': 0.6745, 'gap': 0.0205}, {'label': 'favorito 4+ más joven rival WC', 'age_cat': 'joven4', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 282, 'brier': 0.192508, 'fav_win_rate': 0.7305, 'mean_p_fav': 0.6584, 'gap': 0.0721}, {'label': 'favorito 4+ más joven rival LL', 'age_cat': 'joven4', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 108, 'brier': 0.18998, 'fav_win_rate': 0.7315, 'mean_p_fav': 0.6712, 'gap': 0.0603}, {'label': 'brecha menor de 4 años rival directo', 'age_cat': 'media', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 4441, 'brier': 0.214973, 'fav_win_rate': 0.6546, 'mean_p_fav': 0.6357, 'gap': 0.0189}, {'label': 'brecha menor de 4 años rival Q', 'age_cat': 'media', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 723, 'brier': 0.223692, 'fav_win_rate': 0.6169, 'mean_p_fav': 0.6601, 'gap': -0.0432}, {'label': 'brecha menor de 4 años rival WC', 'age_cat': 'media', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 267, 'brier': 0.220342, 'fav_win_rate': 0.6479, 'mean_p_fav': 0.6508, 'gap': -0.0029}, {'label': 'brecha menor de 4 años rival LL', 'age_cat': 'media', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 181, 'brier': 0.207943, 'fav_win_rate': 0.6685, 'mean_p_fav': 0.6667, 'gap': 0.0018}, {'label': 'favorito 4+ más viejo rival directo', 'age_cat': 'viejo4', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1856, 'brier': 0.22561, 'fav_win_rate': 0.5948, 'mean_p_fav': 0.6329, 'gap': -0.0381}, {'label': 'favorito 4+ más viejo rival Q', 'age_cat': 'viejo4', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 370, 'brier': 0.231948, 'fav_win_rate': 0.6027, 'mean_p_fav': 0.6667, 'gap': -0.064}, {'label': 'favorito 4+ más viejo rival WC', 'age_cat': 'viejo4', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 182, 'brier': 0.231162, 'fav_win_rate': 0.5714, 'mean_p_fav': 0.6411, 'gap': -0.0697}, {'label': 'favorito 4+ más viejo rival LL', 'age_cat': 'viejo4', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 104, 'brier': 0.257823, 'fav_win_rate': 0.5962, 'mean_p_fav': 0.6444, 'gap': -0.0482}]}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, edad_g,
    edad_p, entrada_g, entrada_p), muestra comun."""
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
                wa = float(r["winner_age"])
                la = float(r["loser_age"])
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


def _cell(label, age_cat, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "age_cat": age_cat,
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
        for key, cl, cond in AGE_CATS:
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
        "proxy": "winner_age/loser_age y winner_entry/"
                 "loser_entry del rival (no favorito) "
                 "reales de la fuente, sin proxy; brecha "
                 "de edad firmada del favorito",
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


def analyze(index=9):
    """Celda real (brecha de edad x rival directo/Q/WC/LL,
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
