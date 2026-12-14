"""Comisiones del agente (ola 11): metodología + ejemplo ILUSTRATIVO.

Ningún atleta, agente ni contrato real, y ninguna afirmación sobre
tasas «típicas»: la tasa es un supuesto del lector y las reglas que
la limitan (liga, federación, jurisdicción) hay que verificarlas en
la fuente vigente antes de usar cualquier cifra.

La pregunta metodológica apunta a la BASE, más que al porcentaje:
  - sobre el nominal total (titular de prensa),
  - sobre lo garantizado,
  - sobre el valor presente esperado (garantizado + fracción
    esperada de lo no garantizado, descontado).
Con dos ofertas ilustrativas, A: 5 años, $100 M nominales, $50 M
garantizados; B: 4 años, $80 M, $70 M garantizados, la base cambia
la recomendación que le conviene al agente, y solo la base PV
esperado alinea su comisión con el valor para el atleta. También
importa CUÁNDO se paga: comisión por adelantado sobre el nominal
vale más (y arriesga menos) que la misma comisión cobrada año a año
si el contrato se corta. Checklist en el sitio: definición de base,
momento de pago, qué pasa si hay traspaso/corte, comisiones de
patrocinio separadas del contrato deportivo, impuestos y quién paga.
Educación, no consejo legal ni de negociación.
"""

OFFERS = {
    "A": {"years": 5, "nominal": 100.0, "guaranteed": 50.0},
    "B": {"years": 4, "nominal": 80.0, "guaranteed": 70.0},
}


def _offer(offer, fee_rate, discount, p_paid):
    years = offer["years"]
    annual = offer["nominal"] / years
    guar_annual = offer["guaranteed"] / years
    expected_annual = guar_annual + p_paid * (annual - guar_annual)
    pv = sum(expected_annual / (1 + discount) ** t
             for t in range(1, years + 1))
    # Comisión cobrada año a año sobre lo efectivamente esperado.
    fee_pv_as_paid = sum(fee_rate * expected_annual
                         / (1 + discount) ** t
                         for t in range(1, years + 1))
    return {
        "years": years, "nominal": offer["nominal"],
        "guaranteed": offer["guaranteed"],
        "expected_annual": expected_annual, "pv_expected": pv,
        "fee_on_nominal": fee_rate * offer["nominal"],
        "fee_on_guaranteed": fee_rate * offer["guaranteed"],
        "fee_on_pv": fee_rate * pv,
        "fee_pv_as_paid": fee_pv_as_paid,
        "athlete_pv_net_of_fee": pv - fee_pv_as_paid,
    }


def analyze(fee_rate=0.03, discount=0.08, p_paid=0.5):
    """$M ilustrativos. p_paid: fracción esperada de lo no garantizado
    que efectivamente se cobra (corte, lesión, rendimiento)."""
    if not 0 <= fee_rate < 1 or discount < 0 or not 0 <= p_paid <= 1:
        raise ValueError("tasa en [0,1), descuento >= 0, p en [0,1]")
    out = {k: _offer(v, fee_rate, discount, p_paid)
           for k, v in OFFERS.items()}
    out["athlete_prefers"] = ("B" if out["B"]["pv_expected"]
                              > out["A"]["pv_expected"] else "A")
    out["fee_nominal_prefers"] = ("B" if out["B"]["fee_on_nominal"]
                                  > out["A"]["fee_on_nominal"] else "A")
    out["fee_guaranteed_prefers"] = (
        "B" if out["B"]["fee_on_guaranteed"]
        > out["A"]["fee_on_guaranteed"] else "A")
    out["fee_pv_prefers"] = ("B" if out["B"]["fee_on_pv"]
                             > out["A"]["fee_on_pv"] else "A")
    return out
