"""Error del ensamble por indoor proxy x entrada del
rival (ola 75), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce indoor
proxy (nombre del torneo en la lista declarada
INDOOR_NAMES de la ola 46; la cache NO trae campo
indoor/outdoor, proxy declarado e imperfecto) contra
resto (proxy outdoor/no clasificado: mezcla outdoor
real con indoor no listado), x tipo de entrada DEL
RIVAL, el no favorito (directo/Q/WC/LL, campos reales
winner_entry/loser_entry). Distinto de indoor proxy
solo (ola 46), de cuadro x entrada del rival (ola 74)
y de superficie x indoor proxy (ola 67): aqui se
pregunta si la prima del rival Q vive bajo techo
proxy o en el resto. Muestra comun 19.732; rivales con
otro codigo fuera de las celdas (175 validacion, 205
test), declarado. Ninguna celda vacia; la mas chica es
indoor proxy rival LL en test (n=56).

Titular honesto: la brecha contra rival Q vive en el
resto, no bajo techo proxy. Resto rival Q: -1,75 pp
validacion (n=935) a -3,65 pp test (n=1.331, Brier
0,222270), replica y crece. Indoor proxy rival Q
voltea de -2,22 pp validacion (n=239) a +1,29 pp test
(n=198, Brier 0,204942): no replica. Rival directo es
positivo en ambos lados y periodos (indoor proxy
+4,11/+2,27 pp; resto +1,57/+1,40 pp). Indoor proxy
rival WC voltea de +2,34 a -2,29 pp (n=89/137, chica,
sin titular) y resto rival LL se apaga de +6,32 a
+0,39 pp. Confusores: el proxy por nombre mezcla
torneos y superficies (indoor proxy es casi todo
dura), entrada del rival correlacionada con la del
favorito, sin intervalos; diagnostico, no
recalibracion validada ni prueba causal del techo.
Regenerable: python3 -m crossover
--export-indoor-proxy-opponent-entry
docs/data/ensemble_indoor_proxy_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_indoor_proxy import INDOOR_NAMES
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

INDOOR_BINS = ("indoor proxy (nombre)",
               "resto (proxy outdoor/no clasificado)")
LABELS = tuple(f"{label} rival {name}"
               for label in INDOOR_BINS
               for _e, name in ENTRY_BINS)

REAL = {'bins': [{'brier': 0.215738,
           'entry': 'Q',
           'fav_win_rate': 0.6318,
           'gap': -0.0222,
           'indoor_bin': 'indoor proxy (nombre)',
           'label': 'indoor proxy (nombre) rival Q',
           'mean_p_fav': 0.654,
           'n': 239,
           'period': 'validación 2018-2021'},
          {'brier': 0.217553,
           'entry': 'Q',
           'fav_win_rate': 0.6406,
           'gap': -0.0175,
           'indoor_bin': 'resto (proxy outdoor/no clasificado)',
           'label': 'resto (proxy outdoor/no clasificado) rival Q',
           'mean_p_fav': 0.6581,
           'n': 935,
           'period': 'validación 2018-2021'},
          {'brier': 0.204942,
           'entry': 'Q',
           'fav_win_rate': 0.6869,
           'gap': 0.0129,
           'indoor_bin': 'indoor proxy (nombre)',
           'label': 'indoor proxy (nombre) rival Q',
           'mean_p_fav': 0.674,
           'n': 198,
           'period': 'test 2022-2026'},
          {'brier': 0.22227,
           'entry': 'Q',
           'fav_win_rate': 0.6281,
           'gap': -0.0365,
           'indoor_bin': 'resto (proxy outdoor/no clasificado)',
           'label': 'resto (proxy outdoor/no clasificado) rival Q',
           'mean_p_fav': 0.6646,
           'n': 1331,
           'period': 'test 2022-2026'}],
 'cutoff': '2026-05-25',
 'excluded_other': {'test 2022-2026': 205, 'validación 2018-2021': 175},
 'headline': [{'brier': 0.215024,
               'entry': 'directo',
               'fav_win_rate': 0.6592,
               'gap': 0.0227,
               'indoor_bin': 'indoor proxy (nombre)',
               'label': 'indoor proxy (nombre) rival directo',
               'mean_p_fav': 0.6365,
               'n': 1109,
               'period': 'test 2022-2026'},
              {'brier': 0.204942,
               'entry': 'Q',
               'fav_win_rate': 0.6869,
               'gap': 0.0129,
               'indoor_bin': 'indoor proxy (nombre)',
               'label': 'indoor proxy (nombre) rival Q',
               'mean_p_fav': 0.674,
               'n': 198,
               'period': 'test 2022-2026'},
              {'brier': 0.208279,
               'entry': 'WC',
               'fav_win_rate': 0.6423,
               'gap': -0.0229,
               'indoor_bin': 'indoor proxy (nombre)',
               'label': 'indoor proxy (nombre) rival WC',
               'mean_p_fav': 0.6652,
               'n': 137,
               'period': 'test 2022-2026'},
              {'brier': 0.211004,
               'entry': 'LL',
               'fav_win_rate': 0.6786,
               'gap': 0.0093,
               'indoor_bin': 'indoor proxy (nombre)',
               'label': 'indoor proxy (nombre) rival LL',
               'mean_p_fav': 0.6693,
               'n': 56,
               'period': 'test 2022-2026'},
              {'brier': 0.212338,
               'entry': 'directo',
               'fav_win_rate': 0.6523,
               'gap': 0.014,
               'indoor_bin': 'resto (proxy outdoor/no clasificado)',
               'label': 'resto (proxy outdoor/no clasificado) rival '
                        'directo',
               'mean_p_fav': 0.6383,
               'n': 7320,
               'period': 'test 2022-2026'},
              {'brier': 0.22227,
               'entry': 'Q',
               'fav_win_rate': 0.6281,
               'gap': -0.0365,
               'indoor_bin': 'resto (proxy outdoor/no clasificado)',
               'label': 'resto (proxy outdoor/no clasificado) rival Q',
               'mean_p_fav': 0.6646,
               'n': 1331,
               'period': 'test 2022-2026'},
              {'brier': 0.213225,
               'entry': 'WC',
               'fav_win_rate': 0.665,
               'gap': 0.0169,
               'indoor_bin': 'resto (proxy outdoor/no clasificado)',
               'label': 'resto (proxy outdoor/no clasificado) rival WC',
               'mean_p_fav': 0.6481,
               'n': 594,
               'period': 'test 2022-2026'},
              {'brier': 0.217071,
               'entry': 'LL',
               'fav_win_rate': 0.6647,
               'gap': 0.0039,
               'indoor_bin': 'resto (proxy outdoor/no clasificado)',
               'label': 'resto (proxy outdoor/no clasificado) rival LL',
               'mean_p_fav': 0.6608,
               'n': 337,
               'period': 'test 2022-2026'}],
 'license': 'CC BY-NC-SA 4.0',
 'matches': 31860,
 'proxy': 'indoor/outdoor por tourney_name, lista declarada '
          'INDOOR_NAMES (ola 46); resto = proxy outdoor/no '
          'clasificado; winner_entry/loser_entry del rival (no '
          'favorito) reales de la fuente',
 'sample': 19732,
 'signed': [{'brier': 0.215275,
             'entry': 'directo',
             'fav_win_rate': 0.6664,
             'gap': 0.0411,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival directo',
             'mean_p_fav': 0.6253,
             'n': 1055,
             'period': 'validación 2018-2021'},
            {'brier': 0.215738,
             'entry': 'Q',
             'fav_win_rate': 0.6318,
             'gap': -0.0222,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival Q',
             'mean_p_fav': 0.654,
             'n': 239,
             'period': 'validación 2018-2021'},
            {'brier': 0.206816,
             'entry': 'WC',
             'fav_win_rate': 0.6854,
             'gap': 0.0234,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival WC',
             'mean_p_fav': 0.662,
             'n': 89,
             'period': 'validación 2018-2021'},
            {'brier': 0.206465,
             'entry': 'LL',
             'fav_win_rate': 0.6818,
             'gap': -0.0027,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival LL',
             'mean_p_fav': 0.6845,
             'n': 66,
             'period': 'validación 2018-2021'},
            {'brier': 0.21339,
             'entry': 'directo',
             'fav_win_rate': 0.6515,
             'gap': 0.0157,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival '
                      'directo',
             'mean_p_fav': 0.6358,
             'n': 5271,
             'period': 'validación 2018-2021'},
            {'brier': 0.217553,
             'entry': 'Q',
             'fav_win_rate': 0.6406,
             'gap': -0.0175,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival Q',
             'mean_p_fav': 0.6581,
             'n': 935,
             'period': 'validación 2018-2021'},
            {'brier': 0.213048,
             'entry': 'WC',
             'fav_win_rate': 0.6544,
             'gap': -0.0015,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival WC',
             'mean_p_fav': 0.6559,
             'n': 408,
             'period': 'validación 2018-2021'},
            {'brier': 0.20565,
             'entry': 'LL',
             'fav_win_rate': 0.715,
             'gap': 0.0632,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival LL',
             'mean_p_fav': 0.6518,
             'n': 207,
             'period': 'validación 2018-2021'},
            {'brier': 0.215024,
             'entry': 'directo',
             'fav_win_rate': 0.6592,
             'gap': 0.0227,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival directo',
             'mean_p_fav': 0.6365,
             'n': 1109,
             'period': 'test 2022-2026'},
            {'brier': 0.204942,
             'entry': 'Q',
             'fav_win_rate': 0.6869,
             'gap': 0.0129,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival Q',
             'mean_p_fav': 0.674,
             'n': 198,
             'period': 'test 2022-2026'},
            {'brier': 0.208279,
             'entry': 'WC',
             'fav_win_rate': 0.6423,
             'gap': -0.0229,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival WC',
             'mean_p_fav': 0.6652,
             'n': 137,
             'period': 'test 2022-2026'},
            {'brier': 0.211004,
             'entry': 'LL',
             'fav_win_rate': 0.6786,
             'gap': 0.0093,
             'indoor_bin': 'indoor proxy (nombre)',
             'label': 'indoor proxy (nombre) rival LL',
             'mean_p_fav': 0.6693,
             'n': 56,
             'period': 'test 2022-2026'},
            {'brier': 0.212338,
             'entry': 'directo',
             'fav_win_rate': 0.6523,
             'gap': 0.014,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival '
                      'directo',
             'mean_p_fav': 0.6383,
             'n': 7320,
             'period': 'test 2022-2026'},
            {'brier': 0.22227,
             'entry': 'Q',
             'fav_win_rate': 0.6281,
             'gap': -0.0365,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival Q',
             'mean_p_fav': 0.6646,
             'n': 1331,
             'period': 'test 2022-2026'},
            {'brier': 0.213225,
             'entry': 'WC',
             'fav_win_rate': 0.665,
             'gap': 0.0169,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival WC',
             'mean_p_fav': 0.6481,
             'n': 594,
             'period': 'test 2022-2026'},
            {'brier': 0.217071,
             'entry': 'LL',
             'fav_win_rate': 0.6647,
             'gap': 0.0039,
             'indoor_bin': 'resto (proxy outdoor/no clasificado)',
             'label': 'resto (proxy outdoor/no clasificado) rival LL',
             'mean_p_fav': 0.6608,
             'n': 337,
             'period': 'test 2022-2026'}],
 'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo '
           'Aneeshers/tennis-sackmann-archive (cache repo hermano)',
 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}}
def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, nombre
    del torneo, entrada_g, entrada_p), muestra comun."""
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
                draw = r["tourney_name"]
            except (TypeError, ValueError):
                pass
            else:
                p = grand_prob(p_elo,
                               rank_prob(wr, lr, BETA_RANK),
                               p_sr, FROZEN)
                data.append((year, p, draw,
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


def _indoor_bin(name):
    return INDOOR_BINS[0] if name in INDOOR_NAMES \
        else INDOOR_BINS[1]


def _cell(label, indoor_bin, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "indoor_bin": indoor_bin,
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
        for year, p, name, we, le in data:
            if year in years:
                oe = le if p >= 0.5 else we
                recs.append((p, _indoor_bin(name), oe))
        excluded[period] = sum(
            1 for _p, _l, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for label in INDOOR_BINS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, lv, oe in recs
                      if lv == label and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{label} rival {name}", label,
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
        "proxy": "indoor/outdoor por tourney_name, lista "
                 "declarada INDOOR_NAMES (ola 46); resto = "
                 "proxy outdoor/no clasificado; "
                 "winner_entry/loser_entry del rival (no "
                 "favorito) reales de la fuente",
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


def analyze(index=1):
    """Celda real (0-3 indoor proxy rival directo/Q/WC/LL,
    4-7 resto; filas ausentes = celda vacia, declarado)."""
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
