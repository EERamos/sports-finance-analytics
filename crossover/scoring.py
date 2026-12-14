"""Reglas de puntuación propias (proper scoring rules): Brier y log score.

Matemática pura. La única cifra empírica es la validación walk-forward del
Elo ATP del repo hermano sports-analytics (datos Sackmann CC BY-NC-SA 4.0,
corte 2026-05-25), transcrita con cita; `--verify-sibling` la contrasta
contra el JSON hermano si está presente. Esa pieza hermana aún no está
publicada (push en cola): aquí se cita como «en curso», no en vivo.
"""
import math

# Transcritos de sports-analytics/docs/data/atp_elo.json -> validation
# (generado por tennis/src/atp_elo_serve_return.py, ola 3, sin publicar aún).
TENNIS_VALIDATION = {
    "source": "sports-analytics (repo hermano, en curso), Elo ATP propio "
              "sobre datos Jeff Sackmann / Tennis Abstract, CC BY-NC-SA 4.0",
    "cutoff": "2026-05-25",
    "period": "2025-01-01 a fecha de corte, ambos con 10+ partidos previos",
    "n": 3649,
    "brier": 0.2204,
    "log_loss": 0.631,
    "favorite_accuracy": 0.6437,
    "ranking_baseline_n": 3647,
    "ranking_baseline_accuracy": 0.6397,
}


def brier(p, y):
    """(p - y)^2, y en {0,1}. Menor es mejor; 0 perfecto, 1 peor caso."""
    return (p - y) ** 2


def log_loss(p, y):
    """-ln(p) si ocurre, -ln(1-p) si no. Castiga la certeza equivocada sin techo."""
    p = min(max(p, 1e-15), 1 - 1e-15)
    return -math.log(p) if y else -math.log(1 - p)


def expected_brier(q, p):
    """Brier esperado si la prob. verdadera es q y declaras p. Mínimo en p=q."""
    return q * brier(p, 1) + (1 - q) * brier(p, 0)


def expected_log_loss(q, p):
    """Log loss esperado si la prob. verdadera es q y declaras p. Mínimo en p=q."""
    return q * log_loss(p, 1) + (1 - q) * log_loss(p, 0)


def coin_flip_brier():
    """Referencia: declarar 50% siempre da Brier 0.25 ocurra lo que ocurra."""
    return brier(0.5, 1)
