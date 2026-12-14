"""Vida media de la eficiencia: descubrimiento de precio (ola 17).

SIMULADOR ETIQUETADO: ningún mercado ni cuota real (términos de
la fuente, ola 2). La noticia, la probabilidad verdadera tras ella
y la velocidad de ajuste son supuestos del lector; la matemática
de la convergencia es exacta.

Modelo declarado: en t=0 llega una noticia que mueve la
probabilidad verdadera de p0 a p1, pero el precio del mercado
converge exponencialmente con vida media H (minutos):

  p_mercado(t) = p1 - (p1-p0) * 2^(-t/H)

Apostar a favor a la cuota ofrecida (con margen m cargado:
cuota = 1/(p_mercado*(1+m))) tiene EV por unidad
p1*cuota - 1, que decae con la misma vida media y se vuelve
negativo cuando el mercado ya incorporó la noticia y solo queda
el margen. Es la otra cara del CLV (ola 5): el closing line
value que capturas es, en este modelo, la distancia que el
precio aún no recorrió cuando apostaste. Y enlaza con el LMSR
(ola 12): en un creador de mercado logarítmico, mover el precio
de p0 a mitad de camino cuesta un flujo de acciones
b*(logit(p_mitad) - logit(p0)), la liquidez b pone precio a la
velocidad: con b grande, hace falta mucho flujo para descubrir
el precio, y la vida media efectiva se alarga.

Límites declarados: convergencia exponencial suave (los mercados
reales saltan, sobre-reaccionan y tienen horquillas); p1 se trata
como conocida por el lector, que es justo lo que nadie conoce;
sin costos de transacción ni límites. Educación, no consejo.
"""
import math


def _logit(p):
    return math.log(p / (1.0 - p))


def analyze(p0=0.50, p1=0.65, half_life_min=30.0, margin=0.05,
            liquidity_b=100.0):
    """EV de apostar tras la noticia según el tiempo transcurrido."""
    if not 0.0 < p0 < 1.0 or not 0.0 < p1 < 1.0:
        raise ValueError("p0 y p1 deben estar en (0, 1)")
    if p0 == p1:
        raise ValueError("sin noticia (p0 == p1) no hay descubrimiento")
    if half_life_min <= 0:
        raise ValueError("half_life_min debe ser positivo")
    if not 0.0 <= margin < 1.0:
        raise ValueError("margin debe estar en [0, 1)")
    if liquidity_b <= 0:
        raise ValueError("liquidity_b debe ser positivo")

    def market_p(t):
        return p1 - (p1 - p0) * 0.5 ** (t / half_life_min)

    def ev_at(t):
        odds = 1.0 / (market_p(t) * (1.0 + margin))
        return p1 * odds - 1.0

    rows = []
    for mult in (0.0, 0.5, 1.0, 2.0, 3.0, 4.0):
        t = mult * half_life_min
        pm = market_p(t)
        rows.append({
            "half_lives": mult, "minutes": t, "market_p": pm,
            "odds_offered": 1.0 / (pm * (1.0 + margin)),
            "ev": ev_at(t),
            "gap_pp": (p1 - pm) * 100.0,
        })
    # Instante en que el EV se agota: p_mercado = p1/(1+m).
    p_breakeven = p1 / (1.0 + margin)
    frac = (p1 - p_breakeven) / (p1 - p0)
    if 0.0 < frac < 1.0:
        t_breakeven = half_life_min * math.log2(1.0 / frac)
    elif frac >= 1.0:
        t_breakeven = 0.0  # ni en t=0 hay EV: el margen ya come todo
    else:
        t_breakeven = math.inf  # sin margen, EV>0 siempre (decae a 0)
    p_mid = (p0 + p1) / 2.0
    return {
        "p0": p0, "p1": p1, "half_life_min": half_life_min,
        "margin": margin, "liquidity_b": liquidity_b,
        "rows": rows,
        "ev_at_zero": ev_at(0.0),
        "ev_one_half_life": ev_at(half_life_min),
        "t_breakeven_min": t_breakeven,
        # LMSR (ola 12): acciones para llevar el precio a mitad de
        # camino; el costo neto de comprarlas es la integral.
        "lmsr_shares_to_mid": liquidity_b
        * (_logit(p_mid) - _logit(p0)),
        "lmsr_cost_to_mid": liquidity_b * (
            math.log(1.0 + math.exp(_logit(p_mid)))
            - math.log(1.0 + math.exp(_logit(p0)))),
    }
