"""Error del ensamble por mes de transicion de superficie
(ola 48), real, proxy declarado.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. PROXY
DECLARADO: no hay campo de "transicion" en la fuente; se
declara mes de transicion al mes de INICIO del torneo
(tourney_date) en que el calendario cambia de superficie
dominante: abril (dura->arcilla), junio (arcilla->cesped)
y julio (salida del cesped, mes mixto dura/arcilla/cesped
en la cache). El resto de meses es "estable" en este
proxy grueso. Un torneo que cruza de mes atribuye todo al
mes de inicio, y dentro de julio conviven superficies:
es diagnostico de calendario, no prueba causal de la
transicion ni variable del ensamble. Distinto de
mes/temporada (ola 47, trimestre) e indoor proxy
(ola 46). Muestra comun 2018-2026 con ranking y >=10
partidos previos: 19.732.
Titular honesto: la brecha de transicion VOLTEA entre
periodos. Validacion: transicion +0,34 pp (n=2.168,
Brier 0,222730) contra estable +1,74 pp (n=6.277).
Test: transicion +1,56 pp (n=3.099, Brier 0,215577)
contra estable +0,63 pp (n=8.188). El Brier de
transicion es peor en ambos periodos, pero la brecha
no replica el signo relativo: en test la empuja junio
a cesped (+3,13 pp), mientras abril a arcilla es chico
(-0,56/+0,57 pp) y julio mixto voltea (-0,53/+1,47 pp).
Regenerable: python3 -m crossover
--export-surface-transition
docs/data/ensemble_surface_transition.json
"""
import json

from .ensemble_format_gap import _metrics
from .ensemble_month_season import _collect
from .ensemble_weights_by_year import FROZEN
from .elo_mov import set_margin
from .rating_decay import DEFAULT_CACHE, _load

LABELS = ("abr a arcilla", "jun a césped", "jul mixto",
          "estable")
TRANSITION_MONTHS = (4, 6, 7)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-transition.
REAL = {'bins': [{'brier': 0.22273,
           'fav_win_rate': 0.6324,
           'gap': 0.0034,
           'label': 'transición',
           'mean_p_fav': 0.629,
           'n': 2168,
           'period': 'validación 2018-2021'},
          {'brier': 0.211005,
           'fav_win_rate': 0.6605,
           'gap': 0.0174,
           'label': 'estable',
           'mean_p_fav': 0.6431,
           'n': 6277,
           'period': 'validación 2018-2021'},
          {'brier': 0.215577,
           'fav_win_rate': 0.6492,
           'gap': 0.0156,
           'label': 'transición',
           'mean_p_fav': 0.6336,
           'n': 3099,
           'period': 'test 2022-2026'},
          {'brier': 0.213195,
           'fav_win_rate': 0.6533,
           'gap': 0.0063,
           'label': 'estable',
           'mean_p_fav': 0.647,
           'n': 8188,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.22273,
               'fav_win_rate': 0.6324,
               'gap': 0.0034,
               'label': 'transición',
               'mean_p_fav': 0.629,
               'n': 2168,
               'period': 'validación 2018-2021'},
              {'brier': 0.211005,
               'fav_win_rate': 0.6605,
               'gap': 0.0174,
               'label': 'estable',
               'mean_p_fav': 0.6431,
               'n': 6277,
               'period': 'validación 2018-2021'},
              {'brier': 0.215577,
               'fav_win_rate': 0.6492,
               'gap': 0.0156,
               'label': 'transición',
               'mean_p_fav': 0.6336,
               'n': 3099,
               'period': 'test 2022-2026'},
              {'brier': 0.213195,
               'fav_win_rate': 0.6533,
               'gap': 0.0063,
               'label': 'estable',
               'mean_p_fav': 0.647,
               'n': 8188,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'mes de inicio del torneo (tourney_date) '
          'declarado de transicion de superficie: abril '
          'dura->arcilla, junio arcilla->cesped, julio '
          'salida del cesped (mixto); resto estable; sin '
          'campo de transicion en la fuente',
 'sample': 19732,
 'signed': [{'brier': 0.225151,
             'fav_win_rate': 0.6203,
             'gap': -0.0056,
             'label': 'abr a arcilla',
             'mean_p_fav': 0.6259,
             'n': 698,
             'period': 'validación 2018-2021'},
            {'brier': 0.215766,
             'fav_win_rate': 0.6552,
             'gap': 0.0293,
             'label': 'jun a césped',
             'mean_p_fav': 0.6259,
             'n': 551,
             'period': 'validación 2018-2021'},
            {'brier': 0.225067,
             'fav_win_rate': 0.6279,
             'gap': -0.0053,
             'label': 'jul mixto',
             'mean_p_fav': 0.6332,
             'n': 919,
             'period': 'validación 2018-2021'},
            {'brier': 0.211005,
             'fav_win_rate': 0.6605,
             'gap': 0.0174,
             'label': 'estable',
             'mean_p_fav': 0.6431,
             'n': 6277,
             'period': 'validación 2018-2021'},
            {'brier': 0.217428,
             'fav_win_rate': 0.6418,
             'gap': 0.0057,
             'label': 'abr a arcilla',
             'mean_p_fav': 0.6361,
             'n': 1195,
             'period': 'test 2022-2026'},
            {'brier': 0.213873,
             'fav_win_rate': 0.6639,
             'gap': 0.0313,
             'label': 'jun a césped',
             'mean_p_fav': 0.6326,
             'n': 830,
             'period': 'test 2022-2026'},
            {'brier': 0.214834,
             'fav_win_rate': 0.6462,
             'gap': 0.0147,
             'label': 'jul mixto',
             'mean_p_fav': 0.6315,
             'n': 1074,
             'period': 'test 2022-2026'},
            {'brier': 0.213195,
             'fav_win_rate': 0.6533,
             'gap': 0.0063,
             'label': 'estable',
             'mean_p_fav': 0.647,
             'n': 8188,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _label(month):
    """Mes de inicio (1-12) -> etiqueta del proxy."""
    if not 1 <= month <= 12:
        raise ValueError("mes fuera de rango")
    return {4: LABELS[0], 6: LABELS[1],
            7: LABELS[2]}.get(month, LABELS[3])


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
    signed, bins = [], []
    for period, years in PERIODS:
        recs = [(p, mo) for year, p, mo in data
                if year in years]
        for label in LABELS:
            ps = [p for p, mo in recs
                  if _label(mo) == label]
            if ps:
                signed.append(_cell(label, period, ps))
        for label, months in (
                ("transición", TRANSITION_MONTHS),
                ("estable", tuple(
                    m for m in range(1, 13)
                    if m not in TRANSITION_MONTHS))):
            ps = [p for p, mo in recs if mo in months]
            bins.append(_cell(label, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": bins, "headline": bins}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "mes de inicio del torneo (tourney_date) "
                 "declarado de transicion de superficie: "
                 "abril dura->arcilla, junio arcilla->cesped, "
                 "julio salida del cesped (mixto); resto "
                 "estable; sin campo de transicion en la "
                 "fuente",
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


def analyze(index=0):
    """Etiqueta del proxy (0 abr, 1 jun, 2 jul, 3 estable)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(LABELS):
        raise ValueError("etiqueta fuera de la tabla")
    label = LABELS[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
