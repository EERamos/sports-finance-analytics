"""Derechos de TV: paquete contra lotes (ola 31), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, cadena, paquete ni
monto real; ninguna cifra real se afirma. Supuestos
declarados: dos lotes de derechos, n postores supuestos con
valor supuesto independiente U[0, $100 M supuestos] por
lote, segundo precio (equivalencia de ingresos declarada),
sin sinergia: el valor del paquete es la suma. Desagregar
vende cada lote al segundo mayor valor de ese lote
(esperado $200 M*(n-1)/(n+1) supuestos en total); el
paquete vende la suma al segundo mayor total, cuya
distribución triangular concentra a los postores.

Titular con n supuesto 2: el paquete gana, $76,7 M
supuestos contra $66,7 M desagregado (+15,0 % supuesto),
porque con dos postores el segundo precio de cada lote es
el perdedor de ese lote y desagregar deja que cada quien
gane «su» lote barato. Con n supuesto 3 hay empate exacto
($100,0 M supuestos) y con n supuesto 5 desagregar gana
$133,3 M contra $121,2 M supuestos: la competencia por lote
supera la concentración del paquete. Límites: valores
independientes supuestos (sin valor común de audiencia ni
maldición del ganador), sin sinergia de paquete, con
sinergia el paquete ganaría más -, sin colusión ni reserva
(la reserva es la ola 30). Las ventanas son la ola 27.
Educación, no valoración.
"""
V_LOT = 100.0
LADDER_N = (2, 3, 4, 5, 6)


def _cdf_sum(s):
    """CDF de la suma de dos U[0,1] (triangular en [0,2])."""
    if s <= 0:
        return 0.0
    if s >= 2:
        return 1.0
    return s * s / 2.0 if s < 1 else 1.0 - (2.0 - s) ** 2 / 2.0


def expected_bundle(n_bidders, v_lot=V_LOT):
    """E[segundo mayor total] por integración (Simpson)."""
    if n_bidders < 2 or v_lot <= 0:
        raise ValueError("supuestos fuera de rango")
    steps = 2000
    total = 0.0
    for i in range(steps + 1):
        s = 2.0 * i / steps
        cdf = _cdf_sum(s)
        # P(segundo mayor > s): al menos dos sobre s.
        g = 1.0 - cdf ** n_bidders - n_bidders * \
            cdf ** (n_bidders - 1) * (1.0 - cdf)
        weight = 1 if i in (0, steps) else (4 if i % 2 else 2)
        total += weight * g
    return v_lot * total * (2.0 / steps) / 3.0


def expected_unbundled(n_bidders, v_lot=V_LOT):
    """Dos lotes: 2 * V * (n-1)/(n+1), segundo precio."""
    if n_bidders < 2 or v_lot <= 0:
        raise ValueError("supuestos fuera de rango")
    return 2.0 * v_lot * (n_bidders - 1) / (n_bidders + 1)


def analyze(n_bidders=2):
    bundle = expected_bundle(n_bidders)
    unbundled = expected_unbundled(n_bidders)
    return {
        "n_bidders": n_bidders, "v_lot": V_LOT,
        "bundle": bundle, "unbundled": unbundled,
        "bundle_gain": bundle - unbundled,
        "bundle_gain_pct": bundle / unbundled - 1.0,
        "ladder": [{"n_bidders": n,
                    "bundle": expected_bundle(n),
                    "unbundled": expected_unbundled(n)}
                   for n in LADDER_N],
    }
