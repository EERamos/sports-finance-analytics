"""Error del ensamble por formato x entrada (ola 51), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Cruce completo
best_of (Bo3/Bo5) x tipo de entrada DEL FAVORITO (directo
= campo vacio, Q = qualifier, WC = wildcard, LL = lucky
loser), ambos campos reales de la fuente, sin proxy.
Distinto de tipo de entrada solo (ola 42, favorito y rival)
y de formato x ronda (ola 50): aqui se pregunta si el
efecto qualifier/wildcard sobrevive al formato, y si el LL, que en la ola 42 vivia agrupado en "otro", se parece al
Q (tambien jugo la previa) o no. Muestra comun 2018-2026
con ranking y >=10 partidos previos: 19.732. Favoritos con
otro codigo (PR/SE/Alt/...: 73 en validacion, 164 en test,
todos Bo3) quedan fuera de las ocho celdas, declarado.

Titular honesto: el qualifier viene en forma en AMBOS
formatos y el wildcard no. Favorito Q: brecha test
+7,78 pp en Bo3 (n=330, Brier 0,238865) y +11,93 pp en
Bo5 (n=33, celda chica declarada); validacion +6,10 pp
(n=243) y +6,35 pp (n=32): replica en signo en las cuatro
celdas Q. Favorito WC: -5,31 pp en Bo3 test (n=279) y
-2,92 pp en validacion (n=190); en Bo5 las celdas son
minusculas (n=24 test +0,76 pp, n=10 validacion +9,51 pp)
y no se lee nada de ellas. Favorito LL: Bo3 casi plano
(-0,17 pp test n=82, -1,12 pp validacion n=53), perder
la previa no deja la forma que deja ganarla, y Bo5
inestable (-25,58 pp test n=13 contra +9,59 pp validacion
n=11): ruido de celda chica, declarado, sin titular.
Favorito directo: Bo3 plano (-0,29 pp test) y Bo5
+5,64 pp (n=1.972), la timidez de formato de siempre.
Confusores declarados: Bo5 vive casi todo en Grand Slam,
Q/WC/LL en Bo5 son celdas chicas sin intervalos por celda;
es diagnostico, no una recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-entry
docs/data/ensemble_bestof_entry.json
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

ENTRY_BINS = (("", "directo"), ("Q", "Q"), ("WC", "WC"),
              ("LL", "LL"))
LABELS = tuple(f"Bo{fmt} {name}" for fmt in (3, 5)
               for _, name in ENTRY_BINS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-entry.
REAL = {'bins': [{'brier': 0.182405,
           'entry': 'directo',
           'fav_win_rate': 0.7287,
           'format': 5,
           'gap': 0.056,
           'label': 'Bo5 directo',
           'mean_p_fav': 0.6727,
           'n': 1681,
           'period': 'validación 2018-2021'},
          {'brier': 0.220787,
           'entry': 'Q',
           'fav_win_rate': 0.625,
           'format': 5,
           'gap': 0.0635,
           'label': 'Bo5 Q',
           'mean_p_fav': 0.5615,
           'n': 32,
           'period': 'validación 2018-2021'},
          {'brier': 0.254147,
           'entry': 'WC',
           'fav_win_rate': 0.7,
           'format': 5,
           'gap': 0.0951,
           'label': 'Bo5 WC',
           'mean_p_fav': 0.6049,
           'n': 10,
           'period': 'validación 2018-2021'},
          {'brier': 0.235129,
           'entry': 'LL',
           'fav_win_rate': 0.6364,
           'format': 5,
           'gap': 0.0959,
           'label': 'Bo5 LL',
           'mean_p_fav': 0.5405,
           'n': 11,
           'period': 'validación 2018-2021'},
          {'brier': 0.181999,
           'entry': 'directo',
           'fav_win_rate': 0.7272,
           'format': 5,
           'gap': 0.0564,
           'label': 'Bo5 directo',
           'mean_p_fav': 0.6708,
           'n': 1972,
           'period': 'test 2022-2026'},
          {'brier': 0.237172,
           'entry': 'Q',
           'fav_win_rate': 0.6667,
           'format': 5,
           'gap': 0.1193,
           'label': 'Bo5 Q',
           'mean_p_fav': 0.5474,
           'n': 33,
           'period': 'test 2022-2026'},
          {'brier': 0.247817,
           'entry': 'WC',
           'fav_win_rate': 0.5833,
           'format': 5,
           'gap': 0.0076,
           'label': 'Bo5 WC',
           'mean_p_fav': 0.5757,
           'n': 24,
           'period': 'test 2022-2026'},
          {'brier': 0.256654,
           'entry': 'LL',
           'fav_win_rate': 0.3077,
           'format': 5,
           'gap': -0.2558,
           'label': 'Bo5 LL',
           'mean_p_fav': 0.5635,
           'n': 13,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 164,
                    'validación 2018-2021': 73},
 'headline': [{'brier': 0.218513,
               'entry': 'directo',
               'fav_win_rate': 0.6408,
               'format': 3,
               'gap': -0.0029,
               'label': 'Bo3 directo',
               'mean_p_fav': 0.6437,
               'n': 8390,
               'period': 'test 2022-2026'},
              {'brier': 0.238865,
               'entry': 'Q',
               'fav_win_rate': 0.6394,
               'format': 3,
               'gap': 0.0778,
               'label': 'Bo3 Q',
               'mean_p_fav': 0.5616,
               'n': 330,
               'period': 'test 2022-2026'},
              {'brier': 0.244302,
               'entry': 'WC',
               'fav_win_rate': 0.5448,
               'format': 3,
               'gap': -0.0531,
               'label': 'Bo3 WC',
               'mean_p_fav': 0.5979,
               'n': 279,
               'period': 'test 2022-2026'},
              {'brier': 0.239633,
               'entry': 'LL',
               'fav_win_rate': 0.5732,
               'format': 3,
               'gap': -0.0017,
               'label': 'Bo3 LL',
               'mean_p_fav': 0.5749,
               'n': 82,
               'period': 'test 2022-2026'},
              {'brier': 0.181999,
               'entry': 'directo',
               'fav_win_rate': 0.7272,
               'format': 5,
               'gap': 0.0564,
               'label': 'Bo5 directo',
               'mean_p_fav': 0.6708,
               'n': 1972,
               'period': 'test 2022-2026'},
              {'brier': 0.237172,
               'entry': 'Q',
               'fav_win_rate': 0.6667,
               'format': 5,
               'gap': 0.1193,
               'label': 'Bo5 Q',
               'mean_p_fav': 0.5474,
               'n': 33,
               'period': 'test 2022-2026'},
              {'brier': 0.247817,
               'entry': 'WC',
               'fav_win_rate': 0.5833,
               'format': 5,
               'gap': 0.0076,
               'label': 'Bo5 WC',
               'mean_p_fav': 0.5757,
               'n': 24,
               'period': 'test 2022-2026'},
              {'brier': 0.256654,
               'entry': 'LL',
               'fav_win_rate': 0.3077,
               'format': 5,
               'gap': -0.2558,
               'label': 'Bo5 LL',
               'mean_p_fav': 0.5635,
               'n': 13,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y winner_entry/loser_entry del favorito '
          'reales de la fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.220685,
             'entry': 'directo',
             'fav_win_rate': 0.6378,
             'format': 3,
             'gap': 0.0011,
             'label': 'Bo3 directo',
             'mean_p_fav': 0.6367,
             'n': 6152,
             'period': 'validación 2018-2021'},
            {'brier': 0.231496,
             'entry': 'Q',
             'fav_win_rate': 0.6255,
             'format': 3,
             'gap': 0.061,
             'label': 'Bo3 Q',
             'mean_p_fav': 0.5645,
             'n': 243,
             'period': 'validación 2018-2021'},
            {'brier': 0.237035,
             'entry': 'WC',
             'fav_win_rate': 0.5579,
             'format': 3,
             'gap': -0.0292,
             'label': 'Bo3 WC',
             'mean_p_fav': 0.5871,
             'n': 190,
             'period': 'validación 2018-2021'},
            {'brier': 0.244972,
             'entry': 'LL',
             'fav_win_rate': 0.5472,
             'format': 3,
             'gap': -0.0112,
             'label': 'Bo3 LL',
             'mean_p_fav': 0.5584,
             'n': 53,
             'period': 'validación 2018-2021'},
            {'brier': 0.182405,
             'entry': 'directo',
             'fav_win_rate': 0.7287,
             'format': 5,
             'gap': 0.056,
             'label': 'Bo5 directo',
             'mean_p_fav': 0.6727,
             'n': 1681,
             'period': 'validación 2018-2021'},
            {'brier': 0.220787,
             'entry': 'Q',
             'fav_win_rate': 0.625,
             'format': 5,
             'gap': 0.0635,
             'label': 'Bo5 Q',
             'mean_p_fav': 0.5615,
             'n': 32,
             'period': 'validación 2018-2021'},
            {'brier': 0.254147,
             'entry': 'WC',
             'fav_win_rate': 0.7,
             'format': 5,
             'gap': 0.0951,
             'label': 'Bo5 WC',
             'mean_p_fav': 0.6049,
             'n': 10,
             'period': 'validación 2018-2021'},
            {'brier': 0.235129,
             'entry': 'LL',
             'fav_win_rate': 0.6364,
             'format': 5,
             'gap': 0.0959,
             'label': 'Bo5 LL',
             'mean_p_fav': 0.5405,
             'n': 11,
             'period': 'validación 2018-2021'},
            {'brier': 0.218513,
             'entry': 'directo',
             'fav_win_rate': 0.6408,
             'format': 3,
             'gap': -0.0029,
             'label': 'Bo3 directo',
             'mean_p_fav': 0.6437,
             'n': 8390,
             'period': 'test 2022-2026'},
            {'brier': 0.238865,
             'entry': 'Q',
             'fav_win_rate': 0.6394,
             'format': 3,
             'gap': 0.0778,
             'label': 'Bo3 Q',
             'mean_p_fav': 0.5616,
             'n': 330,
             'period': 'test 2022-2026'},
            {'brier': 0.244302,
             'entry': 'WC',
             'fav_win_rate': 0.5448,
             'format': 3,
             'gap': -0.0531,
             'label': 'Bo3 WC',
             'mean_p_fav': 0.5979,
             'n': 279,
             'period': 'test 2022-2026'},
            {'brier': 0.239633,
             'entry': 'LL',
             'fav_win_rate': 0.5732,
             'format': 3,
             'gap': -0.0017,
             'label': 'Bo3 LL',
             'mean_p_fav': 0.5749,
             'n': 82,
             'period': 'test 2022-2026'},
            {'brier': 0.181999,
             'entry': 'directo',
             'fav_win_rate': 0.7272,
             'format': 5,
             'gap': 0.0564,
             'label': 'Bo5 directo',
             'mean_p_fav': 0.6708,
             'n': 1972,
             'period': 'test 2022-2026'},
            {'brier': 0.237172,
             'entry': 'Q',
             'fav_win_rate': 0.6667,
             'format': 5,
             'gap': 0.1193,
             'label': 'Bo5 Q',
             'mean_p_fav': 0.5474,
             'n': 33,
             'period': 'test 2022-2026'},
            {'brier': 0.247817,
             'entry': 'WC',
             'fav_win_rate': 0.5833,
             'format': 5,
             'gap': 0.0076,
             'label': 'Bo5 WC',
             'mean_p_fav': 0.5757,
             'n': 24,
             'period': 'test 2022-2026'},
            {'brier': 0.256654,
             'entry': 'LL',
             'fav_win_rate': 0.3077,
             'format': 5,
             'gap': -0.2558,
             'label': 'Bo5 LL',
             'mean_p_fav': 0.5635,
             'n': 13,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, best_of,
    entrada_g, entrada_p) de la muestra comun con ranking."""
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


def _cell(label, fmt, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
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
        for year, p, bo, we, le in data:
            if year in years:
                fe = we if p >= 0.5 else le
                recs.append((p, bo, fe))
        excluded[period] = sum(
            1 for p, bo, fe in recs
            if fe not in ("", "Q", "WC", "LL"))
        for fmt in (3, 5):
            for code, name in ENTRY_BINS:
                ps = [p for p, bo, fe in recs
                      if bo == fmt and fe == code]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {name}", fmt, name,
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
        "proxy": "best_of y winner_entry/loser_entry del "
                 "favorito reales de la fuente; sin proxy",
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


def analyze(index=5):
    """Celda real (0-3 Bo3, 4-7 Bo5; directo/Q/WC/LL)."""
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
