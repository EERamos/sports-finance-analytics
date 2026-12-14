"""El modelo Elo final apilado (ola 18), datos reales.

Cierre de la serie de diseño del rating: K=24 (ola 15) +
decaimiento por inactividad H=8 años (ola 16) + multiplicador
por margen α=0,4 (ola 17) + la última perilla, el contexto.
En tenis no hay localía: la caché Sackmann no trae país del
torneo, solo el IOC del jugador, y mapear torneo->país sería
una tabla externa no verificada aquí, bloqueado y declarado.
El análogo honesto de la ventaja de localía (ola 12, NFL) es
la superficie: cada jugador lleva además un Elo por superficie
(Hard/Clay/Grass; Carpet y vacío, 72 partidos, se tratan como
Hard declarado) y la predicción mezcla diferencias,
diff = (1-w)·diff_general + w·diff_superficie. Ambos ratings
se actualizan con el mismo K·m y decaen igual (declarado antes
de mirar el test; la sensibilidad K_superficie=36 se reporta,
no se selecciona). w se elige en validación 2018-2021
(n=8.465) y se confirma en test 2022-2026 (n=11.305), mismas
convenciones de las olas 15-17 (Sackmann/Tennis Abstract vía
espejo Aneeshers, CC BY-NC-SA 4.0, 31.860 partidos, corte
2026-05-25, puntuado con ambos con 10+ previos).

Titular: la superficie es la perilla grande. La validación
elige w=0,4 y el test confirma Brier 0,21559 contra 0,21717
del apilado sin superficie (+0,00158, ~3x la ganancia del
margen y ~2x la del decaimiento) y 0,21927 del K=32 pelado
de partida: la escalera completa suma +0,00368 en test.
Límites: Elo de superficie arranca en 1500 sin shrinkage por
pocos partidos (un prior mejor podría ganar más); superficie
gruesa (dura indoor/outdoor juntas); tourney_date es inicio
del torneo. Regenerable:
python3 -m crossover --export-final docs/data/elo_final.json
"""
import collections
import json
import math

from .elo_mov import multiplier, set_margin
from .rating_decay import DEFAULT_CACHE, _load, _ordinal

K_FIXED = 24
HALF_LIFE = 8
ALPHA = 0.4
W_GRID = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6)

REAL = {
    "source": "Jeff Sackmann / Tennis Abstract, ATP, vía espejo "
              "Aneeshers/tennis-sackmann-archive (caché repo hermano)",
    "license": "CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "matches": 31860,
    "k": 24, "half_life_years": 8, "alpha": 0.4,
    "validation": {"period": "2018-2021", "n": 8465},
    "test": {"period": "2022-2026", "n": 11305},
    "rows": [{'w': 0.0, 'val_brier': 0.21757, 'val_log_loss': 0.62276, 'test_brier': 0.21717, 'test_log_loss': 0.62261, 'test_accuracy': 0.6456}, {'w': 0.1, 'val_brier': 0.21673, 'val_log_loss': 0.62085, 'test_brier': 0.21623, 'test_log_loss': 0.62036, 'test_accuracy': 0.6455}, {'w': 0.2, 'val_brier': 0.21622, 'val_log_loss': 0.61973, 'test_brier': 0.21575, 'test_log_loss': 0.61922, 'test_accuracy': 0.6495}, {'w': 0.3, 'val_brier': 0.21597, 'val_log_loss': 0.61922, 'test_brier': 0.21556, 'test_log_loss': 0.61879, 'test_accuracy': 0.649}, {'w': 0.4, 'val_brier': 0.21594, 'val_log_loss': 0.61919, 'test_brier': 0.21559, 'test_log_loss': 0.61887, 'test_accuracy': 0.6479}, {'w': 0.5, 'val_brier': 0.21609, 'val_log_loss': 0.6196, 'test_brier': 0.21581, 'test_log_loss': 0.61936, 'test_accuracy': 0.648}, {'w': 0.6, 'val_brier': 0.21641, 'val_log_loss': 0.6204, 'test_brier': 0.21619, 'test_log_loss': 0.62023, 'test_accuracy': 0.6455}],
    "ladder": [{'label': 'K=32 pelado', 'val_brier': 0.21879, 'test_brier': 0.21927, 'test_accuracy': 0.641}, {'label': 'K=24 (ola 15)', 'val_brier': 0.21848, 'test_brier': 0.21855, 'test_accuracy': 0.6414}, {'label': '+ decaimiento H=8 (ola 16)', 'val_brier': 0.2181, 'test_brier': 0.21771, 'test_accuracy': 0.6419}, {'label': '+ margen α=0,4 (ola 17)', 'val_brier': 0.21757, 'test_brier': 0.21717, 'test_accuracy': 0.6456}, {'label': '+ superficie w=0,4 (ola 18)', 'val_brier': 0.21594, 'test_brier': 0.21559, 'test_accuracy': 0.6479}],
    "sensitivity": [{'label': 'K superficie=36, w=0,4', 'val_brier': 0.21569, 'test_brier': 0.21574}, {'label': 'superficie sin margen', 'val_brier': 0.21664, 'test_brier': 0.21624}, {'label': 'superficie sin decaimiento', 'val_brier': 0.2165, 'test_brier': 0.2169}],
}


def blended_diff(diff_overall, diff_surface, w):
    """diff = (1-w)·general + w·superficie; w fuera de [0,1] no."""
    if not 0.0 <= w <= 1.0:
        raise ValueError("w en [0,1]")
    return (1.0 - w) * diff_overall + w * diff_surface


def _score(rows, k=K_FIXED, half_life=HALF_LIFE, alpha=ALPHA,
           w=0.0, surface_k=None):
    elo, surf, last = {}, {}, {}
    played = collections.Counter()
    agg = {"val": [0.0, 0.0, 0, 0], "test": [0.0, 0.0, 0, 0]}
    sk = surface_k or k
    for r in rows:
        t = _ordinal(r["tourney_date"])
        for pid in (r["winner_id"], r["loser_id"]):
            if pid in elo and half_life:
                days = max(0, t - last[pid])
                f = 0.5 ** (days / (365.25 * half_life))
                elo[pid] = 1500.0 + (elo[pid] - 1500.0) * f
                for s in surf.get(pid, {}):
                    surf[pid][s] = 1500.0 + (surf[pid][s] - 1500.0) * f
            last[pid] = t
        wn, ln = r["winner_id"], r["loser_id"]
        s = r["surface"] if r["surface"] in ("Hard", "Clay", "Grass") \
            else "Hard"
        ew, el = elo.get(wn, 1500.0), elo.get(ln, 1500.0)
        sw = surf.get(wn, {}).get(s, 1500.0)
        sl = surf.get(ln, {}).get(s, 1500.0)
        diff = blended_diff(ew - el, sw - sl, w)
        p = 1.0 / (1.0 + 10.0 ** (-diff / 400.0))
        period = "val" if "20180101" <= r["tourney_date"] < "20220101" \
            else "test" if r["tourney_date"] >= "20220101" else None
        if period and played[wn] >= 10 and played[ln] >= 10:
            a = agg[period]
            a[0] += (p - 1.0) ** 2
            a[1] += -math.log(max(p, 1e-12))
            a[2] += 1
            a[3] += p > 0.5
        m = multiplier(alpha, r["_margin"])
        elo[wn] = ew + k * m * (1.0 - p)
        elo[ln] = el - k * m * (1.0 - p)
        surf.setdefault(wn, {})[s] = sw + sk * m * (1.0 - p)
        surf.setdefault(ln, {})[s] = sl - sk * m * (1.0 - p)
        played[wn] += 1
        played[ln] += 1
    return {name: {"n": a[2], "brier": round(a[0] / a[2], 5),
                   "log_loss": round(a[1] / a[2], 5),
                   "accuracy": round(a[3] / a[2], 4)}
            for name, a in agg.items()}


def compute(cache_dir=DEFAULT_CACHE):
    rows = _load(cache_dir)
    for r in rows:
        r["_margin"] = set_margin(r["score"])
    table = []
    for w in W_GRID:
        s = _score(rows, w=w)
        table.append({"w": w, "val_brier": s["val"]["brier"],
                      "val_log_loss": s["val"]["log_loss"],
                      "test_brier": s["test"]["brier"],
                      "test_log_loss": s["test"]["log_loss"],
                      "test_accuracy": s["test"]["accuracy"]})
    ladder = []
    for label, kw in (("K=32 pelado", dict(k=32, half_life=None,
                                           alpha=0.0)),
                      ("K=24 (ola 15)", dict(half_life=None, alpha=0.0)),
                      ("+ decaimiento H=8 (ola 16)", dict(alpha=0.0)),
                      ("+ margen α=0,4 (ola 17)", dict()),
                      ("+ superficie w=0,4 (ola 18)", dict(w=0.4))):
        s = _score(rows, **kw)
        ladder.append({"label": label, "val_brier": s["val"]["brier"],
                       "test_brier": s["test"]["brier"],
                       "test_accuracy": s["test"]["accuracy"]})
    sens = []
    for label, kw in (("K superficie=36, w=0,4",
                       dict(w=0.4, surface_k=36)),
                      ("superficie sin margen", dict(w=0.4, alpha=0.0)),
                      ("superficie sin decaimiento",
                       dict(w=0.4, half_life=None))):
        s = _score(rows, **kw)
        sens.append({"label": label, "val_brier": s["val"]["brier"],
                     "test_brier": s["test"]["brier"]})
    return {"matches": len(rows),
            "cutoff": max(r["tourney_date"] for r in rows),
            "rows": table, "ladder": ladder, "sensitivity": sens}


def export_from_sibling(cache_dir, out_path):
    data = compute(cache_dir)
    payload = dict(REAL)
    payload.update({"matches": data["matches"],
                    "cutoff": f"{data['cutoff'][:4]}-"
                              f"{data['cutoff'][4:6]}-"
                              f"{data['cutoff'][6:]}",
                    "rows": data["rows"], "ladder": data["ladder"],
                    "sensitivity": data["sensitivity"]})
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(w=0.4):
    """Fila real para un w + óptimos y ganancia del apilado."""
    rows = REAL["rows"]
    by_w = {r["w"]: r for r in rows}
    if w not in by_w:
        raise ValueError(f"w fuera de la rejilla {W_GRID}")
    return {"w": w, "row": by_w[w], "no_surface": by_w[0.0],
            "best_validation": min(rows, key=lambda r: r["val_brier"]),
            "best_test": min(rows, key=lambda r: r["test_brier"]),
            "test_gain_vs_no_surface":
                by_w[0.0]["test_brier"] - by_w[w]["test_brier"],
            "ladder": REAL["ladder"],
            "ladder_total_gain": REAL["ladder"][0]["test_brier"]
            - REAL["ladder"][-1]["test_brier"]}
