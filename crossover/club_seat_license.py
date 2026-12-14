"""Licencia de asiento club, CSL (ola 39), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningun equipo, estadio, licencia
ni precio real. Distinto de la PSL de las olas 26/33:
la personal seat license supuesta es solo el derecho
transferible de comprar el abono; la club seat license
supuesta aqui es NO transferible, de plazo corto
supuesto (10 anos supuestos) y cobra ademas una cuota
anual club supuesta que empaqueta asiento premium y
amenidades supuestas. Comparacion a horizonte supuesto
comun de 10 anos supuestos, descuento supuesto 5 %:
CSL supuesta $15.000 supuestos por adelantado + cuota
club supuesta $6.000/ano supuesto; PSL supuesta $25.000
supuestos + abono supuesto $2.000 el primer ano
supuesto creciendo 3 % supuesto, revendida a $25.000
nominales supuestos al ano 10 supuesto; premium suelto
supuesto $450 supuestos x 10 partidos supuestos/ano.

Titular con supuestos por defecto: PV supuesto CSL
$63.647 supuestos (costo anual equivalente supuesto
$8.243 supuestos) contra PV supuesto PSL neto de
reventa $28.022 supuestos (EAC supuesto $3.629
supuestos) y premium suelto supuesto $36.485 supuestos
(EAC supuesto $4.725 supuestos). La CSL supuesta solo
empata si las amenidades y la certeza supuestas valen
al menos $4.394 supuestos/ano supuesto sobre la PSL
supuesta ($3.350 supuestos/ano supuesto sobre el
premium suelto supuesto): el paquete supuesto se paga
en amenidades supuestas o no se paga. Sin reventa
supuesta (no transferible) el upfront supuesto de la
CSL es costo hundido supuesto al salir. Declarado
fuera: impuestos, valor de relaciones, riesgo de
mudanza. Educacion, no consejo de compra.
"""
YEARS = 10
DISCOUNT = 0.05
CSL_UPFRONT = 15000.0
CSL_ANNUAL = 6000.0
PSL_UPFRONT = 25000.0
PSL_TICKET = 2000.0
PSL_GROWTH = 0.03
PSL_RESALE = 25000.0
PER_GAME = 450.0
GAMES = 10
LADDER_ANNUAL = (4000.0, 5000.0, 6000.0, 7000.0)


def _pv_annual(amount, growth=0.0, years=YEARS):
    return sum(amount * (1 + growth) ** t
               / (1 + DISCOUNT) ** t for t in range(years))


def _eac(pv, years=YEARS):
    return pv * DISCOUNT / (1 - (1 + DISCOUNT) ** -years)


def analyze(annual=CSL_ANNUAL):
    if annual <= 0:
        raise ValueError("cuota club supuesta positiva")
    csl_pv = CSL_UPFRONT + _pv_annual(annual)
    psl_pv = (PSL_UPFRONT + _pv_annual(PSL_TICKET, PSL_GROWTH)
              - PSL_RESALE / (1 + DISCOUNT) ** YEARS)
    per_pv = _pv_annual(PER_GAME * GAMES)
    annuity = _pv_annual(1.0)
    return {"years": YEARS, "annual": annual,
            "csl_pv": csl_pv, "csl_eac": _eac(csl_pv),
            "psl_pv": psl_pv, "psl_eac": _eac(psl_pv),
            "per_game_pv": per_pv, "per_game_eac": _eac(per_pv),
            "amenity_breakeven_vs_psl":
                (csl_pv - psl_pv) / annuity,
            "amenity_breakeven_vs_per_game":
                (csl_pv - per_pv) / annuity,
            "upfront_eac": _eac(CSL_UPFRONT),
            "ladder": [{"annual": a,
                        "csl_pv": CSL_UPFRONT + _pv_annual(a),
                        "csl_eac": _eac(CSL_UPFRONT
                                        + _pv_annual(a))}
                       for a in LADDER_ANNUAL]}
