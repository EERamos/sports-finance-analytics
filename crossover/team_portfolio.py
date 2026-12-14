"""Portafolio de equipos entre ligas (ola 16), ilustrativo.

Correlaciones INVENTADAS y etiquetadas: ninguna liga, equipo ni
retorno real se afirma (sin nóminas/precios con licencia no hay
serie que medir). Equipos con la misma sigma, pesos iguales,
correlación rho_dentro entre equipos de la misma liga y rho_entre
entre ligas distintas (bloques equicorrelacionados, fórmula exacta):

  var_p / sigma^2 = [1 + (m-1)*rho_dentro + (N-m)*rho_entre] / N

con N equipos y m=N/L por liga. Por defecto N=20, L=4,
rho_dentro=0,30, rho_entre=0,05 supuestos: sigma del portafolio
0,38*sigma y 6,8 apuestas efectivas, contra 0,58*sigma (3,0
efectivas) si los 20 viven en una sola liga y 0,22*sigma si fueran
independientes. La lección es la del portafolio de contratos
(ola 9) un nivel arriba: diversificar entre ligas compra lo que
diversificar dentro no puede, porque el factor común (calendario,
reglas, economía de la liga) es el que queda. Y el suelo lo pone
rho_entre: con correlación cruzada 0,05, ni infinitos equipos
bajan de sqrt(0,05)=0,22*sigma. Educación.
"""
import math


def _var_factor(n, leagues, rho_same, rho_cross):
    m = n / leagues
    return (1.0 + (m - 1.0) * rho_same
            + (n - m) * rho_cross) / n


def analyze(n_teams=20, leagues=4, rho_same=0.30, rho_cross=0.05):
    if n_teams < 1 or leagues < 1 or leagues > n_teams:
        raise ValueError("1 <= ligas <= equipos")
    if not 0.0 <= rho_cross <= rho_same < 1.0:
        raise ValueError("0 <= rho_entre <= rho_dentro < 1")
    vf = _var_factor(n_teams, leagues, rho_same, rho_cross)
    one = _var_factor(n_teams, 1, rho_same, rho_cross)
    return {"n_teams": n_teams, "leagues": leagues,
            "rho_same": rho_same, "rho_cross": rho_cross,
            "sigma_ratio": math.sqrt(vf),
            "effective_bets": 1.0 / vf,
            "one_league_sigma_ratio": math.sqrt(one),
            "one_league_effective": 1.0 / one,
            "independent_sigma_ratio": 1.0 / math.sqrt(n_teams),
            "floor_sigma_ratio": math.sqrt(rho_cross)}
