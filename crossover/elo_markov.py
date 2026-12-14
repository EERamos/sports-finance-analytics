"""El Elo como cadena de Markov (ola 14), simulador etiquetado.

Ningún pool real: la desviación del rating respecto a la media vive
en 13 estados (-300 a +300, paso 50) y cada periodo salta con un
núcleo gaussiano discretizado hacia (1-theta)·x, reversión a la
media theta (fuerza del campo, recambio, regresión entre temporadas:
la mecánica de la ola 11) con innovación sigma (ruido de resultados,
cf. el RD de la ola 13). La cadena es ergódica: tiene distribución
estacionaria única (iteración de potencias determinista, idéntica en
Python y JS) y un tiempo de mezcla: periodos hasta que la distancia
de variación total al estacionario cae bajo 0,01 desde el peor
arranque.

Titular (theta=0,2, sigma=60): estacionaria con media 0 y SD 99
puntos, el «ancho» del pool no lo pone el ruido solo, lo pone
sigma/sqrt(2·theta-theta²) -, P(>=+200) = 3,8 %, vida media de una
desviación 3,1 periodos y mezcla en 21 periodos. Con theta=0,05 la
SD estacionaria sube a 150 y la mezcla tarda 55: pools sin reversión
se ensanchan y recuerdan (la inflación Elo de la ola 11 es el caso
theta≈0 con deriva). Educación, no consejo.
"""
import math

BINS = [-300 + 50 * i for i in range(13)]


def transition(theta=0.2, sigma=60.0):
    if not 0 < theta < 1:
        raise ValueError("theta en (0,1)")
    if sigma <= 0:
        raise ValueError("sigma > 0")
    rows = []
    for x in BINS:
        row = [math.exp(-((y - (1 - theta) * x) ** 2)
                        / (2 * sigma * sigma)) for y in BINS]
        total = sum(row)
        rows.append([r / total for r in row])
    return rows


def stationary(theta=0.2, sigma=60.0, iterations=2000):
    P = transition(theta, sigma)
    pi = [1.0 / len(BINS)] * len(BINS)
    for _ in range(iterations):
        pi = [sum(pi[i] * P[i][j] for i in range(len(BINS)))
              for j in range(len(BINS))]
    return pi


def mixing_time(theta=0.2, sigma=60.0, tol=0.01):
    """Periodos hasta TV<tol desde el peor estado inicial."""
    P, pi = transition(theta, sigma), stationary(theta, sigma)
    worst = 0
    for start in range(len(BINS)):
        dist = [1.0 if i == start else 0.0 for i in range(len(BINS))]
        steps = 0
        while (0.5 * sum(abs(dist[i] - pi[i])
                         for i in range(len(BINS))) > tol
               and steps < 500):
            dist = [sum(dist[i] * P[i][j] for i in range(len(BINS)))
                    for j in range(len(BINS))]
            steps += 1
        worst = max(worst, steps)
    return worst


def analyze(theta=0.2, sigma=60.0):
    pi = stationary(theta, sigma)
    mean = sum(p * x for p, x in zip(pi, BINS))
    sd = math.sqrt(sum(p * (x - mean) ** 2 for p, x in zip(pi, BINS)))
    return {"theta": theta, "sigma": sigma, "stationary": pi,
            "mean": mean, "sd": sd,
            "p_top200": sum(p for p, x in zip(pi, BINS) if x >= 200),
            "p_center": pi[len(BINS) // 2],
            "half_life": math.log(0.5) / math.log(1 - theta),
            "mixing": mixing_time(theta, sigma),
            "sd_formula": sigma / math.sqrt(2 * theta - theta ** 2)}
