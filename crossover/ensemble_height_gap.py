"""Error del ensamble por brecha de altura (ola 39), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Campos de
altura verificados en la cache: winner_ht y loser_ht en
cm (777 partidos sin altura en la cache completa y 9
valores implausibles fuera de 150-220 cm, excluidos y
declarado; la muestra comun 2018-2026 con ranking,
>=10 partidos previos y altura plausible suma 19.695).
Pregunta: ¿el error del ensamble depende de la brecha de
altura? Dos cortes: magnitud |ht1-ht2| en tramos
0-3/3-6/6-10/10+ cm, y signo: favorito mas alto o mas
bajo que el no favorito.

Titular honesto: el favorito alto esta infravalorado y
el bajo no simetricamente. En test 2022-2026 favorito
7+ cm mas alto: brecha +1,99 pp (n=3.470, Brier
0,205046); validacion +3,44 pp (n=2.543): replica en
signo, atenuado. Favorito 7+ cm mas bajo: test +0,71 pp
(n=1.949, Brier 0,222677) contra validacion -1,56 pp:
no replica, asi que no hay espejo limpio como en la
brecha de edad (ola 38). Por magnitud en test la brecha
va de -0,82 pp (0-3 cm) a +1,76 pp (10+ cm). Lectura:
la altura alta aporta saque que Elo/ranking/saque-resto
capturan solo en parte; ser el bajo no castiga igual.
Declarado: la altura correlaciona con saque, superficie
y estilo; no se re-pesa nada aqui, es diagnostico, no un
modelo nuevo. Regenerable: python3 -m crossover
--export-height-gap docs/data/ensemble_height_gap.json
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

ABS_BINS = ((0.0, 3.0, "0-3 cm"), (3.0, 6.0, "3-6 cm"),
            (6.0, 10.0, "6-10 cm"), (10.0, 99.0, "10+ cm"))
# Brecha firmada = altura del favorito - no favorito (cm).
SIGNED_BINS = ((-99.0, -10.0, "favorito 10+ cm más bajo"),
               (-10.0, -7.0, "favorito 7-10 cm más bajo"),
               (-7.0, -4.0, "favorito 4-7 cm más bajo"),
               (-4.0, 0.0, "favorito 0-4 cm más bajo"),
               (0.0, 4.0, "favorito 0-4 cm más alto"),
               (4.0, 7.0, "favorito 4-7 cm más alto"),
               (7.0, 10.0, "favorito 7-10 cm más alto"),
               (10.0, 99.0, "favorito 10+ cm más alto"))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-height-gap (ver docstring).
REAL = {'absolute': [{'brier': 0.211678,
               'fav_win_rate': 0.655,
               'gap': 0.0188,
               'label': '0-3 cm',
               'mean_p_fav': 0.6362,
               'n': 1568,
               'period': 'validación 2018-2021'},
              {'brier': 0.219413,
               'fav_win_rate': 0.6433,
               'gap': 0.0086,
               'label': '3-6 cm',
               'mean_p_fav': 0.6347,
               'n': 2464,
               'period': 'validación 2018-2021'},
              {'brier': 0.216454,
               'fav_win_rate': 0.655,
               'gap': 0.0156,
               'label': '6-10 cm',
               'mean_p_fav': 0.6394,
               'n': 1319,
               'period': 'validación 2018-2021'},
              {'brier': 0.209938,
               'fav_win_rate': 0.6593,
               'gap': 0.0143,
               'label': '10+ cm',
               'mean_p_fav': 0.645,
               'n': 3091,
               'period': 'validación 2018-2021'},
              {'brier': 0.218678,
               'fav_win_rate': 0.6327,
               'gap': -0.0082,
               'label': '0-3 cm',
               'mean_p_fav': 0.6409,
               'n': 2352,
               'period': 'test 2022-2026'},
              {'brier': 0.21591,
               'fav_win_rate': 0.646,
               'gap': 0.0073,
               'label': '3-6 cm',
               'mean_p_fav': 0.6387,
               'n': 3240,
               'period': 'test 2022-2026'},
              {'brier': 0.211944,
               'fav_win_rate': 0.6561,
               'gap': 0.0132,
               'label': '6-10 cm',
               'mean_p_fav': 0.6429,
               'n': 1928,
               'period': 'test 2022-2026'},
              {'brier': 0.210389,
               'fav_win_rate': 0.6668,
               'gap': 0.0176,
               'label': '10+ cm',
               'mean_p_fav': 0.6492,
               'n': 3733,
               'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.202401,
               'fav_win_rate': 0.6893,
               'gap': 0.0344,
               'label': 'favorito 7+ cm más alto',
               'mean_p_fav': 0.6549,
               'n': 2543,
               'period': 'validación 2018-2021'},
              {'brier': 0.225881,
               'fav_win_rate': 0.6105,
               'gap': -0.0156,
               'label': 'favorito 7+ cm más bajo',
               'mean_p_fav': 0.6261,
               'n': 1733,
               'period': 'validación 2018-2021'},
              {'brier': 0.211678,
               'fav_win_rate': 0.655,
               'gap': 0.0188,
               'label': 'brecha menor de 3 cm',
               'mean_p_fav': 0.6362,
               'n': 1568,
               'period': 'validación 2018-2021'},
              {'brier': 0.205046,
               'fav_win_rate': 0.681,
               'gap': 0.0199,
               'label': 'favorito 7+ cm más alto',
               'mean_p_fav': 0.6611,
               'n': 3470,
               'period': 'test 2022-2026'},
              {'brier': 0.222677,
               'fav_win_rate': 0.6285,
               'gap': 0.0071,
               'label': 'favorito 7+ cm más bajo',
               'mean_p_fav': 0.6214,
               'n': 1949,
               'period': 'test 2022-2026'},
              {'brier': 0.218678,
               'fav_win_rate': 0.6327,
               'gap': -0.0082,
               'label': 'brecha menor de 3 cm',
               'mean_p_fav': 0.6409,
               'n': 2352,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'sample': 19695,
 'signed': [{'brier': 0.227767,
             'fav_win_rate': 0.6058,
             'gap': -0.0167,
             'label': 'favorito 10+ cm más bajo',
             'mean_p_fav': 0.6225,
             'n': 1205,
             'period': 'validación 2018-2021'},
            {'brier': 0.221577,
             'fav_win_rate': 0.6212,
             'gap': -0.013,
             'label': 'favorito 7-10 cm más bajo',
             'mean_p_fav': 0.6342,
             'n': 528,
             'period': 'validación 2018-2021'},
            {'brier': 0.222604,
             'fav_win_rate': 0.6448,
             'gap': 0.0195,
             'label': 'favorito 4-7 cm más bajo',
             'mean_p_fav': 0.6253,
             'n': 715,
             'period': 'validación 2018-2021'},
            {'brier': 0.224581,
             'fav_win_rate': 0.6358,
             'gap': 0.0103,
             'label': 'favorito 0-4 cm más bajo',
             'mean_p_fav': 0.6255,
             'n': 799,
             'period': 'validación 2018-2021'},
            {'brier': 0.210721,
             'fav_win_rate': 0.6546,
             'gap': 0.014,
             'label': 'favorito 0-4 cm más alto',
             'mean_p_fav': 0.6406,
             'n': 1824,
             'period': 'validación 2018-2021'},
            {'brier': 0.214799,
             'fav_win_rate': 0.6522,
             'gap': 0.0086,
             'label': 'favorito 4-7 cm más alto',
             'mean_p_fav': 0.6436,
             'n': 828,
             'period': 'validación 2018-2021'},
            {'brier': 0.213465,
             'fav_win_rate': 0.6773,
             'gap': 0.035,
             'label': 'favorito 7-10 cm más alto',
             'mean_p_fav': 0.6423,
             'n': 657,
             'period': 'validación 2018-2021'},
            {'brier': 0.198547,
             'fav_win_rate': 0.6935,
             'gap': 0.0342,
             'label': 'favorito 10+ cm más alto',
             'mean_p_fav': 0.6593,
             'n': 1886,
             'period': 'validación 2018-2021'},
            {'brier': 0.223147,
             'fav_win_rate': 0.6322,
             'gap': 0.014,
             'label': 'favorito 10+ cm más bajo',
             'mean_p_fav': 0.6182,
             'n': 1267,
             'period': 'test 2022-2026'},
            {'brier': 0.221805,
             'fav_win_rate': 0.6217,
             'gap': -0.0055,
             'label': 'favorito 7-10 cm más bajo',
             'mean_p_fav': 0.6272,
             'n': 682,
             'period': 'test 2022-2026'},
            {'brier': 0.215945,
             'fav_win_rate': 0.6474,
             'gap': 0.0133,
             'label': 'favorito 4-7 cm más bajo',
             'mean_p_fav': 0.6341,
             'n': 848,
             'period': 'test 2022-2026'},
            {'brier': 0.218336,
             'fav_win_rate': 0.634,
             'gap': -0.0048,
             'label': 'favorito 0-4 cm más bajo',
             'mean_p_fav': 0.6388,
             'n': 1101,
             'period': 'test 2022-2026'},
            {'brier': 0.217543,
             'fav_win_rate': 0.6377,
             'gap': -0.0026,
             'label': 'favorito 0-4 cm más alto',
             'mean_p_fav': 0.6403,
             'n': 2655,
             'period': 'test 2022-2026'},
            {'brier': 0.212438,
             'fav_win_rate': 0.6561,
             'gap': 0.0107,
             'label': 'favorito 4-7 cm más alto',
             'mean_p_fav': 0.6454,
             'n': 1230,
             'period': 'test 2022-2026'},
            {'brier': 0.20802,
             'fav_win_rate': 0.6723,
             'gap': 0.0211,
             'label': 'favorito 7-10 cm más alto',
             'mean_p_fav': 0.6512,
             'n': 1004,
             'period': 'test 2022-2026'},
            {'brier': 0.203835,
             'fav_win_rate': 0.6845,
             'gap': 0.0194,
             'label': 'favorito 10+ cm más alto',
             'mean_p_fav': 0.6651,
             'n': 2466,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, ht_g,
    ht_p) de la muestra comun con altura verificada."""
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
                fav_ht = wa if p >= 0.5 else la
                dog_ht = la if p >= 0.5 else wa
                recs.append((p, fav_ht - dog_ht,
                             abs(wa - la)))
        for lo, hi, label in SIGNED_BINS:
            # Lado bajo: magnitud (lo, hi] para que el
            # -7,0 exacto caiga en 7-10 y sume el titular.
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
                ("favorito 7+ cm más alto",
                 lambda d: d >= 7.0),
                ("favorito 7+ cm más bajo",
                 lambda d: d <= -7.0),
                ("brecha menor de 3 cm",
                 lambda d: abs(d) < 3.0)):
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


def analyze(index=6):
    """Tramo firmado real (0 favorito mucho mas bajo ...
    7 favorito mucho mas alto; 6 = 7-10 cm mas alto)."""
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
