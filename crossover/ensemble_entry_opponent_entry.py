"""Error del ensamble por tipo de entrada x entrada del
rival (ola 82), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
completo 4x4: entrada DEL FAVORITO (directo/Q/WC/LL) x
entrada DEL RIVAL, el no favorito (directo/Q/WC/LL),
campos reales winner_entry/loser_entry, sin proxy y sin
agrupar un resto. Distinto del tipo de entrada agrupado
de la ola 42 (6 celdas con resto de combinaciones, LL
sin separar) y de siembra x entrada del rival (ola 81).
La entrada NO es componente del ensamble: resume como
entro cada jugador al cuadro. Otros codigos (PR/SE/Alt
y demas) fuera de las celdas, declarado: 248 validacion
/ 366 test. Las 16 celdas tienen partidos en ambos
periodos, pero varias son chicas (minimo n=4): ruido
declarado, no titular.

Titular honesto: el qualifier favorito viene en forma y
el modelo no lo ve, y replica. Favorito Q contra rival
directo: +6,35 pp validacion (n=167) a +9,78 pp test
(n=226, Brier 0,238915). El espejo tambien replica:
favorito directo contra rival Q -2,10 pp (n=1.052) a
-3,02 pp (n=1.365). Favorito WC contra rival directo
replica negativo (-1,63 a -3,83 pp, n=134/193) y ambos
directos queda positivo y estable (+1,94 a +1,48 pp,
n=5.944/7.839). Lo que no replica: favorito directo
contra rival LL voltea (+3,76 pp n=233 a -0,40 pp
n=326) y las celdas chicas Q/WC/LL contra Q/WC/LL
saltan sin patron (favorito Q rival WC +17,19 pp test
con n=34; favorito LL rival WC -18,71 pp con n=13),
declarado como ruido. Confusores: entrada resume forma
reciente y tamano del torneo, celdas chicas sin
intervalos; diagnostico, no recalibracion validada ni
prueba causal de la entrada.

Regenerable: python3 -m crossover
--export-entry-opponent-entry
docs/data/ensemble_entry_opponent_entry.json
"""
import json

from .ensemble_format_gap import _metrics
from .ensemble_seed_gap_opponent_entry import _collect
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN
from .elo_mov import set_margin
from .rating_decay import DEFAULT_CACHE, _load

LABELS = tuple(f"favorito {fn}, rival {on}"
               for _fc, fn in ENTRY_BINS
               for _oc, on in ENTRY_BINS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'winner_entry/loser_entry de favorito y rival reales de la fuente, sin proxy; cruce completo 4x4 sin agrupar resto; otros codigos fuera de las celdas, declarado', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'favorito directo, rival directo', 'fav_entry': 'directo', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 5944, 'brier': 0.212174, 'fav_win_rate': 0.6578, 'mean_p_fav': 0.6384, 'gap': 0.0194}, {'label': 'favorito directo, rival Q', 'fav_entry': 'directo', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 1052, 'brier': 0.215266, 'fav_win_rate': 0.6445, 'mean_p_fav': 0.6655, 'gap': -0.021}, {'label': 'favorito directo, rival WC', 'fav_entry': 'directo', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 446, 'brier': 0.211157, 'fav_win_rate': 0.6682, 'mean_p_fav': 0.6631, 'gap': 0.0051}, {'label': 'favorito directo, rival LL', 'fav_entry': 'directo', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 233, 'brier': 0.203543, 'fav_win_rate': 0.7082, 'mean_p_fav': 0.6706, 'gap': 0.0376}, {'label': 'favorito Q, rival directo', 'fav_entry': 'Q', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 167, 'brier': 0.231247, 'fav_win_rate': 0.6228, 'mean_p_fav': 0.5593, 'gap': 0.0635}, {'label': 'favorito Q, rival Q', 'fav_entry': 'Q', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 58, 'brier': 0.23752, 'fav_win_rate': 0.5862, 'mean_p_fav': 0.5662, 'gap': 0.02}, {'label': 'favorito Q, rival WC', 'fav_entry': 'Q', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 26, 'brier': 0.228287, 'fav_win_rate': 0.5769, 'mean_p_fav': 0.5887, 'gap': -0.0118}, {'label': 'favorito Q, rival LL', 'fav_entry': 'Q', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 16, 'brier': 0.207663, 'fav_win_rate': 0.8125, 'mean_p_fav': 0.5658, 'gap': 0.2467}, {'label': 'favorito WC, rival directo', 'fav_entry': 'WC', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 134, 'brier': 0.239434, 'fav_win_rate': 0.5597, 'mean_p_fav': 0.576, 'gap': -0.0163}, {'label': 'favorito WC, rival Q', 'fav_entry': 'WC', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 35, 'brier': 0.232579, 'fav_win_rate': 0.6, 'mean_p_fav': 0.615, 'gap': -0.015}, {'label': 'favorito WC, rival WC', 'fav_entry': 'WC', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 13, 'brier': 0.251266, 'fav_win_rate': 0.4615, 'mean_p_fav': 0.5981, 'gap': -0.1366}, {'label': 'favorito WC, rival LL', 'fav_entry': 'WC', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 11, 'brier': 0.213078, 'fav_win_rate': 0.6364, 'mean_p_fav': 0.625, 'gap': 0.0114}, {'label': 'favorito LL, rival directo', 'fav_entry': 'LL', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 36, 'brier': 0.24515, 'fav_win_rate': 0.5556, 'mean_p_fav': 0.555, 'gap': 0.0006}, {'label': 'favorito LL, rival Q', 'fav_entry': 'LL', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 16, 'brier': 0.242982, 'fav_win_rate': 0.5625, 'mean_p_fav': 0.5492, 'gap': 0.0133}, {'label': 'favorito LL, rival WC', 'fav_entry': 'LL', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 6, 'brier': 0.240381, 'fav_win_rate': 0.5, 'mean_p_fav': 0.5626, 'gap': -0.0626}, {'label': 'favorito LL, rival LL', 'fav_entry': 'LL', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 4, 'brier': 0.22753, 'fav_win_rate': 0.75, 'mean_p_fav': 0.5451, 'gap': 0.2049}, {'label': 'favorito directo, rival directo', 'fav_entry': 'directo', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 7839, 'brier': 0.210528, 'fav_win_rate': 0.6576, 'mean_p_fav': 0.6428, 'gap': 0.0148}, {'label': 'favorito directo, rival Q', 'fav_entry': 'directo', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 1365, 'brier': 0.21785, 'fav_win_rate': 0.6425, 'mean_p_fav': 0.6727, 'gap': -0.0302}, {'label': 'favorito directo, rival WC', 'fav_entry': 'directo', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 642, 'brier': 0.209903, 'fav_win_rate': 0.6682, 'mean_p_fav': 0.6614, 'gap': 0.0068}, {'label': 'favorito directo, rival LL', 'fav_entry': 'directo', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 326, 'brier': 0.210938, 'fav_win_rate': 0.6748, 'mean_p_fav': 0.6788, 'gap': -0.004}, {'label': 'favorito Q, rival directo', 'fav_entry': 'Q', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 226, 'brier': 0.238915, 'fav_win_rate': 0.6504, 'mean_p_fav': 0.5526, 'gap': 0.0978}, {'label': 'favorito Q, rival Q', 'fav_entry': 'Q', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 58, 'brier': 0.245458, 'fav_win_rate': 0.569, 'mean_p_fav': 0.5799, 'gap': -0.0109}, {'label': 'favorito Q, rival WC', 'fav_entry': 'Q', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.2113, 'fav_win_rate': 0.7353, 'mean_p_fav': 0.5634, 'gap': 0.1719}, {'label': 'favorito Q, rival LL', 'fav_entry': 'Q', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 38, 'brier': 0.252504, 'fav_win_rate': 0.6316, 'mean_p_fav': 0.5663, 'gap': 0.0653}, {'label': 'favorito WC, rival directo', 'fav_entry': 'WC', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 193, 'brier': 0.244722, 'fav_win_rate': 0.5492, 'mean_p_fav': 0.5875, 'gap': -0.0383}, {'label': 'favorito WC, rival Q', 'fav_entry': 'WC', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 66, 'brier': 0.253907, 'fav_win_rate': 0.4848, 'mean_p_fav': 0.6279, 'gap': -0.1431}, {'label': 'favorito WC, rival WC', 'fav_entry': 'WC', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 25, 'brier': 0.225353, 'fav_win_rate': 0.68, 'mean_p_fav': 0.5822, 'gap': 0.0978}, {'label': 'favorito WC, rival LL', 'fav_entry': 'WC', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 17, 'brier': 0.24142, 'fav_win_rate': 0.5882, 'mean_p_fav': 0.5912, 'gap': -0.003}, {'label': 'favorito LL, rival directo', 'fav_entry': 'LL', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 57, 'brier': 0.244472, 'fav_win_rate': 0.5614, 'mean_p_fav': 0.5689, 'gap': -0.0075}, {'label': 'favorito LL, rival Q', 'fav_entry': 'LL', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 18, 'brier': 0.248202, 'fav_win_rate': 0.5556, 'mean_p_fav': 0.5948, 'gap': -0.0392}, {'label': 'favorito LL, rival WC', 'fav_entry': 'LL', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 13, 'brier': 0.236202, 'fav_win_rate': 0.3846, 'mean_p_fav': 0.5717, 'gap': -0.1871}, {'label': 'favorito LL, rival LL', 'fav_entry': 'LL', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 4, 'brier': 0.201109, 'fav_win_rate': 0.75, 'mean_p_fav': 0.5734, 'gap': 0.1766}], 'excluded_other': {'validación 2018-2021': 248, 'test 2022-2026': 366}, 'bins': [{'label': 'favorito Q, rival directo', 'fav_entry': 'Q', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 167, 'brier': 0.231247, 'fav_win_rate': 0.6228, 'mean_p_fav': 0.5593, 'gap': 0.0635}, {'label': 'favorito Q, rival Q', 'fav_entry': 'Q', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 58, 'brier': 0.23752, 'fav_win_rate': 0.5862, 'mean_p_fav': 0.5662, 'gap': 0.02}, {'label': 'favorito Q, rival WC', 'fav_entry': 'Q', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 26, 'brier': 0.228287, 'fav_win_rate': 0.5769, 'mean_p_fav': 0.5887, 'gap': -0.0118}, {'label': 'favorito Q, rival LL', 'fav_entry': 'Q', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 16, 'brier': 0.207663, 'fav_win_rate': 0.8125, 'mean_p_fav': 0.5658, 'gap': 0.2467}, {'label': 'favorito Q, rival directo', 'fav_entry': 'Q', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 226, 'brier': 0.238915, 'fav_win_rate': 0.6504, 'mean_p_fav': 0.5526, 'gap': 0.0978}, {'label': 'favorito Q, rival Q', 'fav_entry': 'Q', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 58, 'brier': 0.245458, 'fav_win_rate': 0.569, 'mean_p_fav': 0.5799, 'gap': -0.0109}, {'label': 'favorito Q, rival WC', 'fav_entry': 'Q', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.2113, 'fav_win_rate': 0.7353, 'mean_p_fav': 0.5634, 'gap': 0.1719}, {'label': 'favorito Q, rival LL', 'fav_entry': 'Q', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 38, 'brier': 0.252504, 'fav_win_rate': 0.6316, 'mean_p_fav': 0.5663, 'gap': 0.0653}], 'headline': [{'label': 'favorito directo, rival directo', 'fav_entry': 'directo', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 7839, 'brier': 0.210528, 'fav_win_rate': 0.6576, 'mean_p_fav': 0.6428, 'gap': 0.0148}, {'label': 'favorito directo, rival Q', 'fav_entry': 'directo', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 1365, 'brier': 0.21785, 'fav_win_rate': 0.6425, 'mean_p_fav': 0.6727, 'gap': -0.0302}, {'label': 'favorito directo, rival WC', 'fav_entry': 'directo', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 642, 'brier': 0.209903, 'fav_win_rate': 0.6682, 'mean_p_fav': 0.6614, 'gap': 0.0068}, {'label': 'favorito directo, rival LL', 'fav_entry': 'directo', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 326, 'brier': 0.210938, 'fav_win_rate': 0.6748, 'mean_p_fav': 0.6788, 'gap': -0.004}, {'label': 'favorito Q, rival directo', 'fav_entry': 'Q', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 226, 'brier': 0.238915, 'fav_win_rate': 0.6504, 'mean_p_fav': 0.5526, 'gap': 0.0978}, {'label': 'favorito Q, rival Q', 'fav_entry': 'Q', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 58, 'brier': 0.245458, 'fav_win_rate': 0.569, 'mean_p_fav': 0.5799, 'gap': -0.0109}, {'label': 'favorito Q, rival WC', 'fav_entry': 'Q', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 34, 'brier': 0.2113, 'fav_win_rate': 0.7353, 'mean_p_fav': 0.5634, 'gap': 0.1719}, {'label': 'favorito Q, rival LL', 'fav_entry': 'Q', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 38, 'brier': 0.252504, 'fav_win_rate': 0.6316, 'mean_p_fav': 0.5663, 'gap': 0.0653}, {'label': 'favorito WC, rival directo', 'fav_entry': 'WC', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 193, 'brier': 0.244722, 'fav_win_rate': 0.5492, 'mean_p_fav': 0.5875, 'gap': -0.0383}, {'label': 'favorito WC, rival Q', 'fav_entry': 'WC', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 66, 'brier': 0.253907, 'fav_win_rate': 0.4848, 'mean_p_fav': 0.6279, 'gap': -0.1431}, {'label': 'favorito WC, rival WC', 'fav_entry': 'WC', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 25, 'brier': 0.225353, 'fav_win_rate': 0.68, 'mean_p_fav': 0.5822, 'gap': 0.0978}, {'label': 'favorito WC, rival LL', 'fav_entry': 'WC', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 17, 'brier': 0.24142, 'fav_win_rate': 0.5882, 'mean_p_fav': 0.5912, 'gap': -0.003}, {'label': 'favorito LL, rival directo', 'fav_entry': 'LL', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 57, 'brier': 0.244472, 'fav_win_rate': 0.5614, 'mean_p_fav': 0.5689, 'gap': -0.0075}, {'label': 'favorito LL, rival Q', 'fav_entry': 'LL', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 18, 'brier': 0.248202, 'fav_win_rate': 0.5556, 'mean_p_fav': 0.5948, 'gap': -0.0392}, {'label': 'favorito LL, rival WC', 'fav_entry': 'LL', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 13, 'brier': 0.236202, 'fav_win_rate': 0.3846, 'mean_p_fav': 0.5717, 'gap': -0.1871}, {'label': 'favorito LL, rival LL', 'fav_entry': 'LL', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 4, 'brier': 0.201109, 'fav_win_rate': 0.75, 'mean_p_fav': 0.5734, 'gap': 0.1766}]}

_CODES = ("", "Q", "WC", "LL")


def _cell(label, fav_entry, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "fav_entry": fav_entry,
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
        for year, p, _ws, _ls, we, le in data:
            if year in years:
                fe, oe = (we, le) if p >= 0.5 else (le, we)
                recs.append((p, fe, oe))
        excluded[period] = sum(
            1 for _p, fe, oe in recs
            if fe not in _CODES or oe not in _CODES)
        for fcode, fname in ENTRY_BINS:
            for ocode, oname in ENTRY_BINS:
                ps = [p for p, fe, oe in recs
                      if fe == fcode and oe == ocode]
                if ps:
                    signed.append(_cell(
                        f"favorito {fname}, rival {oname}",
                        fname, oname, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["fav_entry"] == "Q"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "winner_entry/loser_entry de favorito y "
                 "rival reales de la fuente, sin proxy; "
                 "cruce completo 4x4 sin agrupar resto; "
                 "otros codigos fuera de las celdas, "
                 "declarado",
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


def analyze(index=4):
    """Celda real del cruce 4x4 (16 celdas con partidos;
    indice 4 = favorito Q, rival directo, el titular)."""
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
