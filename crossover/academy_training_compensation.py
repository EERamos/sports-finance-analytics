"""Compensación de formación de academia (ola 36), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún club, jugador, academia,
categoría ni regla real se afirma; las cifras y pesos son
supuestos del lector y cualquier regla vigente hay que
verificarla en la fuente antes de usar un numero. Distinto
del sell-on (ola 34), las cuotas/add-ons (ola 35) y la
comisión de agente (ola 11): aqui el club formador supuesto
cobra por los ANOS de formación supuestos cuando el jugador
supuesto firma profesional en otro club supuesto, mas una
participación solidaria supuesta si luego hay un traspaso
supuesto. Supuestos: costo de formación supuesto $60.000/
año, 9 años supuestos (12 a 20), cohorte supuesta de 25
jugadores supuestos de los que 1 supuesto llega a
profesional, descuento supuesto 5 %.

Titular con supuestos por defecto: la compensación supuesta
es 9 x $60.000 = $540.000 supuestos, reembolsa el costo
supuesto de UN jugador, no el riesgo de la cohorte
supuesta: formar a los 25 supuestos cuesta $13,5 M
supuestos, asi que un profesional supuesto cubre 4,0 %
supuesto del costo de cohorte, y el valor esperado supuesto
por ingresante es $21.600 supuestos contra $540.000
supuestos de costo. Ademas el costo supuesto se incurrió
durante 9 años supuestos: capitalizado al 5 % supuesto son
$661.594 supuestos, asi que la compensación supuesta sin
intereses ni siquiera reembolsa en valor presente. La
solidaridad supuesta (bolsa supuesta 5 % de un traspaso
futuro supuesto de $20 M = $1 M supuesto; participación
supuesta 50 % de la bolsa por los años supuestos) suma
$500.000 supuestos solo si ese traspaso supuesto ocurre.
Declarado fuera: reglas reales por federación/categoría,
edad exacta de corte, becas, valor deportivo de quedarse.
Educación, no consejo legal ni de negociación.
"""

ANNUAL_COST = 60000.0
YEARS = 9
COHORT = 25
PROS = 1
DISCOUNT = 0.05
FUTURE_FEE = 20_000_000.0
SOLIDARITY_POOL = 0.05
SOLIDARITY_SHARE = 0.50
LADDER_YEARS = (5, 7, 9, 11)


def training_fee(years=YEARS, annual_cost=ANNUAL_COST):
    if years <= 0 or annual_cost <= 0.0:
        raise ValueError("años/costo supuestos > 0")
    return years * annual_cost


def capitalized_cost(years=YEARS, annual_cost=ANNUAL_COST,
                     rate=DISCOUNT):
    """Costo supuesto capitalizado al firmar (fin de cada año)."""
    if years <= 0 or annual_cost <= 0.0 or rate < 0.0:
        raise ValueError("años/costo supuestos > 0, tasa >= 0")
    return sum(annual_cost * (1.0 + rate) ** (years - 1 - t)
               for t in range(years))


def analyze(years=YEARS, annual_cost=ANNUAL_COST, cohort=COHORT,
            pros=PROS, rate=DISCOUNT):
    if cohort <= 0 or pros < 0 or pros > cohort:
        raise ValueError("cohorte supuesta valida")
    fee = training_fee(years, annual_cost)
    cohort_cost = cohort * fee
    solidarity = FUTURE_FEE * SOLIDARITY_POOL * SOLIDARITY_SHARE
    ladder = [{"years": y, "fee": training_fee(y, annual_cost),
               "capitalized": capitalized_cost(y, annual_cost, rate)}
              for y in LADDER_YEARS]
    return {"years": years, "annual_cost": annual_cost,
            "cohort": cohort, "pros": pros, "rate": rate,
            "fee": fee,
            "capitalized_cost": capitalized_cost(
                years, annual_cost, rate),
            "pv_shortfall": capitalized_cost(
                years, annual_cost, rate) - fee,
            "cohort_cost": cohort_cost,
            "fees_collected": pros * fee,
            "coverage": pros * fee / cohort_cost,
            "expected_fee_per_entrant": pros * fee / cohort,
            "solidarity_if_future_fee": solidarity,
            "total_if_both": fee + solidarity,
            "pros_to_break_even": cohort,
            "ladder": ladder}
