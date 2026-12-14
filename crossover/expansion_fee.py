"""Cuota de expansión y dilución (ola 27), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, equipo, cuota ni
ingreso real (bloqueo de franquicias/medios sin cambios).
Cuando una liga admite equipos nuevos, los incumbentes
cobran una cuota de expansión única, pero el fondo común
de ingresos se reparte entre más bocas para siempre. La
pregunta: ¿la cuota compensa la dilución perpetua?

Titular con supuestos por defecto (fondo común supuesto
$9.000 M/año, 30 equipos supuestos, 2 equipos nuevos
supuestos pagando $2.000 M supuestos cada uno, descuento
supuesto 5 %): el reparto por equipo baja de $300,0 M a
$281,3 M (−6,25 %) si el fondo no crece; la pérdida anual
de $18,8 M por incumbente vale $375 M en valor presente
perpetuo, pero la cuota que recibe cada incumbente es solo
$133,3 M. Para compensar solo con cuota harían falta
$5.625 M por equipo nuevo; para compensar solo con
crecimiento del fondo, que este suba 6,67 % (a $9.600 M)
antes de repartir. La cuota es un pago único contra una
dilución perpetua: a menos que los mercados nuevos hagan
crecer el fondo, expandir transfiere valor de los
incumbentes a los entrantes. Declarado fuera: draft de
expansión (ola 22), talento diluido, ingresos locales no
compartidos, parte de los jugadores (ola 25). Educación.
"""
import math

LADDER_FEES = (500.0, 1000.0, 2000.0, 4000.0, 5625.0, 8000.0)


def analyze(pool=9000.0, teams=30, new_teams=2, fee=2000.0,
            discount=0.05, pool_growth=0.0):
    if pool <= 0 or teams < 1 or new_teams < 1 or fee < 0:
        raise ValueError("supuestos positivos")
    if discount <= 0:
        raise ValueError("descuento positivo")
    before = pool / teams
    after = pool * (1.0 + pool_growth) / (teams + new_teams)
    annual_loss = before - after
    pv_loss = annual_loss / discount
    fee_share = new_teams * fee / teams
    breakeven_fee = teams * pv_loss / new_teams \
        if pool_growth == 0.0 else None
    breakeven_pool = pool * (teams + new_teams) / teams
    ladder = []
    for f in LADDER_FEES:
        share = new_teams * f / teams
        ladder.append({"fee": f, "fee_share": share,
                       "net_pv": share - pv_loss})
    return {
        "pool": pool, "teams": teams, "new_teams": new_teams,
        "fee": fee, "discount": discount,
        "pool_growth": pool_growth,
        "per_team_before": before, "per_team_after": after,
        "dilution_pct": after / before - 1.0,
        "annual_loss": annual_loss, "pv_loss": pv_loss,
        "fee_share": fee_share, "net_pv": fee_share - pv_loss,
        "breakeven_fee": breakeven_fee,
        "breakeven_pool": breakeven_pool,
        "breakeven_pool_growth": breakeven_pool / pool - 1.0,
        "ladder": ladder,
        "fee_covers": fee_share >= pv_loss,
    }
