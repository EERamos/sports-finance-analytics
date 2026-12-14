"""Error del ensamble por transicion x entrada del rival
(ola 71), real, proxy declarado.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce transicion
(proxy declarado de mes de inicio del torneo en
abril/junio/julio, ola 48; resto estable) x tipo de
entrada DEL RIVAL, el no favorito (directo/Q/WC/LL,
campos reales winner_entry/loser_entry). Distinto de
superficie x entrada del rival (ola 70), de superficie
x transicion (ola 69) y de transicion sola (ola 48):
aqui se pregunta si la prima del rival Q vive en los
meses de cambio de superficie o en los estables.
Muestra comun 19.732; rivales con otro codigo (175
validacion, 205 test) fuera de las ocho celdas,
declarado. Ninguna celda vacia; la mas chica es
transicion rival LL en validacion (n=79).

Titular honesto: contra rival Q el favorito rinde por
debajo de lo declarado en las cuatro celdas, pero la
brecha vive en estable y se apaga en transicion.
Estable rival Q: -1,82 pp validacion (n=874) a -4,15 pp
test (n=1.088, Brier 0,221075); transicion rival Q:
-1,91 pp (n=300) a -0,18 pp test (n=441, Brier
0,217436). Rival WC parte el signo por transicion y
replica: transicion +5,11/+7,96 pp (n=144/178) contra
estable -1,67/-1,31 pp (n=353/553). Rival directo
positivo en las cuatro celdas; estable rival LL se
apaga (+6,24 a +0,02 pp). Confusores: transicion es
proxy de calendario correlacionado con superficie y
formato, entrada del rival correlacionada con la del
favorito, sin intervalos; diagnostico, no
recalibracion validada.
Regenerable: python3 -m crossover
--export-transition-opponent-entry
docs/data/ensemble_transition_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

TRANSITION_MONTHS = (4, 6, 7)
LABELS = tuple(f"{t} rival {name}"
               for t in ("transición", "estable")
               for _c, name in ENTRY_BINS)

# Tabla real derivada de la cache hermana; regenerable con
# python3 -m crossover --export-transition-opponent-entry.
REAL = {'bins': [{'brier': 0.228826,
           'entry': 'Q',
           'fav_win_rate': 0.63,
           'gap': -0.0191,
           'label': 'transición rival Q',
           'mean_p_fav': 0.6491,
           'n': 300,
           'period': 'validación 2018-2021',
           'transition': True},
          {'brier': 0.213187,
           'entry': 'Q',
           'fav_win_rate': 0.6419,
           'gap': -0.0182,
           'label': 'estable rival Q',
           'mean_p_fav': 0.6601,
           'n': 874,
           'period': 'validación 2018-2021',
           'transition': False},
          {'brier': 0.217436,
           'entry': 'Q',
           'fav_win_rate': 0.6553,
           'gap': -0.0018,
           'label': 'transición rival Q',
           'mean_p_fav': 0.6571,
           'n': 441,
           'period': 'test 2022-2026',
           'transition': True},
          {'brier': 0.221075,
           'entry': 'Q',
           'fav_win_rate': 0.6278,
           'gap': -0.0415,
           'label': 'estable rival Q',
           'mean_p_fav': 0.6693,
           'n': 1088,
           'period': 'test 2022-2026',
           'transition': False}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 205,
                    'validación 2018-2021': 175},
 'headline': [{'brier': 0.217584,
               'entry': 'directo',
               'fav_win_rate': 0.6395,
               'gap': 0.0108,
               'label': 'transición rival directo',
               'mean_p_fav': 0.6287,
               'n': 2297,
               'period': 'test 2022-2026',
               'transition': True},
              {'brier': 0.217436,
               'entry': 'Q',
               'fav_win_rate': 0.6553,
               'gap': -0.0018,
               'label': 'transición rival Q',
               'mean_p_fav': 0.6571,
               'n': 441,
               'period': 'test 2022-2026',
               'transition': True},
              {'brier': 0.195498,
               'entry': 'WC',
               'fav_win_rate': 0.7191,
               'gap': 0.0796,
               'label': 'transición rival WC',
               'mean_p_fav': 0.6395,
               'n': 178,
               'period': 'test 2022-2026',
               'transition': True},
              {'brier': 0.213642,
               'entry': 'LL',
               'fav_win_rate': 0.6557,
               'gap': 0.0145,
               'label': 'transición rival LL',
               'mean_p_fav': 0.6412,
               'n': 122,
               'period': 'test 2022-2026',
               'transition': True},
              {'brier': 0.210859,
               'entry': 'directo',
               'fav_win_rate': 0.6583,
               'gap': 0.0167,
               'label': 'estable rival directo',
               'mean_p_fav': 0.6416,
               'n': 6132,
               'period': 'test 2022-2026',
               'transition': False},
              {'brier': 0.221075,
               'entry': 'Q',
               'fav_win_rate': 0.6278,
               'gap': -0.0415,
               'label': 'estable rival Q',
               'mean_p_fav': 0.6693,
               'n': 1088,
               'period': 'test 2022-2026',
               'transition': False},
              {'brier': 0.217706,
               'entry': 'WC',
               'fav_win_rate': 0.642,
               'gap': -0.0131,
               'label': 'estable rival WC',
               'mean_p_fav': 0.6551,
               'n': 553,
               'period': 'test 2022-2026',
               'transition': False},
              {'brier': 0.217361,
               'entry': 'LL',
               'fav_win_rate': 0.6716,
               'gap': 0.0002,
               'label': 'estable rival LL',
               'mean_p_fav': 0.6714,
               'n': 271,
               'period': 'test 2022-2026',
               'transition': False}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'transicion = proxy declarado de mes de inicio '
          'del torneo (tourney_date) en abril/junio/julio '
          '(ola 48), resto estable; '
          'winner_entry/loser_entry del rival (no '
          'favorito) reales de la fuente',
 'sample': 19732,
 'signed': [{'brier': 0.222273,
             'entry': 'directo',
             'fav_win_rate': 0.6267,
             'gap': 0.0033,
             'label': 'transición rival directo',
             'mean_p_fav': 0.6234,
             'n': 1594,
             'period': 'validación 2018-2021',
             'transition': True},
            {'brier': 0.228826,
             'entry': 'Q',
             'fav_win_rate': 0.63,
             'gap': -0.0191,
             'label': 'transición rival Q',
             'mean_p_fav': 0.6491,
             'n': 300,
             'period': 'validación 2018-2021',
             'transition': True},
            {'brier': 0.209917,
             'entry': 'WC',
             'fav_win_rate': 0.6875,
             'gap': 0.0511,
             'label': 'transición rival WC',
             'mean_p_fav': 0.6364,
             'n': 144,
             'period': 'validación 2018-2021',
             'transition': True},
            {'brier': 0.233929,
             'entry': 'LL',
             'fav_win_rate': 0.6582,
             'gap': 0.0101,
             'label': 'transición rival LL',
             'mean_p_fav': 0.6481,
             'n': 79,
             'period': 'validación 2018-2021',
             'transition': True},
            {'brier': 0.210818,
             'entry': 'directo',
             'fav_win_rate': 0.6631,
             'gap': 0.0254,
             'label': 'estable rival directo',
             'mean_p_fav': 0.6377,
             'n': 4732,
             'period': 'validación 2018-2021',
             'transition': False},
            {'brier': 0.213187,
             'entry': 'Q',
             'fav_win_rate': 0.6419,
             'gap': -0.0182,
             'label': 'estable rival Q',
             'mean_p_fav': 0.6601,
             'n': 874,
             'period': 'validación 2018-2021',
             'transition': False},
            {'brier': 0.212754,
             'entry': 'WC',
             'fav_win_rate': 0.6487,
             'gap': -0.0167,
             'label': 'estable rival WC',
             'mean_p_fav': 0.6654,
             'n': 353,
             'period': 'validación 2018-2021',
             'transition': False},
            {'brier': 0.194411,
             'entry': 'LL',
             'fav_win_rate': 0.7268,
             'gap': 0.0624,
             'label': 'estable rival LL',
             'mean_p_fav': 0.6644,
             'n': 194,
             'period': 'validación 2018-2021',
             'transition': False},
            {'brier': 0.217584,
             'entry': 'directo',
             'fav_win_rate': 0.6395,
             'gap': 0.0108,
             'label': 'transición rival directo',
             'mean_p_fav': 0.6287,
             'n': 2297,
             'period': 'test 2022-2026',
             'transition': True},
            {'brier': 0.217436,
             'entry': 'Q',
             'fav_win_rate': 0.6553,
             'gap': -0.0018,
             'label': 'transición rival Q',
             'mean_p_fav': 0.6571,
             'n': 441,
             'period': 'test 2022-2026',
             'transition': True},
            {'brier': 0.195498,
             'entry': 'WC',
             'fav_win_rate': 0.7191,
             'gap': 0.0796,
             'label': 'transición rival WC',
             'mean_p_fav': 0.6395,
             'n': 178,
             'period': 'test 2022-2026',
             'transition': True},
            {'brier': 0.213642,
             'entry': 'LL',
             'fav_win_rate': 0.6557,
             'gap': 0.0145,
             'label': 'transición rival LL',
             'mean_p_fav': 0.6412,
             'n': 122,
             'period': 'test 2022-2026',
             'transition': True},
            {'brier': 0.210859,
             'entry': 'directo',
             'fav_win_rate': 0.6583,
             'gap': 0.0167,
             'label': 'estable rival directo',
             'mean_p_fav': 0.6416,
             'n': 6132,
             'period': 'test 2022-2026',
             'transition': False},
            {'brier': 0.221075,
             'entry': 'Q',
             'fav_win_rate': 0.6278,
             'gap': -0.0415,
             'label': 'estable rival Q',
             'mean_p_fav': 0.6693,
             'n': 1088,
             'period': 'test 2022-2026',
             'transition': False},
            {'brier': 0.217706,
             'entry': 'WC',
             'fav_win_rate': 0.642,
             'gap': -0.0131,
             'label': 'estable rival WC',
             'mean_p_fav': 0.6551,
             'n': 553,
             'period': 'test 2022-2026',
             'transition': False},
            {'brier': 0.217361,
             'entry': 'LL',
             'fav_win_rate': 0.6716,
             'gap': 0.0002,
             'label': 'estable rival LL',
             'mean_p_fav': 0.6714,
             'n': 271,
             'period': 'test 2022-2026',
             'transition': False}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via '
           'espejo Aneeshers/tennis-sackmann-archive '
           '(cache repo hermano)',
 'weights': {'elo': 0.5,
             'rank': 0.05,
             'serve_return': 0.45}}

def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mes de
    inicio, entrada_g, entrada_p) de la muestra comun."""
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
                month = int(r["tourney_date"][4:6])
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, month,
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


def _cell(label, transition, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "transition": transition,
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
        for year, p, month, we, le in data:
            if year in years:
                oe = le if p >= 0.5 else we
                recs.append((p, month in TRANSITION_MONTHS,
                             oe))
        excluded[period] = sum(
            1 for _p, _t, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for transition, tl in ((True, "transición"),
                               (False, "estable")):
            for code, name in ENTRY_BINS:
                ps = [p for p, tr, oe in recs
                      if tr == transition and oe == code]
                if ps:
                    signed.append(_cell(
                        f"{tl} rival {name}", transition,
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
        "proxy": "transicion = proxy declarado de mes de "
                 "inicio del torneo (tourney_date) en "
                 "abril/junio/julio (ola 48), resto "
                 "estable; winner_entry/loser_entry del "
                 "rival (no favorito) reales de la fuente",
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
    """Celda real (0-3 transicion rival directo/Q/WC/LL,
    4-7 estable rival directo/Q/WC/LL)."""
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
