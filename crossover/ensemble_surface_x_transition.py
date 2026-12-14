"""Error del ensamble por superficie x transicion
(ola 69), real, proxy declarado.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos, muestra comun
19.732), pesos congelados 0,50/0,05/0,45, sin recalibrar,
validacion 2018-2021 / test 2022-2026 declarados. Cruce
superficie (dura/arcilla/hierba, campo real) x transicion
(proxy declarado de la ola 48: mes de INICIO del torneo
en abril/junio/julio = transicion, resto = estable; no
hay campo de transicion en la fuente). Distinto de
transicion sola (ola 48) y superficie x mes (ola 68):
aqui se pregunta si la brecha de transicion vive dentro
de cada superficie. Titular honesto: solo hierba
replica, hierba transicion +2,89 pp validacion
(n=853) y +4,03 pp test (n=1.113, Brier 0,208834), y
su celda estable es degenerada (n=3 en validacion,
vacia en test, declarada: la hierba vive en los meses
de transicion). Arcilla transicion voltea (-2,50 a
+0,17 pp) y dura transicion se apaga (+2,85 a +0,29 pp,
n=291/308); las estables de dura/arcilla quedan chicas
en test (+0,77/+0,13 pp).
Confusores: mes de inicio (no dia del partido), nivel y
composicion de torneos por mes; sin intervalos por
celda; diagnostico, no recalibracion validada ni prueba
causal de la transicion.
Regenerable: python3 -m crossover
--export-surface-x-transition
docs/data/ensemble_surface_x_transition.json
"""
import json

from .ensemble_format_gap import _metrics
from .ensemble_surface_month import _collect
from .ensemble_weights_by_year import FROZEN
from .elo_mov import set_margin
from .rating_decay import DEFAULT_CACHE, _load

SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
TRANSITION_MONTHS = (4, 6, 7)
LABELS = tuple(f"{sl} {t}" for _s, sl in SURFACES
               for t in ("transición", "estable"))
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-x-transition.
REAL = {'bins': [{'brier': 0.216559,
           'fav_win_rate': 0.6701,
           'gap': 0.0285,
           'label': 'dura transición',
           'mean_p_fav': 0.6416,
           'n': 291,
           'period': 'validación 2018-2021',
           'surface': 'Hard',
           'transition': True},
          {'brier': 0.212142,
           'fav_win_rate': 0.6567,
           'gap': 0.0123,
           'label': 'dura estable',
           'mean_p_fav': 0.6444,
           'n': 4861,
           'period': 'validación 2018-2021',
           'surface': 'Hard',
           'transition': False},
          {'brier': 0.233283,
           'fav_win_rate': 0.5957,
           'gap': -0.025,
           'label': 'arcilla transición',
           'mean_p_fav': 0.6207,
           'n': 1024,
           'period': 'validación 2018-2021',
           'surface': 'Clay',
           'transition': True},
          {'brier': 0.207315,
           'fav_win_rate': 0.673,
           'gap': 0.0344,
           'label': 'arcilla estable',
           'mean_p_fav': 0.6386,
           'n': 1413,
           'period': 'validación 2018-2021',
           'surface': 'Clay',
           'transition': False},
          {'brier': 0.212167,
           'fav_win_rate': 0.6635,
           'gap': 0.0289,
           'label': 'hierba transición',
           'mean_p_fav': 0.6346,
           'n': 853,
           'period': 'validación 2018-2021',
           'surface': 'Grass',
           'transition': True},
          {'brier': 0.22314,
           'fav_win_rate': 0.6266,
           'gap': 0.0029,
           'label': 'dura transición',
           'mean_p_fav': 0.6237,
           'n': 308,
           'period': 'test 2022-2026',
           'surface': 'Hard',
           'transition': True},
          {'brier': 0.212315,
           'fav_win_rate': 0.657,
           'gap': 0.0077,
           'label': 'dura estable',
           'mean_p_fav': 0.6493,
           'n': 6336,
           'period': 'test 2022-2026',
           'surface': 'Hard',
           'transition': False},
          {'brier': 0.218661,
           'fav_win_rate': 0.6365,
           'gap': 0.0017,
           'label': 'arcilla transición',
           'mean_p_fav': 0.6348,
           'n': 1678,
           'period': 'test 2022-2026',
           'surface': 'Clay',
           'transition': True},
          {'brier': 0.216204,
           'fav_win_rate': 0.6404,
           'gap': 0.0013,
           'label': 'arcilla estable',
           'mean_p_fav': 0.6391,
           'n': 1852,
           'period': 'test 2022-2026',
           'surface': 'Clay',
           'transition': False},
          {'brier': 0.208834,
           'fav_win_rate': 0.6748,
           'gap': 0.0403,
           'label': 'hierba transición',
           'mean_p_fav': 0.6345,
           'n': 1113,
           'period': 'test 2022-2026',
           'surface': 'Grass',
           'transition': True}],
 'headline': [{'brier': 0.22314,
               'fav_win_rate': 0.6266,
               'gap': 0.0029,
               'label': 'dura transición',
               'mean_p_fav': 0.6237,
               'n': 308,
               'period': 'test 2022-2026',
               'surface': 'Hard',
               'transition': True},
              {'brier': 0.212315,
               'fav_win_rate': 0.657,
               'gap': 0.0077,
               'label': 'dura estable',
               'mean_p_fav': 0.6493,
               'n': 6336,
               'period': 'test 2022-2026',
               'surface': 'Hard',
               'transition': False},
              {'brier': 0.218661,
               'fav_win_rate': 0.6365,
               'gap': 0.0017,
               'label': 'arcilla transición',
               'mean_p_fav': 0.6348,
               'n': 1678,
               'period': 'test 2022-2026',
               'surface': 'Clay',
               'transition': True},
              {'brier': 0.216204,
               'fav_win_rate': 0.6404,
               'gap': 0.0013,
               'label': 'arcilla estable',
               'mean_p_fav': 0.6391,
               'n': 1852,
               'period': 'test 2022-2026',
               'surface': 'Clay',
               'transition': False},
              {'brier': 0.208834,
               'fav_win_rate': 0.6748,
               'gap': 0.0403,
               'label': 'hierba transición',
               'mean_p_fav': 0.6345,
               'n': 1113,
               'period': 'test 2022-2026',
               'surface': 'Grass',
               'transition': True}],
 'signed': [{'brier': 0.216559,
             'fav_win_rate': 0.6701,
             'gap': 0.0285,
             'label': 'dura transición',
             'mean_p_fav': 0.6416,
             'n': 291,
             'period': 'validación 2018-2021',
             'surface': 'Hard',
             'transition': True},
            {'brier': 0.212142,
             'fav_win_rate': 0.6567,
             'gap': 0.0123,
             'label': 'dura estable',
             'mean_p_fav': 0.6444,
             'n': 4861,
             'period': 'validación 2018-2021',
             'surface': 'Hard',
             'transition': False},
            {'brier': 0.233283,
             'fav_win_rate': 0.5957,
             'gap': -0.025,
             'label': 'arcilla transición',
             'mean_p_fav': 0.6207,
             'n': 1024,
             'period': 'validación 2018-2021',
             'surface': 'Clay',
             'transition': True},
            {'brier': 0.207315,
             'fav_win_rate': 0.673,
             'gap': 0.0344,
             'label': 'arcilla estable',
             'mean_p_fav': 0.6386,
             'n': 1413,
             'period': 'validación 2018-2021',
             'surface': 'Clay',
             'transition': False},
            {'brier': 0.212167,
             'fav_win_rate': 0.6635,
             'gap': 0.0289,
             'label': 'hierba transición',
             'mean_p_fav': 0.6346,
             'n': 853,
             'period': 'validación 2018-2021',
             'surface': 'Grass',
             'transition': True},
            {'brier': 0.107699,
             'fav_win_rate': 1.0,
             'gap': 0.3234,
             'label': 'hierba estable',
             'mean_p_fav': 0.6766,
             'n': 3,
             'period': 'validación 2018-2021',
             'surface': 'Grass',
             'transition': False},
            {'brier': 0.22314,
             'fav_win_rate': 0.6266,
             'gap': 0.0029,
             'label': 'dura transición',
             'mean_p_fav': 0.6237,
             'n': 308,
             'period': 'test 2022-2026',
             'surface': 'Hard',
             'transition': True},
            {'brier': 0.212315,
             'fav_win_rate': 0.657,
             'gap': 0.0077,
             'label': 'dura estable',
             'mean_p_fav': 0.6493,
             'n': 6336,
             'period': 'test 2022-2026',
             'surface': 'Hard',
             'transition': False},
            {'brier': 0.218661,
             'fav_win_rate': 0.6365,
             'gap': 0.0017,
             'label': 'arcilla transición',
             'mean_p_fav': 0.6348,
             'n': 1678,
             'period': 'test 2022-2026',
             'surface': 'Clay',
             'transition': True},
            {'brier': 0.216204,
             'fav_win_rate': 0.6404,
             'gap': 0.0013,
             'label': 'arcilla estable',
             'mean_p_fav': 0.6391,
             'n': 1852,
             'period': 'test 2022-2026',
             'surface': 'Clay',
             'transition': False},
            {'brier': 0.208834,
             'fav_win_rate': 0.6748,
             'gap': 0.0403,
             'label': 'hierba transición',
             'mean_p_fav': 0.6345,
             'n': 1113,
             'period': 'test 2022-2026',
             'surface': 'Grass',
             'transition': True}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _cell(label, surface, transition, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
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
        recs = [(p, s, m) for y, p, s, m in data
                if y in years]
        for surface, sl in SURFACES:
            for transition in (True, False):
                ps = [p for p, s, m in recs
                      if s == surface
                      and (m in TRANSITION_MONTHS)
                      == transition]
                if ps:
                    signed.append(_cell(
                        f"{sl} {'transición' if transition else 'estable'}",
                        surface, transition, period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "bins": [r for r in signed if r["n"] >= 250],
            "headline": [r for r in signed
                         if r["period"].startswith("test")
                         and r["n"] >= 250]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "superficie real de la fuente; transicion "
                 "= proxy declarado de mes de inicio del "
                 "torneo (tourney_date) en abril/junio/"
                 "julio (ola 48), resto estable; sin campo "
                 "de transicion en la fuente",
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


def analyze(index=4):
    """Celda real (0 dura transicion, 1 dura estable,
    2 arcilla transicion, 3 arcilla estable,
    4 hierba transicion, 5 hierba estable)."""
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
