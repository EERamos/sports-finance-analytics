"""Reparto colectivo de ingresos, CBA (ola 25), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, convenio, ingreso ni
nómina real (las nóminas siguen sin licencia verificada,
ola 2). El corazón de un convenio colectivo es una fracción:
los jugadores reciben una parte s de los ingresos de la
liga y el salary cap por equipo sale de dividir ese fondo
entre los equipos. Modelo declarado: ingresos supuestos
$10.000 M, 30 equipos y 15 jugadores por plantilla
supuestos; fondo = s x ingresos, cap = fondo/equipos,
media por jugador = cap/plantilla. La pregunta no es solo
cuánto: es quién carga el riesgo cuando los ingresos caen.

Titular con supuestos por defecto (s=50 %): fondo
$5.000 M, cap $166,7 M por equipo, media $11,1 M por
jugador; 1 pp de reparto vale $100 M, $3,33 M de cap por
equipo, por eso se negocia por décimas. Si los ingresos
caen 20 % supuesto con s fijo, el cap cae a $133,3 M y el
riesgo lo comparten; si el cap quedara fijo en $166,7 M,
la parte de los jugadores subiría a 62,5 % y el riesgo lo
cargaría el dueño. A 10 años con crecimiento supuesto del
5 %, el fondo acumulado suma $62.889 M: la fracción de hoy
es una anualidad, como los derechos de medios (ola 7).
Límites: sin definición de ingresos (qué entra en la
bolsa), sin escrow, sin mínimo salarial ni excepciones,
sin impuestos: el mecanismo, no un convenio. Educación.
"""

SHARE_LADDER = (0.45, 0.48, 0.50, 0.52, 0.55)


def _split(revenue, share, teams, roster):
    pool = revenue * share
    cap = pool / teams
    return {"revenue": revenue, "share": share, "pool": pool,
            "owners": revenue - pool, "cap_per_team": cap,
            "avg_per_player": cap / roster}


def analyze(revenue=10000.0, share=0.50, shock=0.0,
            teams=30, roster=15, growth=0.05, years=10):
    """revenue en $M supuestos; shock: cambio de ingresos."""
    if revenue <= 0 or not 0.0 < share < 1.0:
        raise ValueError("ingresos positivos, parte en (0,1)")
    if teams < 1 or roster < 1 or years < 1 or shock <= -1.0:
        raise ValueError("equipos/plantilla/años >= 1, shock > -1")
    main = _split(revenue, share, teams, roster)
    shocked_revenue = revenue * (1.0 + shock)
    shocked = _split(shocked_revenue, share, teams, roster)
    fixed_cap_share = main["pool"] / shocked_revenue
    ladder = [_split(revenue, s, teams, roster)
              for s in SHARE_LADDER]
    pool_year_n = revenue * (1.0 + growth) ** years * share
    cumulative_pool = sum(
        revenue * (1.0 + growth) ** t * share
        for t in range(years))
    return {
        "revenue": revenue, "share": share, "shock": shock,
        "teams": teams, "roster": roster, "growth": growth,
        "years": years, "main": main, "shocked": shocked,
        "fixed_cap_share": fixed_cap_share,
        "one_pp_value": revenue * 0.01,
        "one_pp_cap": revenue * 0.01 / teams,
        "pool_year_n": pool_year_n,
        "cumulative_pool": cumulative_pool,
        "ladder": ladder,
    }
