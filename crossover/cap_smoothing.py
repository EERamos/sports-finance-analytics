"""Suavizado del salary cap y escrow (ola 17), ilustrativo.

ILUSTRATIVO ETIQUETADO: ninguna liga, convenio, ingreso ni
nómina real (el bloqueo de licencias de nóminas sigue, ola 2).
La trayectoria de ingresos, el reparto y el tope de crecimiento
son supuestos del lector; la contabilidad es exacta.

La mecánica genérica: los jugadores reciben una fracción s de
los ingresos de la liga; el pool por equipo (el cap sin
suavizar) es s*ingresos/equipos. Si los ingresos saltan un año
(un contrato de TV nuevo), el cap saltaría igual, y los contratos
firmados en el pico quedan imposibles cuando el ingreso se
normaliza. El suavizado limita el crecimiento anual del cap a
g_max: el exceso del pool sobre el cap suavizado va a un escrow
(depósito en garantía) y se devuelve en años flojos, cuando el
cap suavizado supera al pool. El escrow también funciona al
revés como retención: un porcentaje de los salarios se retiene
hasta verificar que el reparto s se cumplió.

Contabilidad declarada (sin intereses sobre el escrow): saldo
escrow_t = saldo_{t-1} + (pool_t - cap_suavizado_t)*equipos. Si
el saldo se vuelve negativo, la liga adelantó dinero que el pool
aún no generó: ese es el riesgo que el suavizado traslada. En
largo plazo, si el ingreso se estabiliza, el cap suavizado
alcanza al pool y el escrow se vacía: suavizar cambia el cuándo,
no el cuánto. Enlaza con el cap/impuesto (ola 5) y el reparto de
ingresos (ola 12).
"""


def analyze(base_revenue=10.0, shock=0.35, growth_after=0.03,
            share=0.50, teams=30, max_growth=0.10, years=8,
            escrow_withhold=0.10):
    """Cap suavizado vs pool, con salto de ingresos en el año 2.

    base_revenue en miles de millones ilustrativos; el ingreso del
    año 1 es la base, el año 2 salta `shock` y luego crece
    `growth_after` anual. Devuelve filas por año y titulares.
    """
    if base_revenue <= 0 or teams < 1 or years < 2:
        raise ValueError("base_revenue/teams/years fuera de rango")
    if not 0.0 < share < 1.0:
        raise ValueError("share debe estar en (0, 1)")
    if max_growth < 0 or not 0.0 <= escrow_withhold < 1.0:
        raise ValueError("max_growth/escrow_withhold fuera de rango")
    if shock <= -1.0 or growth_after <= -1.0:
        raise ValueError("shock/growth_after deben ser > -1")

    rows = []
    revenue = base_revenue
    smoothed_cap = None
    escrow = 0.0  # miles de millones, saldo acumulado
    for year in range(1, years + 1):
        if year == 2:
            revenue = revenue * (1.0 + shock)
        elif year > 2:
            revenue = revenue * (1.0 + growth_after)
        pool_cap = share * revenue * 1000.0 / teams  # $M por equipo
        if smoothed_cap is None:
            smoothed_cap = pool_cap
        elif pool_cap > smoothed_cap:
            # Salto del pool: el cap crece como máximo max_growth
            # y el exceso va al escrow.
            smoothed_cap = min(pool_cap,
                               smoothed_cap * (1.0 + max_growth))
        else:
            # Pool flojo: el cap baja como máximo max_growth y el
            # escrow financia la diferencia (puede quedar negativo
            # si no alcanza: la liga adelantó el dinero).
            smoothed_cap = max(pool_cap,
                               smoothed_cap * (1.0 - max_growth))
        escrow += (pool_cap - smoothed_cap) * teams / 1000.0
        # Cuando el cap ya alcanzó al pool, el escrow acumulado es
        # dinero diferido de los jugadores: se devuelve directo
        # (no vía cap) amortizado en 3 años, declarado.
        payout = 0.0
        if escrow > 0 and abs(pool_cap - smoothed_cap) < 0.5 \
                and year > 2:
            payout = escrow / 3.0
            escrow -= payout
        if abs(escrow) < 1e-9:
            escrow = 0.0
        rows.append({
            "year": year, "revenue": revenue,
            "pool_cap": pool_cap, "smoothed_cap": smoothed_cap,
            "escrow_balance": escrow, "escrow_payout": payout,
            "escrow_pct_payroll": escrow * 1000.0
            / (smoothed_cap * teams) if smoothed_cap else 0.0,
        })
    peak = max(rows, key=lambda r: r["escrow_balance"])
    catch_up = next((r["year"] for r in rows[1:]
                     if abs(r["pool_cap"] - r["smoothed_cap"]) < 0.5),
                    None)
    return {
        "base_revenue": base_revenue, "shock": shock,
        "growth_after": growth_after, "share": share,
        "teams": teams, "max_growth": max_growth,
        "escrow_withhold": escrow_withhold,
        "rows": rows,
        "cap_year1": rows[0]["pool_cap"],
        "pool_cap_year2": rows[1]["pool_cap"],
        "smoothed_cap_year2": rows[1]["smoothed_cap"],
        "escrow_peak": peak["escrow_balance"],
        "escrow_peak_year": peak["year"],
        "escrow_peak_pct_payroll": peak["escrow_pct_payroll"],
        "catch_up_year": catch_up,
        "escrow_final": rows[-1]["escrow_balance"],
        # Retención necesaria en el año del pico para cubrir el
        # escrow con el porcentaje retenido de los salarios.
        "withhold_covers_peak": escrow_withhold
        >= peak["escrow_pct_payroll"],
    }
