"""Diseño de un torneo de predicción (ola 10): SIMULACIÓN etiquetada.

La ola 4 mostró que Brier/log son reglas propias: en esperanza, declarar
tu creencia es óptimo. Pero un torneo con premio al ganador no paga el
score esperado: paga quedar primero entre muchos, y eso premia la
varianza. Esta simulación declarada lo mide:

  - campo de 12: 1 hábil honesto (sigma 0,05), 10 débiles honestos
    (sigma 0,12) y 1 débil extremo (misma creencia ruidosa, extremada
    con 0,5 + k*(creencia-0,5), k=1,8 por defecto);
  - cada pregunta: probabilidad verdadera p ~ U[0,15, 0,85], resultado
    Bernoulli(p); creencia = p + sigma*z, z normal aprox. (Irwin-Hall
    de 4 uniformes escalado, mulberry32 semilla 42, idéntico JS);
  - gana el menor score medio (Brier o log) tras N preguntas.

Con 10 preguntas el extremo -el peor score esperado del campo- gana
más seguido que el hábil; con 100, la habilidad manda. Palancas de
diseño que enumera el sitio: más preguntas, pagar por score (lineal)
en vez de winner-take-all, log castiga la certeza falsa en el score
medio, registrar pronósticos antes del evento. Ningún torneo,
pronosticador ni premio real. Educación.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kelly.kelly import Mulberry32  # noqa: E402

CLIP = 0.01
FIELD = 12  # 1 hábil + 10 débiles honestos + 1 débil extremo


def _clip(p):
    return min(1 - CLIP, max(CLIP, p))


def _z(rng):
    """Normal aprox.: (suma de 4 uniformes - 2) * sqrt(3), varianza 1."""
    return (rng.random() + rng.random() + rng.random()
            + rng.random() - 2.0) * math.sqrt(3.0)


def _score(rule, p, y):
    if rule == "brier":
        return (p - y) ** 2
    if rule == "log":
        return -math.log(p) if y else -math.log(1 - p)
    raise ValueError(f"regla desconocida: {rule}")


def simulate(n_questions=30, sigma_skilled=0.05, sigma_weak=0.12,
             extremity=1.8, rule="brier", tournaments=1000, seed=42):
    if n_questions < 1 or tournaments < 1:
        raise ValueError("preguntas y torneos deben ser positivos")
    if sigma_skilled < 0 or sigma_weak < 0 or extremity < 0:
        raise ValueError("sigma y extremidad no pueden ser negativos")
    rng = Mulberry32(seed)
    wins = [0, 0, 0]      # hábil, débiles honestos (total), extremo
    means = [0.0, 0.0, 0.0]
    for _ in range(tournaments):
        scores = [0.0] * FIELD
        for _ in range(n_questions):
            p_true = 0.15 + 0.70 * rng.random()
            y = 1 if rng.random() < p_true else 0
            for i in range(FIELD):
                sigma = sigma_skilled if i == 0 else sigma_weak
                belief = _clip(p_true + sigma * _z(rng))
                if i == FIELD - 1:
                    belief = _clip(0.5 + extremity * (belief - 0.5))
                scores[i] += _score(rule, belief, y)
        best = min(range(FIELD), key=lambda i: scores[i])
        wins[0 if best == 0 else 2 if best == FIELD - 1 else 1] += 1
        means[0] += scores[0] / n_questions
        means[1] += scores[1] / n_questions
        means[2] += scores[FIELD - 1] / n_questions
    return {
        "rule": rule, "n_questions": n_questions, "field": FIELD,
        "tournaments": tournaments,
        "mean_score_skilled": means[0] / tournaments,
        "mean_score_weak": means[1] / tournaments,
        "mean_score_extreme": means[2] / tournaments,
        "p_win_skilled": wins[0] / tournaments,
        "p_win_weak_each": wins[1] / tournaments / (FIELD - 2),
        "p_win_extreme": wins[2] / tournaments,
    }
