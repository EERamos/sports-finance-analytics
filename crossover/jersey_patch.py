"""Parche de patrocinio en la camiseta (ola 22), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún equipo, patrocinador, audiencia
ni fee real (las cifras de franquicias/medios siguen sin
fuente verificable con licencia, olas 3 y 7). El parche es
inventario de medios diminuto y permanente: su valor anual
para el patrocinador se modela como impresiones valoradas a
CPM supuesto, partidos × audiencia por partido × CPM/1.000, recortadas por un factor de visibilidad supuesto (el parche
se ve de refilón, no es un anuncio) y amplificadas por un
multiplicador social supuesto (clips y fotos donde el parche
viaja gratis). Contra ese valor, un fee anual supuesto que
crece g, descontado a r con hazard de contraparte h, como la
anualidad de naming rights de la ola 21: PV esperado del fee
contra PV del valor de medios, y el CPM de equilibrio que
iguala ambos.

Titular con supuestos por defecto (60 partidos, audiencia
1,0 M/partido, CPM $25, visibilidad 0,4, social 1,5×, fee
$1 M/año, g=3 %, r=8 %, T=5, h=1 %, todo supuesto): el valor
de medios es $0,90 M/año y el fee $1,00 M, el patrocinador
paga un 11 % por encima del valor CPM, prima que solo se
justifica si el parche vale algo fuera de impresiones
(asociación, hospitalidad, categoría exclusiva). El CPM de
equilibrio es $27,78; con audiencia doble el valor de medios
($1,80 M) deja el fee barato. Límites: CPM lineal supuesto,
sin saturación ni medición real de visibilidad, impuestos
fuera. Educación, no valoración de ningún activo real.
"""
from .naming_rights import expected_pv


def media_value(games=60, audience_millions=1.0, cpm=25.0,
                visibility=0.4, social=1.5):
    """Valor de medios anual en $M: impresiones × CPM recortado."""
    return (games * audience_millions * 1e6 / 1000.0 * cpm
            * visibility * social / 1e6)


def analyze(games=60, audience_millions=1.0, cpm=25.0,
            visibility=0.4, social=1.5, fee=1.0, growth=0.03,
            discount=0.08, years=5, hazard=0.01):
    if games <= 0 or audience_millions <= 0 or cpm <= 0 \
            or fee <= 0 or years < 1 or int(years) != years:
        raise ValueError("supuestos positivos, años enteros")
    if not 0.0 < visibility <= 1.0 or social <= 0 \
            or not 0.0 <= hazard < 1.0:
        raise ValueError("visibilidad/social/hazard fuera de rango")
    annual_media = media_value(games, audience_millions, cpm,
                               visibility, social)
    pv_media = expected_pv(annual_media, growth, discount,
                           years, hazard)
    pv_fee = expected_pv(fee, growth, discount, years, hazard)
    nominal_fee = sum(fee * (1.0 + growth) ** t
                      for t in range(years))
    ladder = []
    for aud in (0.5, 1.0, 2.0, 4.0):
        m = media_value(games, aud, cpm, visibility, social)
        ladder.append({"audience_millions": aud,
                       "annual_media": m,
                       "pv_media": expected_pv(
                           m, growth, discount, years, hazard),
                       "fee_over_media": fee / m})
    return {
        "games": games, "audience_millions": audience_millions,
        "cpm": cpm, "visibility": visibility, "social": social,
        "fee": fee, "growth": growth, "discount": discount,
        "years": years, "hazard": hazard,
        "impressions_millions": games * audience_millions,
        "annual_media": annual_media,
        "pv_media": pv_media, "pv_fee": pv_fee,
        "nominal_fee": nominal_fee,
        "fee_over_media": fee / annual_media,
        "premium_pct": 100.0 * (fee / annual_media - 1.0),
        "breakeven_cpm": cpm * fee / annual_media,
        "breakeven_audience": audience_millions * fee
        / annual_media,
        "ladder": ladder,
    }
