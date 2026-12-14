"""Piso dinámico en la reventa de boletos (ola 20), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún equipo, estadio, plataforma ni
precio real; enlaza el precio dinámico primario de la ola 11
(misma demanda isoelástica supuesta, eps=1,4, capacidad 20.000,
demanda base 26.000 a $50). El precio que vacía el mercado de
reventa es el clearing de la ola 11 con el multiplicador de
demanda m del lector. Una plataforma con piso de reventa
(precio mínimo, típicamente el facial) transa a
max(piso, clearing): si la demanda es fuerte el piso no muerde, el mercado ya paga más, y si es débil el piso muerde y
deja inventario perecedero sin vender, porque a precio piso
la demanda es (piso/clearing)^(-eps) del inventario.

Titular con supuestos por defecto (facial $50, piso=100 % del
facial, m=0,6 demanda débil supuesta, comisión de plataforma
15 % supuesta sobre el vendedor): el clearing es $41,87, el
piso lo deja en $50 y solo se vende el 78,0 %; el vendedor
neta $33,15 esperados por boleto contra $35,59 si el piso
bajara dinámicamente al clearing al acercarse el evento
(+7,4 %), el asiento vacío al pitazo vale cero (ola 11). Con
m=1,0 el clearing es $60,31 y el piso es irrelevante: un piso
fijo solo actúa cuando duele. El piso protege el mercado
primario y la marca; su costo lo paga el vendedor en
sell-through, y un piso dinámico (que decae hacia el clearing
con el reloj) reparte ese costo. Límites: una categoría de
asiento, sin techo anti-reventa, sin fraude ni identidad,
eps supuesto. Educación, no consejo de precios.
"""
from .ticket_pricing import analyze as _primary

FACE = 50.0
ELASTICITY = 1.4


def analyze(demand_multiplier=0.6, floor_pct=1.0, platform_fee=0.15,
            face=FACE, elasticity=ELASTICITY):
    if demand_multiplier <= 0 or floor_pct <= 0 or face <= 0 \
            or not 0.0 <= platform_fee < 1.0 or elasticity <= 1:
        raise ValueError("supuestos fuera de rango")
    primary = _primary(capacity=20000.0, base_demand=26000.0,
                       ref_price=face, elasticity=elasticity,
                       price=face, multiplier=demand_multiplier)
    clearing = primary["clearing_price"]
    floor = face * floor_pct
    price = max(floor, clearing)
    sell_through = min(1.0, (price / clearing) ** (-elasticity)) \
        if price > clearing else 1.0
    seller_net = price * (1.0 - platform_fee) * sell_through
    # Piso dinámico: decae hasta el clearing (nunca por encima
    # del piso fijo): vende todo al clearing.
    dynamic_floor = min(floor, clearing)
    dynamic_net = clearing * (1.0 - platform_fee)
    ladder = []
    for m in (0.4, 0.6, 0.8, 1.0, 1.3):
        c_m = _primary(capacity=20000.0, base_demand=26000.0,
                       ref_price=face, elasticity=elasticity,
                       price=face,
                       multiplier=m)["clearing_price"]
        price_m = max(floor, c_m)
        sell_m = min(1.0, (price_m / c_m) ** (-elasticity)) \
            if price_m > c_m else 1.0
        ladder.append({"multiplier": m, "clearing": c_m,
                       "sell_through": sell_m,
                       "seller_net": price_m
                       * (1.0 - platform_fee) * sell_m,
                       "floor_binds": floor > c_m})
    return {
        "face": face, "floor": floor, "floor_pct": floor_pct,
        "demand_multiplier": demand_multiplier,
        "platform_fee": platform_fee, "elasticity": elasticity,
        "clearing": clearing, "price": price,
        "floor_binds": floor > clearing,
        "sell_through": sell_through,
        "unsold_share": 1.0 - sell_through,
        "seller_net": seller_net,
        "dynamic_floor": dynamic_floor,
        "dynamic_seller_net": dynamic_net,
        "dynamic_gain": dynamic_net - seller_net,
        "dynamic_gain_pct": (dynamic_net / seller_net - 1.0)
        if seller_net > 0 else 0.0,
        "ladder": ladder,
    }
