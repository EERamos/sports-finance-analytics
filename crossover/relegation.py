"""Economía del descenso y el ascenso (ola 20), DP ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, club ni ingreso real;
ingresos, probabilidades y descuento son supuestos del lector
(la nómina y las cifras de franquicia siguen bloqueadas por
licencia, olas 2-3). Tres estados, primera división, segunda
con parachute (pago de descenso, solo el primer año abajo) y
segunda, y programación dinámica exacta a horizonte T:

    V1  = R1 + d*[(1-pr)*V1' + pr*Vp']
    Vp  = R2 + parachute + d*[pp*V1' + (1-pp)*V2']
    V2  = R2 + d*[pp*V1' + (1-pp)*V2']

con pr = P(descender), pp = P(ascender), d = descuento anual.
El descenso no es perder un año de ingresos: es cambiar de
estado, y el valor del estado es el acantilado. Titular con
supuestos por defecto (R1=$100 M, R2=$40 M, pr=15 %, pp=25 %,
parachute=$30 M, d=0,92 supuesto, T=10 temporadas): V1=$618,5 M
contra V2=$475,8 M, un acantilado de $142,8 M, 1,43x el
ingreso anual de primera, y aun con pr=15 % anual, la
probabilidad de descender al menos una vez en 10 temporadas
es 80,3 % (temporadas esperadas arriba: 7,2 de 10). El
parachute de $30 M sube V1 en $20,5 M (el PV de los parachutes
esperados) y amortigua el primer año abajo dólar a dólar,
pero no cierra el acantilado: asegura el aterrizaje, no el
estado. Sin parachute V1 cae a $598,0 M. Límites declarados:
probabilidades constantes e independientes del gasto (gastar
para bajar pr es el siguiente modelo, no este), sin deuda, sin
cláusulas de descenso en contratos, ingresos planos.
Educación, no valoración de ningún club.
"""


def analyze(rev_top=100.0, rev_second=40.0, p_relegated=0.15,
            p_promoted=0.25, parachute=30.0, discount=0.92,
            horizon=10):
    if rev_top <= 0 or rev_second < 0 or parachute < 0 \
            or not 0.0 <= p_relegated <= 1.0 \
            or not 0.0 <= p_promoted <= 1.0 \
            or not 0.0 < discount <= 1.0 or horizon < 1:
        raise ValueError("supuestos fuera de rango")
    horizon = int(horizon)

    def values(par):
        v_top = v_par = v_second = 0.0
        for _ in range(horizon):
            v_top, v_par, v_second = (
                rev_top + discount * ((1 - p_relegated) * v_top
                                      + p_relegated * v_par),
                rev_second + par + discount
                * (p_promoted * v_top
                   + (1 - p_promoted) * v_second),
                rev_second + discount
                * (p_promoted * v_top
                   + (1 - p_promoted) * v_second))
        return v_top, v_par, v_second

    v_top, v_par, v_second = values(parachute)
    v_top_no_par, _, _ = values(0.0)
    # Distribución hacia adelante desde primera: temporadas
    # esperadas arriba y P(descender al menos una vez).
    dist_top, dist_par, dist_second = 1.0, 0.0, 0.0
    expected_top_seasons = 0.0
    survive = 1.0  # P(nunca descender) = (1-pr)^T desde arriba
    for _ in range(horizon):
        expected_top_seasons += dist_top
        dist_top, dist_par, dist_second = (
            dist_top * (1 - p_relegated)
            + (dist_par + dist_second) * p_promoted,
            dist_top * p_relegated,
            (dist_par + dist_second) * (1 - p_promoted))
    survive = (1.0 - p_relegated) ** horizon
    cliff = v_top - v_second
    return {
        "rev_top": rev_top, "rev_second": rev_second,
        "p_relegated": p_relegated, "p_promoted": p_promoted,
        "parachute": parachute, "discount": discount,
        "horizon": horizon,
        "v_top": v_top, "v_parachute_year": v_par,
        "v_second": v_second,
        "v_top_no_parachute": v_top_no_par,
        "parachute_value_top": v_top - v_top_no_par,
        "cliff": cliff,
        "cliff_vs_rev_top": cliff / rev_top,
        "cliff_after_parachute": v_top - v_par,
        "expected_top_seasons": expected_top_seasons,
        "p_ever_relegated": 1.0 - survive,
        "p_top_at_horizon": dist_top,
    }
