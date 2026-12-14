"""Error del ensamble por brecha de edad (ola 38), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Campos de edad
verificados en la cache: winner_age y loser_age (23
partidos sin edad en la cache completa; la muestra comun
2018-2026 con ranking y >=10 partidos previos suma
19.732, todos con edad). Pregunta: ¿el error del ensamble
depende de la brecha de edad entre jugadores? Dos cortes:
magnitud |edad1-edad2| en tramos 0-2/2-4/4-6/6-9/9+ anos,
y signo: favorito mas joven o mas viejo que el no favorito
por >=4 anos.

Titular honesto: la magnitud casi no dice nada y el signo
lo dice casi todo. En test 2022-2026 la brecha del
favorito por magnitud va de +0,11 pp (9+ anos, n=1.637) a
+1,37 pp (4-6 anos): plana. Por signo: favorito mas viejo
por >=4 anos, brecha -4,53 pp (n=2.543, Brier 0,228714), el ensamble SOBREVALORA al favorito veterano; favorito
mas joven por >=4 anos, brecha +5,12 pp (n=3.044, Brier
0,197371), lo infravalora. Validacion 2018-2021 repite
el patron (-3,83 y +4,66 pp): no es un artefacto del
test. Lectura: Elo/ranking/saque-resto miran el pasado;
la edad firmada aproxima la trayectoria (el joven mejora,
el veterano declina) y el ensamble no la ve. Declarado:
edad correlaciona con nivel, superficie y calendario; no
se re-pesa nada aqui, es diagnostico, no un modelo nuevo.
Regenerable: python3 -m crossover --export-age-gap
docs/data/ensemble_age_gap.json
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

ABS_BINS = ((0.0, 2.0, "0-2 años"), (2.0, 4.0, "2-4 años"),
            (4.0, 6.0, "4-6 años"), (6.0, 9.0, "6-9 años"),
            (9.0, 99.0, "9+ años"))
# Brecha firmada = edad del favorito - edad del no favorito.
SIGNED_BINS = ((-99.0, -9.0, "favorito 9+ años más joven"),
               (-9.0, -6.0, "favorito 6-9 años más joven"),
               (-6.0, -4.0, "favorito 4-6 años más joven"),
               (-4.0, -2.0, "favorito 2-4 años más joven"),
               (-2.0, 0.0, "favorito 0-2 años más joven"),
               (0.0, 2.0, "favorito 0-2 años más viejo"),
               (2.0, 4.0, "favorito 2-4 años más viejo"),
               (4.0, 6.0, "favorito 4-6 años más viejo"),
               (6.0, 9.0, "favorito 6-9 años más viejo"),
               (9.0, 99.0, "favorito 9+ años más viejo"))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-age-gap (ver docstring).
REAL = {'absolute': [{'brier': 0.210505,
               'fav_win_rate': 0.6665,
               'gap': 0.0297,
               'label': '0-2 años',
               'mean_p_fav': 0.6368,
               'n': 1931,
               'period': 'validación 2018-2021'},
              {'brier': 0.214266,
               'fav_win_rate': 0.6592,
               'gap': 0.0228,
               'label': '2-4 años',
               'mean_p_fav': 0.6364,
               'n': 1831,
               'period': 'validación 2018-2021'},
              {'brier': 0.210423,
               'fav_win_rate': 0.6521,
               'gap': 0.0082,
               'label': '4-6 años',
               'mean_p_fav': 0.6439,
               'n': 1469,
               'period': 'validación 2018-2021'},
              {'brier': 0.214851,
               'fav_win_rate': 0.6529,
               'gap': 0.0144,
               'label': '6-9 años',
               'mean_p_fav': 0.6385,
               'n': 1665,
               'period': 'validación 2018-2021'},
              {'brier': 0.220604,
               'fav_win_rate': 0.6314,
               'gap': -0.0121,
               'label': '9+ años',
               'mean_p_fav': 0.6435,
               'n': 1549,
               'period': 'validación 2018-2021'},
              {'brier': 0.215729,
               'fav_win_rate': 0.6525,
               'gap': 0.0129,
               'label': '0-2 años',
               'mean_p_fav': 0.6396,
               'n': 3016,
               'period': 'test 2022-2026'},
              {'brier': 0.21634,
               'fav_win_rate': 0.6483,
               'gap': 0.0073,
               'label': '2-4 años',
               'mean_p_fav': 0.641,
               'n': 2684,
               'period': 'test 2022-2026'},
              {'brier': 0.210169,
               'fav_win_rate': 0.6579,
               'gap': 0.0137,
               'label': '4-6 años',
               'mean_p_fav': 0.6442,
               'n': 2090,
               'period': 'test 2022-2026'},
              {'brier': 0.21282,
               'fav_win_rate': 0.6489,
               'gap': 0.0054,
               'label': '6-9 años',
               'mean_p_fav': 0.6435,
               'n': 1860,
               'period': 'test 2022-2026'},
              {'brier': 0.212167,
               'fav_win_rate': 0.6542,
               'gap': 0.0011,
               'label': '9+ años',
               'mean_p_fav': 0.6531,
               'n': 1637,
               'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.219101,
               'fav_win_rate': 0.6098,
               'gap': -0.0383,
               'label': 'favorito 4+ años más viejo',
               'mean_p_fav': 0.6481,
               'n': 2368,
               'period': 'validación 2018-2021'},
              {'brier': 0.211543,
               'fav_win_rate': 0.6821,
               'gap': 0.0466,
               'label': 'favorito 4+ años más joven',
               'mean_p_fav': 0.6355,
               'n': 2315,
               'period': 'validación 2018-2021'},
              {'brier': 0.210505,
               'fav_win_rate': 0.6665,
               'gap': 0.0297,
               'label': 'brecha menor de 2 años',
               'mean_p_fav': 0.6368,
               'n': 1931,
               'period': 'validación 2018-2021'},
              {'brier': 0.228714,
               'fav_win_rate': 0.5938,
               'gap': -0.0453,
               'label': 'favorito 4+ años más viejo',
               'mean_p_fav': 0.6391,
               'n': 2543,
               'period': 'test 2022-2026'},
              {'brier': 0.197371,
               'fav_win_rate': 0.704,
               'gap': 0.0512,
               'label': 'favorito 4+ años más joven',
               'mean_p_fav': 0.6528,
               'n': 3044,
               'period': 'test 2022-2026'},
              {'brier': 0.215729,
               'fav_win_rate': 0.6525,
               'gap': 0.0129,
               'label': 'brecha menor de 2 años',
               'mean_p_fav': 0.6396,
               'n': 3016,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'sample': 19732,
 'signed': [{'brier': 0.215472,
             'fav_win_rate': 0.6919,
             'gap': 0.0577,
             'label': 'favorito 9+ años más joven',
             'mean_p_fav': 0.6342,
             'n': 740,
             'period': 'validación 2018-2021'},
            {'brier': 0.21096,
             'fav_win_rate': 0.681,
             'gap': 0.0488,
             'label': 'favorito 6-9 años más joven',
             'mean_p_fav': 0.6322,
             'n': 837,
             'period': 'validación 2018-2021'},
            {'brier': 0.208263,
             'fav_win_rate': 0.6734,
             'gap': 0.033,
             'label': 'favorito 4-6 años más joven',
             'mean_p_fav': 0.6404,
             'n': 738,
             'period': 'validación 2018-2021'},
            {'brier': 0.217709,
             'fav_win_rate': 0.6637,
             'gap': 0.0326,
             'label': 'favorito 2-4 años más joven',
             'mean_p_fav': 0.6311,
             'n': 907,
             'period': 'validación 2018-2021'},
            {'brier': 0.20944,
             'fav_win_rate': 0.6691,
             'gap': 0.0338,
             'label': 'favorito 0-2 años más joven',
             'mean_p_fav': 0.6353,
             'n': 952,
             'period': 'validación 2018-2021'},
            {'brier': 0.21154,
             'fav_win_rate': 0.6639,
             'gap': 0.0256,
             'label': 'favorito 0-2 años más viejo',
             'mean_p_fav': 0.6383,
             'n': 979,
             'period': 'validación 2018-2021'},
            {'brier': 0.210886,
             'fav_win_rate': 0.6548,
             'gap': 0.0133,
             'label': 'favorito 2-4 años más viejo',
             'mean_p_fav': 0.6415,
             'n': 924,
             'period': 'validación 2018-2021'},
            {'brier': 0.212603,
             'fav_win_rate': 0.6306,
             'gap': -0.0168,
             'label': 'favorito 4-6 años más viejo',
             'mean_p_fav': 0.6474,
             'n': 731,
             'period': 'validación 2018-2021'},
            {'brier': 0.218784,
             'fav_win_rate': 0.6244,
             'gap': -0.0205,
             'label': 'favorito 6-9 años más viejo',
             'mean_p_fav': 0.6449,
             'n': 828,
             'period': 'validación 2018-2021'},
            {'brier': 0.225298,
             'fav_win_rate': 0.576,
             'gap': -0.0759,
             'label': 'favorito 9+ años más viejo',
             'mean_p_fav': 0.6519,
             'n': 809,
             'period': 'validación 2018-2021'},
            {'brier': 0.196057,
             'fav_win_rate': 0.7166,
             'gap': 0.0622,
             'label': 'favorito 9+ años más joven',
             'mean_p_fav': 0.6544,
             'n': 875,
             'period': 'test 2022-2026'},
            {'brier': 0.198419,
             'fav_win_rate': 0.7088,
             'gap': 0.0565,
             'label': 'favorito 6-9 años más joven',
             'mean_p_fav': 0.6523,
             'n': 1061,
             'period': 'test 2022-2026'},
            {'brier': 0.197404,
             'fav_win_rate': 0.6895,
             'gap': 0.0376,
             'label': 'favorito 4-6 años más joven',
             'mean_p_fav': 0.6519,
             'n': 1108,
             'period': 'test 2022-2026'},
            {'brier': 0.208487,
             'fav_win_rate': 0.6776,
             'gap': 0.0317,
             'label': 'favorito 2-4 años más joven',
             'mean_p_fav': 0.6459,
             'n': 1368,
             'period': 'test 2022-2026'},
            {'brier': 0.21079,
             'fav_win_rate': 0.6647,
             'gap': 0.0252,
             'label': 'favorito 0-2 años más joven',
             'mean_p_fav': 0.6395,
             'n': 1539,
             'period': 'test 2022-2026'},
            {'brier': 0.220876,
             'fav_win_rate': 0.6398,
             'gap': 0.0002,
             'label': 'favorito 0-2 años más viejo',
             'mean_p_fav': 0.6396,
             'n': 1477,
             'period': 'test 2022-2026'},
            {'brier': 0.224502,
             'fav_win_rate': 0.6178,
             'gap': -0.018,
             'label': 'favorito 2-4 años más viejo',
             'mean_p_fav': 0.6358,
             'n': 1316,
             'period': 'test 2022-2026'},
            {'brier': 0.224572,
             'fav_win_rate': 0.6222,
             'gap': -0.0132,
             'label': 'favorito 4-6 años más viejo',
             'mean_p_fav': 0.6354,
             'n': 982,
             'period': 'test 2022-2026'},
            {'brier': 0.231943,
             'fav_win_rate': 0.5695,
             'gap': -0.0622,
             'label': 'favorito 6-9 años más viejo',
             'mean_p_fav': 0.6317,
             'n': 799,
             'period': 'test 2022-2026'},
            {'brier': 0.230666,
             'fav_win_rate': 0.5827,
             'gap': -0.0689,
             'label': 'favorito 9+ años más viejo',
             'mean_p_fav': 0.6516,
             'n': 762,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (cache repo hermano)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, edad_g,
    edad_p) de la muestra comun con edad verificada."""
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
                data.append((year, p, wa, la))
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
    signed, absolute, headline = [], [], []
    for period, years in PERIODS:
        recs = []
        for year, p, wa, la in data:
            if year in years:
                fav_age = wa if p >= 0.5 else la
                dog_age = la if p >= 0.5 else wa
                recs.append((p, fav_age - dog_age,
                             abs(wa - la)))
        for lo, hi, label in SIGNED_BINS:
            # Lado joven: magnitud (lo, hi] para que el
            # 4,0 exacto caiga en 4-6 y sume el titular.
            if hi <= 0:
                ps = [p for p, d, _a in recs
                      if lo < d < hi or (hi < 0 and d == hi)]
            else:
                ps = [p for p, d, _a in recs
                      if lo <= d < hi]
            if ps:
                signed.append(_cell(label, period, ps))
        for lo, hi, label in ABS_BINS:
            ps = [p for p, _d, a in recs if lo <= a < hi]
            if ps:
                absolute.append(_cell(label, period, ps))
        for label, cond in (
                ("favorito 4+ años más viejo",
                 lambda d: d >= 4.0),
                ("favorito 4+ años más joven",
                 lambda d: d <= -4.0),
                ("brecha menor de 2 años",
                 lambda d: abs(d) < 2.0)):
            ps = [p for p, d, _a in recs if cond(d)]
            headline.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "absolute": absolute, "headline": headline}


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
        "absolute": data["absolute"],
        "headline": data["headline"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=8):
    """Tramo firmado real (0 favorito mucho mas joven ...
    9 favorito mucho mas viejo; 8 = 6-9 anos mas viejo)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(SIGNED_BINS):
        raise ValueError("tramo fuera de la tabla")
    label = SIGNED_BINS[index][2]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "absolute": REAL["absolute"],
            "headline": REAL["headline"]}
