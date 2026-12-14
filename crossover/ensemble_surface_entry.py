"""Error del ensamble por superficie x entrada (ola 60), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce superficie
(dura/arcilla/hierba, campo real) x tipo de entrada DEL
FAVORITO (directo/Q/WC/LL, campos reales, sin proxy).
Distinto de entrada sola (ola 42), formato x entrada
(ola 51) y formato x superficie (ola 49): aqui se
pregunta si la prima del qualifier vive en alguna
superficie o en todas. Muestra comun 19.732; favoritos
con otro codigo (73 validacion, 164 test) fuera de las
doce celdas, declarado.

Titular honesto: la prima Q vive en dura y arcilla; en
hierba la celda Q es chica y ruidosa. Favorito Q test:
dura +8,14 pp (n=192, Brier 0,237020), arcilla +8,90 pp
(n=135, Brier 0,239818), hierba +5,43 pp (n=36); en
validacion dura +9,45 pp (n=160), arcilla +2,18 pp
(n=94), hierba -1,44 pp (n=21): replica dura, arcilla
crece, hierba no se lee. Favorito WC test negativo en
las tres (-1,64 dura n=181, -6,94 arcilla n=100,
-21,51 hierba n=22), pero hierba WC en validacion era
+12,12 pp (n=22): volteo de celda minuscula, declarado,
sin titular. Favorito directo: hierba +4,53 pp test
(n=1.020) tras +3,03 validacion, la timidez de hierba
replica, contra dura +0,62 y arcilla +0,07 en test.
Favorito LL test negativo en las tres superficies
(-1,87/-5,78/-6,32 pp, n=54/25/16); su +14,09 de
arcilla en validacion (n=22) no replica. Confusores:
superficie correlacionada con formato y calendario,
celdas WC/LL/Q de hierba chicas, sin intervalos;
diagnostico, no recalibracion validada.
Regenerable: python3 -m crossover
--export-surface-entry docs/data/ensemble_surface_entry.json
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
ENTRY_BINS = (("", "directo"), ("Q", "Q"), ("WC", "WC"),
              ("LL", "LL"))
LABELS = tuple(f"{sl} {name}" for _s, sl in SURFACES
               for _c, name in ENTRY_BINS)
PERIODS = (("validación 2018-2021", range(2018, 2022)),
           ("test 2022-2026", range(2022, 2027)))

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-surface-entry.
REAL = {'bins': [{'brier': 0.223567,
           'entry': 'Q',
           'fav_win_rate': 0.6625,
           'gap': 0.0945,
           'label': 'dura Q',
           'mean_p_fav': 0.568,
           'n': 160,
           'period': 'validación 2018-2021',
           'surface': 'Hard'},
          {'brier': 0.237704,
           'entry': 'Q',
           'fav_win_rate': 0.5851,
           'gap': 0.0218,
           'label': 'arcilla Q',
           'mean_p_fav': 0.5633,
           'n': 94,
           'period': 'validación 2018-2021',
           'surface': 'Clay'},
          {'brier': 0.247803,
           'entry': 'Q',
           'fav_win_rate': 0.5238,
           'gap': -0.0144,
           'label': 'hierba Q',
           'mean_p_fav': 0.5382,
           'n': 21,
           'period': 'validación 2018-2021',
           'surface': 'Grass'},
          {'brier': 0.23702,
           'entry': 'Q',
           'fav_win_rate': 0.6458,
           'gap': 0.0814,
           'label': 'dura Q',
           'mean_p_fav': 0.5644,
           'n': 192,
           'period': 'test 2022-2026',
           'surface': 'Hard'},
          {'brier': 0.239818,
           'entry': 'Q',
           'fav_win_rate': 0.6444,
           'gap': 0.089,
           'label': 'arcilla Q',
           'mean_p_fav': 0.5554,
           'n': 135,
           'period': 'test 2022-2026',
           'surface': 'Clay'},
          {'brier': 0.243575,
           'entry': 'Q',
           'fav_win_rate': 0.6111,
           'gap': 0.0543,
           'label': 'hierba Q',
           'mean_p_fav': 0.5568,
           'n': 36,
           'period': 'test 2022-2026',
           'surface': 'Grass'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 164,
                    'validación 2018-2021': 73},
 'headline': [{'brier': 0.210794,
               'entry': 'directo',
               'fav_win_rate': 0.6596,
               'gap': 0.0062,
               'label': 'dura directo',
               'mean_p_fav': 0.6534,
               'n': 6131,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.23702,
               'entry': 'Q',
               'fav_win_rate': 0.6458,
               'gap': 0.0814,
               'label': 'dura Q',
               'mean_p_fav': 0.5644,
               'n': 192,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.237785,
               'entry': 'WC',
               'fav_win_rate': 0.5856,
               'gap': -0.0164,
               'label': 'dura WC',
               'mean_p_fav': 0.602,
               'n': 181,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.238628,
               'entry': 'LL',
               'fav_win_rate': 0.5556,
               'gap': -0.0187,
               'label': 'dura LL',
               'mean_p_fav': 0.5743,
               'n': 54,
               'period': 'test 2022-2026',
               'surface': 'Hard'},
              {'brier': 0.214659,
               'entry': 'directo',
               'fav_win_rate': 0.6437,
               'gap': 0.0007,
               'label': 'arcilla directo',
               'mean_p_fav': 0.643,
               'n': 3211,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.239818,
               'entry': 'Q',
               'fav_win_rate': 0.6444,
               'gap': 0.089,
               'label': 'arcilla Q',
               'mean_p_fav': 0.5554,
               'n': 135,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.253762,
               'entry': 'WC',
               'fav_win_rate': 0.52,
               'gap': -0.0694,
               'label': 'arcilla WC',
               'mean_p_fav': 0.5894,
               'n': 100,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.252192,
               'entry': 'LL',
               'fav_win_rate': 0.52,
               'gap': -0.0578,
               'label': 'arcilla LL',
               'mean_p_fav': 0.5778,
               'n': 25,
               'period': 'test 2022-2026',
               'surface': 'Clay'},
              {'brier': 0.206453,
               'entry': 'directo',
               'fav_win_rate': 0.6853,
               'gap': 0.0453,
               'label': 'hierba directo',
               'mean_p_fav': 0.64,
               'n': 1020,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.243575,
               'entry': 'Q',
               'fav_win_rate': 0.6111,
               'gap': 0.0543,
               'label': 'hierba Q',
               'mean_p_fav': 0.5568,
               'n': 36,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.258754,
               'entry': 'WC',
               'fav_win_rate': 0.3636,
               'gap': -0.2151,
               'label': 'hierba WC',
               'mean_p_fav': 0.5787,
               'n': 22,
               'period': 'test 2022-2026',
               'surface': 'Grass'},
              {'brier': 0.237234,
               'entry': 'LL',
               'fav_win_rate': 0.5,
               'gap': -0.0632,
               'label': 'hierba LL',
               'mean_p_fav': 0.5632,
               'n': 16,
               'period': 'test 2022-2026',
               'surface': 'Grass'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'surface y winner_entry/loser_entry del favorito '
          'reales de la fuente; sin proxy',
 'sample': 19732,
 'signed': [{'brier': 0.210955,
             'entry': 'directo',
             'fav_win_rate': 0.6604,
             'gap': 0.011,
             'label': 'dura directo',
             'mean_p_fav': 0.6494,
             'n': 4765,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.223567,
             'entry': 'Q',
             'fav_win_rate': 0.6625,
             'gap': 0.0945,
             'label': 'dura Q',
             'mean_p_fav': 0.568,
             'n': 160,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.238821,
             'entry': 'WC',
             'fav_win_rate': 0.5797,
             'gap': -0.0091,
             'label': 'dura WC',
             'mean_p_fav': 0.5888,
             'n': 138,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.244751,
             'entry': 'LL',
             'fav_win_rate': 0.5128,
             'gap': -0.0501,
             'label': 'dura LL',
             'mean_p_fav': 0.5629,
             'n': 39,
             'period': 'validación 2018-2021',
             'surface': 'Hard'},
            {'brier': 0.216139,
             'entry': 'directo',
             'fav_win_rate': 0.6468,
             'gap': 0.0108,
             'label': 'arcilla directo',
             'mean_p_fav': 0.636,
             'n': 2265,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.237704,
             'entry': 'Q',
             'fav_win_rate': 0.5851,
             'gap': 0.0218,
             'label': 'arcilla Q',
             'mean_p_fav': 0.5633,
             'n': 94,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.259667,
             'entry': 'WC',
             'fav_win_rate': 0.425,
             'gap': -0.1503,
             'label': 'arcilla WC',
             'mean_p_fav': 0.5753,
             'n': 40,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.235436,
             'entry': 'LL',
             'fav_win_rate': 0.6818,
             'gap': 0.1409,
             'label': 'arcilla LL',
             'mean_p_fav': 0.5409,
             'n': 22,
             'period': 'validación 2018-2021',
             'surface': 'Clay'},
            {'brier': 0.211111,
             'entry': 'directo',
             'fav_win_rate': 0.6687,
             'gap': 0.0303,
             'label': 'hierba directo',
             'mean_p_fav': 0.6384,
             'n': 803,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.247803,
             'entry': 'Q',
             'fav_win_rate': 0.5238,
             'gap': -0.0144,
             'label': 'hierba Q',
             'mean_p_fav': 0.5382,
             'n': 21,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.192459,
             'entry': 'WC',
             'fav_win_rate': 0.7273,
             'gap': 0.1212,
             'label': 'hierba WC',
             'mean_p_fav': 0.6061,
             'n': 22,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.281683,
             'entry': 'LL',
             'fav_win_rate': 0.3333,
             'gap': -0.2291,
             'label': 'hierba LL',
             'mean_p_fav': 0.5624,
             'n': 3,
             'period': 'validación 2018-2021',
             'surface': 'Grass'},
            {'brier': 0.210794,
             'entry': 'directo',
             'fav_win_rate': 0.6596,
             'gap': 0.0062,
             'label': 'dura directo',
             'mean_p_fav': 0.6534,
             'n': 6131,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.23702,
             'entry': 'Q',
             'fav_win_rate': 0.6458,
             'gap': 0.0814,
             'label': 'dura Q',
             'mean_p_fav': 0.5644,
             'n': 192,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.237785,
             'entry': 'WC',
             'fav_win_rate': 0.5856,
             'gap': -0.0164,
             'label': 'dura WC',
             'mean_p_fav': 0.602,
             'n': 181,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.238628,
             'entry': 'LL',
             'fav_win_rate': 0.5556,
             'gap': -0.0187,
             'label': 'dura LL',
             'mean_p_fav': 0.5743,
             'n': 54,
             'period': 'test 2022-2026',
             'surface': 'Hard'},
            {'brier': 0.214659,
             'entry': 'directo',
             'fav_win_rate': 0.6437,
             'gap': 0.0007,
             'label': 'arcilla directo',
             'mean_p_fav': 0.643,
             'n': 3211,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.239818,
             'entry': 'Q',
             'fav_win_rate': 0.6444,
             'gap': 0.089,
             'label': 'arcilla Q',
             'mean_p_fav': 0.5554,
             'n': 135,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.253762,
             'entry': 'WC',
             'fav_win_rate': 0.52,
             'gap': -0.0694,
             'label': 'arcilla WC',
             'mean_p_fav': 0.5894,
             'n': 100,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.252192,
             'entry': 'LL',
             'fav_win_rate': 0.52,
             'gap': -0.0578,
             'label': 'arcilla LL',
             'mean_p_fav': 0.5778,
             'n': 25,
             'period': 'test 2022-2026',
             'surface': 'Clay'},
            {'brier': 0.206453,
             'entry': 'directo',
             'fav_win_rate': 0.6853,
             'gap': 0.0453,
             'label': 'hierba directo',
             'mean_p_fav': 0.64,
             'n': 1020,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.243575,
             'entry': 'Q',
             'fav_win_rate': 0.6111,
             'gap': 0.0543,
             'label': 'hierba Q',
             'mean_p_fav': 0.5568,
             'n': 36,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.258754,
             'entry': 'WC',
             'fav_win_rate': 0.3636,
             'gap': -0.2151,
             'label': 'hierba WC',
             'mean_p_fav': 0.5787,
             'n': 22,
             'period': 'test 2022-2026',
             'surface': 'Grass'},
            {'brier': 0.237234,
             'entry': 'LL',
             'fav_win_rate': 0.5,
             'gap': -0.0632,
             'label': 'hierba LL',
             'mean_p_fav': 0.5632,
             'n': 16,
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
    entrada_g, entrada_p) de la muestra comun."""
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



def _cell(label, surface, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "surface": surface,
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
        for year, p, surface, we, le in data:
            if year in years:
                fe = we if p >= 0.5 else le
                recs.append((p, surface, fe))
        excluded[period] = sum(
            1 for _p, _s, fe in recs
            if fe not in ("", "Q", "WC", "LL"))
        for surface, sl in SURFACES:
            for code, name in ENTRY_BINS:
                ps = [p for p, s, fe in recs
                      if s == surface and fe == code]
                if ps:
                    signed.append(_cell(
                        f"{sl} {name}", surface, name,
                        period, ps))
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
    """Celda real (0-3 dura, 4-7 arcilla, 8-11 hierba;
    directo/Q/WC/LL en cada superficie)."""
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
