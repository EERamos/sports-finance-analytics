"""Draft de expansión: valor de proteger (ola 22), ilustrativo.

ILUSTRATIVO ETIQUETADO: ningún equipo, jugador ni regla real
(las cifras de franquicias/nóminas siguen sin fuente
verificable con licencia). Plantilla supuesta de 15 jugadores
con valor para su equipo (en $M supuestos, decreciente) y un
multiplicador de necesidad del equipo de expansión supuesto
por jugador, cuánto le vale a él cada perfil, por posición o
edad. El equipo protege K jugadores; el de expansión se lleva
al expuesto que más le vale A ÉL (valor propio × necesidad),
y la pérdida es el valor para el equipo de origen de ese
jugador. La lista óptima se busca exacta por enumeración de
subconjuntos (C(15,K), sin Monte Carlo), con desempate
declarado: entre pérdidas iguales, proteger más valor propio
total. La ingenua protege a los K de más valor propio.

Titular con supuestos por defecto (K=7, necesidades tal cual):
la ingenua pierde $15 M, protege por valor propio y deja
expuesto al jugador 9, que el rival quiere mucho (necesidad
1,6), y la óptima pierde $10 M protegiendo al 9 y dejando
expuesto al 8, que vale más en casa ($18 M) pero el rival
apenas quiere (necesidad 0,6): se protege lo que el rival
quiere, no lo que tú valoras. El valor marginal de un cupo
extra no es monótono: del 7 al 8 vale $0 y del 8 al 9, $4 M,
porque los cupos solo muerden cuando tapan al siguiente
objetivo del rival. Con dispersión de necesidades cero
(todos necesidad 1) la óptima y la ingenua coinciden.
Límites: un solo pick, valores y necesidades supuestos y
conocidos, sin compensación ni pull-back. Educación.
"""
import itertools

# Plantilla supuesta: (valor propio $M, necesidad del rival).
ROSTER = ((40.0, 1.0), (36.0, 0.9), (33.0, 1.1), (30.0, 0.8),
          (27.0, 1.2), (24.0, 0.7), (21.0, 1.3), (18.0, 0.6),
          (15.0, 1.6), (12.0, 0.5), (10.0, 1.8), (8.0, 0.4),
          (6.0, 2.0), (5.0, 0.3), (4.0, 2.2))


def _values(need_scale):
    home = [v for v, _ in ROSTER]
    rival = [v * (1.0 + need_scale * (n - 1.0))
             for v, n in ROSTER]
    return home, rival


def _outcome(protected, home, rival):
    exposed = [i for i in range(len(home)) if i not in protected]
    taken = max(exposed, key=lambda i: (rival[i], -i))
    return taken, home[taken]


def optimal_protection(k=7, need_scale=1.0):
    """Lista exacta que minimiza la pérdida; desempate declarado."""
    if k < 0 or k >= len(ROSTER) or int(k) != k:
        raise ValueError("K entero en [0, 14]")
    if need_scale < 0:
        raise ValueError("dispersión no negativa")
    home, rival = _values(need_scale)
    best = None
    for prot in itertools.combinations(range(len(home)), k):
        taken, loss = _outcome(set(prot), home, rival)
        key = (loss, -sum(home[i] for i in prot), prot)
        if best is None or key < best[0]:
            best = (key, prot, taken, loss)
    _, prot, taken, loss = best
    return {"protected": list(prot), "taken": taken, "loss": loss}


def analyze(k=7, need_scale=1.0):
    home, rival = _values(need_scale)
    opt = optimal_protection(k, need_scale)
    naive_prot = list(range(k))  # K de más valor propio
    naive_taken, naive_loss = _outcome(set(naive_prot), home, rival)
    ladder = []
    for kk in range(3, 13):
        o = optimal_protection(kk, need_scale)
        ladder.append({"k": kk, "loss": o["loss"],
                       "taken": o["taken"] + 1})
    for i, row in enumerate(ladder):
        row["marginal_next"] = (row["loss"] - ladder[i + 1]["loss"]
                                if i + 1 < len(ladder) else None)
    return {
        "k": k, "need_scale": need_scale,
        "roster": [{"player": i + 1, "home_value": home[i],
                    "rival_value": rival[i]}
                   for i in range(len(home))],
        "protected": [i + 1 for i in opt["protected"]],
        "taken": opt["taken"] + 1, "loss": opt["loss"],
        "naive_protected": [i + 1 for i in naive_prot],
        "naive_taken": naive_taken + 1, "naive_loss": naive_loss,
        "saving": naive_loss - opt["loss"],
        "exposed_but_kept": [i + 1 for i in range(len(home))
                             if i not in opt["protected"]
                             and i != opt["taken"]
                             and home[i] > opt["loss"]],
        "ladder": ladder,
    }
