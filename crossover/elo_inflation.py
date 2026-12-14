"""Inflación/deflación del Elo (ola 11): mecánica, etiquetada.

Un partido Elo con el mismo K para ambos es suma cero: los puntos no
se crean ni se destruyen jugando. La media del pool solo se mueve por
las puertas de entrada y salida, y por reglas asimétricas:

1. Recambio: cada año sale una fracción f del pool con rating medio
   (media + offset_salida) y entra la misma fracción en el rating
   inicial (1.500 en el Elo del repo hermano: inicio 1500, K=32,
   Sackmann CC BY-NC-SA). Deriva anual de la media:
       f * (rating_entrada - (media + offset))  ~  -f*offset
   si la entrada es la media de referencia. Si se retiran estrellas
   (offset>0) la media cae: deflación, un 2.000 de hoy es más
   difícil que un 2.000 de hace una década. Si salen los débiles
   (offset<0) hay inflación.
2. K asimétrico (novato K=64, veterano K=32): los puntos netos
   esperados por partido son (K_novato-K_veterano)*(p_real-p_rating).
   Si el rating del novato está calibrado (p_real=p_rating) no se
   crea nada; si los novatos llegan sistemáticamente infravalorados
   (p_real>p_rating), cada partido inyecta puntos: inflación.
3. Regresión entre temporadas (rating <- 1500 + s*(rating-1500)):
   no mueve la media si esta es 1.500, pero comprime la dispersión:
   deflacta la cima e infla el fondo.

Corrección estándar: recentrar la media a 1.500 cada temporada
(sumar una constante a todos: no cambia diferencias ni
probabilidades dentro del pool) o anclar la entrada al nivel de
salida. Límite honesto: el repo hermano publica solo el top-60
(media 1.757 al corte 2026-05-25, selección, no el pool), así que
aquí NO se mide la inflación real de ningún pool: se deriva la
mecánica con supuestos del lector. Educación, no consejo.
"""


def analyze(turnover=0.10, leaver_offset=350.0, entrant=1500.0,
            mean0=1500.0, years=10, k_new=64.0, k_vet=32.0,
            rated_p=0.50, true_p=0.60, shrink=0.75,
            top=2200.0, bottom=1300.0):
    if not 0 <= turnover <= 1 or years < 0:
        raise ValueError("recambio en [0,1] y años >= 0")
    if not (0 < rated_p < 1 and 0 < true_p < 1):
        raise ValueError("probabilidades en (0,1)")
    if not 0 <= shrink <= 1:
        raise ValueError("shrink en [0,1]")
    # Deriva con offset de salida constante sobre la media vigente y
    # entrada fija: media_{t+1} = media_t + f*(entrada-media_t-offset),
    # geométrica hacia el equilibrio entrada-offset.
    mean = mean0
    for _ in range(int(years)):
        mean += turnover * (entrant - mean - leaver_offset)
    drift_first_year = turnover * (entrant - mean0 - leaver_offset)
    injection = (k_new - k_vet) * (true_p - rated_p)
    return {
        "drift_first_year": drift_first_year,
        "mean_after": mean,
        "mean_change": mean - mean0,
        "equilibrium_mean": entrant - leaver_offset,
        "injection_per_match": injection,
        # Entrada que neutraliza la deriva: igualar al que sale.
        "neutral_entrant": mean0 + leaver_offset,
        "top_shrunk": 1500.0 + shrink * (top - 1500.0),
        "bottom_shrunk": 1500.0 + shrink * (bottom - 1500.0),
        "spread_before": top - bottom,
        "spread_after": shrink * (top - bottom),
    }
