"""Error del ensamble por temporada x entrada del rival
(ola 77), real.

Misma muestra comun ATP (Sackmann CC BY-NC-SA 4.0, cache
hermana, corte 2026-05-25, 31.860 partidos), pesos
congelados 0,50/0,05/0,45, sin recalibrar, validacion
2018-2021 / test 2022-2026 declarados. Cruce temporada
(trimestre de calendario del mes de inicio del torneo,
tourney_date, declarado: ene-mar, abr-jun, jul-sep,
oct-dic; un torneo que cruza de mes atribuye todos sus
partidos al mes de inicio, no al dia real) x tipo de
entrada DEL RIVAL, el no favorito (directo/Q/WC/LL,
campos reales winner_entry/loser_entry). Distinto de
mes x entrada del rival (ola 76, 48 celdas finas), de
mes/temporada solo (ola 47) y de formato x temporada
(ola anterior de bestof). Muestra comun 19.732; rivales
con otro codigo fuera de las celdas (175 validacion,
205 test), declarado. Ninguna celda vacia de las 16 por
periodo; la mas chica es oct-dic rival LL en test
(n=45), declarado.

Titular honesto: contra rival Q el favorito rinde por
debajo de lo declarado en las 4 temporadas de test.
Jul-sep rival Q replica negativo (-5,70 pp validacion
n=361 a -4,98 pp test n=355, Brier 0,223807) y ene-mar
rival Q tambien (-1,86 a -3,82 pp, n=332/531). Abr-jun
rival Q voltea (+1,59 a -1,37 pp) y oct-dic rival Q
tambien, chico (+0,20 a -0,93 pp). Rival directo es
positivo en las 4 temporadas de test. Al agregar por
trimestre la brecha Q no se apaga: se ordena. Confusores:
temporada gruesa que mezcla superficies, niveles y
torneos; mes de inicio (no dia del partido); entrada del
rival correlacionada con la del favorito; sin intervalos;
diagnostico, no recalibracion validada ni prueba causal
de la temporada.
Regenerable: python3 -m crossover
--export-season-opponent-entry
docs/data/ensemble_season_opponent_entry.json
"""
import collections
import json

from .elo_ensemble import rank_prob
from .elo_final import ALPHA, HALF_LIFE, K_FIXED
from .elo_mov import multiplier, set_margin
from .ensemble_format_gap import _metrics
from .ensemble_month_season import SEASONS, _season
from .ensemble_surface_entry import ENTRY_BINS, PERIODS
from .ensemble_weights_by_year import FROZEN, _num
from .grand_ensemble import (BETA_RANK, BETA_SR, K_SR,
                             W_SURFACE, grand_prob)
from .rating_decay import DEFAULT_CACHE, _load, _ordinal
from .serve_return import match_prob, serve_point_prob

LABELS = tuple(f"{season} rival {name}"
               for season in SEASONS
               for _e, name in ENTRY_BINS)

REAL = {'source': 'Jeff Sackmann / Tennis Abstract, ATP, via espejo Aneeshers/tennis-sackmann-archive (cache repo hermano)', 'license': 'CC BY-NC-SA 4.0', 'proxy': 'temporada = trimestre de calendario del mes de inicio del torneo (tourney_date, declarado: ene-mar/abr-jun/jul-sep/oct-dic; un torneo que cruza de mes atribuye todos sus partidos al mes de inicio); winner_entry/loser_entry del rival (no favorito) reales de la fuente', 'weights': {'elo': 0.5, 'rank': 0.05, 'serve_return': 0.45}, 'matches': 31860, 'cutoff': '2026-05-25', 'sample': 19732, 'signed': [{'label': 'ene-mar rival directo', 'season': 'ene-mar', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1935, 'brier': 0.216904, 'fav_win_rate': 0.6403, 'mean_p_fav': 0.6387, 'gap': 0.0016}, {'label': 'ene-mar rival Q', 'season': 'ene-mar', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 332, 'brier': 0.22052, 'fav_win_rate': 0.6386, 'mean_p_fav': 0.6572, 'gap': -0.0186}, {'label': 'ene-mar rival WC', 'season': 'ene-mar', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 144, 'brier': 0.230535, 'fav_win_rate': 0.625, 'mean_p_fav': 0.659, 'gap': -0.034}, {'label': 'ene-mar rival LL', 'season': 'ene-mar', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 66, 'brier': 0.171466, 'fav_win_rate': 0.8182, 'mean_p_fav': 0.6567, 'gap': 0.1615}, {'label': 'abr-jun rival directo', 'season': 'abr-jun', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1545, 'brier': 0.212291, 'fav_win_rate': 0.6537, 'mean_p_fav': 0.6295, 'gap': 0.0242}, {'label': 'abr-jun rival Q', 'season': 'abr-jun', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 299, 'brier': 0.210309, 'fav_win_rate': 0.6756, 'mean_p_fav': 0.6597, 'gap': 0.0159}, {'label': 'abr-jun rival WC', 'season': 'abr-jun', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 133, 'brier': 0.210103, 'fav_win_rate': 0.6692, 'mean_p_fav': 0.6468, 'gap': 0.0224}, {'label': 'abr-jun rival LL', 'season': 'abr-jun', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 75, 'brier': 0.211819, 'fav_win_rate': 0.7067, 'mean_p_fav': 0.6466, 'gap': 0.0601}, {'label': 'jul-sep rival directo', 'season': 'jul-sep', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 1899, 'brier': 0.214031, 'fav_win_rate': 0.6551, 'mean_p_fav': 0.6323, 'gap': 0.0228}, {'label': 'jul-sep rival Q', 'season': 'jul-sep', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 361, 'brier': 0.223268, 'fav_win_rate': 0.6011, 'mean_p_fav': 0.6581, 'gap': -0.057}, {'label': 'jul-sep rival WC', 'season': 'jul-sep', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 148, 'brier': 0.205405, 'fav_win_rate': 0.6622, 'mean_p_fav': 0.6563, 'gap': 0.0059}, {'label': 'jul-sep rival LL', 'season': 'jul-sep', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 79, 'brier': 0.232415, 'fav_win_rate': 0.6203, 'mean_p_fav': 0.6557, 'gap': -0.0354}, {'label': 'oct-dic rival directo', 'season': 'oct-dic', 'entry': 'directo', 'period': 'validación 2018-2021', 'n': 947, 'brier': 0.208818, 'fav_win_rate': 0.68, 'mean_p_fav': 0.6357, 'gap': 0.0443}, {'label': 'oct-dic rival Q', 'season': 'oct-dic', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 182, 'brier': 0.210326, 'fav_win_rate': 0.6538, 'mean_p_fav': 0.6518, 'gap': 0.002}, {'label': 'oct-dic rival WC', 'season': 'oct-dic', 'entry': 'WC', 'period': 'validación 2018-2021', 'n': 72, 'brier': 0.191522, 'fav_win_rate': 0.7083, 'mean_p_fav': 0.6731, 'gap': 0.0352}, {'label': 'oct-dic rival LL', 'season': 'oct-dic', 'entry': 'LL', 'period': 'validación 2018-2021', 'n': 53, 'brier': 0.200608, 'fav_win_rate': 0.6981, 'mean_p_fav': 0.6878, 'gap': 0.0103}, {'label': 'ene-mar rival directo', 'season': 'ene-mar', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2774, 'brier': 0.210258, 'fav_win_rate': 0.6608, 'mean_p_fav': 0.6415, 'gap': 0.0193}, {'label': 'ene-mar rival Q', 'season': 'ene-mar', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 531, 'brier': 0.223834, 'fav_win_rate': 0.6328, 'mean_p_fav': 0.671, 'gap': -0.0382}, {'label': 'ene-mar rival WC', 'season': 'ene-mar', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 253, 'brier': 0.20629, 'fav_win_rate': 0.6877, 'mean_p_fav': 0.6459, 'gap': 0.0418}, {'label': 'ene-mar rival LL', 'season': 'ene-mar', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 145, 'brier': 0.22065, 'fav_win_rate': 0.669, 'mean_p_fav': 0.6761, 'gap': -0.0071}, {'label': 'abr-jun rival directo', 'season': 'abr-jun', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2441, 'brier': 0.211972, 'fav_win_rate': 0.6559, 'mean_p_fav': 0.6356, 'gap': 0.0203}, {'label': 'abr-jun rival Q', 'season': 'abr-jun', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 459, 'brier': 0.215025, 'fav_win_rate': 0.6514, 'mean_p_fav': 0.6651, 'gap': -0.0137}, {'label': 'abr-jun rival WC', 'season': 'abr-jun', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 194, 'brier': 0.209858, 'fav_win_rate': 0.6804, 'mean_p_fav': 0.6524, 'gap': 0.028}, {'label': 'abr-jun rival LL', 'season': 'abr-jun', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 137, 'brier': 0.216202, 'fav_win_rate': 0.6496, 'mean_p_fav': 0.6482, 'gap': 0.0014}, {'label': 'jul-sep rival directo', 'season': 'jul-sep', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2136, 'brier': 0.215184, 'fav_win_rate': 0.6414, 'mean_p_fav': 0.6352, 'gap': 0.0062}, {'label': 'jul-sep rival Q', 'season': 'jul-sep', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 355, 'brier': 0.223807, 'fav_win_rate': 0.6141, 'mean_p_fav': 0.6639, 'gap': -0.0498}, {'label': 'jul-sep rival WC', 'season': 'jul-sep', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 155, 'brier': 0.21394, 'fav_win_rate': 0.6387, 'mean_p_fav': 0.6418, 'gap': -0.0031}, {'label': 'jul-sep rival LL', 'season': 'jul-sep', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 66, 'brier': 0.208641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6643, 'gap': 0.0024}, {'label': 'oct-dic rival directo', 'season': 'oct-dic', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1078, 'brier': 0.215643, 'fav_win_rate': 0.6512, 'mean_p_fav': 0.6405, 'gap': 0.0107}, {'label': 'oct-dic rival Q', 'season': 'oct-dic', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 184, 'brier': 0.214216, 'fav_win_rate': 0.6467, 'mean_p_fav': 0.656, 'gap': -0.0093}, {'label': 'oct-dic rival WC', 'season': 'oct-dic', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 129, 'brier': 0.225778, 'fav_win_rate': 0.6047, 'mean_p_fav': 0.6716, 'gap': -0.0669}, {'label': 'oct-dic rival LL', 'season': 'oct-dic', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 45, 'brier': 0.212998, 'fav_win_rate': 0.7111, 'mean_p_fav': 0.6554, 'gap': 0.0557}], 'excluded_other': {'validación 2018-2021': 175, 'test 2022-2026': 205}, 'bins': [{'label': 'ene-mar rival Q', 'season': 'ene-mar', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 332, 'brier': 0.22052, 'fav_win_rate': 0.6386, 'mean_p_fav': 0.6572, 'gap': -0.0186}, {'label': 'abr-jun rival Q', 'season': 'abr-jun', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 299, 'brier': 0.210309, 'fav_win_rate': 0.6756, 'mean_p_fav': 0.6597, 'gap': 0.0159}, {'label': 'jul-sep rival Q', 'season': 'jul-sep', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 361, 'brier': 0.223268, 'fav_win_rate': 0.6011, 'mean_p_fav': 0.6581, 'gap': -0.057}, {'label': 'oct-dic rival Q', 'season': 'oct-dic', 'entry': 'Q', 'period': 'validación 2018-2021', 'n': 182, 'brier': 0.210326, 'fav_win_rate': 0.6538, 'mean_p_fav': 0.6518, 'gap': 0.002}, {'label': 'ene-mar rival Q', 'season': 'ene-mar', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 531, 'brier': 0.223834, 'fav_win_rate': 0.6328, 'mean_p_fav': 0.671, 'gap': -0.0382}, {'label': 'abr-jun rival Q', 'season': 'abr-jun', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 459, 'brier': 0.215025, 'fav_win_rate': 0.6514, 'mean_p_fav': 0.6651, 'gap': -0.0137}, {'label': 'jul-sep rival Q', 'season': 'jul-sep', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 355, 'brier': 0.223807, 'fav_win_rate': 0.6141, 'mean_p_fav': 0.6639, 'gap': -0.0498}, {'label': 'oct-dic rival Q', 'season': 'oct-dic', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 184, 'brier': 0.214216, 'fav_win_rate': 0.6467, 'mean_p_fav': 0.656, 'gap': -0.0093}], 'headline': [{'label': 'ene-mar rival directo', 'season': 'ene-mar', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2774, 'brier': 0.210258, 'fav_win_rate': 0.6608, 'mean_p_fav': 0.6415, 'gap': 0.0193}, {'label': 'ene-mar rival Q', 'season': 'ene-mar', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 531, 'brier': 0.223834, 'fav_win_rate': 0.6328, 'mean_p_fav': 0.671, 'gap': -0.0382}, {'label': 'ene-mar rival WC', 'season': 'ene-mar', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 253, 'brier': 0.20629, 'fav_win_rate': 0.6877, 'mean_p_fav': 0.6459, 'gap': 0.0418}, {'label': 'ene-mar rival LL', 'season': 'ene-mar', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 145, 'brier': 0.22065, 'fav_win_rate': 0.669, 'mean_p_fav': 0.6761, 'gap': -0.0071}, {'label': 'abr-jun rival directo', 'season': 'abr-jun', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2441, 'brier': 0.211972, 'fav_win_rate': 0.6559, 'mean_p_fav': 0.6356, 'gap': 0.0203}, {'label': 'abr-jun rival Q', 'season': 'abr-jun', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 459, 'brier': 0.215025, 'fav_win_rate': 0.6514, 'mean_p_fav': 0.6651, 'gap': -0.0137}, {'label': 'abr-jun rival WC', 'season': 'abr-jun', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 194, 'brier': 0.209858, 'fav_win_rate': 0.6804, 'mean_p_fav': 0.6524, 'gap': 0.028}, {'label': 'abr-jun rival LL', 'season': 'abr-jun', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 137, 'brier': 0.216202, 'fav_win_rate': 0.6496, 'mean_p_fav': 0.6482, 'gap': 0.0014}, {'label': 'jul-sep rival directo', 'season': 'jul-sep', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 2136, 'brier': 0.215184, 'fav_win_rate': 0.6414, 'mean_p_fav': 0.6352, 'gap': 0.0062}, {'label': 'jul-sep rival Q', 'season': 'jul-sep', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 355, 'brier': 0.223807, 'fav_win_rate': 0.6141, 'mean_p_fav': 0.6639, 'gap': -0.0498}, {'label': 'jul-sep rival WC', 'season': 'jul-sep', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 155, 'brier': 0.21394, 'fav_win_rate': 0.6387, 'mean_p_fav': 0.6418, 'gap': -0.0031}, {'label': 'jul-sep rival LL', 'season': 'jul-sep', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 66, 'brier': 0.208641, 'fav_win_rate': 0.6667, 'mean_p_fav': 0.6643, 'gap': 0.0024}, {'label': 'oct-dic rival directo', 'season': 'oct-dic', 'entry': 'directo', 'period': 'test 2022-2026', 'n': 1078, 'brier': 0.215643, 'fav_win_rate': 0.6512, 'mean_p_fav': 0.6405, 'gap': 0.0107}, {'label': 'oct-dic rival Q', 'season': 'oct-dic', 'entry': 'Q', 'period': 'test 2022-2026', 'n': 184, 'brier': 0.214216, 'fav_win_rate': 0.6467, 'mean_p_fav': 0.656, 'gap': -0.0093}, {'label': 'oct-dic rival WC', 'season': 'oct-dic', 'entry': 'WC', 'period': 'test 2022-2026', 'n': 129, 'brier': 0.225778, 'fav_win_rate': 0.6047, 'mean_p_fav': 0.6716, 'gap': -0.0669}, {'label': 'oct-dic rival LL', 'season': 'oct-dic', 'entry': 'LL', 'period': 'test 2022-2026', 'n': 45, 'brier': 0.212998, 'fav_win_rate': 0.7111, 'mean_p_fav': 0.6554, 'gap': 0.0557}]}


def _collect(rows):
    """Replay identico al gran ensamble; (ano, p, mes de
    inicio, entrada_g, entrada_p), muestra comun."""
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
                draw = int(r["tourney_date"][4:6])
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



def _cell(label, season, entry, period, ps):
    m = _metrics(ps)
    return {"label": label, "season": season,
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
                recs.append((p, _season(month), oe))
        excluded[period] = sum(
            1 for _p, _l, oe in recs
            if oe not in ("", "Q", "WC", "LL"))
        for season in SEASONS:
            for ecode, name in ENTRY_BINS:
                ps = [p for p, lv, oe in recs
                      if lv == season and oe == ecode]
                if ps:
                    signed.append(_cell(
                        f"{season} rival {name}",
                        season, name, period, ps))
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
        "proxy": "temporada = trimestre de calendario del "
                 "mes de inicio del torneo (tourney_date, "
                 "declarado: ene-mar/abr-jun/jul-sep/"
                 "oct-dic; un torneo que cruza de mes "
                 "atribuye todos sus partidos al mes de "
                 "inicio); winner_entry/loser_entry del "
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


def analyze(index=9):
    """Celda real (temporada x rival directo/Q/WC/LL,
    16 celdas; filas ausentes = celda vacia, declarado)."""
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
