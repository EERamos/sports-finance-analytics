"""El draft como opción real, curva de valor histórica (datos reales).

Educación únicamente; no es consejo de inversión ni de gestión deportiva.

FUENTE Y LICENCIA (verificado 2026-12-13)
-----------------------------------------
nflverse, release `draft_picks` de nflverse-data:
  https://github.com/nflverse/nflverse-data/releases/download/draft_picks/draft_picks.csv.gz
Selecciones del draft NFL desde 1980, cortesía de Pro Football Reference
vía nflverse. La documentación de nflreadpy (PyPI, consultada 2026-12-13)
declara que la mayoría de los datos de nflverse, todo salvo FTN, está
licenciado CC-BY 4.0. Atribución: nflverse (CC-BY 4.0); datos subyacentes
de Pro Football Reference. La caché local vive en draft/cache/ (gitignored);
lo que se publica es el agregado docs/data/draft.json.

QUÉ SE MIDE
-----------
Cohorte madura 1980–2015 (36 drafts): carreras esencialmente completas al
corte, aunque algunos jugadores de 2013–2015 seguían activos (censura
declarada; excluirlos cambiaría poco y sesgaría contra los buenos).
Por bucket de pick:
  w_av   Approximate Value ponderado de carrera (métrica de PFR, no propia)
  dr_av  AV acumulado con el equipo que lo drafteó (valor capturado)
  P(Pro Bowl ≥1), P(All-Pro ≥1), P(titular ≥3 temporadas), P(w_av < 10)
w_av/dr_av ausente = nunca jugó un partido (verificado: games ausente en
el 100 % de esos casos) y cuenta como 0, no se excluye: excluir a los que
nunca jugaron inflaría la curva, sobre todo tarde.

La curva ajustada w_av ≈ a + b·ln(pick) es OLS sobre picks individuales
1–256; es una descripción, no una ley. El simulador de opciones del sitio
es un modelo ilustrativo con supuestos del lector, separado de estos datos.
No hay datos salariales en la fuente: no calculamos excedente sobre el
contrato de novato, que es donde vive el valor económico real del pick.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import statistics
import urllib.request
from pathlib import Path

URL = ("https://github.com/nflverse/nflverse-data/releases/download/"
       "draft_picks/draft_picks.csv.gz")
REPO = Path(__file__).resolve().parents[1]
CACHE = REPO / "draft" / "cache" / "draft_picks.csv.gz"
COHORT = (1980, 2015)
BUCKETS = [(1, 1), (2, 5), (6, 10), (11, 20), (21, 32), (33, 64),
           (65, 100), (101, 150), (151, 200), (201, 256)]


def download(refresh: bool = False) -> Path:
    if CACHE.exists() and not refresh:
        return CACHE
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "sports-finance-analytics/0.1"})
    with urllib.request.urlopen(req, timeout=120) as r, open(CACHE, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    return CACHE


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def load_rows(path: Path | None = None) -> list[dict]:
    path = path or download()
    with gzip.open(path, "rt", newline="") as f:
        return list(csv.DictReader(f))


def _quantile(sorted_vals, q):
    if not sorted_vals:
        return None
    i = min(len(sorted_vals) - 1, int(q * len(sorted_vals)))
    return sorted_vals[i]


def bucket_stats(rows, lo, hi):
    rs = [r for r in rows if lo <= int(r["pick"]) <= hi]
    wav = sorted((_num(r["w_av"]) or 0.0) for r in rs)
    drav = [(_num(r["dr_av"]) or 0.0) for r in rs]
    n = len(rs)
    share = lambda pred: round(sum(1 for r in rs if pred(r)) / n, 4) if n else None
    return {
        "lo": lo, "hi": hi, "n": n,
        "mean_w_av": round(statistics.mean(wav), 2) if n else None,
        "median_w_av": statistics.median(wav) if n else None,
        "p75_w_av": _quantile(wav, 0.75), "p90_w_av": _quantile(wav, 0.90),
        "mean_dr_av": round(statistics.mean(drav), 2) if n else None,
        "capture_ratio": round(statistics.mean(drav) / statistics.mean(wav), 4)
        if n and statistics.mean(wav) else None,
        "p_pro_bowl": share(lambda r: (_num(r["probowls"]) or 0) >= 1),
        "p_all_pro": share(lambda r: (_num(r["allpro"]) or 0) >= 1),
        "p_starter3": share(lambda r: (_num(r["seasons_started"]) or 0) >= 3),
        "p_bust_wav_lt10": share(lambda r: (_num(r["w_av"]) or 0) < 10),
        "p_never_played": share(lambda r: _num(r["games"]) is None),
    }


def fit_log_curve(rows, max_pick=256):
    """OLS w_av ~ a + b·ln(pick) sobre picks individuales."""
    xs, ys = [], []
    for r in rows:
        p = int(r["pick"])
        if p <= max_pick:
            xs.append(math.log(p)); ys.append(_num(r["w_av"]) or 0.0)
    mx, my = statistics.mean(xs), statistics.mean(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    return {"a": round(a, 4), "b": round(b, 4), "n": len(xs),
            "pred": {str(p): round(a + b * math.log(p), 2)
                     for p in (1, 5, 10, 20, 32, 64, 100, 150, 256)}}


def option_value(p_hit, payoff, cost, discount_rate, years):
    """Modelo ILUSTRATIVO de opción real (supuestos del lector, no datos).

    EV = p·payoff/(1+r)^t − cost. Devuelve también la p de equilibrio.
    payoff/cost en las unidades que elija el lector (p. ej. $M de excedente).
    """
    if not (0.0 <= p_hit <= 1.0) or years < 0 or discount_rate <= -1:
        raise ValueError("supuestos fuera de rango")
    pv_payoff = payoff / (1 + discount_rate) ** years
    return {"pv_payoff": pv_payoff, "ev": p_hit * pv_payoff - cost,
            "breakeven_p": cost / pv_payoff if pv_payoff > 0 else None}


def analyse(rows=None, cohort=COHORT):
    rows = rows if rows is not None else load_rows()
    lo_y, hi_y = cohort
    cohort_rows = [r for r in rows if lo_y <= int(r["season"]) <= hi_y]
    buckets = [bucket_stats(cohort_rows, lo, hi) for lo, hi in BUCKETS]
    rounds = []
    for rd in range(1, 8):
        rs = [r for r in cohort_rows if int(r["round"]) == rd]
        wav = [(_num(r["w_av"]) or 0.0) for r in rs]
        rounds.append({"round": rd, "n": len(rs),
                       "mean_w_av": round(statistics.mean(wav), 2),
                       "median_w_av": statistics.median(wav)})
    first = sorted(((_num(r["w_av"]) or 0.0) for r in cohort_rows
                    if int(r["round"]) == 1), reverse=True)
    top10 = first[:len(first) // 10]
    return {
        "source": "nflverse draft_picks (Pro Football Reference vía nflverse), CC-BY 4.0",
        "url": URL, "cohort": list(cohort), "cutoff": "2026-12-13",
        "n_cohort": len(cohort_rows),
        "n_drafts": hi_y - lo_y + 1,
        "buckets": buckets, "rounds": rounds,
        "fit": fit_log_curve(cohort_rows),
        "first_round_top_decile_av_share": round(sum(top10) / sum(first), 4),
        "notes": [
            "w_av/dr_av ausente = nunca jugó; cuenta como 0",
            "AV es la métrica Approximate Value de Pro Football Reference",
            "sin datos salariales: no se calcula excedente sobre contrato de novato",
            "cohorte 1980-2015; censura residual en 2013-2015 declarada",
        ],
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--export", metavar="PATH")
    ap.add_argument("--refresh", action="store_true")
    args = ap.parse_args(argv)
    if args.refresh:
        download(refresh=True)
    res = analyse()
    print(f"Cohorte {res['cohort'][0]}–{res['cohort'][1]}: "
          f"{res['n_cohort']} picks, {res['n_drafts']} drafts (nflverse/PFR, CC-BY 4.0)")
    for b in res["buckets"]:
        print(f"  pick {b['lo']:>3}–{b['hi']:<3} n={b['n']:>4}  w_av media {b['mean_w_av']:>5} "
              f"mediana {b['median_w_av']:>4}  dr_av {b['mean_dr_av']:>5}  "
              f"ProBowl {b['p_pro_bowl']:.1%}  w_av<10 {b['p_bust_wav_lt10']:.1%}")
    f = res["fit"]
    print(f"Ajuste w_av ≈ {f['a']} {f['b']:+}·ln(pick); "
          f"pred pick1={f['pred']['1']} pick32={f['pred']['32']} pick100={f['pred']['100']}")
    print(f"Primera ronda: el decil superior concentra "
          f"{res['first_round_top_decile_av_share']:.1%} del w_av total")
    if args.export:
        Path(args.export).write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(f"Exportado {args.export}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
