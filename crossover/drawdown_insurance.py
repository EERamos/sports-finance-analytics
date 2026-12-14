"""Seguro de drawdown del bankroll (ola 15), simulación etiquetada.

¿Una regla de stop-loss o de trailing drawdown «asegura» el bankroll
de Kelly (ola 1), y cuánto crecimiento cuesta la prima? Monte Carlo
con semilla (mulberry32 idéntico en Python y JS, como kelly/): las
mismas 1.000 trayectorias de 250 apuestas binarias (p y cuota del
lector, fracción f supuesta) se corren bajo tres reglas:

- sin regla: f constante;
- stop-loss: si el bankroll cae el gatillo (defecto 30 %) bajo el
  inicial, se deja de apostar para siempre (el dinero queda quieto);
- trailing: si el drawdown desde el pico llega al gatillo, la
  fracción se multiplica por el recorte (defecto x0,5) hasta tocar
  un pico nuevo.

Titular (p=55 %, cuota 2,00, f=10 % = Kelly completo, gatillo 30 %,
recorte x0,5, 1.000 trayectorias, semilla 42): sin regla mediana
3,16x pero drawdown mediano 75,0 % y P(drawdown >= 50 %) 96,8 %;
trailing mediana 2,42x, drawdown mediano 59,2 %, P(>=50 %) 86,1 % y
crecimiento log medio -12,7 % (la prima); stop-loss mediana 0,69x, se dispara en el 62,8 % de trayectorias y vende el fondo: asegura
el suelo destruyendo
la mediana. La regla no crea ventaja: cambia la forma de la
distribución, y con p sobreestimada (ola 1) ninguna regla rescata un
f demasiado grande. Educación, no consejo de apuesta ni de inversión.
"""
import math
import statistics

MASK32 = 0xFFFFFFFF


class _Mulberry32:
    """mulberry32, idéntico a kelly/ y a docs/drawdown-insurance.js."""

    def __init__(self, seed=42):
        self.state = seed & MASK32

    def random(self):
        self.state = (self.state + 0x6D2B79F5) & MASK32
        t = self.state
        t = ((t ^ (t >> 15)) * (t | 1)) & MASK32
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & MASK32)) & MASK32
        return ((t ^ (t >> 14)) & MASK32) / 4294967296.0


def _run_rule(outcomes, odds, f, trigger, cut, rule):
    bank = peak = 1.0
    max_dd = 0.0
    triggered = False
    for win in outcomes:
        if rule == "stop" and triggered:
            break
        frac = f
        if rule == "trail" and bank <= peak * (1.0 - trigger):
            frac = f * cut
            triggered = True
        bank *= (1.0 + frac * (odds - 1.0)) if win else (1.0 - frac)
        peak = max(peak, bank)
        max_dd = max(max_dd, 1.0 - bank / peak)
        if rule == "stop" and bank <= 1.0 - trigger:
            triggered = True
    return bank, max_dd, triggered


def analyze(p=0.55, odds=2.0, f=0.10, trigger=0.30, cut=0.5,
            n_bets=250, paths=1000, seed=42):
    """Tres reglas sobre las mismas trayectorias; resumen por regla."""
    if not 0 < p < 1:
        raise ValueError("p en (0,1)")
    if odds <= 1:
        raise ValueError("cuota > 1")
    if not 0 <= f < 1:
        raise ValueError("f en [0,1)")
    if not 0 < trigger < 1:
        raise ValueError("gatillo en (0,1)")
    if not 0 <= cut <= 1:
        raise ValueError("recorte en [0,1]")
    rng = _Mulberry32(seed)
    finals = {r: [] for r in ("none", "stop", "trail")}
    drawdowns = {r: [] for r in finals}
    triggers = {r: 0 for r in finals}
    for _ in range(paths):
        outcomes = [rng.random() < p for _ in range(n_bets)]
        for rule in finals:
            bank, max_dd, trig = _run_rule(
                outcomes, odds, f, trigger, cut, rule)
            finals[rule].append(bank)
            drawdowns[rule].append(max_dd)
            triggers[rule] += trig
    out = {"p": p, "odds": odds, "f": f, "trigger": trigger,
           "cut": cut, "n_bets": n_bets, "paths": paths, "seed": seed}
    for rule in finals:
        out[rule] = {
            "median_final": statistics.median(finals[rule]),
            "mean_log_growth": (sum(math.log(x) for x in finals[rule])
                                / paths / n_bets),
            "median_max_dd": statistics.median(drawdowns[rule]),
            "p_dd50": sum(1 for d in drawdowns[rule] if d >= 0.5) / paths,
            "p_trigger": triggers[rule] / paths,
        }
    base = out["none"]["mean_log_growth"]
    for rule in ("stop", "trail"):
        g = out[rule]["mean_log_growth"]
        out[rule]["growth_cost_pct"] = (
            100.0 * (g / base - 1.0) if base > 0 else float("nan"))
    return out
