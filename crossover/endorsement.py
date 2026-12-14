"""El patrocinio como opción (ola 10): modelo ILUSTRATIVO etiquetado.

Ningún atleta, marca ni contrato real: cifras redondas del lector.
Un contrato de endorsement típico tiene tres piezas con forma de
opción, y se valoran distinto:

  1. Base fija anual B durante T años: una anualidad, PV con descuento.
  2. Bono por desempeño/audiencia: paga s * max(I_T - K, 0) al final,
     donde I es un índice (audiencia, ventas atribuidas, ranking)
     normalizado a 100 hoy. Es un call: se valora Black-Scholes
     lognormal (el índice no puede ser negativo), con deriva = tasa
     de descuento (neutral al riesgo, declarado: no hay mercado donde
     cubrir este índice, así que es una convención de valoración,
     no un precio de arbitraje, mismo límite que la ola 9).
  3. Opción de renovación de la marca: el derecho a extender pagando
     la base pactada si el índice subió; vale como otro call sobre la
     base futura. Aquí se aproxima como el call del bono escalado por
     los años de renovación (simplificación declarada en el sitio).

Riesgo de corte (lesión, escándalo, cláusula de moralidad): con
probabilidad anual h el contrato se termina y se pierde lo futuro;
se aplica como supervivencia (1-h)^t a cada flujo, igual que el
capital humano de la ola 8. Educación, no consejo.
"""
import math


def _phi(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def _cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def analyze(base_annual=2.0, years=3, bonus_share=0.05, strike_index=120.0,
            vol=0.35, discount=0.08, hazard=0.05, renewal_years=2):
    """PV en $M ilustrativos. Índice hoy = 100 (normalizado)."""
    if years <= 0 or vol <= 0 or strike_index <= 0:
        raise ValueError("años, volatilidad y strike deben ser positivos")
    if not 0 <= hazard < 1:
        raise ValueError("riesgo de corte fuera de [0, 1)")
    index0 = 100.0
    # 1) Base: anualidad con supervivencia y descuento.
    pv_base = sum(base_annual * (1 - hazard) ** t / (1 + discount) ** t
                  for t in range(1, years + 1))
    nominal_base = base_annual * years
    # 2) Bono call Black-Scholes sobre el índice, pagado al año T.
    d1 = (math.log(index0 / strike_index)
          + (discount + 0.5 * vol ** 2) * years) / (vol * math.sqrt(years))
    d2 = d1 - vol * math.sqrt(years)
    call_index = (index0 * _cdf(d1)
                  - strike_index * math.exp(-discount * years) * _cdf(d2))
    survival_t = (1 - hazard) ** years
    pv_bonus = bonus_share * call_index * survival_t
    # 3) Renovación: call equivalente por año renovado (aprox. declarada).
    pv_renewal = (pv_bonus / max(years, 1)) * renewal_years \
        if renewal_years > 0 else 0.0
    pv_total = pv_base + pv_bonus + pv_renewal
    return {
        "pv_base": pv_base, "nominal_base": nominal_base,
        "pv_bonus": pv_bonus, "pv_renewal": pv_renewal,
        "pv_total": pv_total,
        "option_share": (pv_bonus + pv_renewal) / pv_total
        if pv_total else 0.0,
        "p_bonus_pays": _cdf(d2),  # neutral al riesgo, declarado
        "call_index": call_index,
        "survival": survival_t,
        # Índice que hace el bono igual a un año de base (sin descuento).
        "breakeven_index": strike_index + base_annual / bonus_share
        if bonus_share > 0 else float("inf"),
    }
