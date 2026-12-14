"""Recalibración por fuerza del favorito (ola 26), REAL.

La ola 25 diagnosticó: el gran ensamble (pesos congelados
0,50/0,05/0,45) es tímido con los favoritos fuertes. Aquí
se prueba el arreglo más simple, fuera de muestra y sin
mirar el test para elegir: escalado de temperatura sobre
el logit, p' = sigmoid(a * logit(p)), con a elegido SOLO
en validación 2018-2021 minimizando log-loss en una
rejilla declarada a = 0,80..1,60 paso 0,01. a>1 afila
(más confianza arriba y abajo, simétrico: p y 1-p se
transforman en espejo, sin intercepto que rompa la
simetría del modelo). El a elegido se congela y se
confirma en test 2022-2026.

Titular: validación elige a=1,15. En test (n=11.287) el
Brier baja 0,21385 -> 0,21366, el log-loss 0,61532 ->
0,61467 y el ECE por tramos 1,54 -> 1,18 pp; la
exactitud no cambia (la transformación es monótona y
conserva el signo: recalibrar no reordena partidos). El
tramo 80-90 % recalibrado predice 84,3 % y gana 85,5 %
(brecha +1,2 pp contra +4,8 pp sin recalibrar), pero ojo:
los tramos tras recalibrar contienen OTROS partidos
(n=1.171 contra 830), declarado. La ganancia es chica
porque el defecto era chico: la mayor parte del Brier es
incertidumbre irreducible del partido, no timidez.
Límites: un solo parámetro global (no por superficie ni
nivel), sin intervalos, y a se eligió por log-loss; por
Brier validación elegiría 1,13, casi lo mismo. Caché ATP
hermana, Sackmann CC BY-NC-SA 4.0, corte 2026-05-25,
31.860 partidos. Regenerable:
python3 -m crossover --export-recalibration docs/data/ensemble_recalibration.json
"""
import json
import math

from .ensemble_errors import PERIODS, _collect_entries, bin_rows
from .elo_mov import set_margin
from .rating_decay import DEFAULT_CACHE, _load

A_GRID = tuple(round(0.80 + 0.01 * i, 2) for i in range(81))
LADDER_A = (0.95, 1.00, 1.05, 1.10, 1.15, 1.20)
MAP_P = (0.525, 0.65, 0.8409, 0.9246)

# Tabla real derivada de la caché hermana; regenerable con
# python3 -m crossover --export-recalibration (ver docstring).
REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, vía espejo '
           'Aneeshers/tennis-sackmann-archive (caché repo hermano)',
 'license': 'CC BY-NC-SA 4.0',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45},
 'matches': 31860,
 'cutoff': '2026-05-25',
 'missing_rank': {'val': 20, 'test': 18},
 'missing_serve_stats': 1424,
 'chosen_a': 1.15,
 'grid': {'lo': 0.8,
          'hi': 1.6,
          'step': 0.01,
          'criterion': 'log-loss en validación 2018-2021'},
 'periods': {'test 2022-2026': {'n': 11287,
                                'before': {'brier': 0.21385,
                                           'log_loss': 0.61532,
                                           'accuracy': 0.6522,
                                           'ece_bins': 0.01535},
                                'after': {'brier': 0.21366,
                                          'log_loss': 0.61467,
                                          'accuracy': 0.6522,
                                          'ece_bins': 0.01182},
                                'bins_before': [{'period': 'test '
                                                           '2022-2026',
                                                 'bin': '50–55 %',
                                                 'lo': 0.5,
                                                 'hi': 0.55,
                                                 'n': 2419,
                                                 'share': 0.2143,
                                                 'mean_p_fav': 0.525,
                                                 'fav_win_rate': 0.5097,
                                                 'gap': -0.0153,
                                                 'brier': 0.24996,
                                                 'error_share': 0.2505},
                                                {'period': 'test '
                                                           '2022-2026',
                                                 'bin': '55–60 %',
                                                 'lo': 0.55,
                                                 'hi': 0.6,
                                                 'n': 2182,
                                                 'share': 0.1933,
                                                 'mean_p_fav': 0.5749,
                                                 'fav_win_rate': 0.5807,
                                                 'gap': 0.0057,
                                                 'brier': 0.24293,
                                                 'error_share': 0.2196},
                                                {'period': 'test '
                                                           '2022-2026',
                                                 'bin': '60–70 %',
                                                 'lo': 0.6,
                                                 'hi': 0.7,
                                                 'n': 3572,
                                                 'share': 0.3165,
                                                 'mean_p_fav': 0.6473,
                                                 'fav_win_rate': 0.6604,
                                                 'gap': 0.0131,
                                                 'brier': 0.22377,
                                                 'error_share': 0.3312},
                                                {'period': 'test '
                                                           '2022-2026',
                                                 'bin': '70–80 %',
                                                 'lo': 0.7,
                                                 'hi': 0.8,
                                                 'n': 2132,
                                                 'share': 0.1889,
                                                 'mean_p_fav': 0.7441,
                                                 'fav_win_rate': 0.7603,
                                                 'gap': 0.0162,
                                                 'brier': 0.18156,
                                                 'error_share': 0.1604},
                                                {'period': 'test '
                                                           '2022-2026',
                                                 'bin': '80–90 %',
                                                 'lo': 0.8,
                                                 'hi': 0.9,
                                                 'n': 830,
                                                 'share': 0.0735,
                                                 'mean_p_fav': 0.8409,
                                                 'fav_win_rate': 0.8892,
                                                 'gap': 0.0482,
                                                 'brier': 0.10138,
                                                 'error_share': 0.0349},
                                                {'period': 'test '
                                                           '2022-2026',
                                                 'bin': '90+ %',
                                                 'lo': 0.9,
                                                 'hi': 1.0,
                                                 'n': 152,
                                                 'share': 0.0135,
                                                 'mean_p_fav': 0.9246,
                                                 'fav_win_rate': 0.9408,
                                                 'gap': 0.0162,
                                                 'brier': 0.05554,
                                                 'error_share': 0.0035}],
                                'bins_after': [{'period': 'test '
                                                          '2022-2026',
                                                'bin': '50–55 %',
                                                'lo': 0.5,
                                                'hi': 0.55,
                                                'n': 2117,
                                                'share': 0.1876,
                                                'mean_p_fav': 0.5252,
                                                'fav_win_rate': 0.5064,
                                                'gap': -0.0188,
                                                'brier': 0.25021,
                                                'error_share': 0.2196},
                                               {'period': 'test '
                                                          '2022-2026',
                                                'bin': '55–60 %',
                                                'lo': 0.55,
                                                'hi': 0.6,
                                                'n': 1927,
                                                'share': 0.1707,
                                                'mean_p_fav': 0.5747,
                                                'fav_win_rate': 0.5636,
                                                'gap': -0.0111,
                                                'brier': 0.24566,
                                                'error_share': 0.1963},
                                               {'period': 'test '
                                                          '2022-2026',
                                                'bin': '60–70 %',
                                                'lo': 0.6,
                                                'hi': 0.7,
                                                'n': 3388,
                                                'share': 0.3002,
                                                'mean_p_fav': 0.6478,
                                                'fav_win_rate': 0.6491,
                                                'gap': 0.0013,
                                                'brier': 0.2267,
                                                'error_share': 0.3185},
                                               {'period': 'test '
                                                          '2022-2026',
                                                'bin': '70–80 %',
                                                'lo': 0.7,
                                                'hi': 0.8,
                                                'n': 2386,
                                                'share': 0.2114,
                                                'mean_p_fav': 0.7458,
                                                'fav_win_rate': 0.7251,
                                                'gap': -0.0208,
                                                'brier': 0.1985,
                                                'error_share': 0.1964},
                                               {'period': 'test '
                                                          '2022-2026',
                                                'bin': '80–90 %',
                                                'lo': 0.8,
                                                'hi': 0.9,
                                                'n': 1171,
                                                'share': 0.1037,
                                                'mean_p_fav': 0.8427,
                                                'fav_win_rate': 0.8548,
                                                'gap': 0.0121,
                                                'brier': 0.12308,
                                                'error_share': 0.0598},
                                               {'period': 'test '
                                                          '2022-2026',
                                                'bin': '90+ %',
                                                'lo': 0.9,
                                                'hi': 1.0,
                                                'n': 298,
                                                'share': 0.0264,
                                                'mean_p_fav': 0.9295,
                                                'fav_win_rate': 0.9161,
                                                'gap': -0.0134,
                                                'brier': 0.07624,
                                                'error_share': 0.0094}]},
             'validación 2018-2021': {'n': 8445,
                                      'before': {'brier': 0.21402,
                                                 'log_loss': 0.61513,
                                                 'accuracy': 0.6533,
                                                 'ece_bins': 0.01495},
                                      'after': {'brier': 0.21375,
                                                'log_loss': 0.6141,
                                                'accuracy': 0.6533,
                                                'ece_bins': 0.00803},
                                      'bins_before': [{'period': 'validación '
                                                                 '2018-2021',
                                                       'bin': '50–55 %',
                                                       'lo': 0.5,
                                                       'hi': 0.55,
                                                       'n': 1918,
                                                       'share': 0.2271,
                                                       'mean_p_fav': 0.525,
                                                       'fav_win_rate': 0.5224,
                                                       'gap': -0.0026,
                                                       'brier': 0.24928,
                                                       'error_share': 0.2645},
                                                      {'period': 'validación '
                                                                 '2018-2021',
                                                       'bin': '55–60 %',
                                                       'lo': 0.55,
                                                       'hi': 0.6,
                                                       'n': 1715,
                                                       'share': 0.2031,
                                                       'mean_p_fav': 0.5748,
                                                       'fav_win_rate': 0.5866,
                                                       'gap': 0.0118,
                                                       'brier': 0.24254,
                                                       'error_share': 0.2301},
                                                      {'period': 'validación '
                                                                 '2018-2021',
                                                       'bin': '60–70 %',
                                                       'lo': 0.6,
                                                       'hi': 0.7,
                                                       'n': 2577,
                                                       'share': 0.3052,
                                                       'mean_p_fav': 0.6457,
                                                       'fav_win_rate': 0.6616,
                                                       'gap': 0.0159,
                                                       'brier': 0.22374,
                                                       'error_share': 0.319},
                                                      {'period': 'validación '
                                                                 '2018-2021',
                                                       'bin': '70–80 %',
                                                       'lo': 0.7,
                                                       'hi': 0.8,
                                                       'n': 1501,
                                                       'share': 0.1777,
                                                       'mean_p_fav': 0.744,
                                                       'fav_win_rate': 0.7588,
                                                       'gap': 0.0148,
                                                       'brier': 0.18224,
                                                       'error_share': 0.1513},
                                                      {'period': 'validación '
                                                                 '2018-2021',
                                                       'bin': '80–90 %',
                                                       'lo': 0.8,
                                                       'hi': 0.9,
                                                       'n': 608,
                                                       'share': 0.072,
                                                       'mean_p_fav': 0.8407,
                                                       'fav_win_rate': 0.8947,
                                                       'gap': 0.0541,
                                                       'brier': 0.09568,
                                                       'error_share': 0.0322},
                                                      {'period': 'validación '
                                                                 '2018-2021',
                                                       'bin': '90+ %',
                                                       'lo': 0.9,
                                                       'hi': 1.0,
                                                       'n': 126,
                                                       'share': 0.0149,
                                                       'mean_p_fav': 0.9213,
                                                       'fav_win_rate': 0.9603,
                                                       'gap': 0.039,
                                                       'brier': 0.0396,
                                                       'error_share': 0.0028}],
                                      'bins_after': [{'period': 'validación '
                                                                '2018-2021',
                                                      'bin': '50–55 %',
                                                      'lo': 0.5,
                                                      'hi': 0.55,
                                                      'n': 1677,
                                                      'share': 0.1986,
                                                      'mean_p_fav': 0.5251,
                                                      'fav_win_rate': 0.5206,
                                                      'gap': -0.0046,
                                                      'brier': 0.24933,
                                                      'error_share': 0.2316},
                                                     {'period': 'validación '
                                                                '2018-2021',
                                                      'bin': '55–60 %',
                                                      'lo': 0.55,
                                                      'hi': 0.6,
                                                      'n': 1542,
                                                      'share': 0.1826,
                                                      'mean_p_fav': 0.5751,
                                                      'fav_win_rate': 0.5824,
                                                      'gap': 0.0073,
                                                      'brier': 0.2425,
                                                      'error_share': 0.2072},
                                                     {'period': 'validación '
                                                                '2018-2021',
                                                      'bin': '60–70 %',
                                                      'lo': 0.6,
                                                      'hi': 0.7,
                                                      'n': 2507,
                                                      'share': 0.2969,
                                                      'mean_p_fav': 0.6469,
                                                      'fav_win_rate': 0.643,
                                                      'gap': -0.0039,
                                                      'brier': 0.22833,
                                                      'error_share': 0.3171},
                                                     {'period': 'validación '
                                                                '2018-2021',
                                                      'bin': '70–80 %',
                                                      'lo': 0.7,
                                                      'hi': 0.8,
                                                      'n': 1640,
                                                      'share': 0.1942,
                                                      'mean_p_fav': 0.7466,
                                                      'fav_win_rate': 0.7287,
                                                      'gap': -0.018,
                                                      'brier': 0.19662,
                                                      'error_share': 0.1786},
                                                     {'period': 'validación '
                                                                '2018-2021',
                                                      'bin': '80–90 %',
                                                      'lo': 0.8,
                                                      'hi': 0.9,
                                                      'n': 850,
                                                      'share': 0.1007,
                                                      'mean_p_fav': 0.8429,
                                                      'fav_win_rate': 0.8447,
                                                      'gap': 0.0018,
                                                      'brier': 0.1295,
                                                      'error_share': 0.061},
                                                     {'period': 'validación '
                                                                '2018-2021',
                                                      'bin': '90+ %',
                                                      'lo': 0.9,
                                                      'hi': 1.0,
                                                      'n': 229,
                                                      'share': 0.0271,
                                                      'mean_p_fav': 0.9299,
                                                      'fav_win_rate': 0.9651,
                                                      'gap': 0.0351,
                                                      'brier': 0.03544,
                                                      'error_share': 0.0045}]}},
 'ladder': [{'a': 0.95,
             'val_log_loss': 0.61598,
             'val_brier': 0.21429,
             'test_log_loss': 0.61606,
             'test_brier': 0.21411},
            {'a': 1.0,
             'val_log_loss': 0.61513,
             'val_brier': 0.21402,
             'test_log_loss': 0.61532,
             'test_brier': 0.21385},
            {'a': 1.05,
             'val_log_loss': 0.61454,
             'val_brier': 0.21384,
             'test_log_loss': 0.61485,
             'test_brier': 0.21369},
            {'a': 1.1,
             'val_log_loss': 0.6142,
             'val_brier': 0.21375,
             'test_log_loss': 0.61464,
             'test_brier': 0.21363},
            {'a': 1.15,
             'val_log_loss': 0.6141,
             'val_brier': 0.21375,
             'test_log_loss': 0.61467,
             'test_brier': 0.21366},
            {'a': 1.2,
             'val_log_loss': 0.61423,
             'val_brier': 0.21383,
             'test_log_loss': 0.61494,
             'test_brier': 0.21377}],
 'mapping': [{'p': 0.525, 'p_recalibrated': 0.5287},
             {'p': 0.65, 'p_recalibrated': 0.6708},
             {'p': 0.8409, 'p_recalibrated': 0.8715},
             {'p': 0.9246, 'p_recalibrated': 0.947}]}


def recalibrate(p, a):
    """p' = sigmoid(a*logit(p)); a=1 identidad, a>1 afila."""
    if not 0.0 < p < 1.0 or a <= 0.0:
        raise ValueError("p en (0,1) y a positivo")
    return 1.0 / (1.0 + math.exp(-a * math.log(p / (1.0 - p))))


def _metrics(entries, a):
    ps = [recalibrate(e["p"], a) for e in entries]
    n = len(ps)
    return {
        "brier": round(sum((p - 1.0) ** 2 for p in ps) / n, 5),
        "log_loss": round(
            -sum(math.log(max(p, 1e-15)) for p in ps) / n, 5),
        "accuracy": round(
            sum(1 for p in ps if p > 0.5) / n, 4),
    }


def _bins(entries, a, label):
    moved = [dict(e, p=recalibrate(e["p"], a)) for e in entries]
    rows = bin_rows(moved, label)
    ece = sum(r["share"] * abs(r["gap"]) for r in rows)
    return rows, round(ece, 5)


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, missing_rank, missing_serve = _collect_entries(rows)
    # Elección SOLO en validación, por log-loss, rejilla fija.
    def raw_log_loss(entries, a):
        return -sum(math.log(max(recalibrate(e["p"], a), 1e-15))
                    for e in entries) / len(entries)
    scored = [(a, raw_log_loss(data["val"], a)) for a in A_GRID]
    chosen_a = min(scored, key=lambda t: t[1])[0]
    periods = {}
    for key, label in (("test", PERIODS[0]), ("val", PERIODS[1])):
        entries = data[key]
        before = _metrics(entries, 1.0)
        after = _metrics(entries, chosen_a)
        bins_before, ece_before = _bins(entries, 1.0, label)
        bins_after, ece_after = _bins(entries, chosen_a, label)
        before["ece_bins"] = ece_before
        after["ece_bins"] = ece_after
        periods[label] = {
            "n": len(entries), "before": before, "after": after,
            "bins_before": bins_before, "bins_after": bins_after,
        }
    ladder = []
    for a in LADDER_A:
        ladder.append({
            "a": a,
            "val_log_loss": _metrics(data["val"], a)["log_loss"],
            "val_brier": _metrics(data["val"], a)["brier"],
            "test_log_loss": _metrics(data["test"], a)["log_loss"],
            "test_brier": _metrics(data["test"], a)["brier"],
        })
    return {
        "matches": len(rows),
        "cutoff": max(r["tourney_date"] for r in rows),
        "missing_rank": missing_rank,
        "missing_serve_stats": missing_serve,
        "chosen_a": chosen_a,
        "grid": {"lo": A_GRID[0], "hi": A_GRID[-1], "step": 0.01,
                 "criterion": "log-loss en validación 2018-2021"},
        "periods": periods, "ladder": ladder,
        "mapping": [{"p": p,
                     "p_recalibrated": round(
                         recalibrate(p, chosen_a), 4)}
                    for p in MAP_P],
    }


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, vía "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(caché repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "weights": {"elo": 0.5, "rank": 0.05,
                    "serve_return": 0.45},
        "matches": data["matches"],
        "cutoff": f"{data['cutoff'][:4]}-{data['cutoff'][4:6]}"
                  f"-{data['cutoff'][6:]}",
        "missing_rank": data["missing_rank"],
        "missing_serve_stats": data["missing_serve_stats"],
        "chosen_a": data["chosen_a"], "grid": data["grid"],
        "periods": data["periods"], "ladder": data["ladder"],
        "mapping": data["mapping"]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(index=0):
    """Vista real por periodo (defecto: test 2022-2026)."""
    if not 0 <= index < len(PERIODS):
        raise ValueError("periodo fuera de la tabla")
    if not REAL:
        raise ValueError("tabla real sin cargar")
    period = PERIODS[index]
    block = REAL["periods"][period]
    strong_before = [r for r in block["bins_before"]
                     if r["bin"] == "80–90 %"][0]
    strong_after = [r for r in block["bins_after"]
                    if r["bin"] == "80–90 %"][0]
    return {"index": index, "period": period,
            "chosen_a": REAL["chosen_a"], "n": block["n"],
            "before": block["before"], "after": block["after"],
            "bins_before": block["bins_before"],
            "bins_after": block["bins_after"],
            "strong_before": strong_before,
            "strong_after": strong_after,
            "ladder": REAL["ladder"], "mapping": REAL["mapping"],
            "weights": REAL["weights"]}
