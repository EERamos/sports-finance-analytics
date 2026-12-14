"""Creador de mercado en reventa de boletos (ola 25).

ILUSTRATIVO ETIQUETADO: ninguna plataforma, evento, boleto
ni precio real. En la reventa el valor del boleto depende
de algo que aún no se sabe (¿clasifica el equipo?, ¿juega
la estrella?): modelo declarado de dos estados supuestos,
valor alto $160 con probabilidad supuesta 50 % y valor
bajo $60, y una fracción alfa de compradores/vendedores
informados que ya saben el estado. El creador de mercado
cotiza bid/ask sin perder en esperanza (Glosten-Milgrom):
ask = E[valor | alguien compra], bid = E[valor | alguien
vende]. Comprar es mala noticia para quien te vende: quien
compra puede saber que el valor es el alto.

Titular con supuestos por defecto (alfa=30 %): ask $125,
bid $95, spread $30 sobre un valor medio de $110 (27 %),
sin que nadie gane en esperanza, el spread es el precio
de la selección adversa, no codicia. Sin informados
(alfa=0) el spread es cero; con alfa=50 % sube a $50. Con
comisión supuesta del 10 % por lado, el comprador paga
$137,50 y el vendedor recibe $85,50: el viaje redondo
cuesta $52, casi la mitad del valor medio. Cuando el
evento se resuelve, la incertidumbre muere y el spread
debería colapsar: cobrarlo igual hasta el final es donde
sí habría renta. Enlaces: LMSR (ola 12, subsidiar
liquidez) y piso de reventa (ola 20). Educación.
"""

ALPHA_LADDER = (0.0, 0.10, 0.30, 0.50)


def quotes(alpha, q=0.50, v_high=160.0, v_low=60.0):
    """Bid/ask de equilibrio con informados fracción alfa."""
    if not 0.0 <= alpha <= 1.0 or not 0.0 < q < 1.0:
        raise ValueError("alfa en [0,1], q en (0,1)")
    if v_high < v_low or v_low < 0:
        raise ValueError("valor alto >= bajo >= 0")
    uninformed = (1.0 - alpha) / 2.0
    p_buy_high = alpha + uninformed
    p_buy = q * p_buy_high + (1.0 - q) * uninformed
    ask = (q * p_buy_high * v_high
           + (1.0 - q) * uninformed * v_low) / p_buy
    p_sell_low = alpha + uninformed
    p_sell = 1.0 - p_buy
    bid = (q * uninformed * v_high
           + (1.0 - q) * p_sell_low * v_low) / p_sell
    fair = q * v_high + (1.0 - q) * v_low
    return {"alpha": alpha, "ask": ask, "bid": bid,
            "mid": 0.5 * (ask + bid), "fair": fair,
            "spread": ask - bid,
            "spread_pct_fair": (ask - bid) / fair
            if fair > 0 else 0.0, "p_buy": p_buy}


def analyze(alpha=0.30, q=0.50, v_high=160.0, v_low=60.0,
            fee=0.10):
    if not 0.0 <= fee < 1.0:
        raise ValueError("comisión en [0,1)")
    main = quotes(alpha, q, v_high, v_low)
    buyer_all_in = main["ask"] * (1.0 + fee)
    seller_net = main["bid"] * (1.0 - fee)
    return {
        "alpha": alpha, "q": q, "v_high": v_high,
        "v_low": v_low, "fee": fee, "main": main,
        "buyer_all_in": buyer_all_in,
        "seller_net": seller_net,
        "round_trip_cost": buyer_all_in - seller_net,
        "ladder": [quotes(a, q, v_high, v_low)
                   for a in ALPHA_LADDER],
    }
