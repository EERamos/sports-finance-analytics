"""Error del ensamble por formato x superficie (ola 49), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar. Cruce completo
best_of (Bo3/Bo5) x superficie (dura/arcilla/hierba), ambos
campos reales de la fuente, sin proxy. Distinto de formato
x brecha (ola 33, temperatura por formato), superficie x
brecha (ola 32) y Bo3 por superficie (ola 35, temperatura):
aqui no se elige ningun parametro, solo se mide la brecha
del favorito (gana menos predicho) y el Brier en las seis
celdas y en ambos periodos. Muestra comun 2018-2026 con
ranking y >=10 partidos previos: 19.732.
Titular honesto: la timidez con el favorito es de FORMATO,
no de superficie. En Bo5 la brecha es grande en las tres
superficies y en ambos periodos: validacion +4,29 pp dura
(n=922), +9,23 arcilla (n=457), +4,63 hierba (n=355);
test +4,90 dura (n=1.042, Brier 0,182407), +5,01 arcilla
(n=556), +7,47 hierba (n=444, Brier 0,187558). En Bo3 es
chica o negativa salvo hierba: test -0,02 dura (n=5.602),
-0,76 arcilla (n=2.974) y +1,75 hierba (n=669), que
replica +1,84 de validacion. El Brier Bo5 es mucho menor
pese a la brecha: el favorito Bo5 gana mas (71-76 %) y el
ensamble lo predice solo 65-67 %. Confusores declarados:
Bo5 vive casi todo en Grand Slam (ola 33) y las celdas Bo5
de arcilla/hierba son chicas, sin intervalos por celda; es
diagnostico, no una recalibracion validada.
Regenerable: python3 -m crossover
--export-bestof-surface
docs/data/ensemble_bestof_surface.json
"""
import json

from .ensemble_breakdown import _collect_meta
from .ensemble_format_gap import _metrics
from .ensemble_weights_by_year import FROZEN
from .elo_mov import set_margin
from .grand_ensemble import grand_prob
from .rating_decay import DEFAULT_CACHE, _load

LABELS = ("Bo3 dura", "Bo3 arcilla", "Bo3 hierba",
          "Bo5 dura", "Bo5 arcilla", "Bo5 hierba")
SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
PERIODS = (("validación 2018-2021", "val"),
           ("test 2022-2026", "test"))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-bestof-surface.
REAL = {'bins': [{'brier': 0.184617,
           'fav_win_rate': 0.7158,
           'format': 5,
           'gap': 0.0429,
           'label': 'Bo5 dura',
           'mean_p_fav': 0.6729,
           'n': 922,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.172873,
           'fav_win_rate': 0.7615,
           'format': 5,
           'gap': 0.0923,
           'label': 'Bo5 arcilla',
           'mean_p_fav': 0.6692,
           'n': 457,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.196046,
           'fav_win_rate': 0.707,
           'format': 5,
           'gap': 0.0463,
           'label': 'Bo5 hierba',
           'mean_p_fav': 0.6607,
           'n': 355,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'brier': 0.182407,
           'fav_win_rate': 0.7236,
           'format': 5,
           'gap': 0.049,
           'label': 'Bo5 dura',
           'mean_p_fav': 0.6746,
           'n': 1042,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'brier': 0.184655,
           'fav_win_rate': 0.714,
           'format': 5,
           'gap': 0.0501,
           'label': 'Bo5 arcilla',
           'mean_p_fav': 0.6639,
           'n': 556,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'brier': 0.187558,
           'fav_win_rate': 0.7275,
           'format': 5,
           'gap': 0.0747,
           'label': 'Bo5 hierba',
           'mean_p_fav': 0.6528,
           'n': 444,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'headline': [{'brier': 0.218473,
               'fav_win_rate': 0.643,
               'format': 3,
               'gap': -0.0002,
               'label': 'Bo3 dura',
               'mean_p_fav': 0.6432,
               'n': 5602,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.223489,
               'fav_win_rate': 0.6244,
               'format': 3,
               'gap': -0.0076,
               'label': 'Bo3 arcilla',
               'mean_p_fav': 0.632,
               'n': 2974,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.222955,
               'fav_win_rate': 0.6398,
               'format': 3,
               'gap': 0.0175,
               'label': 'Bo3 hierba',
               'mean_p_fav': 0.6223,
               'n': 669,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.182407,
               'fav_win_rate': 0.7236,
               'format': 5,
               'gap': 0.049,
               'label': 'Bo5 dura',
               'mean_p_fav': 0.6746,
               'n': 1042,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.184655,
               'fav_win_rate': 0.714,
               'format': 5,
               'gap': 0.0501,
               'label': 'Bo5 arcilla',
               'mean_p_fav': 0.6639,
               'n': 556,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.187558,
               'fav_win_rate': 0.7275,
               'format': 5,
               'gap': 0.0747,
               'label': 'Bo5 hierba',
               'mean_p_fav': 0.6528,
               'n': 444,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'best_of y surface reales de la fuente; sin '
          'proxy',
 'sample': 19732,
 'signed': [{'brier': 0.218445,
             'fav_win_rate': 0.6447,
             'format': 3,
             'gap': 0.0067,
             'label': 'Bo3 dura',
             'mean_p_fav': 0.638,
             'n': 4230,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.228694,
             'fav_win_rate': 0.6126,
             'format': 3,
             'gap': -0.0097,
             'label': 'Bo3 arcilla',
             'mean_p_fav': 0.6223,
             'n': 1980,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.222964,
             'fav_win_rate': 0.6347,
             'format': 3,
             'gap': 0.0184,
             'label': 'Bo3 hierba',
             'mean_p_fav': 0.6163,
             'n': 501,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.184617,
             'fav_win_rate': 0.7158,
             'format': 5,
             'gap': 0.0429,
             'label': 'Bo5 dura',
             'mean_p_fav': 0.6729,
             'n': 922,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.172873,
             'fav_win_rate': 0.7615,
             'format': 5,
             'gap': 0.0923,
             'label': 'Bo5 arcilla',
             'mean_p_fav': 0.6692,
             'n': 457,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.196046,
             'fav_win_rate': 0.707,
             'format': 5,
             'gap': 0.0463,
             'label': 'Bo5 hierba',
             'mean_p_fav': 0.6607,
             'n': 355,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.218473,
             'fav_win_rate': 0.643,
             'format': 3,
             'gap': -0.0002,
             'label': 'Bo3 dura',
             'mean_p_fav': 0.6432,
             'n': 5602,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.223489,
             'fav_win_rate': 0.6244,
             'format': 3,
             'gap': -0.0076,
             'label': 'Bo3 arcilla',
             'mean_p_fav': 0.632,
             'n': 2974,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.222955,
             'fav_win_rate': 0.6398,
             'format': 3,
             'gap': 0.0175,
             'label': 'Bo3 hierba',
             'mean_p_fav': 0.6223,
             'n': 669,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.182407,
             'fav_win_rate': 0.7236,
             'format': 5,
             'gap': 0.049,
             'label': 'Bo5 dura',
             'mean_p_fav': 0.6746,
             'n': 1042,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.184655,
             'fav_win_rate': 0.714,
             'format': 5,
             'gap': 0.0501,
             'label': 'Bo5 arcilla',
             'mean_p_fav': 0.6639,
             'n': 556,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.187558,
             'fav_win_rate': 0.7275,
             'format': 5,
             'gap': 0.0747,
             'label': 'Bo5 hierba',
             'mean_p_fav': 0.6528,
             'n': 444,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}


def _cell(label, fmt, surface, period, ps):
    m = _metrics(ps)
    return {"label": label, "format": fmt,
            "surface": surface, "period": period,
            "n": m["n"], "brier": m["brier"],
            "fav_win_rate": m["fav_win_rate"],
            "mean_p_fav": m["mean_p_fav"],
            "gap": round(m["fav_win_rate"]
                         - m["mean_p_fav"], 6)}


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data, _, _ = _collect_meta(rows)
    signed = []
    for period, key in PERIODS:
        for fmt in (3, 5):
            for surface, lab in SURFACES:
                sel = [e for e in data[key]
                       if e[5] == fmt and e[3] == surface]
                ps = [grand_prob(e[0], e[1], e[2], FROZEN)
                      for e in sel]
                if ps:
                    signed.append(_cell(
                        f"Bo{fmt} {lab}", fmt, surface,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": sum(len(v) for v in data.values()),
            "signed": signed,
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
        "proxy": "best_of y surface reales de la fuente; "
                 "sin proxy",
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


def analyze(index=5):
    """Celda real (0-2 Bo3 dura/arcilla/hierba, 3-5 Bo5)."""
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
