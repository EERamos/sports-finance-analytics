"""Incertidumbre del rating: RD estilo Glicko (ola 13), simulador
etiquetado.

Ningún jugador ni rating real: dos ratings inventados con la misma
diferencia Elo y distinta incertidumbre. Elo a secas (olas 4-5)
cotiza la diferencia como si fuera exacta; Glicko añade la
desviación del rating (RD): cuánto puede estar equivocado el número.
Un recién llegado y un veterano pueden compartir 2.100 y no valer
el mismo precio.

Precio con incertidumbre (Glicko-1, Glickman): la probabilidad
esperada usa g(RD) = 1/sqrt(1 + 3 q^2 RD^2/pi^2), q = ln(10)/400,
con el RD del rival: E = 1/(1 + 10^(-g(RD)*diferencia/400)). Al
crecer RD, g cae y el precio se encoge hacia el 50 %: con +100 pts,
RD=0 cotiza 64,0 % (cuota justa 1,56), RD=200 cotiza 61,9 %
(1,62) y RD=350, el RD inicial típico de Glicko, 59,5 % (1,68).
Además se reporta la banda de precio: la diferencia verdadera
±1,96*sqrt(RD1^2+RD2^2) pasada por la curva Elo (con RD=200 en
ambos, +100 pts es compatible con probabilidades del 6,8 % al
97,7 %: el número puntual esconde casi todo el rango).

Conexión Kelly (ola 1): a cuota 1,91, apostar el Kelly del precio
puntual (f=24,5 %) cuando el precio con RD es 61,9 % sobreapuesta
frente al óptimo con incertidumbre (20,1 %): la incertidumbre no
solo mueve el precio, encoge el tamaño. Educación, no consejo.
"""
import math

Q = math.log(10) / 400.0


def glicko_g(rd):
    """Factor de atenuación g(RD) de Glicko-1, en (0, 1]."""
    if rd < 0:
        raise ValueError("RD >= 0")
    return 1.0 / math.sqrt(1 + 3 * Q * Q * rd * rd / math.pi ** 2)


def analyze(diff=100.0, rd=200.0, odds=1.91):
    """Precio puntual vs precio con RD, banda y tamaño Kelly.

    diff = Elo propio - Elo rival; rd = RD de ambos (simétrico, el
    lector mueve uno); odds = cuota decimal ofrecida al favorito.
    """
    if odds <= 1:
        raise ValueError("cuota > 1")
    g = glicko_g(rd)
    p_point = 1.0 / (1.0 + 10 ** (-diff / 400.0))
    p_glicko = 1.0 / (1.0 + 10 ** (-g * diff / 400.0))
    half_band = 1.96 * math.sqrt(2) * rd
    p_low = 1.0 / (1.0 + 10 ** (-(diff - half_band) / 400.0))
    p_high = 1.0 / (1.0 + 10 ** (-(diff + half_band) / 400.0))
    b = odds - 1

    def kelly(p):
        return max(0.0, (b * p - (1 - p)) / b)

    return {"diff": diff, "rd": rd, "odds": odds, "g": g,
            "p_point": p_point, "p_glicko": p_glicko,
            "shrink_pp": 100.0 * (p_point - p_glicko),
            "fair_odds_point": 1.0 / p_point,
            "fair_odds_glicko": 1.0 / p_glicko,
            "p_low": p_low, "p_high": p_high,
            "band_width_pp": 100.0 * (p_high - p_low),
            "kelly_point": kelly(p_point),
            "kelly_glicko": kelly(p_glicko)}
