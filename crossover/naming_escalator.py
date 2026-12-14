"""Escalador de naming rights con collar (ola 40).

ILUSTRATIVO ETIQUETADO: ningun estadio, patrocinador,
indice ni monto real. Distinto de la ola 21 (anualidad
con crecimiento fijo supuesto y hazard supuesto) y de la
subasta de naming (ola 30): aqui el fee supuesto escala
con una inflacion supuesta con piso supuesto y techo
supuesto (collar supuesto): escalador supuesto =
min(max(inflacion supuesta, piso supuesto), techo
supuesto). Supuestos: fee supuesto $10 M, plazo supuesto
20 anos, descuento supuesto 8 %, piso supuesto 1 %,
techo supuesto 4 %. Inflacion supuesta iid por ano con
estados supuestos -1 %/2 %/4 %/7 % a probabilidades
supuestas 10/40/30/20 % (declarado: iid supuesto, sin
persistencia supuesta; con iid el PV esperado supuesto
usa el escalador esperado supuesto exacto).

Titular con supuestos por defecto: inflacion esperada
supuesta 3,30 % pero escalador esperado supuesto solo
2,90 % (el techo supuesto recorta mas de lo que el piso
supuesto regala: asimetria supuesta). PV esperado
supuesto con collar supuesto $131,3 M supuestos contra
$135,4 M supuestos sin collar supuesto y $132,3 M
supuestos con crecimiento fijo supuesto 3 %. El collar
supuesto es un seguro supuesto que paga el patrocinador
supuesto en deflacion supuesta y cobra el club supuesto
en inflacion alta supuesta: en el estado supuesto 7 %
persistente el PV supuesto cae de $183,3 M supuestos a
$143,1 M supuestos; en deflacion supuesta -1 % sube de
$98,9 M supuestos a $113,9 M supuestos. Educacion, no
valoracion de ningun activo real.
"""
# (inflacion supuesta, probabilidad supuesta)
STATES = ((-0.01, 0.10), (0.02, 0.40), (0.04, 0.30),
          (0.07, 0.20))
BASE = 10.0
YEARS = 20
DISCOUNT = 0.08
FLOOR = 0.01
CAP = 0.04


def pv(growth, base=BASE, years=YEARS, discount=DISCOUNT):
    return sum(base * (1.0 + growth) ** t
               / (1.0 + discount) ** t
               for t in range(years))


def expected_escalator(floor=FLOOR, cap=CAP):
    return sum(w * min(max(pi, floor), cap)
               for pi, w in STATES)


def analyze(cap=CAP, floor=FLOOR):
    if not -1.0 < floor <= cap < 1.0:
        raise ValueError("piso supuesto <= techo supuesto")
    e_esc = expected_escalator(floor, cap)
    e_inf = sum(w * pi for pi, w in STATES)
    scenarios = []
    for pi, w in STATES:
        esc = min(max(pi, floor), cap)
        scenarios.append({"inflation": pi, "prob": w,
                          "escalator": esc,
                          "pv_collared": pv(esc),
                          "pv_uncapped": pv(pi)})
    ladder = []
    for cap_i in (0.02, 0.03, 0.04, 0.05, 0.10):
        e_i = expected_escalator(floor, cap_i)
        ladder.append({"cap": cap_i,
                       "expected_escalator": e_i,
                       "pv": pv(e_i)})
    return {"cap": cap, "floor": floor,
            "expected_inflation": e_inf,
            "expected_escalator": e_esc,
            "pv_collared": pv(e_esc),
            "pv_uncapped": pv(e_inf),
            "pv_fixed_3": pv(0.03),
            "scenarios": scenarios, "ladder": ladder}
