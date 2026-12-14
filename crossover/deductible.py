"""Deducible óptimo para un equipo (ola 18), ilustrativo.

Primo del seguro del atleta (ola 4) y la cobertura de equipos
(ola 6), del otro lado del contrato: dado el recargo del
asegurador, ¿cuánto riesgo conviene retener vía deducible?
MODELO ILUSTRATIVO: ningún equipo, lesión ni prima real.
Pérdida anual discreta SUPUESTA en $M (0 con 80 %, 5 con
12 %, 20 con 6 %, 60 con 2 %; esperanza $3,0 M). Prima =
(1+recargo)·E[máx(pérdida−d, 0)]; el equipo retiene
E[mín(pérdida, d)] y elige d en una rejilla maximizando el
equivalente cierto CRRA de su riqueza (declarado: un solo
año, sin reaseguro ni impuestos).

Titular (recargo 30 %, γ=2, riqueza $200 M): el óptimo es
d=$30 M, prima $0,78 M contra $3,90 M sin deducible, con
CE $196,60 M vs $196,10 M de cobertura total. Sin recargo
gana d=0 (el seguro justo es gratis en esperanza y quita
varianza); sin aversión (γ=0) gana retenerlo todo si hay
recargo. El deducible óptimo sube con el recargo y baja con
la aversión: retener el riesgo frecuente y barato, asegurar
la cola. Educación, no consejo de seguros.
"""
import math

SCENARIOS = ((0.80, 0.0), (0.12, 5.0), (0.06, 20.0), (0.02, 60.0))
DEDUCTIBLES = (0.0, 2.5, 5.0, 10.0, 15.0, 20.0, 30.0, 40.0, 60.0)


def _ce(outcomes, gamma):
    if gamma == 0.0:
        return sum(p * w for p, w in outcomes)
    if gamma == 1.0:
        return math.exp(sum(p * math.log(w) for p, w in outcomes))
    return (sum(p * w ** (1.0 - gamma)
                for p, w in outcomes)) ** (1.0 / (1.0 - gamma))


def analyze(loading=0.30, gamma=2.0, wealth=200.0):
    if loading < 0 or gamma < 0 or wealth <= 60.0:
        raise ValueError("recargo/γ >= 0 y riqueza > pérdida máxima")
    rows = []
    for d in DEDUCTIBLES:
        expected_indemnity = sum(p * max(loss - d, 0.0)
                                 for p, loss in SCENARIOS)
        premium = (1.0 + loading) * expected_indemnity
        expected_retained = sum(p * min(loss, d)
                                for p, loss in SCENARIOS)
        ce = _ce([(p, wealth - premium - min(loss, d))
                  for p, loss in SCENARIOS], gamma)
        rows.append({"deductible": d, "premium": premium,
                     "expected_retained": expected_retained,
                     "expected_total_cost": premium
                     + expected_retained,
                     "certainty_equivalent": ce})
    best = max(rows, key=lambda r: r["certainty_equivalent"])
    return {"rows": rows, "best": best,
            "expected_loss": sum(p * loss for p, loss in SCENARIOS),
            "full_coverage": rows[0], "no_insurance": rows[-1],
            "ce_gain_vs_full": best["certainty_equivalent"]
            - rows[0]["certainty_equivalent"]}
