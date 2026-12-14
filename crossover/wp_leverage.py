"""Índice de apalancamiento de win probability (ola 16), real + modelo.

WPA (win probability added) es cuánto mueve una jugada la
probabilidad de ganar. El leverage index (LI) de un estado es
E|ΔWP| en ese estado dividido entre E|ΔWP| promedio: LI=2 significa
que la próxima jugada pesa el doble que una jugada típica. Es la
misma idea que el leverage de bullpen del repo hermano y que la
volatilidad condicional en finanzas: el riesgo no se reparte parejo
en el tiempo, se concentra.

REAL: caché NFL del repo hermano (solo lectura), nflverse open data
(play-by-play de nflfastR, CC-BY 4.0), temporadas 2021-2025 (último
partido 2026-02-08), 243.657 jugadas con wp/wpa no nulos (todas las
filas con WPA, incluidos kickoffs: declarado). WP/WPA son del modelo
nflfastR, no una verdad física. Media |WPA| 0,0220, mediana 0,0128,
p90 0,0531, p99 0,1526: el 1 % de jugadas concentra el 10,1 % de
todo el |WPA| y el 5 % el 28,7 %. Por estado: Q4 con diferencia
<=7 LI=2,00 (media 0,0440) contra Q4 con diferencia >14 LI=0,08
(0,0018), 25 veces más peso por jugada; tiempo extra LI=3,20.
Ojo: Q4 en bloque LI=1,03, porque mezcla partidos cerrados y
palizas; el apalancamiento es del estado (WP y reloj), no del
cuarto. WP entre 40-60 % LI=1,40; WP extremo (<10 % o >90 %)
LI=0,29.

MODELO etiquetado (simulador del sitio): WP como martingala que
termina en 0 o 1; si quedan N jugadas con varianza parecida, la
varianza por jugada es ~wp(1-wp)/N y E|ΔWP| ~ sqrt(2/pi)*sigma con
aproximación normal. No es el modelo nflfastR: es la aritmética de
por qué el LI explota cuando wp~50 % y el reloj se acaba.
Regenerable: python3 -m crossover --export-wp docs/data/wp_leverage.json
"""
import csv
import glob
import gzip
import json
import math
import os
from array import array

DEFAULT_CACHE = os.path.join(os.path.dirname(__file__), "..", "..",
                             "sports-analytics", "nfl", "cache")

# Tabla real derivada de la caché hermana (ver docstring).
REAL = {
    "source": "nflverse open data (play-by-play nflfastR) vía repo "
              "hermano; WP/WPA del modelo nflfastR",
    "license": "CC-BY 4.0",
    "seasons": "2021-2025",
    "cutoff": "2026-02-08",
    "plays": 243657,
    "mean_abs_wpa": 0.02203,
    "median_abs_wpa": 0.01277,
    "p90_abs_wpa": 0.05313,
    "p99_abs_wpa": 0.15255,
    "top1_share": 0.101,
    "top5_share": 0.2874,
    "top10_share": 0.4305,
    "buckets": [
        {"label": "Q1", "n": 54523, "mean_abs_wpa": 0.02294, "li": 1.04},
        {"label": "Q2", "n": 68393, "mean_abs_wpa": 0.02086, "li": 0.95},
        {"label": "Q3", "n": 53853, "mean_abs_wpa": 0.02027, "li": 0.92},
        {"label": "Q4", "n": 65189, "mean_abs_wpa": 0.02267, "li": 1.03},
        {"label": "Q4, diferencia <=7", "n": 27553,
         "mean_abs_wpa": 0.04401, "li": 2.00},
        {"label": "Q4, diferencia >14", "n": 15999,
         "mean_abs_wpa": 0.00176, "li": 0.08},
        {"label": "Tiempo extra", "n": 1699,
         "mean_abs_wpa": 0.07059, "li": 3.20},
        {"label": "WP 40-60 %", "n": 59831,
         "mean_abs_wpa": 0.03079, "li": 1.40},
        {"label": "WP <10 % o >90 %", "n": 55738,
         "mean_abs_wpa": 0.00642, "li": 0.29},
    ],
    # Celdas reloj x WP: filas 1a mitad / Q3 / Q4+OT,
    # columnas WP extremo / intermedio / cerrado (30-70 %).
    "cells": [
        [{"n": 6220, "mean_abs_wpa": 0.00689, "li": 0.31},
         {"n": 38868, "mean_abs_wpa": 0.01703, "li": 0.77},
         {"n": 77828, "mean_abs_wpa": 0.02535, "li": 1.15}],
        [{"n": 15145, "mean_abs_wpa": 0.00635, "li": 0.29},
         {"n": 21361, "mean_abs_wpa": 0.02040, "li": 0.93},
         {"n": 17347, "mean_abs_wpa": 0.03227, "li": 1.46}],
        [{"n": 34373, "mean_abs_wpa": 0.00637, "li": 0.29},
         {"n": 18423, "mean_abs_wpa": 0.03471, "li": 1.58},
         {"n": 14092, "mean_abs_wpa": 0.05247, "li": 2.38}],
    ],
}


def compute(cache_dir=DEFAULT_CACHE):
    """Streaming (sin cargar filas): reproduce la tabla REAL."""
    vals = array("d")
    buckets = {}

    def add(key, v):
        b = buckets.setdefault(key, [0, 0.0])
        b[0] += 1
        b[1] += v

    cutoff = ""
    for path in sorted(glob.glob(os.path.join(
            cache_dir, "play_by_play_202[1-5].csv.gz"))):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["wpa"] in ("", "NA") or r["wp"] in ("", "NA"):
                    continue
                wpa, wp = abs(float(r["wpa"])), float(r["wp"])
                vals.append(wpa)
                cutoff = max(cutoff, r["game_date"])
                add("q" + r["qtr"], wpa)
                sd = r["score_differential"]
                if r["qtr"] == "4" and sd not in ("", "NA"):
                    d = abs(float(sd))
                    add("q4close" if d <= 7 else
                        "q4blow" if d > 14 else "q4mid", wpa)
                if 0.4 <= wp <= 0.6:
                    add("wp4060", wpa)
                if wp < 0.1 or wp > 0.9:
                    add("wpextreme", wpa)
                wb = 0 if wp < 0.1 or wp > 0.9 else \
                    1 if wp < 0.3 or wp > 0.7 else 2
                tb = 0 if r["qtr"] in ("1", "2") else \
                    1 if r["qtr"] == "3" else 2
                add(f"cell{tb}{wb}", wpa)
    s = sorted(vals)
    n, total = len(s), sum(s)
    mean = total / n

    def bucket(key, label):
        c, v = buckets[key]
        return {"label": label, "n": c,
                "mean_abs_wpa": round(v / c, 5),
                "li": round(v / c / mean, 2)}

    return {
        "plays": n, "cutoff": cutoff,
        "mean_abs_wpa": round(mean, 5),
        "median_abs_wpa": round(s[n // 2], 5),
        "p90_abs_wpa": round(s[int(0.9 * n)], 5),
        "p99_abs_wpa": round(s[int(0.99 * n)], 5),
        "top1_share": round(sum(s[-int(0.01 * n):]) / total, 4),
        "top5_share": round(sum(s[-int(0.05 * n):]) / total, 4),
        "top10_share": round(sum(s[-int(0.10 * n):]) / total, 4),
        "buckets": [bucket("q1", "Q1"), bucket("q2", "Q2"),
                    bucket("q3", "Q3"), bucket("q4", "Q4"),
                    bucket("q4close", "Q4, diferencia <=7"),
                    bucket("q4blow", "Q4, diferencia >14"),
                    bucket("q5", "Tiempo extra"),
                    bucket("wp4060", "WP 40-60 %"),
                    bucket("wpextreme", "WP <10 % o >90 %")],
        "cells": [[{k: bucket(f"cell{t}{w}", "")[k]
                    for k in ("n", "mean_abs_wpa", "li")}
                   for w in range(3)] for t in range(3)],
    }


def export_from_sibling(cache_dir, out_path):
    payload = dict(REAL)
    payload.update(compute(cache_dir))
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return payload


def analyze(wp=0.50, plays_left=60):
    """Modelo martingala etiquetado + ancla real (media |WPA|)."""
    if not 0.0 < wp < 1.0:
        raise ValueError("wp debe estar en (0,1)")
    if plays_left < 1:
        raise ValueError("plays_left >= 1")
    sigma = math.sqrt(wp * (1.0 - wp) / plays_left)
    e_abs = math.sqrt(2.0 / math.pi) * sigma
    p_big = 1.0 - math.erf(0.10 / (sigma * math.sqrt(2.0)))
    return {"wp": wp, "plays_left": plays_left, "sigma": sigma,
            "e_abs_delta": e_abs,
            "li_model": e_abs / REAL["mean_abs_wpa"],
            "p_abs_over_10pp": p_big,
            "real_mean_abs_wpa": REAL["mean_abs_wpa"],
            "real_q4_close_li": REAL["buckets"][4]["li"],
            "real_q4_blowout_li": REAL["buckets"][5]["li"]}
