"""Error del ensamble por superficie x manos (ola 61), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce superficie
(dura/arcilla/hierba, campo real) x cruce de manos
favorito-rival (L-R/R-L/L-L/R-R, campos reales
winner_hand/loser_hand, sin proxy). Distinto de manos
solo (ola 43), formato x manos (ola 52) y superficie x
entrada (ola 60): aqui se pregunta si el hueco entre
zurdos vive en alguna superficie. Muestra comun 19.732;
favoritos con otra mano (0 validacion, 32 test) fuera de
las doce celdas, declarado.

Titular honesto: el hueco L-L se muda de superficie, no
replica en una. Favorito zurdo contra zurdo: dura
-10,59 pp en validacion (n=65) pero -2,30 pp en test
(n=99); arcilla +0,61 pp en validacion (n=94) pero
-10,42 pp en test (n=52, Brier 0,235733); hierba L-L es
minuscula (n=15/20, -0,23 a +6,42 pp) y no se lee. Lo
que si replica es la timidez de hierba en la celda
grande R-R: +3,91 pp validacion (n=613) y +4,74 pp test
(n=823). R-L en arcilla test sube a +5,45 pp (n=445)
tras +0,88 pp en validacion (n=326); L-R queda plano
en test en las tres superficies (+1,19/-0,86/-0,17 pp).
Confusores: superficie correlacionada con formato y
calendario, celdas L-L chicas, sin intervalos por
celda; diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-surface-handedness
docs/data/ensemble_surface_handedness.json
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

SURFACES = (("Hard", "dura"), ("Clay", "arcilla"),
            ("Grass", "hierba"))
MATCHUPS = ("L-R", "R-L", "L-L", "R-R")
LABELS = tuple(f"{sl} {m}" for _s, sl in SURFACES
               for m in MATCHUPS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-handedness.
REAL = {'bins': [{'brier': 0.237518,
           'fav_win_rate': 0.5385,
           'gap': -0.1059,
           'label': 'dura L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.6444,
           'n': 65,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.218434,
           'fav_win_rate': 0.6277,
           'gap': 0.0061,
           'label': 'arcilla L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.6216,
           'n': 94,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.223009,
           'fav_win_rate': 0.6,
           'gap': -0.0023,
           'label': 'hierba L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.6023,
           'n': 15,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'brier': 0.218281,
           'fav_win_rate': 0.6162,
           'gap': -0.023,
           'label': 'dura L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.6392,
           'n': 99,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'brier': 0.235733,
           'fav_win_rate': 0.5192,
           'gap': -0.1042,
           'label': 'arcilla L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.6234,
           'n': 52,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'brier': 0.222614,
           'fav_win_rate': 0.65,
           'gap': 0.0642,
           'label': 'hierba L-L',
           'matchup': 'L-L',
           'mean_p_fav': 0.5858,
           'n': 20,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 32,
                    'validación 2018-2021': 0},
 'headline': [{'brier': 0.224698,
               'fav_win_rate': 0.6418,
               'gap': 0.0119,
               'label': 'dura L-R',
               'matchup': 'L-R',
               'mean_p_fav': 0.6299,
               'n': 723,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.221165,
               'fav_win_rate': 0.6357,
               'gap': -0.019,
               'label': 'dura R-L',
               'matchup': 'R-L',
               'mean_p_fav': 0.6547,
               'n': 785,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.218281,
               'fav_win_rate': 0.6162,
               'gap': -0.023,
               'label': 'dura L-L',
               'matchup': 'L-L',
               'mean_p_fav': 0.6392,
               'n': 99,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.209685,
               'fav_win_rate': 0.6612,
               'gap': 0.0112,
               'label': 'dura R-R',
               'matchup': 'R-R',
               'mean_p_fav': 0.65,
               'n': 5030,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.226881,
               'fav_win_rate': 0.5994,
               'gap': -0.0086,
               'label': 'arcilla L-R',
               'matchup': 'L-R',
               'mean_p_fav': 0.608,
               'n': 352,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.20686,
               'fav_win_rate': 0.6921,
               'gap': 0.0545,
               'label': 'arcilla R-L',
               'matchup': 'R-L',
               'mean_p_fav': 0.6376,
               'n': 445,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.235733,
               'fav_win_rate': 0.5192,
               'gap': -0.1042,
               'label': 'arcilla L-L',
               'matchup': 'L-L',
               'mean_p_fav': 0.6234,
               'n': 52,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.218037,
               'fav_win_rate': 0.6363,
               'gap': -0.0047,
               'label': 'arcilla R-R',
               'matchup': 'R-R',
               'mean_p_fav': 0.641,
               'n': 2656,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.217651,
               'fav_win_rate': 0.6116,
               'gap': -0.0017,
               'label': 'hierba L-R',
               'matchup': 'L-R',
               'mean_p_fav': 0.6133,
               'n': 121,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.216613,
               'fav_win_rate': 0.6644,
               'gap': 0.0319,
               'label': 'hierba R-L',
               'matchup': 'R-L',
               'mean_p_fav': 0.6325,
               'n': 149,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.222614,
               'fav_win_rate': 0.65,
               'gap': 0.0642,
               'label': 'hierba L-L',
               'matchup': 'L-L',
               'mean_p_fav': 0.5858,
               'n': 20,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.205795,
               'fav_win_rate': 0.6865,
               'gap': 0.0474,
               'label': 'hierba R-R',
               'matchup': 'R-R',
               'mean_p_fav': 0.6391,
               'n': 823,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y winner_hand/loser_hand reales de la '
          'fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.212195,
             'fav_win_rate': 0.6235,
             'gap': -0.0071,
             'label': 'dura L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6306,
             'n': 494,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.205041,
             'fav_win_rate': 0.6819,
             'gap': 0.0316,
             'label': 'dura R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6503,
             'n': 635,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.237518,
             'fav_win_rate': 0.5385,
             'gap': -0.1059,
             'label': 'dura L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6444,
             'n': 65,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.213182,
             'fav_win_rate': 0.6597,
             'gap': 0.0147,
             'label': 'dura R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.645,
             'n': 3958,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.208725,
             'fav_win_rate': 0.6576,
             'gap': 0.0193,
             'label': 'arcilla L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6383,
             'n': 330,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.224947,
             'fav_win_rate': 0.6319,
             'gap': 0.0088,
             'label': 'arcilla R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6231,
             'n': 326,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.218434,
             'fav_win_rate': 0.6277,
             'gap': 0.0061,
             'label': 'arcilla L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6216,
             'n': 94,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.218775,
             'fav_win_rate': 0.6396,
             'gap': 0.0078,
             'label': 'arcilla R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.6318,
             'n': 1687,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.220031,
             'fav_win_rate': 0.641,
             'gap': 0.0287,
             'label': 'hierba L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6123,
             'n': 78,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.222212,
             'fav_win_rate': 0.64,
             'gap': -0.003,
             'label': 'hierba R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.643,
             'n': 150,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.223009,
             'fav_win_rate': 0.6,
             'gap': -0.0023,
             'label': 'hierba L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6023,
             'n': 15,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.207932,
             'fav_win_rate': 0.6754,
             'gap': 0.0391,
             'label': 'hierba R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.6363,
             'n': 613,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.224698,
             'fav_win_rate': 0.6418,
             'gap': 0.0119,
             'label': 'dura L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6299,
             'n': 723,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.221165,
             'fav_win_rate': 0.6357,
             'gap': -0.019,
             'label': 'dura R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6547,
             'n': 785,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.218281,
             'fav_win_rate': 0.6162,
             'gap': -0.023,
             'label': 'dura L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6392,
             'n': 99,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.209685,
             'fav_win_rate': 0.6612,
             'gap': 0.0112,
             'label': 'dura R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.65,
             'n': 5030,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.226881,
             'fav_win_rate': 0.5994,
             'gap': -0.0086,
             'label': 'arcilla L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.608,
             'n': 352,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.20686,
             'fav_win_rate': 0.6921,
             'gap': 0.0545,
             'label': 'arcilla R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6376,
             'n': 445,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.235733,
             'fav_win_rate': 0.5192,
             'gap': -0.1042,
             'label': 'arcilla L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.6234,
             'n': 52,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.218037,
             'fav_win_rate': 0.6363,
             'gap': -0.0047,
             'label': 'arcilla R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.641,
             'n': 2656,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.217651,
             'fav_win_rate': 0.6116,
             'gap': -0.0017,
             'label': 'hierba L-R',
             'matchup': 'L-R',
             'mean_p_fav': 0.6133,
             'n': 121,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.216613,
             'fav_win_rate': 0.6644,
             'gap': 0.0319,
             'label': 'hierba R-L',
             'matchup': 'R-L',
             'mean_p_fav': 0.6325,
             'n': 149,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.222614,
             'fav_win_rate': 0.65,
             'gap': 0.0642,
             'label': 'hierba L-L',
             'matchup': 'L-L',
             'mean_p_fav': 0.5858,
             'n': 20,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.205795,
             'fav_win_rate': 0.6865,
             'gap': 0.0474,
             'label': 'hierba R-R',
             'matchup': 'R-R',
             'mean_p_fav': 0.6391,
             'n': 823,
             'period': 'test 2022-2026',
             'surface': 'Grass'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, superficie,
    mano_g, mano_p) de la muestra comun."""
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
                data.append((year, p, r["surface"],
                             (r.get("winner_hand") or "").strip(),
                             (r.get("loser_hand")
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



def _cell(label, surface, matchup, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
            "matchup": matchup, "period": period,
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
        for year, p, surface, wh, lh in data:
            if year in years:
                fav, dog = (wh, lh) if p >= 0.5 else (lh, wh)
                recs.append((p, surface, f"{fav}-{dog}"))
        excluded[period] = sum(
            1 for _p, _s, m in recs if m not in MATCHUPS)
        for surface, sl in SURFACES:
            for matchup in MATCHUPS:
                ps = [p for p, s, m in recs
                      if s == surface and m == matchup]
                if ps:
                    signed.append(_cell(
                        f"{sl} {matchup}", surface, matchup,
                        period, ps))
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "sample": len(data), "signed": signed,
            "excluded_other": excluded,
            "bins": [r for r in signed
                     if r["matchup"] == "L-L"],
            "headline": [r for r in signed
                         if r["period"].startswith("test")]}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = {
        "source": "Jeff Sackmann / Tennis Abstract, ATP, via "
                  "espejo Aneeshers/tennis-sackmann-archive "
                  "(cache repo hermano)",
        "license": "CC BY-NC-SA 4.0",
        "proxy": "surface y winner_hand/loser_hand reales "
                 "de la fuente; sin proxy",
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


def analyze(index=6):
    """Celda real (0-3 dura, 4-7 arcilla, 8-11 hierba;
    L-R/R-L/L-L/R-R en cada superficie)."""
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
