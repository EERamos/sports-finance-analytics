"""Eficiencia de mercado y closing line value, CLV (ola 5). EDUCACIÓN.

Sin cuotas reales: la fuente gratuita de cuotas históricas excluye
productos construidos con bots/IA (ola 2), así que no se descarga ni se
republica ninguna línea real. Todo es definición + simulación etiquetada.

Idea: si apuestas a cuota o y el mercado cierra con probabilidad justa
(sin margen) p_cierre, tu CLV = p_cierre*o - 1. Si el cierre fuera la
verdad, ese es tu retorno esperado por unidad. Batir el cierre de forma
sistemática es evidencia de ventaja; un resultado suelto no lo es, porque
la varianza de corto plazo domina. La simulación lo muestra: con CLV
positivo fijo, el ROI realizado tras n apuestas sigue pudiendo ser
negativo con probabilidad nada despreciable. No es consejo de apuesta.
"""
import math
import random


def fair_prob(odds_for, odds_against):
    """Probabilidad justa por normalización proporcional (convención;
    ignora el sesgo favorito-longshot, ver calibración ola 2)."""
    a, b = 1.0 / odds_for, 1.0 / odds_against
    return a / (a + b)


def clv(odds_taken, closing_fair_prob):
    """CLV por unidad apostada si el cierre justo fuera la verdad."""
    return closing_fair_prob * odds_taken - 1.0


def simulate_roi(odds_taken, true_prob, n_bets, n_paths=4000, seed=42):
    """SIMULACIÓN: apuestas planas de 1 unidad, verdad = true_prob (en el
    sitio, la probabilidad justa de cierre que ponga el lector).
    Devuelve media, desviación y P(ROI realizado < 0) del ROI medio."""
    rng = random.Random(seed)
    ev = clv(odds_taken, true_prob)
    # sd exacta del pago X (gana o-1 con p, pierde 1 con 1-p):
    # Var = p*(o-1)^2 + (1-p)*1 - ev^2
    var_one = true_prob * (odds_taken - 1.0) ** 2 + (1.0 - true_prob) - ev ** 2
    sd_one = math.sqrt(max(var_one, 0.0))
    neg, rois = 0, []
    for _ in range(n_paths):
        wins = sum(1 for _ in range(n_bets) if rng.random() < true_prob)
        roi = (wins * (odds_taken - 1.0) - (n_bets - wins)) / n_bets
        rois.append(roi)
        neg += roi < 0
    rois.sort()
    return {"ev_per_bet": ev, "sd_one_bet": sd_one,
            "sd_mean_roi": sd_one / math.sqrt(n_bets),
            "p_negative_roi": neg / n_paths,
            "roi_p10": rois[int(0.10 * n_paths)],
            "roi_median": rois[n_paths // 2],
            "roi_p90": rois[int(0.90 * n_paths)]}
