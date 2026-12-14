"""Clausula de rescision / release clause (ola 39).

ILUSTRATIVO ETIQUETADO: ningun club, jugador, contrato
ni clausula real. Distinto del buyback (ola 37), el
sell-on (ola 34) y la obligacion de compra (ola 38):
aqui cualquier comprador supuesto puede llevarse al
jugador supuesto pagando la clausula supuesta fija, y
el jugador supuesto acepta salario supuesto menor a
cambio de clausula supuesta baja (salida barata). El
club supuesto elige el menu supuesto clausula/salario
anual supuesto: $15 M/$1 M, $25 M/$3 M, $40 M/$5 M,
$60 M/$7 M, sin clausula/$7,5 M supuestos. Valor
supuesto del jugador en 2 anos supuestos: $8 M
supuestos con prob. supuesta 40 %, $25 M supuestos con
40 %, $60 M supuestos con 20 %; descuento supuesto
8 %. Si el valor supera la clausula, la perdida
supuesta es valor menos clausula (recibe la clausula,
pierde al jugador).

Titular con supuestos por defecto: el optimo supuesto
es interior, clausula supuesta $25 M: salario PV
supuesto $5,78 M supuestos + perdida esperada PV
supuesta $6,00 M supuestos = $11,78 M supuestos. La
clausula supuesta $15 M ahorra salario supuesto pero
la perdida esperada PV supuesta sube a $11,15 M
supuestos (total supuesto $13,07 M supuestos); blindar
con $60 M supuestos cuesta $13,48 M supuestos en
salario PV supuesto y sin clausula $14,44 M supuestos.
La clausula supuesta no es un precio: es el punto donde
el ahorro salarial supuesto deja de pagar la cola
supuesta. Declarado fuera: voluntad del jugador,
impuestos, clausulas espejo, negociacion real.
Educacion, no consejo legal ni de negociacion.
"""
MENU = ((15.0, 1.0), (25.0, 3.0), (40.0, 5.0),
        (60.0, 7.0), (None, 7.5))
VALUES = ((8.0, 0.40), (25.0, 0.40), (60.0, 0.20))
YEARS = 2
DISCOUNT = 0.08
DEFAULT_INDEX = 1


def _row(clause, wage):
    if clause is None:
        expected_loss, trigger = 0.0, 0.0
    else:
        expected_loss = sum(p * max(v - clause, 0.0)
                            for v, p in VALUES)
        trigger = sum(p for v, p in VALUES if v > clause)
    wage_pv = sum(wage / (1 + DISCOUNT) ** t
                  for t in range(YEARS))
    loss_pv = expected_loss / (1 + DISCOUNT) ** YEARS
    return {"clause": clause, "wage": wage,
            "trigger_prob": trigger,
            "expected_loss": expected_loss,
            "wage_pv": wage_pv, "loss_pv": loss_pv,
            "total_pv": wage_pv + loss_pv}


def analyze(index=DEFAULT_INDEX):
    if not 0 <= index < len(MENU):
        raise ValueError("menu supuesto fuera de rango")
    ladder = [_row(c, w) for c, w in MENU]
    best = min(ladder, key=lambda r: r["total_pv"])
    return {"index": index, "chosen": ladder[index],
            "best": best, "ladder": ladder,
            "values": VALUES}
