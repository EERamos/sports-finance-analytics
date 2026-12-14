"""Error del ensamble por formato x transicion de
superficie (ola 59), real, proxy declarado.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce best_of
(Bo3/Bo5, campo real) x mes de transicion de superficie
declarado en la ola 48 (mes de INICIO del torneo,
tourney_date: abril dura->arcilla, junio arcilla->cesped,
julio salida del cesped mixto, resto estable; no hay
campo de transicion en la fuente). Muestra comun 19.732.
Distinto de transicion sola (ola 48) y de formato x
temporada (ola 58): aqui se pregunta si la transicion
explica la timidez Bo5 o si el formato manda tambien
cambiando de superficie.
Titular honesto: el formato manda; la transicion no
explica la timidez Bo5. Bo5 test: jun a cesped +8,62 pp
(n=219, Brier 0,189593), jul mixto +6,34 pp (n=225),
estable +4,94 pp (n=1.598); Bo5 abr a arcilla es casi
vacio (validacion n=9, -1,01 pp; test n=0, porque el
Bo5 de arcilla arranca en mayo/junio, no en abril).
En validacion Bo5 jun +7,76 pp (n=120), jul +3,04 pp
(n=235), estable +5,98 pp (n=1.370). Bo3 en cambio ronda
cero en test (+0,57/+1,15/+0,17/-0,42 pp) y su peor
celda es jul mixto en validacion (-1,76 pp, n=684), que
colapsa a +0,17 pp en test. Confusores: proxy de mes de
inicio no dia de partido, julio mezcla superficies,
celdas Bo5 de transicion chicas, sin intervalos;
diagnostico, no recalibracion validada ni prueba causal
de la transicion.
Regenerable: python3 -m crossover
--export-bestof-surface-transition
docs/data/ensemble_bestof_surface_transition.json
"""
import json

from .ensemble_bestof_month_season import _collect
from .ensemble_format_gap import _metrics
from .ensemble_surface_transition import LABELS as _TL
from .ensemble_surface_transition import _label
from .ensemble_weights_by_year import FROZEN
from .elo_mov import set_margin
from .rating_decay import DEFAULT_CACHE, _load

LABELS = tuple(f"Bo{fmt} {lab}" for fmt in (3, 5)
               for lab in _TL)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-surface-transition.
REAL = {'bins': [{'brier': 0.186953,
           'fav_win_rate': 0.6667,
           'format': 5,
           'gap': -0.0101,
           'label': 'Bo5 abr a arcilla',
           'mean_p_fav': 0.6768,
           'n': 9,
           'period': 'validación 2018-2021',
           'transition': 'abr a arcilla'},
          {'brier': 0.191838,
           'fav_win_rate': 0.725,
           'format': 5,
           'gap': 0.0776,
           'label': 'Bo5 jun a césped',
           'mean_p_fav': 0.6474,
           'n': 120,
           'period': 'validación 2018-2021',
           'transition': 'jun a césped'},
          {'brier': 0.198195,
           'fav_win_rate': 0.6979,
           'format': 5,
           'gap': 0.0304,
           'label': 'Bo5 jul mixto',
           'mean_p_fav': 0.6675,
           'n': 235,
           'period': 'validación 2018-2021',
           'transition': 'jul mixto'},
          {'brier': 0.180684,
           'fav_win_rate': 0.7314,
           'format': 5,
           'gap': 0.0598,
           'label': 'Bo5 estable',
           'mean_p_fav': 0.6716,
           'n': 1370,
           'period': 'validación 2018-2021',
           'transition': 'estable'},
          {'brier': 0.189593,
           'fav_win_rate': 0.7397,
           'format': 5,
           'gap': 0.0862,
           'label': 'Bo5 jun a césped',
           'mean_p_fav': 0.6535,
           'n': 219,
           'period': 'test 2022-2026',
           'transition': 'jun a césped'},
          {'brier': 0.185577,
           'fav_win_rate': 0.7156,
           'format': 5,
           'gap': 0.0634,
           'label': 'Bo5 jul mixto',
           'mean_p_fav': 0.6522,
           'n': 225,
           'period': 'test 2022-2026',
           'transition': 'jul mixto'},
          {'brier': 0.183189,
           'fav_win_rate': 0.7203,
           'format': 5,
           'gap': 0.0494,
           'label': 'Bo5 estable',
           'mean_p_fav': 0.6709,
           'n': 1598,
           'period': 'test 2022-2026',
           'transition': 'estable'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.217428,
               'fav_win_rate': 0.6418,
               'format': 3,
               'gap': 0.0057,
               'label': 'Bo3 abr a arcilla',
               'mean_p_fav': 0.6361,
               'n': 1195,
               'period': 'test 2022-2026',
               'transition': 'abr a arcilla'},
              {'brier': 0.222576,
               'fav_win_rate': 0.6367,
               'format': 3,
               'gap': 0.0115,
               'label': 'Bo3 jun a césped',
               'mean_p_fav': 0.6252,
               'n': 611,
               'period': 'test 2022-2026',
               'transition': 'jun a césped'},
              {'brier': 0.222587,
               'fav_win_rate': 0.6278,
               'format': 3,
               'gap': 0.0017,
               'label': 'Bo3 jul mixto',
               'mean_p_fav': 0.6261,
               'n': 849,
               'period': 'test 2022-2026',
               'transition': 'jul mixto'},
              {'brier': 0.220471,
               'fav_win_rate': 0.637,
               'format': 3,
               'gap': -0.0042,
               'label': 'Bo3 estable',
               'mean_p_fav': 0.6412,
               'n': 6590,
               'period': 'test 2022-2026',
               'transition': 'estable'},
              {'brier': 0.189593,
               'fav_win_rate': 0.7397,
               'format': 5,
               'gap': 0.0862,
               'label': 'Bo5 jun a césped',
               'mean_p_fav': 0.6535,
               'n': 219,
               'period': 'test 2022-2026',
               'transition': 'jun a césped'},
              {'brier': 0.185577,
               'fav_win_rate': 0.7156,
               'format': 5,
               'gap': 0.0634,
               'label': 'Bo5 jul mixto',
               'mean_p_fav': 0.6522,
               'n': 225,
               'period': 'test 2022-2026',
               'transition': 'jul mixto'},
              {'brier': 0.183189,
               'fav_win_rate': 0.7203,
               'format': 5,
               'gap': 0.0494,
               'label': 'Bo5 estable',
               'mean_p_fav': 0.6709,
               'n': 1598,
               'period': 'test 2022-2026',
               'transition': 'estable'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of real; transicion = mes de inicio del torneo '
          '(tourney_date) declarado de transicion de superficie: '
          'abril dura->arcilla, junio arcilla->cesped, julio salida '
          'del cesped (mixto); resto estable; sin campo de '
          'transicion en la fuente',
 'sample': 19732,
 'signed': [{'brier': 0.22565,
             'fav_win_rate': 0.6197,
             'format': 3,
             'gap': -0.0055,
             'label': 'Bo3 abr a arcilla',
             'mean_p_fav': 0.6252,
             'n': 689,
             'period': 'validación 2018-2021',
             'transition': 'abr a arcilla'},
            {'brier': 0.222428,
             'fav_win_rate': 0.6357,
             'format': 3,
             'gap': 0.0158,
             'label': 'Bo3 jun a césped',
             'mean_p_fav': 0.6199,
             'n': 431,
             'period': 'validación 2018-2021',
             'transition': 'jun a césped'},
            {'brier': 0.234299,
             'fav_win_rate': 0.6038,
             'format': 3,
             'gap': -0.0176,
             'label': 'Bo3 jul mixto',
             'mean_p_fav': 0.6214,
             'n': 684,
             'period': 'validación 2018-2021',
             'transition': 'jul mixto'},
            {'brier': 0.219471,
             'fav_win_rate': 0.6407,
             'format': 3,
             'gap': 0.0055,
             'label': 'Bo3 estable',
             'mean_p_fav': 0.6352,
             'n': 4907,
             'period': 'validación 2018-2021',
             'transition': 'estable'},
            {'brier': 0.186953,
             'fav_win_rate': 0.6667,
             'format': 5,
             'gap': -0.0101,
             'label': 'Bo5 abr a arcilla',
             'mean_p_fav': 0.6768,
             'n': 9,
             'period': 'validación 2018-2021',
             'transition': 'abr a arcilla'},
            {'brier': 0.191838,
             'fav_win_rate': 0.725,
             'format': 5,
             'gap': 0.0776,
             'label': 'Bo5 jun a césped',
             'mean_p_fav': 0.6474,
             'n': 120,
             'period': 'validación 2018-2021',
             'transition': 'jun a césped'},
            {'brier': 0.198195,
             'fav_win_rate': 0.6979,
             'format': 5,
             'gap': 0.0304,
             'label': 'Bo5 jul mixto',
             'mean_p_fav': 0.6675,
             'n': 235,
             'period': 'validación 2018-2021',
             'transition': 'jul mixto'},
            {'brier': 0.180684,
             'fav_win_rate': 0.7314,
             'format': 5,
             'gap': 0.0598,
             'label': 'Bo5 estable',
             'mean_p_fav': 0.6716,
             'n': 1370,
             'period': 'validación 2018-2021',
             'transition': 'estable'},
            {'brier': 0.217428,
             'fav_win_rate': 0.6418,
             'format': 3,
             'gap': 0.0057,
             'label': 'Bo3 abr a arcilla',
             'mean_p_fav': 0.6361,
             'n': 1195,
             'period': 'test 2022-2026',
             'transition': 'abr a arcilla'},
            {'brier': 0.222576,
             'fav_win_rate': 0.6367,
             'format': 3,
             'gap': 0.0115,
             'label': 'Bo3 jun a césped',
             'mean_p_fav': 0.6252,
             'n': 611,
             'period': 'test 2022-2026',
             'transition': 'jun a césped'},
            {'brier': 0.222587,
             'fav_win_rate': 0.6278,
             'format': 3,
             'gap': 0.0017,
             'label': 'Bo3 jul mixto',
             'mean_p_fav': 0.6261,
             'n': 849,
             'period': 'test 2022-2026',
             'transition': 'jul mixto'},
            {'brier': 0.220471,
             'fav_win_rate': 0.637,
             'format': 3,
             'gap': -0.0042,
             'label': 'Bo3 estable',
             'mean_p_fav': 0.6412,
             'n': 6590,
             'period': 'test 2022-2026',
             'transition': 'estable'},
            {'brier': 0.189593,
             'fav_win_rate': 0.7397,
             'format': 5,
             'gap': 0.0862,
             'label': 'Bo5 jun a césped',
             'mean_p_fav': 0.6535,
             'n': 219,
             'period': 'test 2022-2026',
             'transition': 'jun a césped'},
            {'brier': 0.185577,
             'fav_win_rate': 0.7156,
             'format': 5,
             'gap': 0.0634,
             'label': 'Bo5 jul mixto',
             'mean_p_fav': 0.6522,
             'n': 225,
             'period': 'test 2022-2026',
             'transition': 'jul mixto'},
            {'brier': 0.183189,
             'fav_win_rate': 0.7203,
             'format': 5,
             'gap': 0.0494,
             'label': 'Bo5 estable',
             'mean_p_fav': 0.6709,
             'n': 1598,
             'period': 'test 2022-2026',
             'transition': 'estable'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (cache repo hermano)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}


def _cell(label, fmt, transition, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "transition": transition, "period": period,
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
    signed = []
    for period, years in PERIODS:
        recs = [(p, bo, mo) for year, p, bo, mo in data
                if year in years]
        for fmt in (3, 5):
            for lab in _TL:
                ps = [p for p, bo, mo in recs
                      if bo == fmt and _label(mo) == lab]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {lab}", fmt, lab,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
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
        "proxy": "best_of real; transicion = mes de inicio "
                 "del torneo (tourney_date) declarado de "
                 "transicion de superficie: abril "
                 "dura->arcilla, junio arcilla->cesped, "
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
    """Celda real (0-3 Bo3 abr..estable, 4-7 Bo5)."""
    if not REAL.get("signed"):
        raise ValueError("tabla real sin cargar")
    if not 0 <= index < len(LABELS):
        raise ValueError("celda fuera de la tabla")
    label = LABELS[index]
    return {"index": index, "label": label,
            "rows": [r for r in REAL["signed"]
                     if r["label"] == label],
            "all_signed": REAL["signed"],
            "bins": REAL["bins"],
            "headline": REAL["headline"]}
