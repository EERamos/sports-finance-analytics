"""Error del ensamble por superficie x entrada del rival
(ola 70), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce superficie
(dura/arcilla/hierba, campo real) x tipo de entrada DEL
RIVAL, es decir del no favorito (directo/Q/WC/LL, campos
reales winner_entry/loser_entry, sin proxy). Distinto de
superficie x entrada del favorito (ola 60) y de entrada
sola (ola 42): aqui se pregunta si el ensamble
sobrevalora al favorito cuando el rival entro por la
previa, una invitacion o como lucky loser, y si eso
depende de la superficie. Muestra comun 19.732; rivales
con otro codigo (175 validacion, 205 test) fuera de las
doce celdas, declarado. Ninguna celda vacia; la mas
chica es hierba rival LL en validacion (n=24).

Titular honesto: contra rival Q el favorito rinde por
debajo de lo declarado en dura y arcilla, y replica en
ambos periodos. Rival Q: dura -1,65 pp validacion
(n=694) a -3,66 pp test (n=881, Brier 0,218412);
arcilla -3,26 pp (n=352) a -3,12 pp test (n=499, Brier
0,227192). En hierba rival Q es positivo chico (+1,03 a
+1,22 pp, n=128/149): no replica el signo. Rival
directo positivo en las tres superficies en test
(+1,68 dura, +0,15 arcilla, +4,78 hierba pp), espejo
parcial del Q. Celdas chicas declaradas, sin titular:
hierba rival WC +0,72 pp validacion (n=48) a +8,99 pp
test (n=60) y hierba rival LL voltea de +17,06 pp
(n=24) a -11,32 pp (n=44). Confusores: superficie
correlacionada con formato y calendario, entrada del
rival correlacionada con la del favorito, sin
intervalos; diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-surface-opponent-entry
docs/data/ensemble_surface_opponent_entry.json
"""
import json

from .ensemble_surface_entry import (ENTRY_BINS, PERIODS,
                                     SURFACES, _cell,
                                     _collect)
from .elo_mov import set_margin
from .ensemble_weights_by_year import FROZEN
from .rating_decay import DEFAULT_CACHE, _load

LABELS = tuple(f"{sl} rival {name}" for _s, sl in SURFACES
               for _c, name in ENTRY_BINS)

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-opponent-entry.
REAL = {'bins': [{'brier': 0.211733,
           'entry': 'Q',
           'fav_win_rate': 0.6441,
           'gap': -0.0165,
           'label': 'dura rival Q',
           'mean_p_fav': 0.6606,
           'n': 694,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.228308,
           'entry': 'Q',
           'fav_win_rate': 0.6165,
           'gap': -0.0326,
           'label': 'arcilla rival Q',
           'mean_p_fav': 0.6491,
           'n': 352,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.216143,
           'entry': 'Q',
           'fav_win_rate': 0.6719,
           'gap': 0.0103,
           'label': 'hierba rival Q',
           'mean_p_fav': 0.6616,
           'n': 128,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'brier': 0.218412,
           'entry': 'Q',
           'fav_win_rate': 0.6356,
           'gap': -0.0366,
           'label': 'dura rival Q',
           'mean_p_fav': 0.6722,
           'n': 881,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'brier': 0.227192,
           'entry': 'Q',
           'fav_win_rate': 0.6273,
           'gap': -0.0312,
           'label': 'arcilla rival Q',
           'mean_p_fav': 0.6585,
           'n': 499,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'brier': 0.205568,
           'entry': 'Q',
           'fav_win_rate': 0.6644,
           'gap': 0.0122,
           'label': 'hierba rival Q',
           'mean_p_fav': 0.6522,
           'n': 149,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 205,
                    'validación 2018-2021': 175},
 'headline': [{'brier': 0.211169,
               'entry': 'directo',
               'fav_win_rate': 0.6592,
               'gap': 0.0168,
               'label': 'dura rival directo',
               'mean_p_fav': 0.6424,
               'n': 4979,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.218412,
               'entry': 'Q',
               'fav_win_rate': 0.6356,
               'gap': -0.0366,
               'label': 'dura rival Q',
               'mean_p_fav': 0.6722,
               'n': 881,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.212916,
               'entry': 'WC',
               'fav_win_rate': 0.6433,
               'gap': -0.011,
               'label': 'dura rival WC',
               'mean_p_fav': 0.6543,
               'n': 457,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.217837,
               'entry': 'LL',
               'fav_win_rate': 0.684,
               'gap': 0.0104,
               'label': 'dura rival LL',
               'mean_p_fav': 0.6736,
               'n': 212,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.217021,
               'entry': 'directo',
               'fav_win_rate': 0.6336,
               'gap': 0.0015,
               'label': 'arcilla rival directo',
               'mean_p_fav': 0.6321,
               'n': 2604,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.227192,
               'entry': 'Q',
               'fav_win_rate': 0.6273,
               'gap': -0.0312,
               'label': 'arcilla rival Q',
               'mean_p_fav': 0.6585,
               'n': 499,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.211223,
               'entry': 'WC',
               'fav_win_rate': 0.6822,
               'gap': 0.0304,
               'label': 'arcilla rival WC',
               'mean_p_fav': 0.6518,
               'n': 214,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.208837,
               'entry': 'LL',
               'fav_win_rate': 0.6788,
               'gap': 0.0336,
               'label': 'arcilla rival LL',
               'mean_p_fav': 0.6452,
               'n': 137,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.208324,
               'entry': 'directo',
               'fav_win_rate': 0.6785,
               'gap': 0.0478,
               'label': 'hierba rival directo',
               'mean_p_fav': 0.6307,
               'n': 846,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.205568,
               'entry': 'Q',
               'fav_win_rate': 0.6644,
               'gap': 0.0122,
               'label': 'hierba rival Q',
               'mean_p_fav': 0.6522,
               'n': 149,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.211426,
               'entry': 'WC',
               'fav_win_rate': 0.7167,
               'gap': 0.0899,
               'label': 'hierba rival WC',
               'mean_p_fav': 0.6268,
               'n': 60,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.231297,
               'entry': 'LL',
               'fav_win_rate': 0.5455,
               'gap': -0.1132,
               'label': 'hierba rival LL',
               'mean_p_fav': 0.6587,
               'n': 44,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y winner_entry/loser_entry del rival '
          '(no favorito) reales de la fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.212793,
             'entry': 'directo',
             'fav_win_rate': 0.6582,
             'gap': 0.0196,
             'label': 'dura rival directo',
             'mean_p_fav': 0.6386,
             'n': 3879,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.211733,
             'entry': 'Q',
             'fav_win_rate': 0.6441,
             'gap': -0.0165,
             'label': 'dura rival Q',
             'mean_p_fav': 0.6606,
             'n': 694,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.209089,
             'entry': 'WC',
             'fav_win_rate': 0.6599,
             'gap': -0.0084,
             'label': 'dura rival WC',
             'mean_p_fav': 0.6683,
             'n': 294,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.200126,
             'entry': 'LL',
             'fav_win_rate': 0.7178,
             'gap': 0.042,
             'label': 'dura rival LL',
             'mean_p_fav': 0.6758,
             'n': 163,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.216419,
             'entry': 'directo',
             'fav_win_rate': 0.6429,
             'gap': 0.0169,
             'label': 'arcilla rival directo',
             'mean_p_fav': 0.626,
             'n': 1798,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.228308,
             'entry': 'Q',
             'fav_win_rate': 0.6165,
             'gap': -0.0326,
             'label': 'arcilla rival Q',
             'mean_p_fav': 0.6491,
             'n': 352,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.213784,
             'entry': 'WC',
             'fav_win_rate': 0.6645,
             'gap': 0.0233,
             'label': 'arcilla rival WC',
             'mean_p_fav': 0.6412,
             'n': 155,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.223829,
             'entry': 'LL',
             'fav_win_rate': 0.6628,
             'gap': 0.0229,
             'label': 'arcilla rival LL',
             'mean_p_fav': 0.6399,
             'n': 86,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.211631,
             'entry': 'directo',
             'fav_win_rate': 0.6595,
             'gap': 0.03,
             'label': 'hierba rival directo',
             'mean_p_fav': 0.6295,
             'n': 649,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.216143,
             'entry': 'Q',
             'fav_win_rate': 0.6719,
             'gap': 0.0103,
             'label': 'hierba rival Q',
             'mean_p_fav': 0.6616,
             'n': 128,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.223369,
             'entry': 'WC',
             'fav_win_rate': 0.6458,
             'gap': 0.0072,
             'label': 'hierba rival WC',
             'mean_p_fav': 0.6386,
             'n': 48,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.180266,
             'entry': 'LL',
             'fav_win_rate': 0.7917,
             'gap': 0.1706,
             'label': 'hierba rival LL',
             'mean_p_fav': 0.6211,
             'n': 24,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.211169,
             'entry': 'directo',
             'fav_win_rate': 0.6592,
             'gap': 0.0168,
             'label': 'dura rival directo',
             'mean_p_fav': 0.6424,
             'n': 4979,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.218412,
             'entry': 'Q',
             'fav_win_rate': 0.6356,
             'gap': -0.0366,
             'label': 'dura rival Q',
             'mean_p_fav': 0.6722,
             'n': 881,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.212916,
             'entry': 'WC',
             'fav_win_rate': 0.6433,
             'gap': -0.011,
             'label': 'dura rival WC',
             'mean_p_fav': 0.6543,
             'n': 457,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.217837,
             'entry': 'LL',
             'fav_win_rate': 0.684,
             'gap': 0.0104,
             'label': 'dura rival LL',
             'mean_p_fav': 0.6736,
             'n': 212,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.217021,
             'entry': 'directo',
             'fav_win_rate': 0.6336,
             'gap': 0.0015,
             'label': 'arcilla rival directo',
             'mean_p_fav': 0.6321,
             'n': 2604,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.227192,
             'entry': 'Q',
             'fav_win_rate': 0.6273,
             'gap': -0.0312,
             'label': 'arcilla rival Q',
             'mean_p_fav': 0.6585,
             'n': 499,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.211223,
             'entry': 'WC',
             'fav_win_rate': 0.6822,
             'gap': 0.0304,
             'label': 'arcilla rival WC',
             'mean_p_fav': 0.6518,
             'n': 214,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.208837,
             'entry': 'LL',
             'fav_win_rate': 0.6788,
             'gap': 0.0336,
             'label': 'arcilla rival LL',
             'mean_p_fav': 0.6452,
             'n': 137,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.208324,
             'entry': 'directo',
             'fav_win_rate': 0.6785,
             'gap': 0.0478,
             'label': 'hierba rival directo',
             'mean_p_fav': 0.6307,
             'n': 846,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.205568,
             'entry': 'Q',
             'fav_win_rate': 0.6644,
             'gap': 0.0122,
             'label': 'hierba rival Q',
             'mean_p_fav': 0.6522,
             'n': 149,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.211426,
             'entry': 'WC',
             'fav_win_rate': 0.7167,
             'gap': 0.0899,
             'label': 'hierba rival WC',
             'mean_p_fav': 0.6268,
             'n': 60,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.231297,
             'entry': 'LL',
             'fav_win_rate': 0.5455,
             'gap': -0.1132,
             'label': 'hierba rival LL',
             'mean_p_fav': 0.6587,
             'n': 44,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    data = _collect(rows)
    signed, excluded = [], {}
    for period, years in PERIODS:
        recs = []
        for year, p, surface, we, le in data:
            if year in years:
                oe = le if p >= 0.5 else we
                recs.append((p, surface, oe))
        excluded[period] = sum(
            1 for _p, _s, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for surface, sl in SURFACES:
            for code, name in ENTRY_BINS:
                ps = [p for p, s, oe in recs
                      if s == surface and oe == code]
                if ps:
                    signed.append(_cell(
                        f"{sl} rival {name}", surface,
                        name, period, ps))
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
        "proxy": "surface y winner_entry/loser_entry del "
                 "rival (no favorito) reales de la "
                 "fuente; sin proxy",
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
    """Celda real (0-3 dura, 4-7 arcilla, 8-11 hierba;
    rival directo/Q/WC/LL en cada superficie)."""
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
