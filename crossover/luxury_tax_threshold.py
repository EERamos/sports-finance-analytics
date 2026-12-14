"""Umbral de impuesto de lujo y reparto (ola 26), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, convenio, ingreso,
nómina ni tasa real (nóminas sin licencia, ola 2; los
tramos de aquí son inventados y declarados, no los de
ninguna liga). La ola 5 calculó la mecánica del impuesto
con un umbral dado; la ola 25 derivó el cap del reparto
de ingresos. Aquí se unen: el umbral nace del reparto
(umbral = múltiplo supuesto del cap que sale de la
fracción de los jugadores), el impuesto se reparte a los
que no lo pagan, y el umbral crece con los ingresos.

Titular con supuestos por defecto (ingresos supuestos
$10.000 M, parte supuesta 50 %, 30 equipos supuestos:
cap $166,7 M; múltiplo supuesto 1,20 -> umbral $200 M;
nómina supuesta $230 M): el exceso es $30 M y con tramos
supuestos ($1,00/$1,75/$2,50/$3,25 por $1 de exceso) el
impuesto es $71,3 M; la nómina cuesta $301,3 M en total
y el próximo $1 de salario cuesta $4,25. Si 6 equipos
supuestos pagaran lo mismo, el fondo sería $427,5 M y
cada uno de los 24 que no pagan recibiría $17,8 M: el
impuesto no desaparece, se reparte, es el reparto de
ingresos (ola 12) con otro nombre. Y si los ingresos
crecen 5 % anual supuesto con la nómina congelada, el
umbral alcanza los $230 M en ~2,9 años: se puede
«crecer hasta cumplir» sin recortar a nadie. Límites:
sin excepciones, sin impuesto repetidor, sin definición
de ingresos; el mecanismo, no un convenio. Educación.
"""
import math

# Tramos supuestos: (ancho del tramo en $M de exceso, tasa
# por $1). Inventados para el mecanismo; ninguna liga real.
BRACKETS = ((5.0, 1.00), (5.0, 1.75), (10.0, 2.50),
            (float("inf"), 3.25))
LADDER_PAYROLLS = (180.0, 200.0, 210.0, 220.0, 230.0, 250.0)


def luxury_tax(excess):
    """Impuesto sobre el exceso con los tramos supuestos."""
    if excess <= 0.0:
        return 0.0
    tax, remaining = 0.0, excess
    for width, rate in BRACKETS:
        chunk = min(remaining, width)
        tax += chunk * rate
        remaining -= chunk
        if remaining <= 0.0:
            break
    return tax


def marginal_rate(excess):
    """Tasa del próximo $1 de exceso (0 si no hay exceso)."""
    if excess < 0.0:
        return 0.0
    edge = 0.0
    for width, rate in BRACKETS:
        edge += width
        if excess < edge:
            return rate
    return BRACKETS[-1][1]


def _row(payroll, threshold):
    excess = max(0.0, payroll - threshold)
    tax = luxury_tax(excess)
    return {"payroll": payroll, "excess": excess, "tax": tax,
            "total_cost": payroll + tax,
            "marginal_cost": 1.0 + marginal_rate(excess)
            if payroll >= threshold else 1.0}


def analyze(payroll=230.0, revenue=10000.0, share=0.50,
            teams=30, threshold_multiple=1.20, taxpayers=6,
            growth=0.05):
    """Todo en $M supuestos; umbral derivado del reparto."""
    if revenue <= 0 or not 0.0 < share < 1.0 or teams < 1:
        raise ValueError("ingresos/parte/equipos supuestos")
    if payroll < 0 or threshold_multiple <= 0:
        raise ValueError("nómina >= 0 y múltiplo positivo")
    if not 0 <= taxpayers < teams:
        raise ValueError("contribuyentes entre 0 y equipos-1")
    cap = revenue * share / teams
    threshold = cap * threshold_multiple
    main = _row(payroll, threshold)
    pool = taxpayers * main["tax"]
    rebate = pool / (teams - taxpayers) if teams > taxpayers \
        else 0.0
    years_to_comply = 0.0
    if payroll > threshold and growth > 0:
        years_to_comply = math.log(payroll / threshold) \
            / math.log(1.0 + growth)
    return {
        "payroll": payroll, "revenue": revenue, "share": share,
        "teams": teams, "threshold_multiple": threshold_multiple,
        "cap_per_team": cap, "threshold": threshold,
        "main": main, "taxpayers": taxpayers,
        "pool": pool, "rebate_per_nontaxpayer": rebate,
        "growth": growth, "years_to_comply": years_to_comply,
        "ladder": [_row(p, threshold) for p in LADDER_PAYROLLS],
    }
