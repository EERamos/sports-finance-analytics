"""Suite: arrendamiento de temporada vs por partido (38).

ILUSTRATIVO ETIQUETADO: ningun estadio, suite, precio ni
calendario real. Distinto del paquete hospitality (ola
37, precio de venta del paquete) y de boletos (ola 11):
aqui el COMPRADOR supuesto elige entre arrendar la suite
supuesta toda la temporada supuesta o rentarla partido a
partido supuesto. Supuestos: 41 partidos supuestos en
casa, arrendamiento supuesto $164.000/temporada supuesta
($4.000 supuestos/partido si se usa siempre), renta por
partido supuesta $6.500, reventa supuesta de partidos no
usados $2.000 supuestos, uso esperado supuesto 30
partidos; a 3 anos supuestos, arrendamiento supuesto
escala 3 % supuesto/ano, renta supuesta 5 % supuesto/ano,
descuento supuesto 6 %.

Titular con supuestos por defecto: el equilibrio
supuesto es 25,23 partidos supuestos, usar 26+ supuestos
y el arrendamiento supuesto gana; usar 25 o menos y
rentar gana. Con uso esperado supuesto de 30, rentar
cuesta $195.000 supuestos contra $164.000 supuestos del
arrendamiento supuesto (ahorro supuesto $31.000); pero
en una temporada mala supuesta de 20 usos, rentar cuesta
$130.000 supuestos y el arrendamiento supuesto pierde
$34.000 supuestos: la flexibilidad supuesta es el seguro.
Revender los no usados a $2.000 supuestos baja el
equilibrio supuesto a 18,22 partidos supuestos. A 3 anos
supuestos el PV supuesto es $478.207 supuestos
(arrendamiento) contra $579.498 supuestos (renta a 30
usos supuestos/ano). Declarado fuera: catering, playoffs
supuestos, valor de relaciones, impuestos. Educacion.
"""
GAMES = 41
LEASE = 164000.0
PER_GAME = 6500.0
RESALE = 2000.0
EXPECTED_USED = 30
YEARS = 3
LEASE_GROWTH = 0.03
RENT_GROWTH = 0.05
DISCOUNT = 0.06
LADDER_USED = (20, 25, 26, 30, 35, 41)


def _pv(base, growth):
    return sum(base * (1.0 + growth) ** t
               / (1.0 + DISCOUNT) ** t
               for t in range(YEARS))


def analyze(used=EXPECTED_USED):
    if not 0 <= used <= GAMES:
        raise ValueError("uso supuesto entre 0 y 41")
    rent_cost = PER_GAME * used
    lease_net_resale = LEASE - RESALE * (GAMES - used)
    ladder = []
    for u in LADDER_USED:
        ladder.append({"used": u,
                       "rent_cost": PER_GAME * u,
                       "lease_cost": LEASE,
                       "saving_lease": PER_GAME * u - LEASE})
    return {"games": GAMES, "lease": LEASE,
            "per_game": PER_GAME, "resale": RESALE,
            "used": used, "rent_cost": rent_cost,
            "lease_cost": LEASE,
            "saving_lease": rent_cost - LEASE,
            "lease_per_game_full": LEASE / GAMES,
            "breakeven_used": LEASE / PER_GAME,
            "breakeven_used_resale":
                (LEASE - RESALE * GAMES)
                / (PER_GAME - RESALE),
            "lease_net_resale": lease_net_resale,
            "saving_lease_resale": rent_cost
            - lease_net_resale,
            "pv_lease_3y": _pv(LEASE, LEASE_GROWTH),
            "pv_rent_3y": _pv(PER_GAME * EXPECTED_USED,
                              RENT_GROWTH),
            "ladder": ladder}
