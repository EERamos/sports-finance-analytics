"""Tabla de canje del draft replicada (ola 14), curva REAL, canjes
hipotéticos etiquetados.

La curva es la de la ola 3, sin inventar nada nuevo: nflverse
``draft_picks`` (Pro Football Reference vía nflverse, CC-BY 4.0),
cohorte madura 1980-2015, 10.105 picks; ajuste OLS sobre picks
individuales 1-256: w_av ≈ 77,2212 - 13,2226·ln(pick) (n=9.079).
Normalizada a pick 1 = 1.000 puntos sale una «tabla de canje» tipo
Jimmy Johnson pero estimada de resultados, no de convención:
pick 10 = 606, pick 32 = 407, pick 100 = 211, pick 256 = 50.
``--export-trade`` regenera el JSON desde la caché local de la
ola 3 (draft/cache/, gitignored) y el test lo contrasta.

El canje de ejemplo es HIPOTÉTICO (ningún traspaso histórico se
afirma: verificar paquetes reales exige otra fuente): entregar el
pick 10 (46,8 w_av esperados) por 20+40 (37,6+28,4=66,1) deja un
excedente de +19,3 w_av (+41 %) según la media. La trampa está
declarada: la media aditiva ignora el cupo de plantilla, el salario
de novato (sin datos en la fuente, ola 3) y que el valor de una
estrella no es lineal, P(Pro Bowl) por bucket real: el pick 10
(bucket 6-10) 47,2 % contra 38,3 % (11-20) + 19,3 % (33-64): en
estrellas esperadas el paquete suma 0,58 contra 0,47 (+0,10, mucho
menos que el +41 % en w_av medio). Una tabla, dos
monedas: cantidad de AV o probabilidad de estrella. Educación.
"""
import csv
import gzip
import json
import math
import os

SOURCE = ("nflverse draft_picks (Pro Football Reference vía nflverse), "
          "CC-BY 4.0, cohorte 1980-2015 (ola 3)")
FIT = {"a": 77.2212, "b": -13.2226, "n": 9079, "n_cohort": 10105}
# Buckets reales de la ola 3 (docs/data/draft.json): P(Pro Bowl >=1).
PRO_BOWL_BUCKETS = [(1, 1, 0.6944), (2, 5, 0.5694), (6, 10, 0.4722),
                    (11, 20, 0.3833), (21, 32, 0.2940),
                    (33, 64, 0.1927), (65, 100, 0.1119),
                    (101, 150, 0.0611), (151, 200, 0.0456),
                    (201, 256, 0.0303)]


def pick_value(pick):
    """w_av esperado según el ajuste logarítmico real (pick 1-256)."""
    if not 1 <= pick <= 256:
        raise ValueError("pick en 1..256")
    return max(0.0, FIT["a"] + FIT["b"] * math.log(pick))


def chart_points(pick):
    """Tabla normalizada: pick 1 = 1.000 puntos."""
    return 1000.0 * pick_value(pick) / pick_value(1)


def p_pro_bowl(pick):
    if not 1 <= pick <= 256:
        raise ValueError("pick en 1..256")
    for lo, hi, p in PRO_BOWL_BUCKETS:
        if lo <= pick <= hi:
            return p
    raise AssertionError(pick)


def analyze(give=10, receive_a=20, receive_b=40):
    """Canje HIPOTÉTICO: entregas 1 pick, recibes 1-2 (0 = ninguno)."""
    received = [p for p in (receive_a, receive_b) if p]
    if not received:
        raise ValueError("recibe al menos un pick")
    give_v, recv_v = pick_value(give), sum(pick_value(p)
                                           for p in received)
    give_s = p_pro_bowl(give)
    recv_s = sum(p_pro_bowl(p) for p in received)
    return {"give": give, "received": received,
            "give_value": give_v, "receive_value": recv_v,
            "surplus": recv_v - give_v,
            "surplus_pct": 100.0 * (recv_v / give_v - 1),
            "give_points": chart_points(give),
            "receive_points": sum(chart_points(p) for p in received),
            "give_stars": give_s, "receive_stars": recv_s,
            "star_surplus": recv_s - give_s}


def export_from_cache(cache_path, out_path):
    """Regenera ajuste + tabla desde la caché de la ola 3."""
    xs, ys = [], []
    with gzip.open(cache_path, "rt", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            season, pick = int(row["season"]), int(row["pick"])
            if 1980 <= season <= 2015 and pick <= 256:
                xs.append(math.log(pick))
                ys.append(float(row["w_av"]) if row["w_av"] else 0.0)
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    b = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
         / sum((x - mx) ** 2 for x in xs))
    a = my - b * mx
    payload = {"source": SOURCE, "fit": {"a": round(a, 4),
                                         "b": round(b, 4), "n": n},
               "chart": {str(p): round(1000.0 * max(
                   0.0, a + b * math.log(p)) / a)
                   for p in (1, 5, 10, 20, 32, 40, 64, 100, 150, 256)},
               "note": "Canjes de ejemplo hipotéticos; ningún "
                       "traspaso histórico afirmado. Sin salarios: "
                       "no hay excedente sobre contrato de novato."}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    return payload


DEFAULT_CACHE = os.path.join(os.path.dirname(__file__), "..",
                             "draft", "cache", "draft_picks.csv.gz")
