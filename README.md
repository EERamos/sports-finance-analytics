# Deporte × Finanzas, Sports + Finance Analytics

Proyecto paraguas de **Eduardo Ramos, CFA**: los mismos métodos
cuantitativos, probabilidad, riesgo, optimización, backtesting, aplicados
al deporte y a los mercados. Este repositorio es la portada y el lugar de
los *cruces*: preguntas que son a la vez deportivas y financieras.

**Sitio:** https://eeramos.github.io/sports-finance-analytics/
(GitHub Pages desde `main`/`docs`)

## Repositorios hermanos

| Repo | Sitio | Qué contiene |
|---|---|---|
| [sports-analytics](https://github.com/EERamos/sports-analytics) | [eeramos.github.io/sports-analytics](https://eeramos.github.io/sports-analytics/) | F1 (FastF1), fútbol (StatsBomb xG), NBA, NFL, MLB |
| [finance-analytics](https://github.com/EERamos/finance-analytics) | [eeramos.github.io/finance-analytics](https://eeramos.github.io/finance-analytics/) | Backtests honestos, riesgo, rotación sectorial |

## Pieza insignia: simulador de Kelly

¿Cuánto arriesgar cuando tienes ventaja? El criterio de Kelly responde
para una apuesta binaria con cuota decimal:

```
f* = (b·p − q) / b        b = cuota − 1,  q = 1 − p
g(f) = p·ln(1 + b·f) + q·ln(1 − f)   (crecimiento log esperado)
```

- `kelly/kelly.py`, módulo Python (solo biblioteca estándar): fracción de
  Kelly, Kelly fraccionario, curva de crecimiento g(f), Monte Carlo de
  trayectorias de bankroll con semilla reproducible, probabilidad de ruina
  práctica (caer a ≤10 % del bankroll inicial) y drawdown, y tabla de error
  de estimación.
- `kelly/odds.py`, probabilidad implícita y *overround*: qué probabilidad
  esconde una cuota y cuánto margen lleva.
- `docs/`, sitio interactivo (HTML/CSS/JS vanilla, sin build): simulador
  de Kelly con sliders y trayectorias Monte Carlo en canvas, más la
  calculadora de overround. El JS usa las mismas fórmulas y el mismo
  generador aleatorio (mulberry32) que el Python: los números coinciden.
- `docs/data/kelly.json`, grid precalculado (crecimiento y ruina contra
  fracción de Kelly) bajo supuestos declarados.

### Cómo correr

```bash
python3 -m kelly --export docs/data/kelly.json   # tabla de escenarios + grid
python3 -m unittest discover -s tests -v          # suite completa (794 pruebas)
python3 -m crossover --verify-sibling --export-corr docs/data/elo_correlation.json  # olas 4-10
python3 -m crossover --export-momentum docs/data/elo_momentum.json  # ola 7
python3 tools/a11y_audit.py                       # auditoría a11y estática (olas 6-8)
python3 -m crossover --export-ensemble docs/data/elo_ensemble.json  # ola 20, ensamble real
python3 -m crossover --export-serve-return docs/data/serve_return.json  # ola 21, saque/resto real
python3 -m crossover --export-grand docs/data/grand_ensemble.json  # ola 22, gran ensamble real
python3 -m crossover --export-uncertainty docs/data/ensemble_uncertainty.json  # ola 23, bootstrap real
python3 -m crossover --export-breakdown docs/data/ensemble_breakdown.json  # ola 24, desglose real
python3 -m crossover --export-parity docs/data/nfl_parity.json  # ola 10, NFL real
python3 -m crossover --export-home docs/data/nfl_home.json      # ola 12, localía NFL real
python3 -m crossover --export-trade docs/data/draft_trade.json  # ola 14, tabla de canje real
python3 -m crossover --export-elo-gap docs/data/ensemble_elo_gap.json  # ola 30, brecha Elo real
python3 -m crossover --export-level-gap docs/data/ensemble_level_gap.json  # ola 31, nivel x brecha real
python3 -m crossover --export-surface-gap docs/data/ensemble_surface_gap.json  # ola 32, superficie x brecha real
python3 -m crossover --export-format-gap docs/data/ensemble_format_gap.json  # ola 33, Bo5/Bo3 real
python3 -m crossover --export-bo5-gap docs/data/ensemble_bo5_gap.json  # ola 34, Bo5 por brecha real
python3 -m draft --export docs/data/draft.json     # curva histórica del draft
python3 -m franchise                               # sensibilidad ilustrativa
python3 -m calibration                            # calibración (simulación)
python3 -m http.server --directory docs           # sitio en localhost:8000
```

Sin dependencias para la pieza insignia (biblioteca estándar). El
`pyproject.toml` lista las librerías de los dominios deportivos/financieros
para análisis futuros.

### El supuesto central (y su límite)

Kelly trata la probabilidad de ganar `p` como **conocida**. En la realidad
`p` se estima, y sobreestimarla es mucho más caro que subestimarla: creer
55 % con cuota 2,00 cuando la verdad es 52 % deja ventaja positiva, pero
apostar Kelly completo destruye el crecimiento (g < 0). De ahí el Kelly
fraccionario (½, ¼). El sitio y el módulo muestran esta sensibilidad
explícitamente.

## Ola 2: calibración, nómina e índice de cruces

- **Calibración de probabilidades implícitas, SIMULACIÓN**
  (`calibration/`, sección `#calibracion` del sitio). La fuente gratuita de
  cuotas históricas (football-data.co.uk) declara sus datos para
  particulares y excluye productos construidos con bots/IA, así que **no**
  descargamos ni republicamos cuotas reales. En su lugar: verdad inventada y
  conocida, casa simulada con margen `m` y sesgo favorito-longshot `α`
  (`q_i = (1+m)·p_i^α/Σ p_j^α`, tope q ≤ 0,99), 20 000 partidos con semilla
  42 por defecto. Con α=0,90 y m=5 % (ilustrativos): los longshots (<10 %)
  se cotizan a 6,4 % y ocurren 5,2 %; los favoritos (≥60 %) se cotizan a
  76,6 % y ocurren 80,1 %, quitar el margen proporcionalmente no corrige
  el sesgo. `python3 -m calibration --export docs/data/calibration.json`;
  con `--csv tu_archivo.csv` (columnas `odds_home,odds_draw,odds_away,result`)
  corre el idéntico análisis sobre datos que descargues tú bajo los
  términos de su fuente.
- **Eficiencia salarial, PLANEADO** (sección `#nomina`): método publicado
  (costo por victoria sobre la base, residuo contra log-nómina, frontera
  con salary cap), requisitos de datos explícitos y calculadora de fórmulas
  sobre números que escriba el lector. Sin rankings hasta verificar una
  fuente de nóminas con licencia clara; ningún número de equipo real.
- **Índice de cruces** (sección `#indice`): todos los análisis de los tres
  sitios con estado (publicado / simulación / en preparación / planeado) y
  enlaces a sitios y repos. Lo de la ola 2 de los repos hermanos enlaza a
  la portada de cada sitio hasta publicarse.

## Ola 3: draft como opción real, franquicias e índice actualizado

- **Draft como opción real, DATOS REALES** (`draft/`, sección `#draft`).
  nflverse `draft_picks` (Pro Football Reference vía nflverse, CC-BY 4.0
  según la documentación de nflreadpy, verificada 2026-12-13), cohorte
  madura 1980–2015: 10 105 picks, 36 drafts. w_av (Approximate Value de
  PFR) medio: pick 1 = 73,1; picks 2–5 = 57,0; 21–32 = 35,3; 33–64 = 27,9;
  201–256 = 6,5 con mediana 1. P(Pro Bowl): 69 % en el pick 1, 3 % tras el
  200. Ajuste descriptivo w_av ≈ 77,2 − 13,2·ln(pick). Quien nunca jugó
  cuenta como 0. Sin datos salariales en la fuente: no se calcula el
  excedente sobre el contrato de novato. El simulador de opción de la
  sección es **ilustrativo** (supuestos del lector), separado de los datos.
- **Valoración de franquicias, MÉTODO** (`franchise/`, sección
  `#franquicias`). Sin tabla de valuaciones: las anuales son estimaciones
  privadas sin ingresos auditados ni licencia verificada para republicar.
  Solo transacciones reportadas con fuente y fecha (Chelsea 2022:
  £4 250 M de compromiso = £2 500 M de precio + £1 750 M de inversión,
  SportBusiness 2022-05-25; Commanders 2023: $6 050 M reportados, AP vía
  TVNewsCheck 2023-07-20) y calculadora de múltiplos/sensibilidad
  **ilustrativa** sobre supuestos del lector.
- **Índice de cruces** actualizado: draft y franquicias en cruces; la ola 3
  de los repos hermanos marcada «En curso» enlazando a cada portada hasta
  que se publique, no se afirma en vivo lo que aún no lo está.

## Ola 4: scoring, Elo como precio, seguro del atleta y pulido

- **¿Cómo se califica una probabilidad?** (`crossover/scoring.py`, sección
  `#scoring`). Brier y log score con simulador de reglas propias (el mínimo
  esperado está en declarar tu creencia). Cifra real citada: validación
  walk-forward del Elo ATP del repo hermano sports-analytics, Brier 0,2204,
  log-loss 0,631, n=3 649, corte 2026-05-25 (Sackmann CC BY-NC-SA 4.0);
  esa pieza hermana está **en curso**, aún no publicada.
- **El Elo es un precio** (`crossover/elo_price.py`, sección `#elo`).
  Diferencia de rating → probabilidad, actualización = sorpresa × K, y
  volatilidad/drawdown reales derivados de la historia mensual Elo del repo
  hermano (`docs/data/elo_volatility.json`, misma licencia): σ mensual
  31–42 puntos; drawdown mensual máx. Djokovic −245,1, Zverev −249,7.
  Sinner 2 249,6 vs Alcaraz 2 171,7 al corte = 61,0 %.
- **El atleta es un activo sin diversificar** (`crossover/insurance.py`,
  sección `#seguro`). Modelo **ilustrativo** de seguro de carrera (ruina
  compuesta 1−(1−p)^n, prima justa vs recargo, equivalente cierto CRRA);
  ningún atleta ni prima real. Con los supuestos iniciales: P(ruina)
  30,6 %, prima justa $9,18 M sobre carrera de $50 M.
- **Pulido del sitio**: índice fijo de secciones con enlace activo, barra de
  progreso de lectura, aparición suave de secciones (desactivada con
  `prefers-reduced-motion`), skip-link, tablas con scroll en móvil,
  scripts con `defer`, metadatos OG/theme-color y estilos de impresión.
- **Índice de cruces corregido**: la ola 3 de los repos hermanos (finanzas:
  DCF/VIX/Kelly; deporte: tenis, xT, cuarto down) pasa de «Publicado» a
  **«En curso»**, construida en local, push en cola de aprobación, aún no
  en vivo. Los enlaces apuntan a la portada de cada sitio hasta publicarse.

## Ola 5: cuadro exacto, cap e impuesto, CLV y ruta guiada

- **Un cuadro hipotético, probabilidades exactas** (`crossover/bracket.py`,
  sección `#cuadro`). Cuadro de 8 con siembra estándar calculado exacto por
  programación dinámica (Monte Carlo solo verifica: ±0,3 pp). Los seis
  ratings con nombre son **reales y citados**, Elo propio K=32 del repo
  hermano sobre Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, pieza hermana
  en curso, y los dos cupos restantes son **comodines ilustrativos** sin
  nombre. Resultado: Sinner 53,6 % de título, Alcaraz 31,9 %, resto 14,6 %.
  Sliders: ajuste al primer sembrado y compresión de ratings.
- **Salary cap e impuesto de lujo** (`crossover/cap_tax.py`, sección
  `#cap`). Mecánica genérica **ilustrativa** (ninguna liga, umbral ni nómina
  real; el bloqueo de licencias sigue): tramos de $5 M con tasa marginal
  creciente y reincidencia. Con los valores iniciales (nómina $190 M,
  umbral $170 M): impuesto $45 M, costo total $235 M, y un fichaje de $10 M
  cuesta $47,5 M (4,75× su salario), el costo marginal convexo.
- **Closing line value** (`crossover/clv.py`, sección `#clv`). Definición
  (CLV = p_cierre justa × cuota tomada − 1) + **simulación etiquetada**,
  sin cuotas reales (términos de la fuente, ola 2). Tomar 2,10 y cerrar
  1,91/1,91 da CLV +5,0 %, y aun así el ROI realizado tras 200 apuestas es
  negativo ~26 % de las veces en la simulación del sitio. Educación, no
  consejo de apuesta.
- **Empieza aquí** (sección `#empieza`): tres rutas guiadas (cinco minutos,
  deporte con datos reales, mercados y cruces) enlazando lo mejor de los
  tres sitios. **Índice corregido**: olas 3–5 de los tres repos marcadas
  «En curso / push en cola» (draft, scoring y Elo ya no figuran como
  publicados, porque no lo están); se añaden la ola 4 de los hermanos y las
  tres piezas de la ola 5. Pulido ronda 2: rutas guiadas, barras de
  probabilidad en el cuadro, fila actual en la tabla del cap.
  nada se publica sin aprobación de Eduardo).


## Ola 6: diversificación Elo, premio EV, cobertura, glosario e índice maestro

- **Diversificar con ratings** (`crossover/elo_portfolio.py`, sección
  `#portafolio`). Correlación **real derivada** de los cambios mensuales de
  Elo de los 6 jugadores del repo hermano (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25; pieza hermana en curso): 15 parejas, n=14–52 meses comunes,
  correlación media −0,04 y mediana −0,02. Canasta equiponderada
  σ≈13,6 puntos/mes contra σ media individual 36,3. Límites declarados: el
  Elo es suma cero contra el campo y un rating no es invertible. Simulador
  simétrico σ·√((1+(n−1)ρ)/n). Datos: `docs/data/elo_correlation.json`.
- **El premio esperado de un torneo** (`crossover/prize_ev.py`, sección
  `#premio`). **Simulador etiquetado**: probabilidades exactas del cuadro de
  la ola 5 (Elo real citado + 2 comodines ilustrativos), bolsa y reparto
  **ilustrativos** del lector (ningún torneo real). Por defecto (bolsa 100,
  campeón 40 %): EV Sinner 28,2 (σ 13,3), Alcaraz 22,5; la suma de EV es
  exactamente la bolsa.
- **Seguro y cobertura para equipos** (`crossover/team_hedge.py`, sección
  `#cobertura`). Metodología + modelo **ilustrativo** con riesgo de base
  (acierto/falsa alarma del disparador): con los valores iniciales σ del
  ingreso baja 19,1 → 12,7 (−33 %) por $2,72 M de costo esperado; H*
  óptimo $29,5 M. Ningún equipo ni contrato real.
- **Glosario quant-deporte** (`docs/glosario.html`): 35 términos de los tres
  sitios en español llano, buscables sin acentos, enlazando cada pieza.
- **Índice maestro buscable** (sección `#indice`, `docs/catalog.js`): las
  52 piezas de los tres repos, olas 1–6, con filtro en el cliente por texto
  (sin acentos), repo, ola y estado. Estados honestos: olas 1–2 publicadas;
  **olas 3–6 en curso, push en cola**; las olas 6 hermanas figuran como
  entradas genéricas hasta integrar sus títulos.
- **Pulido ronda 3 + auditoría a11y** (`tools/a11y_audit.py`, sin
  dependencias): lang/título/viewport, ids únicos, etiquetas de controles,
  alt/aria, orden de encabezados, anclas, `defer` y contraste WCAG de la
  paleta (7 pares, todos ≥4,5:1). Foco visible también en `select`/búsqueda,
  objetivos táctiles ≥44 px, conteos con `aria-live`, impresión sin filtros.
  nada se publica sin aprobación de Eduardo).


## Ola 7: momentum/reversión Elo, subastas, derechos de medios e índice 57

- **Momentum o reversión en el Elo** (`crossover/elo_momentum.py`, sección
  `#momentum`). **Real derivado** de la historia mensual Elo del repo
  hermano (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25; pieza hermana en
  curso), solo cadenas de meses consecutivos: a 1 mes correlación
  **−0,02** (n=197, ni momentum ni reversión; por jugador +0,40 Sinner a
  −0,39 Draper); a 3 meses **−0,26** (n=75 ventanas solapadas, pendiente
  −0,26): subir >+50 → −10,0 medio en los 3 siguientes, bajar <−50 →
  +49,3. Leave-one-player-out entre −0,50 y −0,13. Límites declarados:
  6 jugadores ex post (sesgo al alza, intercepto +27,9), ventanas no
  independientes, reversión en parte mecánica del Elo K=32. Datos:
  `docs/data/elo_momentum.json`.
- **Subastas de draft** (`crossover/auction.py`, sección `#subasta`).
  **Simulador etiquetado** de teoría de juegos (ningún jugador/liga real):
  primer precio, valores U[0,100], equilibrio b=v·(n−1)/n, valor 80 con
  8 postores: puja óptima 70, excedente esperado 2,10 contra 0 pujando
  80 (gana 53 %). Valor común con señales ruidosas ±20 (semilla 42,
  20 000 subastas, idéntico Python/JS): pujar tu señal pierde −15,6 en
  promedio al ganar (maldición del ganador); sombrear lo corrige pero
  casi deja de ganar contra rivales ingenuos.
- **Derechos de medios** (`crossover/media_rights.py`, sección `#medios`).
  Actualización de la pieza planeada desde la ola 2: **metodología +
  calculadora ilustrativa**, sin cifras de ningún contrato (privados, sin
  fuente verificable). Anualidad creciente: pago 100, g=5 %, r=8 %, T=6 →
  PV 560 contra 680 nominales; con renovación al 130 % del último año, el
  51 % del valor de dos ciclos vive en la renovación. Incluye crecimiento
  implícito por bisección.
- **Índice maestro** a **57 piezas, olas 1–7** (`docs/catalog.js`): las 3
  piezas de cruces de la ola 7 + entradas genéricas de las olas 7 hermanas
  (títulos al integrar), todas «En curso · push en cola». **Ruta guiada**
  actualizada (momentum en la ruta 2; subasta y medios en la 3; texto
  olas 3–7) y **glosario** a 38 términos.
- **Pulido ronda 4**: `forced-colors` (bordes/foco con colores del
  sistema), `prefers-contrast: more`, foco en `summary`, impresión sin
  TOC/progreso; `tools/a11y_audit.py` ahora exige también esas reglas.
  nada se publica sin aprobación de Eduardo).


## Ola 8: Elo vs. mercado, diseño de formatos, capital humano e índice 62

- **Elo contra el mercado: eficiencia** (`crossover/elo_market.py`,
  sección `#eficiencia`). **Educación, sin cuotas reales** (términos de la
  fuente, ola 2): cuotas del lector. Elo +100 dice 64,0 %; cuota 1,65/2,30
  → mercado justo 58,2 % (margen quitado proporcionalmente, convención con
  sesgo declarado). Apostar al favorito rinde **+5,6 % si tu modelo es la
  verdad y −3,9 % si lo es el mercado**; para apenas empatar hay que darle
  ≥41 % de peso a tu modelo frente al precio. Desacuerdo ≠ ventaja: el
  peso se gana con historial walk-forward contra el cierre, no con
  confianza.
- **Diseñar un torneo** (`crossover/tournament_format.py`, sección
  `#formato`). **Simulador etiquetado** (mulberry32 semilla 42, 20 000 por
  formato, idéntico Python/JS) sobre el cuadro de la ola 5: 6 ratings Elo
  **reales citados** (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25; pieza
  hermana en curso) + 2 comodines ilustrativos. P(gana el mejor):
  eliminatoria simple 53,2 % (7 partidos; verificado contra el DP exacto
  53,6 %), grupos+semifinales 53,5 % (15), Bo3 64,6 % (≈16,3 partidos
  esperados, exacto por enumeración del árbol), liga 69,9 % (28).
  Desempate en liga/grupos por rating, declarado. Contendientes efectivos
  1/Σ p²: de 2,54 a 1,83.
- **Capital humano del atleta** (`crossover/human_capital.py`, sección
  `#capital-humano`). **VPN ilustrativo etiquetado** (ningún atleta ni
  salario real; sin impuestos/agente/patrocinios): $2 M creciendo 8 %,
  12 años, riesgo anual de corte 3 %, descuento 8 % → VPN $21,3 M contra
  $31,4 M nominales esperados; el riesgo de corte resta $3,6 M, el 46 %
  del VPN de carrera llega en 5 años, duración 5,1 años, P(completar la
  carrera) 69 %. Etapa posterior $0,2 M×20 años desde el fin planeado
  (simplificación declarada).
- **Índice maestro** a **62 piezas, olas 1–8** (`docs/catalog.js`): las 3
  piezas de cruces de la ola 8 + entradas genéricas de las olas 8 hermanas
  (títulos al integrar), todas «En curso · push en cola». **Ruta guiada**
  actualizada (formato en la ruta 2; eficiencia y capital humano en la 3;
  texto olas 3–8) y **glosario** a 41 términos (corregido el conteo
  declarado, que decía 35 con 38 reales).
- **Pulido ronda 5**: sección destino marcada (`:target`), simulador
  activo con `focus-within`, primera columna pegajosa en tablas móviles,
  variantes `forced-colors`/impresión; `tools/a11y_audit.py` ahora exige
  también esas reglas.
  nada se publica sin aprobación de Eduardo).


## Ola 9: opciones sobre Elo, margen por mercado, contratos e índice 67

- **Futuros y opciones sobre un Elo** (`crossover/elo_options.py`,
  sección `#elo-opciones`). **Mercado hipotético etiquetado** (no existe
  tal contrato): modelo Bachelier normal en puntos, no Black-Scholes.
  Anclas **reales citadas**: rating 2.249,6 y σ mensual observada 31–42
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25; pieza hermana en curso).
  Con K=2.300, σ=35, 6 meses, sin deriva: P(sobre el strike) 27,8 %,
  call 14,7 puntos, put 65,1 (paridad exacta); con σ=42 el call sube a
  20,7, la volatilidad es el activo. Límite central: el Elo es suma
  cero, sin subyacente invertible ni arbitraje que fuerce el precio.
- **El margen depende del mercado** (`crossover/book_margin.py`,
  sección `#margen-mercado`). **Educación, sin cuotas reales** (ola 2):
  modelo declarado de recorte uniforme por resultado. Recorte de 2,5 pp:
  overround 5 % y margen 4,8 % en 2 vías; 50 % y 33,3 % en 20 resultados, el favorito paga lo mismo, el costo extra lo cargan los longshots.
  Anclas de pizarra: 1,91/1,91 → 4,7 %; 2,10/3,30/3,40 → 7,3 %.
- **El equipo como portafolio de contratos**
  (`crossover/contract_portfolio.py`, sección `#contratos`).
  **Metodología + modelo ilustrativo** (ningún equipo/contrato real;
  fuente con licencia sigue bloqueada): compromiso, concentración HHI,
  duración y flexibilidad. Por defecto: nómina $173 M, compromiso
  $578 M ($462 M garantizados), 7,3 contratos efectivos de 15, top-2
  46 %, duración 3,3 años, flexibilidad 20 %.
- **Índice maestro** a **67 piezas, olas 1–9** (`docs/catalog.js`): las 3
  piezas de cruces de la ola 9 + entradas genéricas de las olas 9
  hermanas, todas «En curso · push en cola». **Ruta guiada** actualizada
  (las 3 piezas en la ruta 3; texto olas 3–9) y **glosario** a 45
  términos. Corregido el filtro de ola del catálogo, que no ofrecía la
  ola 8, y el TOC, que no enlazaba las secciones de la ola 8.
- **Pulido ronda 6**: dígitos tabulares en salidas (sin saltos de
  layout), objetivos táctiles en TOC/ruta en móvil, banner visible en
  `forced-colors`, impresión sin controles; `tools/a11y_audit.py` ahora
  exige también dígitos tabulares.
  nada se publica sin aprobación de Eduardo).

## Ola 10: torneo de predicción, patrocinio-opción, paridad NFL e índice 72

- **Diseñar un torneo de predicción** (`crossover/prediction_tournament.py`,
  sección `#torneo-prediccion`). **Simulación etiquetada** (campo de 12:
  1 hábil honesto σ=0,05, 10 débiles honestos σ=0,12, 1 débil extremo ×1,8;
  mulberry32 semilla 42, 1.000 torneos, idéntico Python/JS). La regla propia
  (ola 4) no basta si el premio es winner-take-all: con 10 preguntas el
  extremo -peor score medio, Brier 0,254 vs 0,212- gana el 10,1 % y el
  hábil el 2,7 %; con 100 preguntas, hábil 26,5 % y extremo 1,1 %. El log
  castiga la certeza falsa en el score medio (0,86 vs 0,61) sin arreglar el
  torneo corto. Palancas: más preguntas, pagar por score, registro previo.
- **El patrocinio como opción** (`crossover/endorsement.py`, sección
  `#patrocinio`). **Ilustrativo etiquetado** (ningún atleta/marca/contrato
  real): base fija $2 M×3 años (anualidad) + bono call Black-Scholes sobre
  índice de audiencia (100 hoy, strike 120, σ=35 %, bono 5 % del exceso) +
  renovación aproximada, con riesgo de corte 5 %/año. PV total $6,53 M, el
  29 % es opción, P(bono paga) 42 %; con σ=60 % el total sube a $7,63 M.
  Sin mercado de cobertura: convención de valoración, no arbitraje.
- **Paridad competitiva NFL** (`crossover/league_parity.py`, sección
  `#paridad`). **Datos reales derivados**: nflverse open data (play-by-play
  nflfastR, CC-BY 4.0 salvo FTN no usado) vía repo hermano, temporada
  regular 2021–2025 (`docs/data/nfl_parity.json`). Noll-Scully 1,31 (2023)
  a 1,77 (2024), Gini de victorias 0,18–0,25, SD win% 0,159–0,215 contra
  ideal 0,121. 2022: 271 partidos (uno cancelado), ideal ajustado por G
  desigual. Benchmark con límites declarados (independencia, calendario,
  muestra de 17 partidos).
- **Índice maestro** a **72 piezas, olas 1–10** (`docs/catalog.js`): las 3
  piezas de cruces de la ola 10 + entradas genéricas de las olas 10
  hermanas, todas «En curso · push en cola». **Ruta guiada** actualizada
  (paridad en la ruta 2; torneo y patrocinio en la 3; texto olas 3–10) y
  **glosario** a 49 términos.
- **Pulido ronda 7**: `scrollbar-gutter: stable` (sin salto de layout),
  guionado español (`hyphens: auto`), `select` con altura táctil ≥44 px y
  variantes `forced-colors`/impresión; `tools/a11y_audit.py` ahora exige
  también esas reglas.
  nada se publica sin aprobación de Eduardo).

## Ola 11: inflación Elo, boletos dinámicos, comisión del agente e índice 77

- **Inflación y deflación del Elo** (`crossover/elo_inflation.py`,
  sección `#inflacion-elo`). **Mecánica etiquetada, sin pool real
  medido** (el hermano publica solo top-60, media 1.757: selección).
  El partido con igual K es suma cero; la media deriva por recambio
  (entrada 1.500 vs salida media+offset), K asimétrico con novatos
  infravalorados, inyección (K_n−K_v)·(p_real−p_rating), cero si está
  calibrado, y regresión entre temporadas. Por defecto: −35 pts el
  primer año, media 1.272 en 10 años; corrección: recentrar.
- **Precio dinámico de boletos** (`crossover/ticket_pricing.py`,
  sección `#boletos`). **Simulador ilustrativo etiquetado** (ningún
  equipo/precio real; elasticidad supuesta, no estimada): demanda
  isoelástica ε>1, capacidad 20.000, inventario perecedero. A $50
  demanda 26.000 e ingreso $1,00 M; clearing $60,31 → $1,21 M (+21 %);
  a $80 ocupación 67 % e ingreso $1,08 M. Precio dinámico = misma
  fórmula con inventario restante.
- **La comisión del agente** (`crossover/agent_fees.py`, sección
  `#agente`). **Metodología + ejemplo ilustrativo** (ningún
  atleta/agente real ni tasa «típica»; límites de liga/federación a
  verificar en fuente vigente): A 5 años $100 M/$50 M garantizados vs
  B 4 años $80 M/$70 M. PV esperado $59,9 M vs $62,1 M (atleta
  prefiere B); comisión 3 % sobre nominal prefiere A ($3,00 M vs
  $2,40 M), sobre garantizado/PV se alinea. Checklist de base, timing,
  corte/traspaso y patrocinio separado.
- **Índice maestro** a **77 piezas, olas 1–11** (`docs/catalog.js`): las 3
  piezas de cruces de la ola 11 + entradas genéricas de las olas 11
  hermanas, todas «En curso · push en cola». **Ruta guiada** actualizada
  (inflación en la ruta 2; boletos y agente en la 3; texto olas 3–11) y
  **glosario** a 53 términos.
- **Pulido ronda 8**: sliders con altura táctil ≥44 px, `accent-color`
  y foco visible propio, subrayados de glosario/índice que no dependen
  solo del color, variantes `forced-colors`/impresión;
  `tools/a11y_audit.py` ahora exige también esas reglas.
  nada se publica sin aprobación de Eduardo).

## Ola 12: localía como precio, LMSR, siembra, reparto e índice 89

- **La ventaja de localía, como precio** (`crossover/home_advantage.py`,
  sección `#localia`). **Ancla real derivada**: nflverse (CC-BY 4.0)
  vía repo hermano, NFL temporada regular 2021–2025 sin sede neutral:
  local 717-612-4 en 1.333, 53,9 % (EE ~1,4 pp), margen +2,06 =
  27,4 pts Elo entre iguales. Descriptivo, no causal (sin control de
  calendario/descanso/viaje). Conversor: h=27 lleva 50,0 % → 53,9 %,
  +388 pb, cuota justa 2,00 → 1,86.
  `python3 -m crossover --export-home docs/data/nfl_home.json`.
- **Mercado de predicción LMSR** (`crossover/lmsr.py`, sección
  `#lmsr`). **Simulador ilustrativo etiquetado** (ningún mercado
  real): precios softmax que suman 1 (sin overround, cf. ola 9),
  impacto propio y pérdida máxima del creador b·ln(n). Por defecto
  n=2, b=100, comprar 50: costo $28,09, precio medio 56,2 %, marginal
  62,2 % (+12,2 pp), subsidio máximo $69,31. Conexión CLV (ola 5):
  tu tamaño mueve tu propia línea de entrada.
- **El valor de la siembra** (`crossover/seeding.py`, sección
  `#siembra`). **Ratings hipotéticos etiquetados** (2.100 bajando de
  50 en 50), DP exacto como la ola 5 contra el promedio exacto sobre
  las 40.320 asignaciones del sorteo: semilla 1 40,6 % vs 35,9 %
  (+4,69 pp), final 1 vs 2 32,6 % vs 16,4 %, contendientes efectivos
  3,72 vs 4,30. Con ratings iguales el valor es cero.
- **Reparto de ingresos e impuesto de equilibrio**
  (`crossover/revenue_sharing.py`, sección `#reparto`). **Ilustrativo
  etiquetado** (ninguna liga/cifra real): 8 equipos $400 M–$95 M,
  pool 40 % + impuesto 20 % sobre el exceso de la mediana → Gini
  0,260 → 0,122, máx/mín 4,21× → 1,92×, suma cero; incentivo
  marginal 65 ¢ por dólar. Enlace a la paridad real NFL (ola 10).
- **Índice maestro** a **89 piezas, olas 1–12** (`docs/catalog.js`):
  las 4 piezas de cruces de la ola 12 + entradas genéricas de las
  olas 12 hermanas, todas «En curso · push en cola»; la ola 11
  hermana ya lleva títulos reales (deporte: penales/VAR WC2022, set
  decisivo ATP, primera posesión OT NFL, parques MLB; finanzas:
  Sahm, vivienda, sentimiento, deuda de margen FINRA). **Ruta
  guiada** actualizada (localía y siembra en la ruta 2; LMSR y
  reparto en la 3; texto olas 3–12) y **glosario** a 59 términos.
- **Pulido ronda 9**: foco visible en enlaces/botones/select/búsqueda,
  botón limpiar con altura táctil ≥44 px, salidas largas con
  `text-wrap: balance`; `tools/a11y_audit.py` ahora exige también
  esas reglas.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 13: descanso-precio, Kelly correlacionado, premios, RD e índice 98

- **El descanso, como precio** (`crossover/rest_edge.py`, sección
  `#descanso`). **Ancla real derivada**: nflverse (CC-BY 4.0) vía repo
  hermano, NFL temporada regular 2021–2025 sin sede neutral, descanso
  desde `game_date` (1.256 partidos): más descanso gana 50,1 %
  (n=493), |diferencial| ≥3 días 54,3 % (n=293), pendiente
  +0,84 pp/día (EE 0,57, no significativa) ≈ 5,9 pts Elo/día.
  Descriptivo, no causal; cubos no monótonos (local en semana corta
  63,8 %). Conversor: +3 días a 6 pts/día → 52,6 %, +259 pb.
  `python3 -m crossover --export-rest docs/data/nfl_rest.json`.
- **Kelly con apuestas correlacionadas**
  (`crossover/kelly_correlated.py`, sección `#kelly-correlacionado`).
  **Simulador ilustrativo etiquetado** (cuota 2,00, p supuesta
  conocida): p=55 %, ρ=0,5 → óptimo conjunto 6,6 % c/u (13,3 % total)
  vs 10,0 % ingenuo; ρ=1 el crecimiento ingenuo es negativo; ρ=0
  simultáneo 9,9 %. Enlaces a Kelly (ola 1) y CLV (ola 5).
- **Diseñar la estructura de premios** (`crossover/payout_design.py`,
  sección `#premios`). **Ratings hipotéticos etiquetados**, DP exacto
  de etapas, bolsa 100 y convexidad r entre rondas: r=2 (40/20/10/5)
  → EV semilla 1 23,9 vs semilla 8 6,0 (4,0×), débil −4,0 tras
  entrada de 10; r=3 campeón 58,7 y razón 9,1×; campo igualado, todo
  EV 12,5.
- **Incertidumbre del rating (RD Glicko)**
  (`crossover/rating_uncertainty.py`, sección `#incertidumbre-elo`).
  **Simulador ilustrativo etiquetado**: +100 pts cotiza 64,0 %
  puntual, 61,9 % con RD=200 y 59,5 % con RD=350; banda ≈95 % con
  RD=200: 6,8–97,7 %; Kelly a 1,91 baja de 24,5 % a 20,1 %.
- **Índice maestro** a **98 piezas, olas 1–13** (`docs/catalog.js`):
  las 4 piezas de cruces de la ola 13 + entradas genéricas de las
  olas 13 hermanas, todas «En curso · push en cola»; la ola 12 de
  deporte ya lleva títulos reales (transición WC2022, break points
  ATP, pateadores NFL, tercera vuelta MLB) y finanzas ola 12 sigue
  genérica (en curso). **Ruta guiada** actualizada (descanso e
  incertidumbre en la ruta 2; Kelly correlacionado y premios en la 3;
  texto olas 3–13) y **glosario** a 65 términos.
- **Pulido ronda 10**: cifras que no se parten entre líneas, etiquetas
  de ruta sin salto, enlaces en banners subrayados sin depender del
  color; `tools/a11y_audit.py` ahora exige también esa regla.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 14: viaje/husos, parlay correlacionado, canje del draft, Elo-Markov e índice 109

- **Viaje, husos y descanso, apilados como precio**
  (`crossover/travel_edge.py`, sección `#viaje`). La caché nflverse trae
  estadio y hora pero **no coordenadas ni huso**, y no hay fuente de
  coordenadas con licencia verificada: sin regresión de distancia.
  Conversor que apila las anclas reales (localía 27,4 pts, ola 12;
  descanso 5,9 pts/día no significativo, ola 13) más precio por huso
  **supuesto** del lector (defecto 4 pts/h). Visitante en semana corta
  cruzando 3 husos: −29,7 pts → 45,7 %, cuota 2,19; espejo local
  descansado: +45,1 → 56,5 %.
- **Parlay del mismo partido** (`crossover/parlay.py`, sección
  `#parlay`). **Simulación etiquetada** (sin cuotas reales): cópula
  gaussiana, conjunta exacta por integral Simpson idéntica Python/JS.
  Patas 55 %/55 %, ρ=0,4: conjunta 36,7 % vs 30,3 % del producto, cuota
  justa 2,72 vs 3,31; la casa ingenua que multiplicara con 5 % de
  margen/pata ofrecería 2,98 (EV +9,5 %), por eso cotiza el conjunto.
  Enlaces a margen por mercado (ola 9) y LMSR (ola 12). ρ=−0,4: 23,8 %.
- **Tabla de canje del draft, replicada** (`crossover/draft_trade.py`,
  sección `#canje-draft`). **Curva real** de la ola 3 (nflverse/PFR
  CC-BY 4.0, 1980–2015, w_av ≈ 77,2212 − 13,2226·ln(pick), n=9.079)
  normalizada a pick 1 = 1.000 (10 = 606, 32 = 407, 100 = 211, 256 = 50;
  `docs/data/draft_trade.json` regenerable desde la caché). Canjes
  **hipotéticos etiquetados** (ningún traspaso histórico afirmado): el
  10 por 20+40 deja +19,3 w_av (+41 %) según la media, pero solo
  0,47 → 0,58 estrellas esperadas (P Pro Bowl real por bucket).
- **El Elo como cadena de Markov** (`crossover/elo_markov.py`, sección
  `#elo-markov`). **Simulación etiquetada**: 13 estados de desviación,
  reversión θ e innovación σ, estacionaria por iteración de potencias.
  θ=0,2, σ=60: SD estacionaria 99 pts (≈σ/√(2θ−θ²)=100), P(≥+200)
  3,8 %, vida media 3,1 periodos, mezcla 21; θ=0,05: SD 150, mezcla 55.
- **Índice maestro** a **109 piezas, olas 1–14** (`docs/catalog.js`):
  las 4 piezas de cruces de la ola 14, todas «En curso · push en cola»;
  finanzas ola 12 ya lleva títulos reales (prima por plazo/curva
  10a−2a +0,14 pp y ACM 0,90 %; Gordon con yield SPY 1,075 % y g*
  3,855 %, CAPE stale 2023-09 declarado; small-cap/value IWM/SPY
  −44,7 % e IWD/IWF −51,9 %; petróleo/XLE con WTI $84,21 y SPY +3,03 %
  mediana tras spikes) y deporte ola 13 también (calibración xG WC2022
  skill 19,8 %; superficies ATP Darderi +11,86/Medvedev −11,18; dos
  puntos NFL EV 0,964 vs 0,951; platoon MLB +0,017 xwOBA). Finanzas
  ola 13 y deporte ola 14 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (viaje y canje en la ruta 2; parlay y
  Markov en la 3; texto olas 3–14) y **glosario** a 71 términos.
- **Pulido ronda 11**: párrafos con `text-wrap: pretty`, salidas sin
  guionado, etiquetas de ruta con borde en `forced-colors`/impresión;
  `tools/a11y_audit.py` ahora exige también la regla `pretty`.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 15: xG-Poisson, seguro de drawdown, factor K real, presupuesto e índice 117

- **xG como precio Poisson, con Dixon-Coles**
  (`crossover/xg_poisson.py`, sección `#xg-poisson`). **Equipos
  hipotéticos etiquetados** (sin cuotas reales): rejilla exacta de
  dos Poisson con corrección τ de Dixon-Coles. λ 1,6 vs 1,1,
  ρ=−0,10 supuesto: 1 = 47,8 % (2,09), X = 27,3 % (3,67),
  2 = 25,0 % (4,01), over 2,5 = 50,6 %, ambos marcan 54,4 %;
  sin corrección el empate cae a 24,9 % (+2,37 pp de la corrección,
  over apenas se mueve). Enlace a calibración (ola 2).
- **Seguro de drawdown: stop-loss y trailing**
  (`crossover/drawdown_insurance.py`, sección `#drawdown`).
  **Simulación etiquetada** (mulberry32 idéntico Python/JS, mismas
  1.000 trayectorias × 250 apuestas, cuota 2,00): p=55 %, f=10 %
  (Kelly completo), gatillo 30 % → sin regla mediana 3,16× con
  drawdown mediano 75,0 % y P(≥50 %) 96,8 %; trailing ×0,5 mediana
  2,42×, drawdown 59,2 %, prima −12,7 % de crecimiento log medio;
  stop-loss se dispara 62,8 % y mediana 0,69×. Enlace a Kelly (ola 1).
- **El factor K óptimo del Elo, fuera de muestra**
  (`crossover/k_factor.py`, sección `#factor-k`,
  `docs/data/k_factor.json` regenerable con `--export-k`).
  **Datos reales derivados**: replay walk-forward de la caché ATP
  hermana (Sackmann CC BY-NC-SA 4.0, 2015–2026, corte 2026-05-25,
  31.860 partidos, ambos con 10+ previos al puntuar). K elegido en
  validación 2018–2021 (n=8.465): óptimo K=24 (Brier 0,21848);
  test 2022–2026 (n=11.305) confirma 0,21855 vs 0,21927 de K=32 y
  0,22086 de K=8; curva plana 18–28, K=64 castiga (0,22414).
  Óptimo ex post de test K=20, declarado como tal.
- **Presupuesto de subasta por posición**
  (`crossover/auction_budget.py`, sección `#presupuesto-subasta`).
  **Ilustrativo etiquetado** (curvas inventadas QB/RB/WR/TE, ningún
  precio real): óptimo por marginales iguales (water-filling).
  B=200 → QB 61,4 · RB 51,8 · WR 54,9 · TE 31,8, valor 188,7 vs
  186,2 del reparto igual (+1,4 %); escasez QB ×1,5 → +2,1 %;
  λ=0,21 precio sombra. Enlaces a canje del draft (ola 14) y
  subasta (ola 7).
- **Índice maestro** a **117 piezas, olas 1–15** (`docs/catalog.js`):
  las 4 piezas de cruces de la ola 15, todas «En curso · push en
  cola»; deporte ola 14 ya lleva títulos reales (reinicios WC2022:
  saque de banda 0,0029 vs córner 0,0347 xG/15 s; tiebreaks ATP
  residual split-half r=0,005; despejes NFL 0,098 EP/decisión;
  spray/defensa MLB solo 2026, sin comparación shift-ban).
  Finanzas ola 13 y deporte ola 15 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (xG-Poisson y factor K en
  la ruta 2; drawdown y presupuesto en la 3; texto olas 3–15) y
  **glosario** a 77 términos.
- **Pulido ronda 12**: titulares con `text-wrap: balance`, sliders
  con `touch-action: pan-y` (no secuestran el scroll), conteo del
  índice con altura reservada; `tools/a11y_audit.py` ahora exige
  también la regla de scroll.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 16: leverage WP real, Kelly longshot, decaimiento Elo real, portafolio e índice 130

- **Leverage de win probability** (`crossover/wp_leverage.py`,
  sección `#leverage-wp`, `docs/data/wp_leverage.json` regenerable
  con `--export-wp`). **Datos reales derivados**: caché NFL hermana
  (nflverse/nflfastR CC-BY 4.0, 2021–2025, corte 2026-02-08,
  243.657 jugadas con wp/wpa, kickoffs incluidos). Media |WPA|
  0,0220; Q4 cerrado (≤7) LI 2,00 vs Q4 paliza (>14) LI 0,08;
  tiempo extra LI 3,20; top 1 % de jugadas = 10,1 % del |WPA|
  total. Deslizadores: modelo martingala etiquetado
  σ=√(wp(1−wp)/N) (wp=50 %, N=60 → E|ΔWP| 5,15 pp, LI 2,34).
- **Kelly en futuros y longshots** (`crossover/kelly_longshot.py`,
  sección `#kelly-longshot`). **Simulación etiquetada** (sin cuotas
  reales; sesgo favorito-longshot supuesto por el lector): sesgo
  30 % a cuota 10 → p verdadera 7,3 %, EV −27 %, Kelly 0 (favorito
  a 1,25, mismo sesgo: −6 %). Con el mismo ROI +5 %, Kelly manda
  20,0 % a cuota 1,25 y 0,56 % a cuota 10. Enlaces a Kelly (ola 1)
  y margen por mercado (ola 9).
- **Decaimiento del rating por inactividad**
  (`crossover/rating_decay.py`, sección `#decaimiento-elo`,
  `docs/data/rating_decay.json` regenerable con `--export-decay`).
  **Datos reales derivados**: replay ATP hermano (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, 31.860 partidos, K=24 de la
  ola 15). Vida media elegida en validación 2018–2021: H=8 años
  (0,21810); test 2022–2026 confirma 0,21771 vs 0,21855 sin
  decaer (+0,00084); H=1 castiga (0,22089); óptimo ex post de
  test H=5 declarado.
- **Portafolio de equipos entre ligas**
  (`crossover/team_portfolio.py`, sección `#portafolio-equipos`).
  **Ilustrativo etiquetado** (correlaciones inventadas, ninguna
  liga real): 20 equipos en 4 ligas, ρ 0,30/0,05 supuestas →
  σ 0,38× y 6,8 apuestas efectivas vs 0,58× (3,0) en una liga;
  suelo √ρ entre ligas. Enlace a portafolio de contratos (ola 9).
- **Índice maestro** a **130 piezas, olas 1–17** (`docs/catalog.js`):
  finanzas ola 13 ya lleva títulos reales (amplitud laboral EPOP
  80,7 % pct 93,7, renuncias corr. 0,81; SLOOS 3/6 recesión,
  crédito corr. −0,78; RSP −24 % vs pico 2014 sin reversión;
  cobre/oro pct 6,0 coincidente no predictivo) y deporte ola 15
  también (compactez WC2022 0,174 vs 0,037 xG/tiro; remontadas
  ATP 19,7 %, 0-2 BO5 6,2 %; presión QB hit −0,234 EPA; tipo y
  conteo MLB 4-seam 0,384 xwOBA al contacto). Finanzas ola 14 y
  deporte olas 16–17 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (leverage y decaimiento en la ruta
  2; Kelly longshot y portafolio en la 3; texto olas 3–16) y
  **glosario** a 83 términos.
- **Pulido ronda 13**: índice con `content-visibility: auto`,
  salidas con altura mínima (sin salto al mover deslizadores),
  enlaces de ruta con área táctil; `tools/a11y_audit.py` ahora
  exige también la regla del índice diferido.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 17: margen Elo real, cobertura de futuro, descubrimiento de precio, escrow e índice 141

- **Multiplicador por margen de victoria** (`crossover/elo_mov.py`,
  sección `#margen-elo`, `docs/data/elo_mov.json` regenerable con
  `--export-mov`). **Datos reales derivados**: replay ATP hermano
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, 31.860 partidos,
  K=24 de la ola 15 + decaimiento H=8 de la 16). Multiplicador
  centrado m = 1 + α(d − 1,80) por margen de sets (retiros, 952,
  m=1 neutro): α=0,4 elegido en validación 2018–2021 (0,21757),
  test 2022–2026 confirma **0,21717 vs 0,21771 sin margen**
  (+0,00054). Sin centrar rinde peor (0,21765, infla K); sin
  decaimiento 0,21853. Enlaces a factor K (ola 15) y decaimiento
  (ola 16).
- **Cobertura escalonada de un futuro** (`crossover/futures_hedge.py`,
  sección `#cobertura-futuro`). **Simulación etiquetada** (sin
  cuotas reales; trayectoria y margen supuestos): $100 a 9,00 en
  4 rondas, la escalera bloquea **+$222,6** apostando $577,4 en
  coberturas; cubrir todo en la ronda 1 bloquea +$18,2 y esperar
  a la última +$496,8 arriesgando el −$100. Identidad exacta:
  Σ(h·o) = stake·cuota bloquea el beneficio.
- **Vida media de la eficiencia** (`crossover/price_discovery.py`,
  sección `#descubrimiento-precio`). **Simulación etiquetada**:
  noticia supuesta 50 %→65 %, convergencia exponencial H=30 min,
  margen 5 %: EV +23,8 % en t=0, +7,7 % tras una vida media,
  **cero a los ~68 min** (el margen se come la cola). Enlaces a
  CLV (ola 5) y LMSR (ola 12: 30,2 acciones llevan el precio a
  mitad de camino con b=100).
- **Suavizado del cap y escrow** (`crossover/cap_smoothing.py`,
  sección `#suavizado-cap`). **Ilustrativo etiquetado** (ninguna
  liga real): salto de ingresos supuesto +35 %, reparto 50 %,
  tope de crecimiento 10 %: cap $166,7 M → pool $225,0 M pero
  suavizado $183,3 M; escrow pico **$2,71 mil M el año 5
  (37,1 % de la nómina)**, alcance el año 6, devolución
  amortizada en 3 años declarada. Enlaces a cap (ola 5) y
  reparto (ola 12).
- **Índice maestro** a **141 piezas, olas 1–18** (`docs/catalog.js`):
  deporte ola 16 ya lleva títulos reales (estado del marcador
  WC2022 0,302 vs 0,414 xG/30 finales; H2H ATP nulo split-half
  −0,09; garbage time NFL 15,1 % y −0,056 EPA; consistencia EV
  MLB p90 r=0,91) y deporte ola 17 también (cambio de orientación
  switch 0,0040 xT, Musiala 1,44; ranking vs Elo 64,3 vs 64,0,
  desacuerdos 49,4 %; motion NFL uso 58,5 %, PA+motion +0,049;
  barrel MLB xwOBA 1,287 reconstruido declarado). Finanzas ola 14
  y deporte ola 18 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (margen en la ruta 2; cobertura,
  descubrimiento y escrow en la 3; texto olas 3–17) y **glosario**
  a 89 términos.
- **Pulido ronda 14**: salidas largas de trayectoria sin
  desbordar (`overflow-wrap: anywhere`), subíndices de fórmulas
  sin salto propio; `tools/a11y_audit.py` ahora exige también la
  regla de salidas largas.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 18: Elo final apilado, shrinkage, bye, deducible e índice 153

- **El Elo final, apilado** (`crossover/elo_final.py`, sección
  `#elo-final`, `docs/data/elo_final.json` regenerable con
  `--export-final`). **Datos reales derivados**: replay ATP
  hermano (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, 31.860
  partidos). K=24 (ola 15) + decaimiento H=8 (ola 16) + margen
  α=0,4 (ola 17) + mezcla de superficie
  diff = (1−w)·general + w·superficie. Sin localía: la caché no
  trae país del torneo (solo IOC), bloqueado y declarado; la
  superficie es el análogo honesto. w=0,4 elegido en validación
  2018–2021 (0,21594), test 2022–2026 confirma **0,21559 vs
  0,21717 sin superficie** (+0,00158); la escalera completa desde
  el K=32 pelado (0,21927) suma +0,00368. w=0,3 empata en test
  (0,21556), declarado, no elegido ahí.
- **Kelly con error de estimación** (`crossover/kelly_shrinkage.py`,
  sección `#kelly-shrinkage`). **Simulación etiquetada** (sin
  cuotas reales): prior Beta media 50 % fuerza s, posterior
  p̃ = (k + 0,5·s)/(n + s). Con p̂=58 % en n=50 y s=100:
  p̃=52,7 %, plug-in 16,0 % con crecimiento **−0,44 %** en p̃,
  shrinkage 5,3 % con +0,14 %, el fundamento del Kelly
  fraccionario.
- **El valor del bye** (`crossover/playoff_bye.py`, sección
  `#bye-playoffs`). **Hipotético, DP exacto**: 6 equipos en
  escalera Elo, semillas 1–2 con bye. Paso 50: semilla 1 título
  44,3 % con bye vs 35,8 % sin (**vale +8,5 pp**), semilla 2
  +9,2 pp; ratings iguales 12,5 pp; paso 100 solo +3,2 pp.
  Contrafactual y sin descanso/óxido, declarados.
- **Deducible óptimo para un equipo** (`crossover/deductible.py`,
  sección `#deducible`). **Ilustrativo etiquetado** (pérdida
  discreta supuesta, esperanza $3,0 M): recargo 30 % y γ=2,
  óptimo **d=$30 M, prima $0,78 M** vs $3,90 M cobertura total,
  CE $196,60 M vs $196,10 M. Sin recargo gana d=0; sin aversión,
  retener todo. Enlaza seguro del atleta (ola 4).
- **Índice maestro** a **153 piezas, olas 1–19**
  (`docs/catalog.js`): finanzas ola 14 ya lleva títulos reales
  (balance del hogar TDSP 11,11 %, hipoteca/ingreso 58,4 vs 99,9
  en 2007; manufactura IP +1,97 %, correlación forward −0,05, ISM
  muerto declarado; carry MXN diferencial 2,69 pp percentil 5,
  correlación SPY 0,57; VVIX 106 / SKEW 141, forward nulo) y
  deporte ola 18 también (duelos WC2022 brecha 5× aéreo; entrada
  ATP qualifier +4,25/100, wildcard −2,33; draft QB compra
  paciencia no EPA; rodados MLB HR 3,68 vs 5,49). Finanzas ola 15
  y deporte ola 19 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (Elo final en la ruta 2; shrinkage,
  bye y deducible en la 3; texto olas 3–18) y **glosario** a 95
  términos.
- **Pulido ronda 15**: dígitos tabulares en salidas (no bailan al
  mover deslizadores), `scroll-margin` de secciones ancladas;
  `tools/a11y_audit.py` ahora exige también la regla tabular.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 19: calibración Elo, Kelly con tope, serie 2-3-2, opción put e índice 161

- **Capa de calibración sobre el Elo final**
  (`crossover/elo_calibration.py`, sección `#calibracion-elo`,
  `docs/data/elo_calibration.json` regenerable con
  `--export-calibration`). **Datos reales derivados**: apilado
  ola 18 (ATP Sackmann CC BY-NC-SA 4.0, corte 2026-05-25,
  31.860 partidos); Platt e isotónica (PAVA) ajustadas en
  validación 2018–2021 (n=8.465), confirmadas en test
  2022–2026 (n=11.305), sin realimentar el rating. Nulo
  honesto: la p cruda ya viene calibrada (ECE test 0,56 pp) y
  ninguna capa ayuda fuera de muestra, Platt (a=1,032) test
  0,21565 vs 0,21559 crudo; isotónica (51 bloques) sobreajusta
  validación (0,21521) y en test 0,21592 con log-loss 0,62664
  vs 0,61887.
- **Kelly con límite de stake** (`crossover/kelly_limits.py`,
  sección `#kelly-limites`). **Simulación etiquetada** (sin
  cuotas ni límites reales): f usada = mín(f*, tope/bankroll).
  Con p=55 %, cuota 2,00, bankroll $10.000 y tope supuesto
  $500: stake 10,0 % → 5,0 %, EV $100 → $50, crecimiento al
  **74,9 %** del libre; con bankroll $20.000 el mismo tope
  deja el crecimiento al 43,7 %.
- **Formato de serie 2-3-2** (`crossover/series_format.py`,
  sección `#formato-serie`). **Hipotético, DP exacto**: con
  brecha y localía supuestas de 50, P(título) 67,2 % en
  cualquier orden con 4 en casa, el orden vale 0,0 pp y la
  asignación de sedes **+1,9 pp** vs neutral; cambian duración
  (5,78 vs 5,76) y cambios de sede (2 vs 4).
- **Opción del jugador como put** (`crossover/player_option.py`,
  sección `#opcion-jugador`). **Ilustrativo etiquetado**
  (Black-Scholes, supuestos del lector; enlaza contratos ola
  9): S=$20 M, K=$22 M, σ=35 % supuesta → put **$3,46 M**
  (17,3 % de S), P(ejercer) neutral al riesgo 63,0 %, valor
  tiempo $2,32 M = call del equipo por paridad.
- **Índice maestro** a **161 piezas, olas 1–20**
  (`docs/catalog.js`): deporte ola 19 ya lleva títulos reales
  (construcción WC2022 xG/tiro pico 0,113 a los 10–20 s; fatiga
  ATP carga +3,08/100 selecciona forma, proxy etiquetado;
  goal-line NFL carrera +0,140 vs pase −0,081 EPA, sneak
  +0,500; popup MLB 7,4 %, persistencia 0,63). Finanzas ola 15
  y deporte ola 20 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (calibración en la ruta 2; tope,
  serie y opción en la 3; texto olas 3–19) y **glosario** a 101
  términos.
- **Pulido ronda 16**: `scroll-padding-top` para anclas bajo el
  índice fijo, salidas sin viudas numéricas; `tools/a11y_audit.py`
  ahora exige también la regla de anclas.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 20: ensamble Elo, Kelly neto, descenso, piso de reventa e índice 173

- **Ensamble Elo + ranking** (`crossover/elo_ensemble.py`,
  sección `#ensamble-elo`, `docs/data/elo_ensemble.json`
  regenerable con `--export-ensemble`). **Datos reales
  derivados**: apilado ola 18 + ranking oficial (ATP Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, 31.860 partidos),
  logit(p) = β·ln(rank rival / rank propio). β=0,50 y peso
  w=0,15 elegidos en validación 2018–2021 (n=8.445; faltan
  rankings en 20, contados), test 2022–2026 (n=11.287)
  confirma **0,21513 vs 0,21555 del Elo solo** (+0,00042),
  aunque el ranking solo marca 0,22222: corr(p) = 0,81. El
  óptimo ex post de test w=0,20 (0,21510), declarado.
- **Kelly después de impuestos y comisiones**
  (`crossover/kelly_tax.py`, sección `#kelly-impuestos`).
  **Simulación etiquetada** (ninguna jurisdicción ni casa
  real): impuesto τ sobre la ganancia neta por apuesta (sin
  compensación de pérdidas, declarado) + comisión % del
  stake. Con p=55 %, cuota 2,00, τ=10 % y comisión 0,5 %
  supuestos: f 10,0 % → **4,4 %**, crecimiento al **17,8 %**
  del bruto, y el tamaño ingenuo crece negativo (−0,052 %
  /apuesta); la ventaja desaparece con τ ≥ 17,3 %.
- **El acantilado del descenso** (`crossover/relegation.py`,
  sección `#descenso`). **Ilustrativo etiquetado, DP exacta**
  a 10 temporadas (supuestos del lector; nómina bloqueada):
  R1=$100 M, R2=$40 M, P(descender)=15 %, P(ascender)=25 %,
  parachute=$30 M → V primera $618,5 M vs V segunda $475,8 M,
  acantilado **$142,8 M (1,43×)**; P(descender ≥1 vez en 10)
  80,3 %. El parachute sube V primera $20,5 M.
- **Piso dinámico de reventa** (`crossover/resale_floor.py`,
  sección `#piso-reventa`; enlaza boletos ola 11).
  **Ilustrativo etiquetado**: demanda débil supuesta ×0,60,
  facial $50, piso al facial, comisión 15 % supuesta →
  clearing $41,87, se vende **78,0 %**, neto $33,15 vs
  **$35,59** con piso dinámico al clearing (+7,4 %). Con
  demanda ×1,0 el piso es irrelevante.
- **Índice maestro** a **173 piezas, olas 1–21**
  (`docs/catalog.js`): finanzas ola 15 ya lleva títulos
  reales (deuda 121,19 % del PIB, intereses/ingresos
  21,79 %; balanza −921,7 mil M/12m, pass-through 0,174;
  XLE 2,497× vs ICLN 0,426×; correlación bono-acción +0,636
  con inflación >6 % vs −0,303) y deporte ola 20 también
  (tercio final WC2022 central 0,0265 xG/entrada; bajo techo
  ATP proxy saque 65,0 vs 64,0, persistencia 0,05; blitz NFL
  28 %, EPA 0,006 vs 0,034; velocidad MLB xwOBA 0,373 a
  90-93 vs 0,338 a 99+). Finanzas ola 16 y deporte ola 21
  siguen genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (ensamble en la ruta 2; Kelly neto, descenso y
  piso en la 3; texto olas 3–20) y **glosario** a 107
  términos.
- **Pulido ronda 17**: foco visible con respiro en la ruta
  guiada, guionado suave en salidas largas;
  `tools/a11y_audit.py` ahora exige también la regla de foco.
  sin publicar; nada se publica sin aprobación de Eduardo).

## Ola 21: ensamble saque/resto, line shopping, lotería, naming rights e índice 182

- **Ensamble Elo + saque/resto** (`crossover/serve_return.py`,
  sección `#saque-resto`, `docs/data/serve_return.json`
  regenerable con `--export-serve-return`). **Datos reales
  derivados**: apilado ola 18 + ratings de punto S/R
  (sigmoide(μ+S−R rival), μ=logit(0,64) declarado; ATP Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, 31.860 partidos; faltan
  estadísticas de saque en 1.424, contados). k=0,4, β=21,5 y
  w=0,45 elegidos en validación 2018–2021 (n=8.465), test
  2022–2026 (n=11.305) confirma **0,21395 vs 0,21559 del Elo
  solo** (+0,00164), aunque saque/resto solo marca 0,21727:
  corr(p)=0,84.
- **Kelly con line shopping** (`crossover/line_shopping.py`,
  sección `#line-shopping`). **Simulación etiquetada** (ninguna
  casa ni cuota real; cotización supuesta 1,91/1,98/2,05 con
  60/30/10 %, independiente entre casas, caso optimista
  declarado): la mejor de 5 casas sube la cuota esperada
  1,945 → **2,003**, EV +7,0 % → **+10,2 %**, Kelly 7,4 % →
  10,1 % y el crecimiento se duplica. Enlaza tope de stake
  (ola 19) y CLV (ola 5).
- **Diseño de lotería del draft** (`crossover/draft_lottery.py`,
  sección `#loteria-draft`). **Ilustrativo etiquetado, DP
  exacto** sobre subconjuntos (ninguna liga real; 10 equipos,
  4 picks sorteados con pesos (11−i)^α, resto por orden
  inverso): con α=1 supuesto el peor tiene 18,2 % del pick 1
  y pick esperado 3,32 (plano: 4,00); la prima de tanking
  5→1 vale **1,35 picks y 1,33 incluso con α=0**, el
  incentivo vive en el orden de reserva, no en los pesos.
- **Naming rights como anualidad** (`crossover/naming_rights.py`,
  sección `#naming-rights`; enlaza derechos de medios, ola 7).
  **Ilustrativo etiquetado**: fee supuesto $10 M, g=3 %, r=8 %,
  20 años, hazard de contraparte 1 % supuesto → nominal
  $268,7 M, PV esperado **$122,3 M (45,5 %)**; el hazard se
  lleva $10,0 M. Con hazard=0 se recupera la anualidad de la
  ola 7 exacta.
- **Índice maestro** a **182 piezas, olas 1–23**
  (`docs/catalog.js`): deporte ola 21 ya lleva títulos reales
  (pase clave WC2022 through 0,222 xG, cutback 0,152, centro
  0,129; formato Bo5/Bo3 ATP favorito +1,51 contra −3,00/100;
  tiro profundo NFL +0,318 EPA, 15-19 óptimo; superficie del
  hit MLB AUC 0,824). Finanzas ola 16 y deporte olas 22–23
  siguen genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (saque/resto en la ruta 2; line shopping,
  lotería y naming rights en la 3; texto olas 3–21) y
  **glosario** a 113 términos.
- **Pulido ronda 18**: subtítulos de sección y salidas con
  escalera sin viudas (`text-wrap: balance`);
  `tools/a11y_audit.py` ahora exige también la regla de
  subtítulos.
  sin publicar; nada se publica sin aprobación de Eduardo).


## Ola 22: gran ensamble, Kelly con límites, expansión, parche e índice 197

- **Gran ensamble Elo + ranking + saque/resto**
  (`crossover/grand_ensemble.py`, sección `#gran-ensamble`,
  `docs/data/grand_ensemble.json` regenerable con
  `--export-grand`). **Datos reales derivados**: parámetros
  heredados de las olas 20/21 (β_rank=0,50; k_SR=0,4,
  β_SR=21,5), solo se elige el triple de pesos en el simplex
  (rejilla 0,05) en validación 2018–2021 (n=8.445, muestra
  común): **0,50/0,05/0,45**. Test 2022–2026 (n=11.287)
  **0,21385 vs 0,21555 del Elo solo** (+0,00170) y solo
  +0,00008 sobre Elo+saque/resto (0,21393) en la misma
  muestra; corr(ranking, saque/resto)=0,70.
- **Kelly correlacionado con límites por casa**
  (`crossover/kelly_book_limits.py`, sección
  `#kelly-limites-casa`). **Simulación etiquetada** (olas 13 +
  19 + 21): ρ=0,5 supuesta, tope supuesto $500/casa,
  bankroll $10.000: óptimo 6,64 %/apuesta recortado a
  **5,00 %**, crecimiento al **93,8 %** del libre; el tope
  rescata al ingenuo (0,491 % → 0,625 %/ronda). Dos casas y
  el tope deja de morder el óptimo.
- **Draft de expansión: a quién proteger**
  (`crossover/expansion_draft.py`, sección
  `#expansion-draft`). **Ilustrativo etiquetado, exacto por
  enumeración de subconjuntos**: plantilla y necesidades
  supuestas, K=7: la lista óptima pierde **$10 M** contra
  $15 M de la ingenua, se protege lo que el rival quiere;
  el valor marginal del cupo no es monótono ($0 del 7 al 8,
  $4 M del 8 al 9).
- **Parche de camiseta a CPM** (`crossover/jersey_patch.py`,
  sección `#parche-camiseta`; enlaza naming rights, ola 21).
  **Ilustrativo etiquetado**: valor de medios supuesto
  $0,90 M/año contra fee supuesto $1 M/año, prima del
  **11,1 %** sobre CPM; CPM de equilibrio $27,78, audiencia
  de equilibrio 1,11 M/partido.
- **Índice maestro** a **197 piezas, olas 1–24**
  (`docs/catalog.js`): finanzas ola 16 ya lleva títulos
  reales (productividad +2,39 %, ULC 1,77 %; M2 5,89 %, Fed
  6,74 tn; vivienda 4,75 años; hedged Bund 4,90, JGB 5,31),
  deporte ola 22 (pie débil WC2022 0,101 xG; tiebreak final
  ATP favorito 52,5 %; screen NFL −0,046 EPA; persistencia
  sweet MLB r 0,265) y deporte ola 23 (primer toque 0,135
  xG, 15,2 %; hold ATP 79,4 %, r 0,749; tercer down NFL
  69,3 → 9,9 %; fly jalado MLB xwOBA 0,608). Finanzas ola 17
  y deporte ola 24 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (gran ensamble en la ruta 2;
  Kelly con límites, expansión y parche en la 3; texto olas
  3–22) y **glosario** a 119 términos.
- **Pulido ronda 19**: salidas grandes sin desborde y
  subrayado con respiro en la ruta guiada;
  `tools/a11y_audit.py` ahora exige también esa regla.
  sin publicar; nada se publica sin aprobación de Eduardo).


## Ola 23: incertidumbre del ensamble, Kelly con retiros, agente libre, estadio e índice 205

- **¿La ganancia del gran ensamble es señal?**
  (`crossover/ensemble_uncertainty.py`, sección
  `#incertidumbre-ensamble`, `docs/data/ensemble_uncertainty.json`
  regenerable con `--export-uncertainty`). **Datos reales
  derivados**: bootstrap pareado B=5.000, semilla 42, pesos de
  la ola 22 congelados. En test contra el Elo solo la
  ganancia **+0,001704** tiene IC 95 % [0,000916, 0,002497]:
  señal. Contra Elo+saque/resto la migaja **+0,000079** tiene
  IC 95 % [−0,000011, 0,000171] y P(ganancia ≤ 0)=4,6 %: no
  se distingue de cero al 95 %. Bootstrap iid declarado
  (partidos que comparten jugadores/torneos).
- **Kelly con retiros fijos** (`crossover/kelly_withdrawals.py`,
  sección `#kelly-retiros`). **Simulación etiquetada**: f=5 %
  y retiro supuesto $500 cada 25 apuestas sobre bankroll
  supuesto $10.000 (p=55 %, cuota 2,00 supuestos): la ruina
  práctica pasa de **0,0 % a 1,7 %** y la mediana final de
  $24.305 a $17.568; con $1.000 la ruina llega a 17,0 %. El
  retiro fijo rompe la invarianza de escala de Kelly.
- **Agente libre como subasta de valor común**
  (`crossover/free_agent_auction.py`, sección
  `#agente-libre-subasta`; enlaza la subasta, ola 7).
  **Ilustrativo etiquetado**: 6 postores y ruido $4 M/año
  supuestos, pujar tu señal gana 16,3 % y pierde
  **$2,83 M/año** al ganar ($14,1 M a 5 años garantizados
  supuestos); sombrear $3 M/año lleva la esperanza a ~cero
  ganando solo 1,0 %.
- **Financiamiento público de un estadio**
  (`crossover/stadium_financing.py`, sección
  `#financiamiento-estadio`; enlaza naming rights, ola 21).
  **Ilustrativo etiquetado**: aporte supuesto $300 M contra
  beneficio neto supuesto $15 M/año (g=2 %, hazard 0,5 %,
  30 años): VPN **−$13,1 M** al 5 %, +$66,2 M al 3 %,
  −$68,3 M al 7 %; beneficio de equilibrio $15,68 M/año. El
  signo lo eligen la tasa y el supuesto de incrementalidad.
- **Índice maestro** a **205 piezas, olas 1–25**
  (`docs/catalog.js`): deporte ola 24 ya lleva títulos
  reales (rebote WC2022 segundo tiro 0,150 xG, sumar xG
  doble-cuenta; doble falta ATP 0,562 pts/DF; tempo NFL
  residuo no-huddle +0,036; warning track MLB 3,86/100
  flies). Finanzas ola 17 y deporte ola 25 siguen genéricas
  (en curso, sin inventar). **Ruta guiada** actualizada
  (incertidumbre en la ruta 2; retiros, agente libre y
  estadio en la 3; texto olas 3–23) y **glosario** a 125
  términos.
- **Pulido ronda 20**: valores de slider tabulares y paradas
  de ruta sin partir; `tools/a11y_audit.py` ahora exige
  también la regla de valores de slider.
  sin publicar; nada se publica sin aprobación de Eduardo).

## Ola 24: desglose del ensamble, Kelly fraccional, arbitraje, abonos e índice 222

- **¿Dónde gana el gran ensamble?** (`crossover/ensemble_breakdown.py`,
  sección `#desglose-ensamble`, `docs/data/ensemble_breakdown.json`
  regenerable con `--export-breakdown`). **Datos reales derivados**:
  la misma muestra común de la ola 22 (pesos 0,50/0,05/0,45
  congelados; Sackmann CC BY-NC-SA 4.0, corte 2026-05-25) repartida
  por superficie y nivel, sin re-elegir nada. En test contra el Elo
  solo gana en las tres superficies, pero la hierba aporta poco por
  partido (**+0,000348**, n=1.113) frente a dura (+0,001960) y
  arcilla (+0,001649); la dura contribuye +0,001154 de la ganancia
  total +0,001704 por volumen. La migaja contra Elo+saque/resto vive
  en arcilla (**+0,000224**) y es negativa en hierba (−0,000165) y
  en Grand Slam (−0,000148). Sin intervalos por subgrupo; grupos
  chicos (Finales n=79, nivel O n=59) no se leen.
- **Kelly fraccional: tabla de robustez**
  (`crossover/kelly_fractional.py`, sección `#kelly-fraccional`).
  **Simulación etiquetada** exacta (p supuesta 55 %, cuota 2,00):
  medio Kelly retiene el **75 %** del crecimiento máximo si p
  acierta, con la mitad de SD; si la verdad es 52 %, Kelly completo
  crece **negativo** (−0,101 %/apuesta) pese a haber ventaja y medio
  Kelly crece +0,075 %, casi el máximo alcanzable con la p
  verdadera. Pasarse de tamaño castiga más que quedarse corto.
- **Arbitraje salarial de oferta final**
  (`crossover/salary_arbitration.py`, sección
  `#arbitraje-salarial`). **Ilustrativo etiquetado**: árbitro
  Normal(μ=$10 M, σ=$2 M) supuestos que elige la oferta más
  cercana. El equilibrio simétrico neutral al riesgo es ofertar
  **$12,51 M contra $7,49 M** (brecha 2,51σ), salario esperado
  $10,00 M con SD $2,51 M; acordar en μ elimina esa lotería. Sin
  comparables ni criterios de ninguna liga.
- **Precio dinámico de renovación de abonos**
  (`crossover/season_ticket_renewal.py`, sección
  `#renovacion-abonos`). **Ilustrativo etiquetado**: segmentos
  supuestos leales/en riesgo sobre abono de $1.000, renovación
  logística y PV a 5 años. La subida uniforme supuesta del 10 %
  ingresa más el año 1 ($852 vs $832 por abonado) pero baja el PV
  de $2.886 a **$2.772**; el dinámico (+12 %/−5 %) renueva 83,5 %,
  ingresa $884 y vale **$3.030** en PV. Identificación de segmento
  y equidad declarados fuera del modelo.
- **Índice maestro** a **222 piezas, olas 1–27**
  (`docs/catalog.js`): finanzas ola 17 ya lleva títulos reales
  (crédito al consumo $5,224 tn, corr. con rezago 0,558; beneficios
  corporativos share máximo 12,12 %; EMLC beta −1,105; bitcoin
  −62,4 % desde su máximo, corr. QQQ 0,466), deporte ola 25
  (colocación WC2022 poste 66,3 % vs centro 12,2 %; aces ATP
  r 0,936; scramble QB +0,404 EPA; línea MLB persistencia r 0,198)
  y deporte ola 26 (portero escoba claim 0 tiros en 15 s; ritmo ATP
  42,3 s/punto r 0,888; RPO NFL pase +0,042; opuesto MLB 6,06/100
  con dos strikes). Finanzas olas 18–19 y deporte ola 27 siguen
  genéricas (en curso, sin inventar). **Ruta guiada** actualizada
  (desglose en la ruta 2; Kelly fraccional, arbitraje y abonos en
  la 3; texto olas 3–24) y **glosario** a 131 términos.
- **Pulido ronda 21**: conteos del índice/glosario tabulares y
  etiquetas de salidas sin viuda; `tools/a11y_audit.py` ahora exige
  también la regla de conteos tabulares.
  publicar; nada se publica sin aprobación de Eduardo).

## Ola 25: errores del ensamble, Kelly mínimo, reparto CBA, reventa e índice 237

- **Los errores del gran ensamble**
  (`crossover/ensemble_errors.py`, sección
  `#errores-ensamble`, `docs/data/ensemble_errors.json`
  regenerable con `--export-errors`). **Datos reales
  derivados**: la misma muestra común de la ola 22 (pesos
  0,50/0,05/0,45 congelados; Sackmann CC BY-NC-SA 4.0,
  corte 2026-05-25), calibración por fuerza del favorito,
  concentración del error y mayores fallos. En test el
  tramo 80–90 % predice **84,1 %** y el favorito gana
  **88,9 %** (brecha +4,8 pp; validación +5,4 pp): tímido
  arriba, algo sobreconfiado en partidos moneda
  (52,5 % vs 51,0 %). El error es difuso: el peor 1 %
  explica el **3,3 %** de la suma de Brier y el peor
  10 %, el 24,4 %. Mayor fallo: p=4,4 % al ganador en
  Roland Garros (inicio 2026-05-25). Sin intervalos por
  tramo, declarado.
- **Kelly cuando la casa pone un mínimo**
  (`crossover/kelly_min_bet.py`, sección `#kelly-minimo`).
  **Simulación etiquetada** exacta (p supuesta 55 %,
  cuota 2,00, bankroll supuesto $500, mínimo supuesto
  $100): el stake Kelly sería $50, pero el piso obliga a
  f=20 %, el doble de Kelly, y el crecimiento cae de
  +0,501 %/apuesta a **−0,014 %/apuesta**. Saltar gana a
  forzar; el mínimo deja de morder con bankroll de
  $1.000. El mínimo es un impuesto al bankroll chico.
- **Reparto colectivo de ingresos (CBA)**
  (`crossover/cba_revenue_split.py`, sección
  `#reparto-cba`). **Ilustrativo etiquetado**: ingresos
  supuestos $10.000 M, parte supuesta 50 %, 30 equipos y
  15 por plantilla supuestos. Fondo $5.000 M, cap
  **$166,7 M** por equipo, media $11,1 M por jugador;
  1 pp vale **$100 M**. Con shock supuesto de −20 % y
  parte fija el cap cae a $133,3 M; con cap fijo la
  parte subiría a 62,5 %: la fracción decide quién carga
  el riesgo. Sin convenio real ni definición de ingresos.
- **El spread de la reventa de boletos**
  (`crossover/ticket_market_maker.py`, sección
  `#reventa-market-maker`). **Ilustrativo etiquetado**:
  valor supuesto $160/$60 al 50 %, informados supuestos
  α=30 %, bid/ask Glosten-Milgrom. Ask **$125**, bid
  **$95**, spread $30 sobre valor medio $110 sin que
  nadie gane en esperanza; con comisión supuesta del
  10 % por lado el viaje redondo cuesta $52. El spread
  es selección adversa, no codicia.
- **Índice maestro** a **237 piezas, olas 1–29**
  (`docs/catalog.js`): finanzas ola 18 ya lleva títulos
  reales (ahorro 4,1 %, percentil 8,6, exceso ≈0;
  inventarios 1,33 coincide; municipales breakeven
  19 %; HY vs IG carry 6,20, precio −1,14), deporte ola
  27 (toques en el área WC2022 22 % posesión, 92,9 %
  xG; dominancia ATP r 0,771, Sinner 1,482; timeouts
  NFL residuo +0,048 proxy; primera entrada MLB
  0,379 xwOBA) y deporte ola 28 (pases progresivos
  27 %; win ugly 4,84 %, r 0,209; explosivas NFL
  9,62 % = 38,8 % del EPA+; contacto duro MLB
  38,93 %). Finanzas ola 19 y deporte ola 29 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (errores en la ruta 2; Kelly mínimo, CBA y
  reventa en la 3; texto olas 3–25) y **glosario** a
  137 términos.
- **Pulido ronda 22**: estado vacío del índice sin viuda
  y guionado en notas de la ruta; `tools/a11y_audit.py`
  ahora exige también la regla del vacío.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 26: recalibración, fichas, umbral de lujo, PSL e índice 249

- **Recalibrar al favorito**
  (`crossover/ensemble_recalibration.py`, sección
  `#recalibracion-ensamble`,
  `docs/data/ensemble_recalibration.json` regenerable con
  `--export-recalibration`). **Datos reales derivados**:
  temperatura sobre el logit con a elegido **solo en
  validación** 2018–2021 por log-loss (rejilla
  0,80–1,60): a=1,15, congelado y confirmado en test
  2022–2026 (n=11.287; Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25). Test: Brier **0,21385 → 0,21366**,
  log-loss 0,61532 → 0,61467, ECE 1,54 → 1,18 pp,
  exactitud igual (monótona). Tramo 80–90 %: brecha
  +4,8 → +1,2 pp, con otros partidos en el tramo tras
  recalibrar, declarado.
- **Kelly cuando el stake se redondea a fichas**
  (`crossover/kelly_chip_rounding.py`, sección
  `#kelly-fichas`). **Simulación etiquetada** exacta
  (p supuesta 55 %, cuota 2,00, bankroll supuesto $850,
  ficha supuesta $25): el stake Kelly de $85 no existe;
  bajar a $75 retiene el **98,6 %** del crecimiento
  máximo y subir a $100 el 96,9 %. Error relativo máximo
  ficha/(2·stake) = 14,7 % a ese tamaño.
- **El umbral del impuesto de lujo nace del reparto**
  (`crossover/luxury_tax_threshold.py`, sección
  `#impuesto-lujo-umbral`). **Ilustrativo etiquetado**:
  cap supuesto $166,7 M del reparto CBA, umbral supuesto
  1,20× = $200 M, nómina supuesta $230 M, tramos
  inventados declarados. Impuesto **$71,3 M**, costo
  total $301,3 M, próximo $1 a $4,25; si 6 equipos
  supuestos pagaran igual, el fondo de $427,5 M se
  reparte ($17,8 M por no contribuyente). Crecer hasta
  cumplir al 5 % supuesto: ~2,9 años.
- **Amortizar una licencia de asiento (PSL)**
  (`crossover/psl_amortization.py`, sección
  `#psl-amortizacion`). **Ilustrativo etiquetado**: PSL
  supuesta $25.000 a 30 años supuestos, abono supuesto
  $2.000 creciendo 3 %, descuento supuesto 5 %. Línea
  recta $833/año contra costo anual equivalente
  **$1.626/año**; valor presente total $68.839; revender
  a los 10 años al mismo nominal deja $1.250/año y
  recuperar en valor presente exige $40.722.
- **Índice maestro** a **249 piezas, olas 1–30**
  (`docs/catalog.js`): finanzas ola 19 ya lleva títulos
  reales (NFCI −0,422, recesión 7,2 → 67,5 %; Phillips
  salarial ECI pendiente estable; GDX beta 1,809 decae;
  SCHD 13,44 vs 14,38) y deporte ola 29 (salida bajo
  presión WC2022 69 vs 85,7 %; saque decisivo ATP
  paridad proxy; targets zona roja NFL TE +0,230; dos
  strikes MLB EV −1,15). Finanzas ola 20 y deporte ola
  30 siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (recalibración en la ruta 2;
  fichas, umbral y PSL en la 3; texto olas 3–26) y
  **glosario** a 143 términos.
- **Pulido ronda 23**: salidas con mapa sin partir y
  subrayado con respiro en banners; `tools/a11y_audit.py`
  ahora exige también la regla de banners.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 27: intervalo, tramos, expansión, ventanas e índice 261

- **¿La recalibración es señal? El intervalo**
  (`crossover/ensemble_recalibration_ci.py`, sección
  `#ic-recalibracion`,
  `docs/data/ensemble_recalibration_ci.json` regenerable con
  `--export-recalibration-ci`). **Datos reales derivados**:
  bootstrap pareado (B=5.000, semilla 42) sobre la ganancia
  de la ola 26 con a=1,15 congelado. En test (n=11.287) la
  ganancia de Brier es +0,000187 pero el IC 95 %
  [−0,000131, +0,000511] **cruza cero** (P≤0 = 12,0 %); el
  log-loss (+0,000653, P=6,8 %) tampoco excluye cero al
  95 %. Dirección correcta, evidencia insuficiente.
- **Kelly por tramos de bankroll**
  (`crossover/kelly_bankroll_tiers.py`, sección
  `#kelly-tramos`). **Simulación etiquetada** (p supuesta
  55 %, cuota 2,00, λ supuesta 0,25/0,50/0,75 con fronteras
  supuestas $1.000/$5.000): retiene el **43,7 / 74,9 /
  93,7 %** del crecimiento máximo; en $1.000 el stake salta
  $24,98 → $50,00 sin que cambie la ventaja. Una λ suave en
  log-bankroll elimina el acantilado.
- **Cuota de expansión contra dilución**
  (`crossover/expansion_fee.py`, sección
  `#cuota-expansion`). **Ilustrativo etiquetado**: fondo
  común supuesto $9.000 M, 30+2 equipos supuestos, cuota
  supuesta $2.000 M, descuento supuesto 5 %. El reparto
  baja $300,0 M → $281,3 M; la dilución vale **$375 M** en
  valor presente por incumbente y la cuota recibida solo
  $133,3 M. Equilibrio: cuota $5.625 M o fondo +6,67 %.
- **Programar las ventanas de televisión**
  (`crossover/broadcast_window.py`, sección `#ventanas-tv`).
  **Ilustrativo etiquetado**: 16 partidos supuestos,
  ventanas supuestas prime 1,50× / fin de semana 1,00× /
  tarde 0,60×, $10 M supuestos por punto. Asortativo
  $184,5 M contra $167,7 M al azar: programar bien vale
  **+$16,8 M (+10,0 %)**.
- **Índice maestro** a **261 piezas, olas 1–32**
  (`docs/catalog.js`): deporte ola 30 ya lleva títulos
  reales (cabezazos WC2022 centro abierto 17 vs 10,64 xG,
  córner 2 vs 6,74; edad y saque ATP meseta 21–28 con
  supervivencia; fuera de la bolsa NFL −0,130 vs +0,030;
  velocidad de bate MLB pendiente 0,917, techo 94,39) y
  deporte ola 31 (field tilt perdiendo 58,9 vs cuota xG
  54,5; edad y resto ATP meseta 36,4, caída desde 37; Q4
  NFL perdiendo pase 73,1 %; longitud de swing MLB r=0,98,
  techo 90,89). Finanzas ola 20 y deporte ola 32 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (intervalo en la ruta 2; tramos, expansión y
  ventanas en la 3; texto olas 3–27) y **glosario** a 149
  términos.
- **Pulido ronda 24**: intervalos tabulares en salidas
  grandes y foco con respiro en la ruta; `tools/a11y_audit.py`
  ahora exige también la regla de intervalos.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 28: pesos por año, shocks, play-in, concesiones e índice 273

- **¿Los pesos del ensamble son estables por año?**
  (`crossover/ensemble_weights_by_year.py`, sección
  `#pesos-por-ano`,
  `docs/data/ensemble_weights_by_year.json` regenerable con
  `--export-weights-year`). **Datos reales derivados**:
  óptimo in-sample anual en rejilla 0,05 sobre la muestra
  común ATP 2018–2026 (n=19.732; Sackmann CC BY-NC-SA 4.0,
  corte 2026-05-25). El peso del Elo vive en **0,40–0,60**
  (media 0,489, SD 0,057); ranking 0,00–0,35 y
  saque/resto 0,20–0,55 bailan, con ranking 0,35 en el
  2026 parcial (n=1.219, ganancia in-sample +0,001090
  optimista, declarado). En años completos los pesos
  congelados pierden como máximo 0,000255.
- **Kelly cuando el bankroll sufre shocks**
  (`crossover/kelly_correlated_shocks.py`, sección
  `#kelly-shocks`). **Simulación etiquetada** (p supuesta
  55 %, cuota 2,00, shock supuesto −20 % con prob. 10 %):
  ρ supuesto +0,30 entre perder y el shock baja f* a
  **7,55 %** contra el ingenuo 10 %; ρ=−0,30 (cobertura)
  lo sube a 11,91 %.
- **El play-in mueve los acantilados**
  (`crossover/playin_value.py`, sección `#play-in`).
  **Ilustrativo etiquetado**, DP exacto con Elo y valores
  supuestos: siembras 7–10 suman **$44,0 M** con y sin
  play-in; el acantilado 8→9 se suaviza ($16,0 → $10,2 M)
  pero 6→7 crece ($8,0 → $12,7 M) y 10→11 nace
  ($0 → $2,9 M).
- **Concesiones: la elasticidad decide el signo**
  (`crossover/concession_pricing.py`, sección
  `#concesiones`). **Ilustrativo etiquetado**: ε supuesto
  −1,8 manda P*=$6,75 y 40.577 unidades, más que la cocina
  supuesta de 25.000; el factible es **$8,83** con
  beneficio $145.852 supuestos contra $140.000 a $10. Con
  ε=−1,2 el consejo se invierte (subir a $18,00).
- **Índice maestro** a **273 piezas, olas 1–33**
  (`docs/catalog.js`): finanzas ola 20 ya lleva títulos
  reales (PIB/GDPNow MAE 1,38; Michigan 4,7 % extrapola;
  XLF/XLK beta con signo roto; Letras del Tesoro 22,51 %
  marketable) y deporte ola 32 (banquillo tardío WC2022
  suplentes 56,8 % del xG desde el 75+; altura-resto ATP
  +10 cm saque +2,5, resto −1,74; tush push proxy NFL
  81,8 %; squared-up MLB 61,2 % proxy). Finanzas ola 21 y
  deporte ola 33 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (pesos por año en la ruta 2;
  shocks, play-in y concesiones en la 3; texto olas 3–28)
  y **glosario** a 155 términos.
- **Pulido ronda 25**: escaleras tabulares y títulos sin
  viuda; `tools/a11y_audit.py` ahora exige también la
  regla de escaleras.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 29: walk-forward, Kelly con ingresos, piso salarial, regalías e índice 281

- **Re-pesar walk-forward contra pesos congelados**
  (`crossover/ensemble_walk_forward.py`, sección
  `#walk-forward`,
  `docs/data/ensemble_walk_forward.json` regenerable con
  `--export-walk-forward`). **Datos reales derivados**:
  ventana expansiva sobre la muestra común ATP 2019–2026
  (n=17.214; Sackmann CC BY-NC-SA 4.0, corte 2026-05-25),
  triple re-elegido solo con años anteriores contra los
  pesos congelados 0,50/0,05/0,45. Nunca gana un año
  (**0/5/3**): ganancia agrupada **−0,000029** de Brier
  (−0,000041 log-loss) y **−0,000015** en el tramo limpio
  2022–2026 (n=11.287), declarado que 2019–2021 favorece al
  congelado elegido mirando esos años.
- **Kelly cuando además tienes ingresos**
  (`crossover/kelly_income_stream.py`, sección
  `#kelly-ingresos`). **Simulación etiquetada** (p supuesta
  55 %, cuota 2,00, ingreso supuesto y=5 % del bankroll):
  identidad exacta f* = f·(1+y) = **10,50 %**; capitalizando
  el flujo con capital humano supuesto H/B=1, el stake es
  20 % del líquido (10 % de la riqueza total) y con H/B=9
  sería el 100 % del líquido.
- **El piso salarial contra el tanking**
  (`crossover/salary_floor.py`, sección `#piso-salarial`).
  **Ilustrativo etiquetado**, piso supuesto $90 M: sin
  penalización tankear a $67,2 M supuestos gana **$2,07 M**
  supuestos; una penalización supuesta mayor que **$0,165**
  por $1 bajo el piso ya mueve el óptimo exactamente al
  piso, y a $1 por $1 tankear a $60 M deja $62,82 M
  supuestos.
- **Regalías de merch y garantía mínima**
  (`crossover/merch_royalty.py`, sección `#regalias-merch`).
  **Ilustrativo etiquetado**: precio supuesto $80, regalía
  supuesta 10 %, garantía supuesta $2,0 M. Con 200.000
  unidades supuestas manda la garantía y la tasa efectiva
  es **12,5 %** (25 % con 100.000); el equilibrio es
  250.000 unidades supuestas.
- **Índice maestro** a **281 piezas, olas 1–34**
  (`docs/catalog.js`): deporte ola 33 ya lleva títulos
  reales (primer gol WC2022: quien marca primero gana el
  75,4 %; bagels ATP con forma de U; calibración WP NFL
  ECE 1,83, Vegas gana; XBH MLB 1,83 → 47,12 % EV).
  Finanzas ola 21 y deporte ola 34 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (walk-forward en la ruta 2; ingresos, piso y regalías en
  la 3; texto olas 3–29) y **glosario** a 161 términos.
- **Pulido ronda 26**: ganancias con signo sin partir en
  salidas grandes; `tools/a11y_audit.py` ahora exige
  también la regla de signo.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 30: brecha Elo, Kelly con deuda, subasta naming, pool NIL e índice 297

- **El ensamble por brecha de Elo**
  (`crossover/ensemble_elo_gap.py`, sección `#brecha-elo`,
  `docs/data/ensemble_elo_gap.json` regenerable con
  `--export-elo-gap`). **Datos reales derivados**: misma
  muestra común ATP, pesos congelados, test 2022–2026
  (n=11.287; Sackmann CC BY-NC-SA 4.0, corte 2026-05-25)
  por brecha mezclada. La ganancia contra el Elo solo es
  **+0,0036** de Brier en 0–25 y 50–100, +0,0009 en
  100–300 y **−0,0013** en 300+ (n=721, log-loss −0,0061;
  validación −0,0010): ahí predice 86,3 % al favorito, que
  gana 89,7 %, y el Elo solo decía 89,6 %.
- **Kelly con deuda y margin call**
  (`crossover/kelly_borrowing.py`, sección `#kelly-deuda`).
  **Simulación etiquetada** (μ supuesto 8 %, σ supuesta
  20 %, spread supuesto 2 %, mantenimiento supuesto 25 %):
  f* baja 2,00× → **1,50×** y la caída que dispara el
  margin call sube 33,3 % → **55,6 %** (prob. supuesta
  normal 4,8 % → 0,27 %/periodo).
- **Subasta de naming rights: el precio de reserva**
  (`crossover/naming_auction.py`, sección
  `#subasta-naming`). **Ilustrativo etiquetado** (n supuesto
  3, valores supuestos U[0, $200 M]): reserva óptima
  supuesta $100 M (= Vmax/2), ingreso esperado $100,0 M →
  **$106,3 M** supuestos, P(no vender) 12,5 %; con n
  supuesto 5 apenas aporta.
- **Pool de imagen (NIL): cómo se reparte**
  (`crossover/nil_pool.py`, sección `#pool-nil`).
  **Ilustrativo etiquetado**, sin cifras reales (pool
  supuesto $10 M, plantilla supuesta 25, α supuesto 1):
  top-1 **26,2 %**, top-5 59,8 %, mediana $0,20 M supuestos
  contra $0,40 M igualitario, Gini supuesto 0,52.
- **Índice maestro** a **297 piezas, olas 1–36**
  (`docs/catalog.js`): finanzas ola 21 ya lleva títulos
  reales (retail control +5,52 % coincide no lidera PCE;
  proxy Philly/Empire, NFIB muerta declarada, recesión
  58,7 % → 3,3 %; XLU beta Δ10y −2,755 %/pp yield 2,90 %;
  VYMI 10,18 % contra VXUS 8,67 % yield 3,87 %), deporte
  ola 34 (remontada WC2022 rescata 25,8 %, déficit 2+ 9,1 %
  0 victorias; retiros ATP R128 3,75 % → final 1,09 %;
  favorito NFL cubre 49,7 % MAE 9,69; dobles MLB pull
  7,22 % contra centro 4,08 %) y deporte ola 35 (clean
  sheets 40, 31,2 %, contra 49,2 Poisson, Courtois +2,23;
  upsets ATP no sembrado 30,8 %, campeón no sembrado
  24,5 %; primetime NFL 0,018 contra 0,005 EPA/jugada,
  jueves 0,030; launch angle MLB recta 20,11° HR 5,42 %
  contra sinker 5,54° HR 3,10 %). Finanzas ola 22 y deporte
  ola 36 siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (brecha en la ruta 2; deuda, subasta
  y pool en la 3; texto olas 3–30) y **glosario** a 167
  términos.
- **Pulido ronda 27**: salidas con ×/α sin partir y tramos
  tabulares; `tools/a11y_audit.py` ahora exige también la
  regla de tramos.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 31: nivel × brecha, Kelly vol-of-vol, derechos en paquete, cesión e índice 305

- **El ensamble por nivel × brecha de Elo**
  (`crossover/ensemble_level_gap.py`, sección
  `#nivel-brecha`, `docs/data/ensemble_level_gap.json`
  regenerable con `--export-level-gap`). **Datos reales
  derivados**: misma muestra común ATP, pesos congelados,
  test 2022–2026 (n=11.287; Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25) por nivel × brecha. En brecha 200+ Grand Slam
  pierde **−0,002443** de Brier (n=524; favorito 89,1 %
  contra predicción 81,7 %) y Masters gana **+0,002939**
  (n=648); en validación los signos se repiten. Confusor
  Bo5 declarado.
- **Kelly con volatilidad estocástica**
  (`crossover/kelly_stochastic_vol.py`, sección
  `#kelly-vol`). **Simulación etiquetada** (μ supuesto 8 %,
  σ media supuesta 20 %, ξ supuesta 0,50): E[σ²] manda y
  f* baja 2,00× → **1,56×**, g supuesto 6,23 % contra
  5,73 % del ingenuo; con ξ supuesta 1,00 el ingenuo
  destruye (−5,75 % supuesto).
- **Derechos de TV: paquete contra lotes**
  (`crossover/broadcast_bundle.py`, sección
  `#derechos-paquete`). **Ilustrativo etiquetado**, sin
  cifras reales (n supuesto 2, valores supuestos
  U[0, $100 M] por lote): paquete **$76,7 M** supuestos
  contra $66,7 M por lotes (+15,0 % supuesto); n supuesto 3
  empate exacto, n supuesto 5 desagregar gana.
- **Cesión con opción de compra**
  (`crossover/player_loan_option.py`, sección
  `#cesion-opcion`). **Ilustrativo etiquetado**, sin cifras
  reales (p supuesta 50 %, strike supuesto $18 M): la
  opción vale **$6,67 M** supuestos en PV, la cuota
  supuesta es $2 M y la cuota justa supuesta $7,62 M.
- **Índice maestro** a **305 piezas, olas 1–37**
  (`docs/catalog.js`): deporte ola 36 ya lleva títulos
  reales (tiro libre directo 46 tiros, 2 goles, 0,043 xG
  contra indirecto 0,089; ganador del primer set ATP 80,3 %
  contra Elo 55,5 %; NFL indoor 0,013 EPA/jugada y 47,4
  puntos contra outdoor 0,005, viento 16+ −0,024; MLB pull
  al cambio 55,4 % contra recta 38,1 %, persistencia
  r=0,681). Finanzas ola 22 y deporte ola 37 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (nivel × brecha en la ruta 2; vol-of-vol,
  paquete y cesión en la 3; texto olas 3–31) y **glosario**
  a 173 términos.
- **Pulido ronda 28**: respiro entre celdas de escalera y
  salidas grandes tabulares; `tools/a11y_audit.py` ahora
  exige también la regla de celdas.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 32: superficie × brecha, Kelly con saltos, banda de reventa, make-good e índice 313

- **El ensamble por superficie × brecha de Elo**
  (`crossover/ensemble_surface_gap.py`, sección
  `#superficie-brecha`, `docs/data/ensemble_surface_gap.json`
  regenerable con `--export-surface-gap`). **Datos reales
  derivados**: misma muestra común ATP, pesos congelados,
  test 2022–2026 (n=11.287; Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25) por superficie × brecha. La dura gana en sus
  seis celdas; hierba 100–200 pierde **−0,004285** de Brier
  (n=309; favorito 74,8 % contra predicción 68,2 %) y
  arcilla 200+ **−0,001954** (n=558), en ambos periodos.
  Confusor estacional de hierba declarado.
- **Kelly con riesgo de salto**
  (`crossover/kelly_jump_risk.py`, sección `#kelly-saltos`).
  **Simulación etiquetada** (μ supuesto 8 %, σ supuesta
  20 %, λ supuesta 0,10, salto supuesto −30 %): f* baja
  2,00× → **0,95×**, g supuesto 2,44 % contra −1,16 % del
  ingenuo; con λ supuesta 0,20, f*=0,33× y desde λ
  supuesta 0,2667, f*=0.
- **Banda de reventa: piso dinámico y tope anti-scalping**
  (`crossover/resale_band.py`, sección `#banda-reventa`).
  **Ilustrativo etiquetado**, sin cifras reales (facial
  supuesto $100, estados supuestos $160/$70, tope supuesto
  $120): el día del evento supuesto el vendedor espera
  **$95** supuestos contra $60 con piso fijo supuesto; el
  tope supuesto transfiere $40 supuestos al comprador.
- **Patrocinio: garantía de audiencia y make-good**
  (`crossover/sponsorship_makegood.py`, sección
  `#make-good`). **Ilustrativo etiquetado**, sin cifras
  reales (fee supuesto $10 M, garantía supuesta 200 M de
  impresiones): rebate esperado **$0,90 M** supuestos
  contra $0,36 M supuestos compensando en especie.
- **Índice maestro** a **313 piezas, olas 1–37**
  (`docs/catalog.js`): finanzas ola 22 ya lleva títulos
  reales (XCIV JOLTS hires 5,365k y layoffs 1,567k,
  congelado; XCV amplitud de inflación 6/8 >3 %, p97.5;
  XCVI PAVE 3.776x contra IGF 2.07x, beta de tasas
  inestable; XCVII MTUM 5.573x, QUAL 5.262x, SPY 5.431x).
  Deporte ola 37 y finanzas ola 23 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (superficie × brecha en la ruta 2; saltos, banda y
  make-good en la 3; texto olas 3–32) y **glosario** a 179
  términos.
- **Pulido ronda 29**: etiquetas de control sin viuda y
  encabezados de salida con respiro; `tools/a11y_audit.py`
  ahora exige también la regla de etiquetas.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 33: Bo5 contra Bo3, Kelly y rebalanceo, reventa PSL, parachute e índice 321

- **El ensamble Bo5 contra Bo3: recalibración por formato**
  (`crossover/ensemble_format_gap.py`, sección
  `#formato-brecha`, `docs/data/ensemble_format_gap.json`
  regenerable con `--export-format-gap`). **Datos reales
  derivados**: misma muestra común ATP, pesos congelados,
  formato real de la fuente (best_of), temperatura por
  formato elegida solo en validación 2018–2021 (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25). Validación elige
  **a=1,52 para Bo5** y a=1,03 para Bo3; en test Bo5
  (n=2.042) el Brier baja 0,184139 → **0,179632** y en Bo3
  (n=9.245) apenas se mueve (0,220411 → 0,220410). La
  temperatura global a=1,15 de la ola 26 era un compromiso
  entre formatos. Bo5 200+ pierde −0,002623 contra el Elo
  solo (n=524); Bo3 gana en sus tres tramos. Confusor
  declarado: el Bo5 vive casi todo en Grand Slam.
- **Kelly con rebalanceo discreto y costos**
  (`crossover/kelly_rebalancing.py`, sección
  `#kelly-rebalanceo`). **Simulación etiquetada** (μ
  supuesto 8 %, σ supuesta 20 %, κ supuesta 0,50 %, τ
  mensual supuesto, aproximación declarada): f* baja
  2,00× → **1,64×**, g supuesto 7,27 % contra 6,78 % del
  ingenuo; semanal y trimestral supuestos rinden menos
  (7,09 % y 7,10 % supuestos), la U del rebalanceo.
- **Reventa PSL: la cuota de transferencia**
  (`crossover/psl_resale_fee.py`, sección `#psl-reventa`).
  **Ilustrativo etiquetado**, sin cifras reales (original
  supuesto $25.000, reventa supuesta $30.000, cuota
  supuesta 10 % + $500): el vendedor cobra **$26.500**
  supuestos netos (+6,0 % supuesto, no +20 %); equilibrio
  supuesto $28.333. Distinto de la amortización de la
  ola 26: aquí manda la cuña de la transferencia.
- **Derechos de medios: el calendario parachute**
  (`crossover/parachute_schedule.py`, sección
  `#parachute-calendario`). **Ilustrativo etiquetado**,
  sin cifras reales ni porcentajes de ninguna liga
  (55/45/20 % supuestos de $100 M supuestos): ingreso
  supuesto **$65/$55/$30 M** y al cuarto año $10 M
  supuestos; PV supuesto del parachute $105,4 M, ventaja
  supuesta 6,5×/5,5×/3,0×. Distinto del DP de la ola 20:
  aquí se mira el calendario, no el valor del estado.
- **Índice maestro** a **321 piezas, olas 1–38**
  (`docs/catalog.js`): deporte ola 37 ya lleva títulos
  reales (140 saque de puerta corto retiene 60,3 % contra
  largo 38,1 %; 141 duración ATP mediana 107 min, >3 h
  7,1 %; 142 shotgun NFL 67,5 %, reversión ajustada; 143
  distancia MLB media 166,7 ft, persistencia r=0,724,
  corrección: plate_x/z sí existen). Finanzas ola 23 y
  deporte ola 38 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (Bo5 × brecha en
  la ruta 2; rebalanceo, reventa PSL y parachute en la 3;
  texto olas 3–33) y **glosario** a 185 términos.
- **Pulido ronda 30**: salidas grandes sin viuda y
  escaleras tabulares; `tools/a11y_audit.py` ahora exige
  también la regla de salidas.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 34: Bo5 por brecha, Kelly CVaR, elasticidad de renovación, sell-on e índice 333

- **El ensamble Bo5 por brecha: partir no gana**
  (`crossover/ensemble_bo5_gap.py`, sección
  `#bo5-brecha`, `docs/data/ensemble_bo5_gap.json`
  regenerable con `--export-bo5-gap`). **Datos reales
  derivados**: misma muestra común ATP, pesos congelados,
  solo Bo5, temperatura por brecha elegida solo en
  validación 2018–2021 (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25). Validación elige **a=1,50/1,36/1,60**
  (200+ en el tope de la rejilla); en test agrupado
  (n=2.042) el Brier es **0,179955** por brecha contra
  **0,179632** con la a única 1,52 de la ola 33: partir
  por brecha no gana fuera de muestra.
- **Kelly con restricción de drawdown (CVaR)**
  (`crossover/kelly_cvar.py`, sección `#kelly-cvar`).
  **Simulación etiquetada** (μ supuesto 8 %, σ supuesta
  20 %, un periodo normal supuesto, límite CVaR95
  supuesto 30 %): f* baja 2,00× → **0,90×**, g supuesto
  **5,59 %** contra 8,00 % pleno; la regla cuesta
  2,41 pp supuestos. Un periodo no es el drawdown
  máximo de una trayectoria (declarado).
- **Elasticidad precio de la renovación de abonos**
  (`crossover/renewal_elasticity.py`, sección
  `#elasticidad-renovacion`). **Ilustrativo etiquetado**,
  sin cifras reales (abono supuesto $1.000, renovación
  base supuesta 85 %, subida supuesta +10 %, ε supuesta
  0,60): renovación supuesta **80,3 %**, ingreso
  supuesto **$883** contra $850; el umbral exacto es
  ε=1 (piso supuesto 77,3 %). Distinto del precio
  dinámico por segmento de la ola 24: aquí manda el
  umbral.
- **Cláusula sell-on: bruto contra plusvalía**
  (`crossover/player_sell_on.py`, sección
  `#clausula-venta`). **Ilustrativo etiquetado**, sin
  cifras reales (inicial supuesta $10 M, sell-on
  supuesto 20 %, futura supuesta $30 M): total supuesto
  **$16,0 M** en bruto contra **$14,0 M** en plusvalía;
  para empatar $13 M supuestos hoy hacen falta $15 M
  supuestos en bruto pero $25 M en plusvalía.
- **Índice maestro** a **333 piezas, olas 1–39**
  (`docs/catalog.js`): finanzas ola 23 ya lleva títulos
  reales (XCIX capex NEWORDER +14,27 %, corr. adelantada
  −0,009; C PPI +12,79 %, brecha 8,71, reversión; CI
  ITA 9,262x contra XAR 10,59x, beta de tasas se
  voltea; CII USMV 5,208x, vol 11,16 %, DD −19,1 %,
  paga 2,82 pp) y deporte ola 38 (144 línea profunda
  0,1229 xG contra alta 0,0447; 145 partido largo,
  siguiente ronda −3,42 pp; 146 hurry-up perdiendo,
  mediana 40,7 s; 147 HR MLB abajo-adentro 7,24 %,
  corazón 6,88 %, fuera 0,49 %). Finanzas ola 24 y
  deporte ola 39 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (Bo5 por brecha
  en la ruta 2; CVaR, elasticidad y sell-on en la 3;
  texto olas 3–34) y **glosario** a 191 términos.
- **Pulido ronda 31**: salidas Bo5/CVaR tabulares y
  escaleras elasticidad/sell-on sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 35: Bo3 por superficie, Kelly ruina, concesiones dinámicas, cuotas/add-ons e índice 341

- **El ensamble Bo3 por superficie: partir tampoco gana**
  (`crossover/ensemble_bo3_surface.py`, sección
  `#bo3-superficie`, `docs/data/ensemble_bo3_surface.json`
  regenerable con `--export-bo3-surface`). **Datos reales
  derivados**: misma muestra común ATP, pesos congelados,
  solo Bo3, temperatura por superficie elegida solo en
  validación 2018–2021 (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25). Validación elige **a=1,05/0,95/1,17**;
  en test agrupado (n=9.245) el Brier es **0,220410**
  por superficie contra **0,220410** con la a única
  1,03 de la ola 33 y el log-loss empeora: partir
  tampoco gana fuera de muestra.
- **Kelly: ruina en horizonte finito**
  (`crossover/kelly_ruin_horizon.py`, sección
  `#kelly-ruina`). **Simulación etiquetada** (p supuesta
  55 %, cuota supuesta 2,00, piso supuesto 10 % del
  bankroll, DP exacta): en 200 apuestas supuestas la
  ruina supuesta es **2,55 %** en Kelly pleno contra
  **0,0017 %** supuesta en medio Kelly supuesto y
  40,5 % supuesta en doble supuesto.
- **Concesiones dinámicas por ventana**
  (`crossover/concession_dynamic.py`, sección
  `#concesiones-dinamicas`). **Ilustrativo etiquetado**,
  sin cifras reales (inventario supuesto 30.000, costo
  supuesto $3, elasticidades supuestas por ventana):
  precios supuestos **$5,97/$19,53/$9,76**, beneficio
  supuesto **$201.936** contra $182.442 supuestos del
  mejor precio único supuesto. Distinto de la ola 28:
  aquí manda la ventana y el precio sombra supuesto.
- **Traspaso en cuotas y add-ons**
  (`crossover/transfer_installments.py`, sección
  `#traspaso-cuotas`). **Ilustrativo etiquetado**, sin
  cifras reales (titular supuesto $30 M en cuotas
  supuestas $10 M x3, descuento supuesto 8 %): PV
  supuesto **$27,83 M**, con add-ons supuestos
  **$29,59 M** contra $26 M supuestos hoy; equilibrio
  supuesto 16,3 % de descuento.
- **Índice maestro** a **341 piezas, olas 1–40**
  (`docs/catalog.js`): deporte ola 39 ya lleva títulos
  reales (148 box entries 4.233, 0,0324 xG, through
  0,0552; 149 pico de resto dura 24, arcilla 21,7; 150
  blitz limpio +0,193, cobertura no observable; 151
  middle-middle xwOBA 0,425, HR 6,86). Finanzas ola 24
  y deporte ola 40 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (Bo3 por
  superficie en la ruta 2; ruina, concesiones dinámicas
  y cuotas en la 3; texto olas 3–35) y **glosario** a
  197 términos.
- **Pulido ronda 32**: salidas Bo3/ruina tabulares y
  escaleras dinámicas/cuotas sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  salidas Bo3/ruina.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 36: calibración por año, Kelly robusto, estacionamiento, academia e índice 349

- **Calibración del ensamble por año: ¿deriva?**
  (`crossover/ensemble_calibration_drift.py`, sección
  `#calibracion-deriva`,
  `docs/data/ensemble_calibration_drift.json` regenerable con
  `--export-calibration-drift`). **Datos reales derivados**:
  misma muestra común ATP, pesos congelados, sin recalibrar
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25). Brecha del
  favorito positiva los 9 años (**+0,39 a +2,82 pp**, pico
  2020), pero la deriva 2018–2025 es **−0,088 pp/año**
  (EE 0,152, t=−0,58): nivel, no tendencia.
- **Kelly fraccional robusto al error de estimación**
  (`crossover/kelly_estimation_robustness.py`, sección
  `#kelly-robustez`). **Simulación etiquetada** (p̂ supuesta
  55 %, cuota supuesta 2,00, σ supuesta 3 pp): Kelly pleno
  supuesto **P(g<0) supuesta 20,3 %**; el λ robusto supuesto
  que maximiza el cuantil 10 % supuesto es **0,23×**
  supuesto (0,74× supuesto con σ supuesta 1 pp). Distinto de
  la tabla determinista de la ola 24: aquí el error es una
  distribución supuesta.
- **Precio del estacionamiento de evento**
  (`crossover/parking_event_pricing.py`, sección
  `#estacionamiento-evento`). **Ilustrativo etiquetado**, sin
  cifras reales (capacidad supuesta 1.800, externalidad
  supuesta $8/auto): llenar supuesto **$23,33**, beneficio
  supuesto **$27,67**, social supuesto **$31,67** con
  ocupación supuesta 72,2 %.
- **Compensación de formación de academia**
  (`crossover/academy_training_compensation.py`, sección
  `#compensacion-academia`). **Ilustrativo etiquetado**, sin
  reglas ni cifras reales (9 años supuestos × $60.000
  supuestos): compensación supuesta **$540.000** supuestos,
  que cubre **4,0 %** supuesto del costo supuesto de la
  cohorte supuesta de 25.
- **Índice maestro** a **349 piezas, olas 1–41**
  (`docs/catalog.js`): deporte ola 40 ya lleva títulos
  reales (152 centros 1.486, raso 0,0581, alto 0,0304; 153
  segundo saque rutina 49,54 %, tiebreak 52,40 %, selección;
  154 disputado profundo 25,59 %, middle-deep +0,461; 155
  dispersión de release Q1 xwOBA 0,362, Q4 0,366, tunneling
  no observable). Finanzas ola 24 y deporte ola 41 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (deriva en la ruta 2; robustez,
  estacionamiento y academia en la 3; texto olas 3–36) y
  **glosario** a 203 términos.
- **Pulido ronda 33**: salidas deriva/robustez tabulares y
  escaleras estacionamiento/academia sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras estacionamiento/academia.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 37: deriva por superficie, Kelly impuestos+costos, hospitality, buyback e índice 365

- **Deriva del ensamble por superficie × año**
  (`crossover/ensemble_drift_surface_year.py`, sección
  `#deriva-superficie-ano`,
  `docs/data/ensemble_drift_surface_year.json` regenerable
  con `--export-drift-surface-year`). **Datos reales
  derivados**: misma muestra común ATP, pesos congelados
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25). Hierba:
  brecha test **+4,03 pp**, deriva **+0,407 pp/año**
  (t=1,30, 7 años); dura y arcilla derivan al revés.
- **Kelly con impuestos y costos combinados**
  (`crossover/kelly_tax_costs_combined.py`, sección
  `#kelly-impuestos-costos`). **Simulación etiquetada**
  (tau supuesto 20 % anual con compensación, comisión y
  costo fijo supuestos): f* supuesta **9,5 %**, g supuesto
  **0,379 %**/apuesta, pérdida subaditiva; retenido por
  apuesta supuesto, f* supuesta cero. Distinto de la
  retención sin compensar de la ola 20.
- **Precio del paquete hospitality**
  (`crossover/hospitality_package_pricing.py`, sección
  `#paquete-hospitality`). **Ilustrativo etiquetado**
  (capacidad supuesta 50): precio supuesto **$9.000**,
  beneficio supuesto **$208.000**; tras canibalización
  supuesta, incremental supuesto **$112.000**.
- **Cláusula de recompra (buyback)**
  (`crossover/buyback_clause.py`, sección
  `#clausula-recompra`). **Ilustrativo etiquetado**
  (strike supuesto $30 M): opción supuesta PV
  **$5,14 M** supuestos contra recorte supuesto de $3 M;
  total supuesto **$22,14 M** supuestos.
- **Índice maestro** a **365 piezas, olas 1–43**
  (`docs/catalog.js`): finanzas ola 24 ya lleva títulos
  reales (CIV términos 112,42, p99,8; CV auto 16,21 M,
  sentimiento 48; CVI SMH 22,70×, SOXX 20,467, beta
  1,514; CVII DGRO 4,219, VIG 3,989), deporte ola 41
  (156 tiros largos 48,95 %, 0,0374 xG; 157 conversión BP
  38,88; 158 RB 25+ toques, EPA siguiente +0,012; 159
  extensión plana, xwOBA 0,361) y deporte ola 42 (160
  segundo balón 11,68 %, segundo tiro; 161 prima altura
  de hold dura +10,84; 162 WR 14+ targets, siguiente 9,1;
  163 spin plano). Finanzas ola 25 y deporte ola 43
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (deriva por superficie en la ruta 2;
  Kelly impuestos+costos, hospitality y buyback en la 3;
  texto olas 3–37) y **glosario** a 209 términos.
- **Pulido ronda 34**: escaleras deriva/hospitality con
  respiro y salidas Kelly/buyback sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras deriva/hospitality.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 38: brecha de edad, Kelly parada, suite lease, obligación e índice 377

- **Error del ensamble por brecha de edad**
  (`crossover/ensemble_age_gap.py`, sección
  `#brecha-edad`,
  `docs/data/ensemble_age_gap.json` regenerable con
  `--export-age-gap`). **Datos reales derivados**: misma
  muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campos winner_age/loser_age verificados,
  n=19.732), pesos congelados. La magnitud es plana en
  test (+0,11 a +1,37 pp); el signo manda: favorito 4+
  años más viejo **−4,53 pp** (Brier 0,228714), favorito
  4+ años más joven **+5,12 pp** (Brier 0,197371), y
  validación replica (−3,83/+4,66 pp).
- **Kelly con bankroll mínimo y regla de parada**
  (`crossover/kelly_stopping_floor.py`, sección
  `#kelly-parada`). **Simulación etiquetada** (piso
  operativo supuesto $500, medio Kelly supuesto, DP
  exacto): desde $1.000 supuestos la parada supuesta es
  **7,94 %**; el bankroll mínimo supuesto para 1 %
  supuesto es **$1.630** supuestos. Distinto de la
  apuesta mínima (ola 25) y la ruina relativa (ola 35).
- **Suite: arrendamiento contra por partido**
  (`crossover/suite_lease.py`, sección
  `#suite-arrendamiento`). **Ilustrativo etiquetado**
  (arrendamiento supuesto $164.000, renta supuesta
  $6.500/partido supuesto): equilibrio supuesto
  **25,23 partidos** supuestos; a 30 usos supuestos
  ahorra $31.000 supuestos, a 20 pierde $34.000
  supuestos.
- **Cesión con obligación de compra**
  (`crossover/loan_obligation.py`, sección
  `#cesion-obligacion`). **Ilustrativo etiquetado**
  (obligación supuesta $18 M): costo PV supuesto
  **$19,14 M** supuestos contra $20 M supuestos hoy;
  sobrepago esperado supuesto **$3,81 M** supuestos,
  justo lo que separa obligación de la opción (ola 31).
- **Índice maestro** a **377 piezas, olas 1–44**
  (`docs/catalog.js`): finanzas ola 25 ya lleva títulos
  reales (CIX construcción residencial −7,2,
  participación 39; CX ecommerce 17,9 máximo; CXI CIBR
  5,357, HACK 4,397; CXII IQLT 2,517, VIGI 2,320, VEA
  2,553) y deporte ola 43 (164 through ball 254, completo
  31,89, xG 3,75/100; 165 return zurdo 36,66 vs 36,21;
  166 QB 45+, EPA siguiente +0,029; 167 movement
  breaking Q4, xwOBA 0,339). Finanzas ola 26 y deporte
  ola 44 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (brecha de edad en la ruta
  de ensamble; Kelly parada, suite lease y obligación en
  la 3; texto olas 3–38) y **glosario** a 215 términos.
- **Pulido ronda 35**: escaleras edad/suite con respiro
  y salidas Kelly parada/obligación sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras edad/suite.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 39: brecha de altura, Kelly límite agregado, CSL, rescisión e índice 389

- **Error del ensamble por brecha de altura**
  (`crossover/ensemble_height_gap.py`, sección
  `#brecha-altura`,
  `docs/data/ensemble_height_gap.json` regenerable con
  `--export-height-gap`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campos winner_ht/loser_ht verificados,
  n=19.695), pesos congelados. Favorito 7+ cm más alto
  **+1,99 pp** en test (Brier 0,205046), validación
  +3,44 pp; favorito 7+ cm más bajo +0,71 pp en test
  contra −1,56 pp en validación: no hay espejo limpio.
- **Kelly correlacionado con límite agregado**
  (`crossover/kelly_correlated_limit.py`, sección
  `#kelly-limite-agregado`). **Simulación etiquetada**
  (límite agregado supuesto 8 %, rho supuesto 0,5):
  reparto óptimo supuesto **6 % + 2 %** supuestos, no el
  proporcional supuesto; con rho supuesto 0,8 la débil
  supuesta sale. Distinto del tope por casa (ola 22).
- **Licencia de asiento club (CSL)**
  (`crossover/club_seat_license.py`, sección
  `#licencia-club`). **Ilustrativo etiquetado** (cuota
  club supuesta $6.000 supuestos): PV supuesto
  **$63.647** supuestos; las amenidades supuestas deben
  valer **$4.394** supuestos/año supuesto sobre la PSL
  supuesta (olas 26/33).
- **Cláusula de rescisión (release clause)**
  (`crossover/release_clause.py`, sección
  `#clausula-rescision`). **Ilustrativo etiquetado**
  (cláusula supuesta $25 M): total PV supuesto
  **$11,78 M** supuestos, óptimo supuesto interior
  contra blindar supuesto o regalar supuesto.
- **Índice maestro** a **389 piezas, olas 1–46**
  (`docs/catalog.js`): deporte ola 44 (168 strict switch
  1.940, 78,87, xT 0,0018; 169 hold zurdo 78,81 vs
  79,47; 170 TE 10+, siguiente 7,4, EPA +0,249; 171 VAA
  FF −4,86 plano Q4, xwOBA 0,340) y deporte ola 45 (172
  diagonal 1.454, completo 52,68; 173 LL hold 77,42; 174
  defensivo 9+ tackles, siguiente 6,9; 175 HAA FF Q4
  0,356, Q1 0,377). Finanzas ola 26 y deporte ola 46
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (brecha de altura en la ruta de
  ensamble; Kelly límite agregado, CSL y rescisión en la
  3; texto olas 3–39) y **glosario** a 221 términos.
- **Pulido ronda 36**: escaleras altura/club con respiro
  y salidas Kelly límite/rescisión sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras altura/club.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 40: brecha de ranking, Kelly tramos+comisiones, naming escalador, tope comisión e índice 405

- **Error del ensamble por brecha de ranking**
  (`crossover/ensemble_rank_gap.py`, sección
  `#brecha-ranking`,
  `docs/data/ensemble_rank_gap.json` regenerable con
  `--export-rank-gap`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campos winner_rank/loser_rank verificados,
  n=19.732), pesos congelados; el ranking ya es componente
  con peso 0,05. Favorito con ranking 4–8× mejor
  **+5,06 pp** en test (Brier 0,188301), validación
  +3,60 pp; 8×+ +2,75/+2,71 pp. Favorito con peor
  ranking no replica (−2,25 pp test, +1,09 pp validación).
- **Kelly por tramos con comisiones**
  (`crossover/kelly_tier_fees.py`, sección
  `#kelly-tramos-comisiones`). **Simulación etiquetada**
  (comisión supuesta 5/3/1,5 % supuestos por tramo
  supuesto, costo fijo supuesto $1 supuesto): con $1.000
  supuestos f* supuesta **8,60 %** supuesta, g supuesto
  0,260 % supuesto; acantilado supuesto $76,12 → $86,00
  supuestos al cruzar $1.000 supuestos. Distinto de los
  tramos de lambda (ola 27).
- **Escalador de naming rights con collar**
  (`crossover/naming_escalator.py`, sección
  `#naming-escalador`). **Ilustrativo etiquetado**
  (collar supuesto 1–4 % supuesto): escalador esperado
  supuesto **2,90 %** supuesto contra inflación esperada
  supuesta 3,30 % supuesta; PV supuesto **$131,3 M**
  supuestos contra $135,4 M supuestos sin collar supuesto.
- **Tope a la comisión del agente**
  (`crossover/agent_commission_cap.py`, sección
  `#tope-comision-agente`). **Ilustrativo etiquetado**
  (tope absoluto supuesto $1,5 M supuestos): muerde
  desde **$25 M** supuestos; a $40 M supuestos la tasa
  efectiva supuesta es 3,75 % supuesta y la marginal
  supuesta es cero. Distinto de la base (ola 11).
- **Índice maestro** a **405 piezas, olas 1–48**
  (`docs/catalog.js`): finanzas ola 26 (CXIV inventarios
  +0,1 pp; CXV durables 10,82, p 17,9; CXVI SKYY 2,658,
  WCLD 1,768; CXVII QEMM 1,805, DGRE 1,827), deporte
  ola 46 (176 backward 37,66, completo 93,44; 177
  fingerprint ace r 0,942; 178 rusher 4+, siguiente 2,37;
  179 PA depth xwOBA 0,372 a 0,353, tempo no observable)
  y deporte ola 47 (180 lateral 53,32, xT 0,0023; 181
  split-half ace r 0,957; 182 secondary 3+, siguiente
  1,64, targets faced no observable; 183 sinker 25,61 a
  17,88). Finanzas ola 27 y deporte ola 48 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (brecha de ranking en la ruta de ensamble;
  Kelly tramos+comisiones, naming escalador y tope
  comisión en la 3; texto olas 3–40) y **glosario** a
  227 términos.
- **Pulido ronda 37**: escaleras ranking/naming con
  respiro y salidas Kelly tramos/tope sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras ranking/naming.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 41: brecha de siembra, Kelly slippage, CPM camiseta, buyout imagen e índice 413

- **Error del ensamble por brecha de siembra**
  (`crossover/ensemble_seed_gap.py`, sección
  `#brecha-siembra`,
  `docs/data/ensemble_seed_gap.json` regenerable con
  `--export-seed-gap`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campos winner_seed/loser_seed verificados,
  n=19.732), pesos congelados; la siembra no es componente
  del ensamble. Favorito sembrado contra rival sin semilla
  **+1,63 pp** en test (Brier 0,194531), validación
  +0,99 pp; ambos sembrados con el favorito mejor sembrado
  +2,07/+3,29 pp, brecha 13+ +5,44/+6,41 pp. Favorito sin
  semilla contra rival sembrado no replica (−3,77 pp test
  contra +0,88 pp validación).
- **Kelly con slippage de ejecución**
  (`crossover/kelly_slippage.py`, sección
  `#kelly-slippage`). **Simulación etiquetada** (p supuesta
  55 %, cuota cotizada supuesta 2,00, slippage supuesto
  sobre la cuota neta supuesta): con slippage supuesto
  2 % supuesto f* supuesta **9,08 %** supuesta, g supuesto
  0,405 % supuesto; con 10 % supuesto el dimensionado
  ingenuo supuesto destruye crecimiento supuesto aunque la
  ventaja supuesta sigue positiva. Distinto de line
  shopping (ola 21) y CLV (ola 5).
- **Patrocinio frontal de camiseta: CPM implícito**
  (`crossover/jersey_sponsorship_cpm.py`, sección
  `#cpm-camiseta`). **Ilustrativo etiquetado** (fee
  supuesto $8 M supuestos, atención supuesta 65 %
  supuesta): CPM supuesto crudo **$20,00** supuesto,
  atento **$30,77** supuesto contra referencia supuesta
  $25 supuesto; hacen falta 492 M de impresiones
  supuestas crudas. Inverso del parche (ola 22).
- **Buyout de derechos de imagen**
  (`crossover/image_rights_buyout.py`, sección
  `#buyout-imagen`). **Ilustrativo etiquetado** (buyout
  supuesto $5 M supuestos, regalía supuesta $0,60 M
  supuestos creciendo 4 % supuesto): PV supuesto de la
  regalía supuesta **$5,73 M** supuestos, regalía supuesta
  de equilibrio $0,52 M supuestos/año supuesto, plazo
  supuesto de equilibrio 13 años supuestos. Distinto del
  endorsement como opción (ola 10).
- **Índice maestro** a **413 piezas, olas 1–49**
  (`docs/catalog.js`): deporte ola 48 (184 forward 61,45,
  diagonal xT 0,0035; 185 fingerprint era ace r 0,902;
  186 OL 75+, siguiente sack 5,99; 187 count mix 3-0 FF
  60,82, entropía 1,574). Finanzas ola 27 y deporte ola 49
  siguen genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (brecha de siembra en la ruta de ensamble;
  Kelly slippage, CPM camiseta y buyout imagen en la 3;
  texto olas 3–41) y **glosario** a 233 términos.
- **Pulido ronda 38**: escaleras siembra/camiseta con
  respiro y salidas Kelly slippage/buyout sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras siembra/camiseta.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 42: tipo de entrada, Kelly pago máximo, ropa de entrenamiento, documental e índice 425

- **Error del ensamble por tipo de entrada**
  (`crossover/ensemble_entry_type.py`, sección
  `#tipo-entrada`,
  `docs/data/ensemble_entry_type.json` regenerable con
  `--export-entry-type`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campos winner_entry/loser_entry verificados,
  n=19.732), pesos congelados; la entrada no es componente
  del ensamble. Favorito Q contra rival directo
  **+9,78 pp** en test (Brier 0,238915), validación
  +6,35 pp; favorito directo contra rival Q −3,02 pp.
  Favorito WC contra rival directo −3,83 pp: el wildcard
  es lo contrario del qualifier.
- **Kelly con pago máximo** (`crossover/kelly_max_payout.py`,
  sección `#kelly-pago-maximo`). **Simulación etiquetada**
  (p supuesta 12 %, cuota supuesta 10,00, pago máximo
  supuesto $1.000 supuestos sobre la ganancia supuesta):
  f supuesta **1,11 %** supuesta, g supuesto 0,160 %
  supuesto; ignorar el tope supuesto trunca la cuota
  supuesta efectiva a 5,50 supuesta y destruye crecimiento
  supuesto. Distinto del límite de stake (ola 19).
- **Patrocinio de ropa de entrenamiento**
  (`crossover/training_kit_sponsorship.py`, sección
  `#patrocinio-entrenamiento`). **Ilustrativo etiquetado**
  (fee supuesto $1,8 M supuestos, solape supuesto 20 %
  supuesto, atención supuesta 50 % supuesta): CPM supuesto
  crudo **$12,00** supuesto, pero incremental atento
  **$30,00** supuesto contra referencia supuesta $25
  supuesto; hacen falta 180 M de impresiones supuestas
  crudas. Distinto del frontal (ola 41).
- **Derechos de documental all-access**
  (`crossover/documentary_rights.py`, sección
  `#derechos-documental`). **Ilustrativo etiquetado**
  (pago único supuesto $2,5 M supuestos, participación
  supuesta 15 % supuesta sobre ingreso bruto supuesto que
  decae 25 % supuesto): PV supuesto de la participación
  supuesta **$2,92 M** supuestos, participación supuesta
  de equilibrio 12,83 % supuesta; la cola supuesta pesa
  poco. Distinto del buyout de imagen (ola 41).
- **Índice maestro** a **425 piezas, olas 1–50**
  (`docs/catalog.js`): finanzas ola 27 (CXIX wages 48,94,
  transfers 18,90; CXX net worth 196,26 T, 810,5 % DPI;
  CXXI ROBO 2,482, BOTZ 2,124; CXXII DGRS 2,143, XSHD
  0,864) y deporte ola 49 (188 pass 30+ 62,21, xT 0,0047;
  189 fingerprint 33+, ace 9,33; 190 kicker 12+, FG 84,96;
  191 entropy r 0,127, Lugo 2,885). Finanzas ola 28 y
  deporte ola 50 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (tipo de entrada
  en la ruta de ensamble; Kelly pago máximo, ropa de
  entrenamiento y documental en la 3; texto olas 3–42) y
  **glosario** a 239 términos.
- **Pulido ronda 39**: escaleras entrada/entrenamiento con
  respiro y salidas Kelly pago/documental sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras entrada/entrenamiento.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 43: cruce de manos, Kelly rezago, manga, podcast e índice 433

- **Error del ensamble por cruce de manos**
  (`crossover/ensemble_handedness.py`, sección
  `#cruce-manos`,
  `docs/data/ensemble_handedness.json` regenerable con
  `--export-handedness`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campos winner_hand/loser_hand verificados,
  n=19.732), pesos congelados; la mano no es componente
  del ensamble. Favorito L contra rival R **+0,45 pp** en
  test (Brier 0,224627): ya está en el precio. Favorito L
  contra rival L **−3,76 pp** (n=171), validación
  −3,65 pp: replica, celdas chicas.
- **Kelly con rezago de liquidación**
  (`crossover/kelly_settlement_lag.py`, sección
  `#kelly-rezago`). **Simulación etiquetada** (p supuesta
  55 %, cuota supuesta 2,00, rezago supuesto 14 días
  supuestos, una oportunidad supuesta diaria supuesta):
  f supuesta **7,14 %** supuesta, g supuesto 0,460 %
  supuesto; la f* supuesta libre bloquearía 140 %
  supuesto. Distinto de retiros (ola 23).
- **Patrocinio de manga (sleeve)**
  (`crossover/sleeve_sponsorship.py`, sección
  `#patrocinio-manga`). **Ilustrativo etiquetado** (fee
  supuesto $0,9 M supuestos, union supuesta 55 %
  supuesto, atención supuesta 65 % supuesta): CPM
  supuesto crudo **$7,50** supuesto, union atento
  **$20,98** supuesto contra referencia supuesta $25
  supuesto; vender por separado sobrevalora 18,2 %
  supuesto. Distinto del parche (ola 22).
- **Derechos de podcast** (`crossover/podcast_rights.py`,
  sección `#derechos-podcast`). **Ilustrativo
  etiquetado** (licencia supuesta $1,2 M supuestos,
  descargas supuestas 1,5 M supuestas/mes supuesto,
  crecimiento supuesto 15 % supuesto): PV supuesto de la
  participación supuesta **$1,48 M** supuestos,
  participación supuesta de equilibrio 48,7 % supuesta.
  Distinto del documental (ola 42, decae).
- **Índice maestro** a **433 piezas, olas 1–51**
  (`docs/catalog.js`): deporte ola 50 (192 pass speed,
  median 13,41; 193 height 196+, ace 13,94, hold 85,07;
  194 returner 4+ 13,52, composition; 195 batter
  entropy, Harper 3,114). Finanzas ola 28 y deporte ola
  51 siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (cruce de manos en la ruta de
  ensamble; Kelly rezago, manga y podcast en la 3; texto
  olas 3–43) y **glosario** a 245 términos.
- **Pulido ronda 40**: escaleras manos/manga con respiro
  y salidas Kelly rezago/podcast sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras manos/manga.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 44: ronda del torneo, Kelly comisión de retiro, shorts, radio e índice 441

- **Error del ensamble por ronda del torneo**
  (`crossover/ensemble_tournament_round.py`, sección
  `#ronda-torneo`,
  `docs/data/ensemble_tournament_round.json` regenerable
  con `--export-round`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campo round verificado, n=19.732), pesos
  congelados; la ronda no es componente del ensamble.
  Temprana (R128+R64) **+1,24 pp** en test (Brier
  0,211420), tardía (QF+SF+F) +0,74 pp: la brecha mayor
  está temprano. La final colapsa de +6,35 pp en
  validación a +0,57 pp en test.
- **Kelly con comisiones de retiro**
  (`crossover/kelly_withdrawal_fees.py`, sección
  `#kelly-comision-retiro`). **Simulación etiquetada**
  (necesidad supuesta $6.000 supuestos/año supuesto,
  comisión supuesta fija $15 supuestos más 0,5 %
  supuesto, descuento supuesto 0,8 % supuesto/mes
  supuesto): óptimo supuesto **trimestral supuesto**, PV
  supuesto **$5.569** supuestos. Distinto de retiros
  fijos (ola 23).
- **Patrocinio de shorts** (`crossover/shorts_sponsorship.py`,
  sección `#patrocinio-shorts`). **Ilustrativo
  etiquetado** (fee supuesto $0,6 M supuestos,
  visibilidad supuesta mezclada 28,5 % supuesto,
  atención supuesta 55 % supuesta): CPM supuesto crudo
  **$4,00** supuesto, atento por estado supuesto
  **$25,52** supuesto contra referencia supuesta $25
  supuesto. Distinto de la manga (ola 43, union).
- **Derechos de radio** (`crossover/radio_rights.py`,
  sección `#derechos-radio`). **Ilustrativo
  etiquetado** (licencia supuesta $0,8 M supuestos, AQH
  supuesto 40 mil supuestos, erosión supuesta 5 %
  supuesto): PV supuesto de la participación supuesta
  **$0,88 M** supuestos, participación supuesta de
  equilibrio 54,5 % supuesta. Distinto del podcast
  (ola 43, crece).
- **Índice maestro** a **441 piezas, olas 1–52**
  (`docs/catalog.js`): deporte ola 51 (196 duration,
  median 1,34, 3+ s 44,05; 197 lefty ace 7,90, hold
  79,62; 198 gunner 3+, repeat 26,85; 199 batter
  entropy, ahead 2,597, behind 2,968). Finanzas ola 28 y
  deporte ola 52 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (ronda del
  torneo en la ruta de ensamble; Kelly comisión de
  retiro, shorts y radio en la 3; texto olas 3–44) y
  **glosario** a 251 términos.
- **Pulido ronda 41**: escaleras ronda/shorts con respiro
  y salidas Kelly comisión/radio sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras ronda/shorts.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 45: tamaño del cuadro, Kelly bono de depósito, calcetines, archivo e índice 453

- **Error del ensamble por tamaño del cuadro**
  (`crossover/ensemble_draw_size.py`, sección
  `#tamano-cuadro`,
  `docs/data/ensemble_draw_size.json` regenerable
  con `--export-draw-size`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, campo draw_size verificado, n=19.732), pesos
  congelados; el tamaño del cuadro no es componente del
  ensamble. Grande (96+128) **+2,13 pp** en test (Brier
  0,202111), chico (28+32) +0,16 pp. El 128 solo sube a
  +3,87 pp y el 96 lo arrastra (−2,75 pp, solo en test).
- **Kelly con bono de depósito y rollover**
  (`crossover/kelly_deposit_bonus.py`, sección
  `#kelly-bono-deposito`). **Simulación etiquetada**
  (depósito supuesto $500 supuestos, bono supuesto
  100 % supuesto, requisito supuesto 10x supuesto, margen
  supuesto 5 % supuesto): valor supuesto neto
  **$250** supuestos, la mitad del titular supuesto; el
  múltiplo supuesto de equilibrio es 20x supuesto.
  Distinto de comisiones de retiro (ola 44).
- **Patrocinio de calcetines**
  (`crossover/socks_sponsorship.py`, sección
  `#patrocinio-calcetines`). **Ilustrativo etiquetado**
  (fee supuesto $0,25 M supuestos, oclusión supuesta
  70 % supuesta, legibilidad supuesta 40 % supuesta):
  visibilidad supuesta efectiva 12 % supuesto, CPM
  supuesto atento **$34,72** supuesto contra referencia
  supuesta $25 supuesto. Distinto de shorts (ola 44).
- **Derechos de archivo audiovisual**
  (`crossover/archive_footage_rights.py`, sección
  `#derechos-archivo`). **Ilustrativo etiquetado**
  (licencia supuesta $1,0 M supuestos, bruto supuesto
  inicial $0,60 M supuestos, decaimiento supuesto 5 %
  supuesto, plazo supuesto 10 años supuestos): PV
  supuesto de la participación supuesta **$1,54 M**
  supuestos; la participación supuesta de equilibrio es
  32,5 % supuesta. Distinto de radio (ola 44).
- **Índice maestro** a **453 piezas, olas 1–53**
  (`docs/catalog.js`): finanzas ola 28 (CXXIV margin
  15,20, p99,7; CXXV PNFI 15,01, IP 5,85; CXXVI ARKG
  1,318, IDNA 1,597; CXXVII XMHQ 5,870, DON 5,226, IJH
  6,013) y deporte ola 52 (200 recipient attack-central
  xT 0,0160; 201 fingerprint YoY ace hard r 0,887; 202
  snapper proxy flat; 203 pitcher entropy ahead 2,968).
  Finanzas ola 29 y deporte ola 53 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (tamaño del cuadro en la ruta de ensamble; Kelly bono,
  calcetines y archivo en la 3; texto olas 3–45) y
  **glosario** a 257 términos.
- **Pulido ronda 42**: escaleras cuadro/calcetines con
  respiro y salidas Kelly bono/archivo sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras cuadro/calcetines.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 46: indoor proxy, Kelly free bet, calentamiento, highlights e índice 465

- **Error del ensamble por indoor/outdoor proxy**
  (`crossover/ensemble_indoor_proxy.py`, sección
  `#indoor-proxy`,
  `docs/data/ensemble_indoor_proxy.json` regenerable
  con `--export-indoor-proxy`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; la caché no
  trae campo indoor, el proxy es el nombre del torneo,
  declarado e imperfecto, y el resto es proxy
  outdoor/no clasificado. Indoor proxy **+1,68 pp** en
  test (n=1.531, Brier 0,212948), resto +0,76 pp; Paris
  Masters solo +2,46 pp en test y +3,28 pp en validación.
- **Kelly con apuesta gratis (free bet)**
  (`crossover/kelly_free_bet.py`, sección
  `#kelly-apuesta-gratis`). **Simulación etiquetada**
  (token supuesto $100 supuestos, cuota supuesta 4,0
  supuesta, margen supuesto 5 % supuesto, stake supuesto
  no devuelto supuesto): valor supuesto esperado
  **$71,25** supuestos, conversión supuesta 71,25 %
  supuesta; la cuota supuesta de equilibrio para
  convertir 70 % supuesto es 3,80 supuesta. Distinto del
  bono de depósito (ola 45).
- **Patrocinio de ropa de calentamiento**
  (`crossover/warmup_kit_sponsorship.py`, sección
  `#patrocinio-calentamiento`). **Ilustrativo etiquetado**
  (fee supuesto $0,40 M supuestos, tune-in supuesto
  35 % supuesto, visibilidad supuesta 60 % supuesta):
  visibilidad supuesta efectiva 21 % supuesto, CPM
  supuesto atento **$47,62** supuesto contra referencia
  supuesta $25 supuesto. Distinto de calcetines (ola 45).
- **Derechos de clips de highlights**
  (`crossover/highlights_clip_rights.py`, sección
  `#derechos-highlights`). **Ilustrativo etiquetado**
  (licencia supuesta $0,50 M supuestos, bruto supuesto
  inicial $0,90 M supuestos, decaimiento supuesto 40 %
  supuesto, plazo supuesto 3 años supuestos): PV
  supuesto de la participación supuesta **$0,75 M**
  supuestos; la participación supuesta de equilibrio es
  33,2 % supuesta. Distinto del archivo (ola 45).
- **Índice maestro** a **465 piezas, olas 1–55**
  (`docs/catalog.js`): deporte ola 53 (204 origin
  attack-central xG 3,91/100; 205 hold Top10 86,58 vs
  101+ 76,54; 206 punt continuity net flat; 207 entropy
  inning1 2,773, 9th 2,867) y deporte ola 54 (208 matrix
  attack channel to central xT 0,0246; 209 seed hold 1-4
  86,31, unseeded 78,17; 210 punt return new 3,87 vs 60+
  4,11; 211 entropy empty 2,822, RISP 2,922). Finanzas
  ola 29 y deporte ola 55 siguen genéricas (en curso,
  sin inventar). **Ruta guiada** actualizada (indoor
  proxy en la ruta de ensamble; Kelly free bet,
  calentamiento y highlights en la 3; texto olas 3–46) y
  **glosario** a 263 términos.
- **Pulido ronda 43**: escaleras indoor/calentamiento con
  respiro y salidas Kelly free bet/highlights sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras indoor/calentamiento.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 47: mes/temporada, Kelly cashback, balón, datos/feed e índice 473

- **Error del ensamble por mes/temporada**
  (`crossover/ensemble_month_season.py`, sección
  `#mes-temporada`,
  `docs/data/ensemble_month_season.json` regenerable
  con `--export-month-season`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; el mes es el de
  inicio del torneo (tourney_date), declarado, y la
  temporada es el trimestre de calendario de ese inicio.
  Abr-jun **+1,77 pp** en test (n=3.273, Brier 0,212078) y
  +2,35 pp en validación; jul-sep se apaga a −0,20 pp;
  junio solo replica +3,13 pp en test.
- **Kelly con cashback (reembolso de pérdida)**
  (`crossover/kelly_cashback.py`, sección
  `#kelly-cashback`). **Simulación etiquetada**
  (probabilidad supuesta 55 % supuesta, cuota supuesta
  2,0 supuesta, cashback supuesto 10 % supuesto en
  efectivo supuesto sin rollover supuesto): Kelly
  supuesto **16,11 %** supuesto contra 10,00 % supuesto
  sin cashback supuesto; la probabilidad supuesta de
  equilibrio supuesto baja a 47,37 % supuesta. Distinto
  de la apuesta gratis (ola 46).
- **Patrocinio del balón de partido**
  (`crossover/ball_sponsorship.py`, sección
  `#patrocinio-balon`). **Ilustrativo etiquetado**
  (fee supuesto $0,45 M supuestos, en-cuadro supuesto
  30 % supuesto, legibilidad supuesta 40 % supuesta):
  visibilidad supuesta efectiva 12 % supuesto, CPM
  supuesto atento **$37,50** supuesto contra referencia
  supuesta $25 supuesto. Distinto de calentamiento
  (ola 46).
- **Derechos de datos / feed oficial**
  (`crossover/data_rights_feed.py`, sección
  `#derechos-datos`). **Ilustrativo etiquetado**
  (licencia supuesta $1,60 M supuestos, bruto supuesto
  inicial $1,20 M supuestos, crecimiento supuesto
  15 % supuesto, plazo supuesto 4 años supuestos): PV
  supuesto de la participación supuesta **$1,87 M**
  supuestos; la participación supuesta de equilibrio es
  34,2 % supuesta. Distinto de highlights (ola 46).
- **Índice maestro** a **473 piezas, olas 1–56**
  (`docs/catalog.js`): deporte ola 55 (212 matrix entropy
  Iran 5,367, Spain 5,034; 213 entry hold direct 80,81,
  LL 75,14; 214 punt landing hang time unobservable;
  215 entropy outs peak 1). Finanzas ola 29 y deporte
  ola 56 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (mes/temporada en la ruta
  de ensamble; Kelly cashback, balón y datos/feed en la
  3; texto olas 3–47) y **glosario** a 269 términos.
- **Pulido ronda 44**: escaleras mes/balón con respiro y
  salidas Kelly cashback/datos sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras mes/balón.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 48: transición de superficie, Kelly odds boost, guante, datos para apuestas e índice 485

- **Error del ensamble por mes de transición de superficie**
  (`crossover/ensemble_surface_transition.py`, sección
  `#transicion-superficie`,
  `docs/data/ensemble_surface_transition.json` regenerable
  con `--export-surface-transition`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; **proxy
  declarado**: mes de inicio del torneo abr/jun/jul como
  transición de superficie dominante, resto estable. La
  brecha de transición **voltea** (+0,34 pp validación,
  **+1,56 pp** test, n=3.099, Brier 0,215577, contra
  +0,63 pp estable); el Brier de transición es peor en
  ambos periodos y junio a césped replica +3,13 pp.
- **Kelly con odds boost (cuota mejorada)**
  (`crossover/kelly_odds_boost.py`, sección
  `#kelly-odds-boost`). **Simulación etiquetada**
  (probabilidad supuesta 55 % supuesta, cuota supuesta
  2,0 supuesta, boost supuesto 25 % supuesto sobre la
  ganancia supuesta neta supuesta sin tope supuesto):
  cuota supuesta mejorada supuesta 2,25 supuesta, Kelly
  supuesto **19,00 %** supuesto contra 10,00 % supuesto
  sin boost supuesto. Distinto del cashback (ola 47).
- **Patrocinio del guante**
  (`crossover/glove_sponsorship.py`, sección
  `#patrocinio-guante`). **Ilustrativo etiquetado**
  (fee supuesto $0,30 M supuestos, en-cuadro supuesto
  20 % supuesto, legibilidad supuesta 50 % supuesta):
  visibilidad supuesta efectiva 10 % supuesto, CPM
  supuesto atento **$40,00** supuesto contra referencia
  supuesta $25 supuesto. Distinto del balón (ola 47).
- **Derechos de datos para apuestas**
  (`crossover/betting_data_rights.py`, sección
  `#derechos-datos-apuestas`). **Ilustrativo etiquetado**
  (licencia supuesta $2,00 M supuestos, bruto supuesto
  inicial $1,50 M supuestos, crecimiento supuesto
  20 % supuesto, plazo supuesto 5 años supuestos): PV
  supuesto de la participación supuesta **$2,86 M**
  supuestos; la participación supuesta de equilibrio es
  24,5 % supuesta. Distinto del feed oficial (ola 47).
- **Índice maestro** a **485 piezas, olas 1–57**
  (`docs/catalog.js`): finanzas ola 29 (CXXIX fed receipts
  18,44 exp 23,91; CXXX openness 26,38; CXXXI UFO 1,511
  ARKX 1,343; CXXXII QUAL 5,262 SPHQ 5,380) y deporte
  ola 56 (216 player entropy Amrabat -0,155 split r 0,875;
  217 round hold R128 78,99 Final 82,56; 218 punt landing
  split r 0,800; 219 entropy win5+ 3,041 lose 2,791
  composition). Finanzas ola 30 y deporte ola 57 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (transición en la ruta de ensamble; Kelly
  odds boost, guante y datos para apuestas en la 3; texto
  olas 3–48) y **glosario** a 275 términos.
- **Pulido ronda 45**: escaleras transición/guante con
  respiro y salidas Kelly odds boost/datos apuestas sin
  viuda; `tools/a11y_audit.py` ahora exige también la
  regla de escaleras transición/guante.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 49: formato×superficie, Kelly pago anticipado, botas, datos scouting e índice 493

- **Error del ensamble por formato × superficie**
  (`crossover/ensemble_bestof_surface.py`, sección
  `#formato-superficie`,
  `docs/data/ensemble_bestof_surface.json` regenerable
  con `--export-bestof-surface`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; cruce completo
  best_of × superficie, campos reales, sin proxy. La
  timidez es de **formato**, no de superficie: Bo5 test
  **+4,90 pp** dura (n=1.042, Brier 0,182407), +5,01
  arcilla, **+7,47 pp** hierba (n=444); Bo3 chica salvo
  hierba (+1,75 pp, replica).
- **Kelly con pago anticipado (early payout)**
  (`crossover/kelly_early_payout.py`, sección
  `#kelly-pago-anticipado`). **Simulación etiquetada**
  (probabilidad supuesta 55 % supuesta, cuota supuesta
  2,0 supuesta, rescate supuesto 5 pp supuestos): la
  probabilidad supuesta efectiva supuesta es 60 %
  supuesta y Kelly supuesto **20,00 %** supuesto contra
  10,00 % supuesto sin pago supuesto anticipado supuesto.
  Distinto del odds boost (ola 48).
- **Patrocinio de las botas**
  (`crossover/boot_sponsorship.py`, sección
  `#patrocinio-botas`). **Ilustrativo etiquetado**
  (fee supuesto $0,25 M supuestos, en-cuadro supuesto
  15 % supuesto, legibilidad supuesta 40 % supuesta):
  visibilidad supuesta efectiva 6 % supuesto, CPM
  supuesto atento **$41,67** supuesto contra referencia
  supuesta $25 supuesto. Distinto del guante (ola 48).
- **Derechos de datos para scouting**
  (`crossover/scouting_data_rights.py`, sección
  `#derechos-datos-scouting`). **Ilustrativo etiquetado**
  (licencia supuesta $0,80 M supuestos, bruto supuesto
  inicial $0,60 M supuestos, crecimiento supuesto 8 %
  supuesto, plazo supuesto 4 años supuestos): PV
  supuesto de la participación supuesta **$0,85 M**
  supuestos; la participación supuesta de equilibrio es
  37,7 % supuesta. Distinto de datos para apuestas
  (ola 48).
- **Índice maestro** a **493 piezas, olas 1–58**
  (`docs/catalog.js`): deporte ola 57 (220 entropy
  position pivots 5,128; 221 draw hold 24-32 80,83; 222
  punt cold residual +1,91; 223 leverage entropy alta
  2,786). Finanzas ola 30 y deporte ola 58 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (formato×superficie en la ruta de ensamble;
  Kelly pago anticipado, botas y datos scouting en la 3;
  texto olas 3–49) y **glosario** a 281 términos.
- **Pulido ronda 46**: escaleras formato/botas con
  respiro y salidas Kelly pago anticipado/datos scouting
  sin viuda; `tools/a11y_audit.py` ahora exige también la
  regla de escaleras formato/botas.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 50: formato×ronda, Kelly push, espinilleras, datos rendimiento e índice 505

- **Error del ensamble por formato × ronda**
  (`crossover/ensemble_bestof_round.py`, sección
  `#formato-ronda`,
  `docs/data/ensemble_bestof_round.json` regenerable
  con `--export-bestof-round`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; cruce completo
  best_of × tramo de ronda, campos reales, sin proxy. La
  brecha temprana era el **formato**: Bo5 test
  **+4,11 pp** temprana (n=1.458), **+10,08 pp** media
  (n=418, Brier 0,161888), +6,54 tardía; Bo3 chica o
  negativa.
- **Kelly con anulación / push**
  (`crossover/kelly_void_push.py`, sección
  `#kelly-push`). **Simulación etiquetada**
  (probabilidad supuesta de ganar 50 % supuesta, push
  supuesto 10 % supuesto, cuota supuesta 2,0 supuesta):
  Kelly supuesto **11,11 %** supuesto contra 0,00 %
  supuesto sin push supuesto. Distinto del pago
  anticipado (ola 49).
- **Patrocinio de las espinilleras**
  (`crossover/shin_guard_sponsorship.py`, sección
  `#patrocinio-espinilleras`). **Ilustrativo etiquetado**
  (fee supuesto $0,15 M supuestos, en-cuadro supuesto
  8 % supuesto, legibilidad supuesta 30 % supuesta):
  visibilidad supuesta efectiva 2,4 % supuesto, CPM
  supuesto atento **$78,13** supuesto contra referencia
  supuesta $25 supuesto. Distinto de las botas (ola 49).
- **Derechos de datos de rendimiento**
  (`crossover/performance_data_rights.py`, sección
  `#derechos-datos-rendimiento`). **Ilustrativo etiquetado**
  (licencia supuesta $1,20 M supuestos, bruto supuesto
  inicial $0,90 M supuestos, crecimiento supuesto 12 %
  supuesto, plazo supuesto 5 años supuestos): PV
  supuesto de la participación supuesta **$1,48 M**
  supuestos; la participación supuesta de equilibrio es
  28,3 % supuesta. Distinto de datos scouting (ola 49).
- **Índice maestro** a **505 piezas, olas 1–60**
  (`docs/catalog.js`): deporte ola 58 (224 entropy
  formation 442 5,343; 225 indoor hold 81,67 vs 79,88;
  226 punt losing15 gross 48,7; 227 park entropy TOR
  2,928 TB 2,764) y ola 59 (228 entropy +1 5,281; 229
  month Jun hold 83,66 Apr 75,82; 230 punt Q4 gross
  46,5; 231 home entropy 2,852 away 2,859). Finanzas
  ola 30 y deporte ola 60 siguen genéricas (en curso,
  sin inventar). **Ruta guiada** actualizada
  (formato×ronda en la ruta de ensamble; Kelly push,
  espinilleras y datos rendimiento en la 3; texto olas
  3–50) y **glosario** a 287 términos.
- **Pulido ronda 47**: escaleras formato-ronda/
  espinilleras con respiro y salidas Kelly push/datos
  rendimiento sin viuda; `tools/a11y_audit.py` ahora
  exige también la regla de escaleras
  formato-ronda/espinilleras.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 51: formato×entrada, Kelly doble oportunidad, brazalete, datos biométricos e índice 517

- **Error del ensamble por formato × entrada**
  (`crossover/ensemble_bestof_entry.py`, sección
  `#formato-entrada`,
  `docs/data/ensemble_bestof_entry.json` regenerable
  con `--export-bestof-entry`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; cruce completo
  best_of × entrada del favorito (directo/Q/WC/LL), campos
  reales, sin proxy; otros códigos excluidos declarados
  (73 validación, 164 test). El qualifier viene en forma
  en ambos formatos: favorito Q test **+7,78 pp** Bo3
  (n=330), **+11,93 pp** Bo5 (n=33, celda chica); WC Bo3
  −5,31 pp; LL Bo5 inestable (−25,58 pp, n=13, ruido
  declarado).
- **Kelly con doble oportunidad / draw-no-bet**
  (`crossover/kelly_double_chance.py`, sección
  `#kelly-doble-oportunidad`). **Simulación etiquetada**
  (vista supuesta 1X2: local supuesto 45 % supuesto,
  empate supuesto 28 % supuesto; cuotas supuestas
  2,30/1,40/1,70 supuestas): Kelly supuesto local
  supuesta **2,69 %** supuesto, doble oportunidad
  supuesta **5,50 %** supuesto, draw-no-bet supuesto
  **8,93 %** supuesto. Distinto del push (ola 50).
- **Patrocinio del brazalete de capitán**
  (`crossover/captain_armband_sponsorship.py`, sección
  `#patrocinio-brazalete`). **Ilustrativo etiquetado**
  (fee supuesto $0,60 M supuestos, en-cuadro supuesto
  25 % supuesto, legibilidad supuesta 50 % supuesta):
  visibilidad supuesta efectiva 12,5 % supuesto, CPM
  supuesto atento **$35,56** supuesto contra referencia
  supuesta $25 supuesto. Distinto de las espinilleras
  (ola 50).
- **Derechos de datos biométricos / wearable**
  (`crossover/biometric_data_rights.py`, sección
  `#derechos-datos-biometricos`). **Ilustrativo etiquetado**
  (licencia supuesta $0,70 M supuestos, bruto supuesto
  inicial $0,50 M supuestos, crecimiento supuesto 15 %
  supuesto, plazo supuesto 6 años supuestos): PV
  supuesto de la participación supuesta **$0,86 M**
  supuestos; la participación supuesta de equilibrio es
  24,4 % supuesta. Distinto de datos de rendimiento
  (ola 50).
- **Índice maestro** a **517 piezas, olas 1–61**
  (`docs/catalog.js`): finanzas ola 30 (CXXXIV
  state/local taxes 8,51 % GDP, property 29,34 %;
  CXXXV trade prices X goods +9,95 % a/a, M goods
  +8,94 %; CXXXVI MSOS 0,157x CAGR −25,93 % DD −95,0 %
  contra YOLO 0,236x; CXXXVII VTV 8,173x/9,64 % contra
  IVE 7,023x/8,91 %) y deporte ola 60 (232 entropy
  minute 90+ 5,322 bits; 233 fingerprint level hold
  G/M 79,32 % F 82,78 %; 234 punt origin 41-50
  inside-10 51,10 %; 235 entropy weekday Mon 2,864
  weekend-weekday +0,003). Finanzas ola 31 y deporte
  ola 61 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (formato×entrada en la ruta
  de ensamble; Kelly doble oportunidad, brazalete y datos
  biométricos en la 3; texto olas 3–51) y **glosario** a
  293 términos.
- **Pulido ronda 48**: escaleras formato-entrada/
  brazalete con respiro y salidas Kelly doble
  oportunidad/datos biométricos sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras formato-entrada/brazalete.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 52: formato×manos, Kelly hándicap asiático, kit arbitral, datos VAR e índice 529

- **Error del ensamble por formato × cruce de manos**
  (`crossover/ensemble_bestof_handedness.py`, sección
  `#formato-manos`,
  `docs/data/ensemble_bestof_handedness.json` regenerable
  con `--export-bestof-handedness`). **Datos reales
  derivados**: misma muestra común ATP (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732), pesos
  congelados; cruce completo best_of × manos
  favorito-rival (L-R/R-L/L-L/R-R), campos reales, sin
  proxy; otra mano excluida declarada (0 validación, 32
  test). El hueco entre zurdos es de Bo3: L-L
  **−4,93 pp** test (n=139), replica validación
  −3,85 pp; L-L Bo5 n=32, ruido declarado; Bo5
  L-R/R-L/R-R +3,73/+3,79/+5,96 pp.
- **Kelly con hándicap asiático**
  (`crossover/kelly_asian_handicap.py`, sección
  `#kelly-handicap-asiatico`). **Simulación etiquetada**
  (margen supuesto ganar supuesto por 2+ supuesto
  35 % supuesto, por 1 supuesto 25 % supuesto, empate
  supuesto 20 % supuesto; cuotas supuestas
  1,80/2,00/2,25/2,50 supuestas): Kelly supuesto −0,5
  supuesto **10,00 %** supuesto, −0,75 supuesto
  **9,14 %** supuesto, −1,0 supuesto 4,00 % supuesto,
  −1,25 supuesto **0,00 %** supuesto. Distinto del
  draw-no-bet (ola 51).
- **Patrocinio del kit arbitral**
  (`crossover/referee_kit_sponsorship.py`, sección
  `#patrocinio-arbitral`). **Ilustrativo etiquetado**
  (fee supuesto $0,35 M supuestos, en-cuadro supuesto
  18 % supuesto, legibilidad supuesta 35 % supuesta):
  visibilidad supuesta efectiva 6,3 % supuesto, CPM
  supuesto atento **$34,72** supuesto contra referencia
  supuesta $25 supuesto. Distinto del brazalete
  (ola 51).
- **Derechos de datos de arbitraje / VAR**
  (`crossover/officiating_var_data_rights.py`, sección
  `#derechos-var`). **Ilustrativo etiquetado**
  (licencia supuesta $0,90 M supuestos, bruto supuesto
  inicial $0,80 M supuestos, crecimiento supuesto 10 %
  supuesto, plazo supuesto 7 años supuestos): PV
  supuesto de la participación supuesta **$1,23 M**
  supuestos; la participación supuesta de equilibrio es
  18,3 % supuesta. Distinto de datos biométricos
  (ola 51).
- **Índice maestro** a **529 piezas, olas 1–62**
  (`docs/catalog.js`): finanzas ola 31 (CXXXIX federal
  tax comp personal 71,32 %, corporate 17,55 %, customs
  7,17 %; CXL trade volumes import goods +13,71 % a/a,
  services −2,30 %; CXLI BETZ 1,106x CAGR 1,58 %
  DD −59 % contra PEJ 2,413x, LCA/BJK muertos pivote;
  CXLII VUG 12,512x/11,70 % contra IVW 11,939x/11,47 %)
  y deporte ola 61 (236 entropy state x minute
  interaction +0,096 bits; 237 entry x surface LL hard
  hold −5,67 pp; 238 punt differential final resid
  −1,80 losing15; 239 entropy month Apr 2,874 Sep
  2,818). Finanzas ola 32 y deporte ola 62 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (formato×manos en la ruta de ensamble;
  Kelly hándicap asiático, kit arbitral y datos VAR en
  la 3; texto olas 3–52) y **glosario** a 299 términos.
- **Pulido ronda 49**: escaleras formato-manos/kit
  arbitral con respiro y salidas Kelly hándicap
  asiático/datos VAR sin viuda; `tools/a11y_audit.py`
  ahora exige también la regla de escaleras
  formato-manos/kit arbitral.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 53: formato×edad, Kelly over/under, mascota, datos estadio e índice 537

- **Error del ensamble por formato × brecha de edad**
  (`crossover/ensemble_bestof_age_gap.py`, sección
  `#formato-edad`,
  `docs/data/ensemble_bestof_age_gap.json` regenerable
  con `--export-bestof-age-gap`). **Datos reales
  derivados**: misma muestra común ATP (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732), pesos
  congelados; cruce completo best_of × brecha de edad
  firmada del favorito, campos reales, sin proxy. Edad y
  formato se suman: favorito 4+ viejo **−5,66 pp** Bo3
  test y **+0,31 pp** Bo5 test; favorito 4+ joven
  +4,13/+9,48 pp; Bo5 desplaza las cuatro celdas
  +5 a +6 pp.
- **Kelly over/under de totales**
  (`crossover/kelly_over_under_totals.py`, sección
  `#kelly-over-under`). **Simulación etiquetada**
  (lambda supuesto 2,70 supuesto goles supuestos
  Poisson supuesto; cuotas supuestas over supuesto
  1,5/2,5/3,5 supuesto 1,35/2,05/3,60 supuestas, under
  supuesto 2,5 supuesto 1,85 supuesta): Kelly supuesto
  over supuesto 1,5 supuesto **4,09 %** supuesto, over
  supuesto 2,5 supuesto **3,63 %** supuesto, over
  supuesto 3,5 supuesto 1,13 % supuesto, under supuesto
  **0,00 %** supuesto. Distinto del hándicap asiático
  (ola 52).
- **Patrocinio de la mascota**
  (`crossover/mascot_sponsorship.py`, sección
  `#patrocinio-mascota`). **Ilustrativo etiquetado**
  (fee supuesto $0,45 M supuestos, en-cuadro supuesto
  12 % supuesto, legibilidad supuesta 60 % supuesta,
  atención supuesta 55 % supuesta): visibilidad
  supuesta efectiva 7,2 % supuesto, CPM supuesto atento
  **$22,73** supuesto bajo la referencia supuesta $25
  supuesto. Distinto del kit arbitral (ola 52).
- **Derechos de datos del estadio / venue**
  (`crossover/venue_data_rights.py`, sección
  `#derechos-datos-estadio`). **Ilustrativo etiquetado**
  (licencia supuesta $1,10 M supuestos, bruto supuesto
  inicial $1,00 M supuestos, crecimiento supuesto 8 %
  supuesto, plazo supuesto 8 años supuestos): PV
  supuesto de la participación supuesta **$1,37 M**
  supuestos; la participación supuesta de equilibrio es
  16,1 % supuesta. Distinto de datos VAR (ola 52).
- **Índice maestro** a **537 piezas, olas 1–63**
  (`docs/catalog.js`): deporte ola 62 (240 entropy
  possession peak 4th-5th 5,268 bits, 10th+ 5,130; 241
  entry x level LL Slam hold −6,07 pp; 242 punt wind x
  origin pin15+ final +3,93 touchbacks; 243 entropy
  count x outs gap interaction −0,283). Finanzas ola 32
  y deporte ola 63 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (formato×edad
  en la ruta de ensamble; Kelly over/under, mascota y
  datos estadio en la 3; texto olas 3–53) y **glosario**
  a 305 términos.
- **Pulido ronda 50**: escaleras formato-edad/mascota
  con respiro y salidas Kelly over/under/datos estadio
  sin viuda; `tools/a11y_audit.py` ahora exige también
  la regla de escaleras formato-edad/mascota.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 54: formato×altura, Kelly BTTS, baile/porras, datos aficionados e índice 549

- **Error del ensamble por formato × brecha de altura**
  (`crossover/ensemble_bestof_height_gap.py`, sección
  `#formato-altura`,
  `docs/data/ensemble_bestof_height_gap.json` regenerable
  con `--export-bestof-height-gap`). **Datos reales
  derivados**: misma muestra común ATP con altura
  plausible (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25,
  n=19.695), pesos congelados; cruce completo best_of ×
  brecha de altura firmada del favorito, campos reales,
  sin proxy. La prima del alto vive en Bo5: gradiente
  test **+3,44 a +6,91 pp** de bajo a alto; Bo3 test
  plano (−0,92 a +0,84 pp) y el castigo Bo3 del bajo en
  validación (−4,32 pp) no replica en test.
- **Kelly ambos equipos marcan (BTTS)**
  (`crossover/kelly_btts.py`, sección `#kelly-btts`).
  **Simulación etiquetada** (lambdas supuestos 1,55/1,15
  supuestos Poisson supuesto; cuotas supuestas ambos
  supuestos 1,95 supuesta, no supuesto 1,80 supuesta,
  combos supuestos 2,60/7,50 supuestas): probabilidad
  supuesta ambos supuestos **53,83 %** supuesta, Kelly
  supuesto **5,23 %** supuesto, combo supuesto con over
  supuesto **5,51 %** supuesto, no supuesto **0,00 %**
  supuesto. Distinto del over/under (ola 53).
- **Patrocinio del equipo de baile / porras**
  (`crossover/dance_cheer_sponsorship.py`, sección
  `#patrocinio-baile`). **Ilustrativo etiquetado** (fee
  supuesto $0,30 M supuestos, en-cuadro supuesto 20 %
  supuesto, legibilidad supuesta 45 % supuesta, atención
  supuesta 65 % supuesta): visibilidad supuesta efectiva
  9,0 % supuesto, CPM supuesto atento **$12,82**
  supuesto bajo la referencia supuesta $25 supuesto.
  Distinto de la mascota (ola 53).
- **Derechos de datos de aficionados / CRM**
  (`crossover/fan_crm_data_rights.py`, sección
  `#derechos-datos-aficionados`). **Ilustrativo
  etiquetado** (licencia supuesta $0,85 M supuestos,
  bruto supuesto inicial $0,65 M supuestos, crecimiento
  supuesto 12 % supuesto, plazo supuesto 7 años
  supuestos): PV supuesto de la participación supuesta
  **$0,87 M** supuestos; la participación supuesta de
  equilibrio es 19,5 % supuesta, casi la supuesta
  pactada supuesta. Distinto de datos estadio (ola 53).
- **Índice maestro** a **549 piezas, olas 1–64**
  (`docs/catalog.js`): finanzas ola 32 (CXLIII fed exp
  health 30,96 %, SS 20,98, interest 16,81, defense
  15,59; CXLIV net exports contrib −3,21 pp; CXLV NERD
  1,684x/7,64 % contra HERO 2,033x/10,54 %; CXLVI VTI
  9,911x/10,57 contra ITOT 9,624x/10,43) y deporte ola
  63 (244 entropy possession origin attack 4,799 contra
  def 5,249; 245 entry x round LL −5,09 both; 246 punt
  temp x origin cold-warm bombazo +3,59 pin −2,45; 247
  entropy bases x outs RISP-empty interaction −0,062).
  Finanzas ola 33 y deporte ola 64 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (formato×altura en la ruta de ensamble; Kelly BTTS,
  baile/porras y datos aficionados en la 3; texto olas
  3–54) y **glosario** a 311 términos.
- **Pulido ronda 51**: escaleras formato-altura/baile
  con respiro y salidas Kelly BTTS/datos aficionados sin
  viuda; `tools/a11y_audit.py` ahora exige también la
  regla de escaleras formato-altura/baile.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 55: formato×ranking, Kelly marcador exacto, túnel/entrada, datos boletería e índice 557

- **Error del ensamble por formato × brecha de ranking**
  (`crossover/ensemble_bestof_rank_gap.py`, sección
  `#formato-ranking`,
  `docs/data/ensemble_bestof_rank_gap.json` regenerable
  con `--export-bestof-rank-gap`). **Datos reales
  derivados**: misma muestra común ATP (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732), pesos
  congelados; cruce completo best_of × brecha de ranking
  firmada s=log2(no favorito/favorito), campos reales,
  sin proxy. Formato y ranking se refuerzan: Bo5 test
  monótono **+0,71 a +9,16 pp** de peor ranking a 4x+
  mejor; Bo3 test solo despega en 4x+ (+2,31 pp) y el
  favorito peor ranking Bo3 test (−2,81 pp) no replica
  validación.
- **Kelly marcador exacto (correct score)**
  (`crossover/kelly_correct_score.py`, sección
  `#kelly-marcador-exacto`). **Simulación etiquetada**
  (lambdas supuestos 1,55/1,15 supuestos Poisson
  supuesto; cuotas supuestas 1-0 supuesto 10,50
  supuesta, 1-1 supuesto 8,00 supuesta): el 1-1
  supuesto es el más probable supuesto (**11,98 %**
  supuesto) y su Kelly supuesto es **0,00 %** supuesto;
  el 1-0 supuesto concentra apenas **0,99 %** supuesto.
  Distinto del BTTS supuesto (ola 54).
- **Patrocinio del túnel / entrada al campo**
  (`crossover/tunnel_entrance_sponsorship.py`, sección
  `#patrocinio-tunel`). **Ilustrativo etiquetado** (fee
  supuesto $0,60 M supuestos, en-cuadro supuesto 12 %
  supuesto, legibilidad supuesta 70 % supuesta, atención
  supuesta 55 % supuesta): visibilidad supuesta efectiva
  8,4 % supuesto, CPM supuesto atento **$25,97**
  supuesto, apenas supuesto sobre supuesto la referencia
  supuesta $25 supuesto. Distinto del baile supuesto
  (ola 54).
- **Derechos de datos de boletería / ticketing**
  (`crossover/ticketing_data_rights.py`, sección
  `#derechos-datos-boleteria`). **Ilustrativo
  etiquetado** (licencia supuesta $0,68 M supuestos,
  bruto supuesto inicial $0,55 M supuestos, crecimiento
  supuesto 9 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,65 M** supuestos, bajo supuesto la licencia
  supuesta; la participación supuesta de equilibrio es
  23,2 % supuesta. Distinto de datos aficionados
  (ola 54).
- **Índice maestro** a **557 piezas, olas 1–65**
  (`docs/catalog.js`): deporte ola 64 (248 entropy
  possession outcome shot 5,162 vs no 5,245 selection
  declared; 249 entry x draw Q hold −3,26 to −4,13; 250
  punt precip text rain −0,05 final snow +5,60 n82
  confounded; 251 entropy score x outs winning5+
  +0,247/0outs). Finanzas ola 33 y deporte ola 65 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (formato×ranking en la ruta de ensamble;
  Kelly marcador exacto, túnel/entrada y datos boletería
  en la 3; texto olas 3–55) y **glosario** a 317
  términos.
- **Pulido ronda 52**: escaleras formato-ranking/túnel
  con respiro y salidas Kelly marcador exacto/datos
  boletería sin viuda; `tools/a11y_audit.py` ahora exige
  también la regla de escaleras formato-ranking/túnel.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 56: formato×siembra, Kelly goleador, banquillo/dugout, datos concesiones e índice 569

- **Error del ensamble por formato × brecha de siembra**
  (`crossover/ensemble_bestof_seed_gap.py`, sección
  `#formato-siembra`,
  `docs/data/ensemble_bestof_seed_gap.json` regenerable
  con `--export-bestof-seed-gap`). **Datos reales
  derivados**: misma muestra común ATP (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732), pesos
  congelados; cruce completo best_of × categoría de
  siembra del favorito, campos reales
  winner_seed/loser_seed, sin proxy. La timidez Bo5 vive
  donde la siembra confirma: favorito sembrado contra
  rival sin semilla Bo5 test **+7,51 pp** (n=1.033)
  contra Bo3 +0,13 pp; ambos sembrados con favorito
  mejor semilla Bo5 +8,12 pp. Donde la siembra
  contradice, las celdas Bo5 son chicas y no replican.
- **Kelly goleador en cualquier momento (anytime
  scorer)** (`crossover/kelly_anytime_scorer.py`, sección
  `#kelly-goleador`). **Simulación etiquetada** (lambda
  supuesto de equipo supuesto 1,55 supuesto; delantero
  supuesto cuota supuesta 30 % supuesta a cuota supuesta
  2,70 supuesta): el delantero supuesto marca supuesto
  **37,19 %** supuesto y su Kelly supuesto es apenas
  **0,24 %** supuesto; el extremo supuesto concentra
  2,21 % supuesto. Distinto del marcador exacto
  supuesto (ola 55).
- **Patrocinio del banquillo / dugout**
  (`crossover/dugout_bench_sponsorship.py`, sección
  `#patrocinio-banquillo`). **Ilustrativo etiquetado**
  (fee supuesto $0,85 M supuestos, en-cuadro supuesto
  18 % supuesto, legibilidad supuesta 55 % supuesta,
  atención supuesta 40 % supuesta): visibilidad supuesta
  efectiva 9,9 % supuesto, CPM supuesto atento
  **$35,77** supuesto, sobre supuesto la referencia
  supuesta $25 supuesto. Distinto del túnel supuesto
  (ola 55).
- **Derechos de datos de concesiones**
  (`crossover/concessions_data_rights.py`, sección
  `#derechos-datos-concesiones`). **Ilustrativo
  etiquetado** (licencia supuesta $0,52 M supuestos,
  bruto supuesto inicial $0,48 M supuestos, crecimiento
  supuesto 11 % supuesto, plazo supuesto 5 años
  supuestos): PV supuesto de la participación supuesta
  **$0,44 M** supuestos, bajo supuesto la licencia
  supuesta; la participación supuesta de equilibrio es
  23,4 % supuesta. Distinto de datos boletería
  (ola 55).
- **Índice maestro** a **569 piezas, olas 1–66**
  (`docs/catalog.js`): finanzas ola 33 (CXLVII
  state/local exp 14,00%GDP consumption 65,29 benefits
  28,74; CXLVIII C/I/G +7,49pp; CXLIX QTUM 5,380x
  22,88% QQQ 17,47; CL VXF 10,369x 9,88 SPTM 10,081x
  9,75) y deporte ola 65 (252 entropy possession
  duration <5s 4,861 peak 10-20 5,286; 253 entry x
  season Q -3,85 to -2,17; 254 punt surface pin
  artificial -2,47; 255 entropy inning x score
  winning5+ late +0,348). Finanzas ola 34 y deporte
  ola 66 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (formato×siembra en la
  ruta de ensamble; Kelly goleador, banquillo/dugout y
  datos concesiones en la 3; texto olas 3–56) y
  **glosario** a 323 términos.
- **Pulido ronda 53**: escaleras formato-siembra/
  banquillo con respiro y salidas Kelly goleador/datos
  concesiones sin viuda; `tools/a11y_audit.py` ahora
  exige también la regla de escaleras
  formato-siembra/banquillo.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 57: formato×indoor proxy, Kelly primer goleador, peto, datos estacionamiento e índice 577

- **Error del ensamble por formato × indoor proxy**
  (`crossover/ensemble_bestof_indoor_proxy.py`, sección
  `#formato-indoor`,
  `docs/data/ensemble_bestof_indoor_proxy.json`
  regenerable con `--export-bestof-indoor-proxy`).
  **Datos reales derivados, proxy declarado**: misma
  muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; best_of real
  × indoor proxy por nombre de torneo (lista ola 46).
  El cruce es casi degenerado: Bo3 indoor proxy test
  **+1,69 pp** (n=1.487) contra Bo3 resto −0,48 pp;
  Bo5 indoor proxy validación n=0 y test n=44 (NextGen
  Finals, sets cortos), +1,43 pp. La timidez Bo5 del
  resto (+5,57 pp) no necesita techo.
- **Kelly primer goleador (first scorer)**
  (`crossover/kelly_first_scorer.py`, sección
  `#kelly-primer-goleador`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto;
  delantero supuesto cuota supuesta 30 % supuesta a
  cuota supuesta 6,50 supuesta): el delantero supuesto
  abre supuesto **16,06 %** supuesto, menos de la
  mitad supuesta de su 37,19 % supuesto en cualquier
  momento supuesto, con Kelly supuesto **0,80 %**
  supuesto; sin gol supuesto 6,72 % supuesto. Distinto
  del goleador en cualquier momento supuesto (ola 56).
- **Patrocinio del peto de calentamiento / warmup bib**
  (`crossover/warmup_bib_sponsorship.py`, sección
  `#patrocinio-peto`). **Ilustrativo etiquetado** (fee
  supuesto $0,18 M supuestos, en-cuadro supuesto 22 %
  supuesto, legibilidad supuesta 48 % supuesta,
  atención supuesta 45 % supuesta): visibilidad
  supuesta efectiva 10,6 % supuesto, CPM supuesto
  atento **$31,57** supuesto, sobre supuesto la
  referencia supuesta $25 supuesto. Distinto del
  banquillo supuesto (ola 56).
- **Derechos de datos de estacionamiento**
  (`crossover/parking_data_rights.py`, sección
  `#derechos-datos-estacionamiento`). **Ilustrativo
  etiquetado** (licencia supuesta $0,38 M supuestos,
  bruto supuesto inicial $0,34 M supuestos, crecimiento
  supuesto 13 % supuesto, plazo supuesto 5 años
  supuestos): PV supuesto de la participación supuesta
  **$0,29 M** supuestos, bajo supuesto la licencia
  supuesta; la participación supuesta de equilibrio es
  23,3 % supuesta. Distinto de datos concesiones
  (ola 56).
- **Índice maestro** a **577 piezas, olas 1–67**
  (`docs/catalog.js`): deporte ola 66 (256 entropy
  possession speed <0,20 5,398 vs 0,60+ 4,449; 257
  entry x age WC -5,63 to -1,66, LL33+ -8,26; 258 punt
  roof x surface interaction -1,02 final; 259 entropy
  bases x score RISP-empty +0,098/+0,108). Finanzas
  ola 34 y deporte ola 67 siguen genéricas (en curso,
  sin inventar). **Ruta guiada** actualizada
  (formato×indoor en la ruta de ensamble; Kelly primer
  goleador, peto y datos estacionamiento en la 3; texto
  olas 3–57) y **glosario** a 329 términos.
- **Pulido ronda 54**: escaleras formato-indoor/peto
  con respiro y salidas Kelly primer goleador/datos
  estacionamiento sin viuda; `tools/a11y_audit.py`
  ahora exige también la regla de escaleras
  formato-indoor/peto.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 58: formato×temporada, Kelly último goleador, fondo de medios, datos retail e índice 589

- **Error del ensamble por formato × mes/temporada**
  (`crossover/ensemble_bestof_month_season.py`, sección
  `#formato-temporada`,
  `docs/data/ensemble_bestof_month_season.json`
  regenerable con `--export-bestof-month-season`).
  **Datos reales derivados**: misma muestra común ATP
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25,
  n=19.732), pesos congelados; best_of real × trimestre
  de calendario del inicio del torneo (tourney_date es
  fecha de inicio, declarado). La timidez Bo5 es de todo
  el año: test ene-mar **+6,22 pp**, abr-jun **+6,03 pp**
  (n=775, validación +9,30 pp), jul-sep +4,51 pp; Bo3
  jul-sep negativo en ambos periodos (−1,03/−1,70 pp) y
  Bo5 oct-dic validación n=0, test n=44 NextGen.
- **Kelly último goleador (last scorer)**
  (`crossover/kelly_last_scorer.py`, sección
  `#kelly-ultimo-goleador`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto, fase
  supuesta tardía supuesta 25 % supuesto; delantero
  supuesto 28 %/36 % supuestos a cuota supuesta 6,00
  supuesta): el delantero supuesto cierra supuesto
  **17,25 %** supuesto con Kelly supuesto **0,70 %**
  supuesto; sin gol supuesto 6,72 % supuesto. Con
  Poisson supuesto homogéneo supuesto coincidiría
  supuesto con el primer goleador supuesto (ola 57).
- **Patrocinio del fondo de medios / media backdrop**
  (`crossover/media_backdrop_sponsorship.py`, sección
  `#patrocinio-fondo-medios`). **Ilustrativo etiquetado**
  (fee supuesto $0,42 M supuestos, en-cuadro supuesto
  68 % supuesto, legibilidad supuesta 55 % supuesta,
  atención supuesta 50 % supuesta): visibilidad
  supuesta efectiva 37,4 % supuesto, CPM supuesto atento
  **$24,96** supuesto, justo bajo supuesto la referencia
  supuesta $25 supuesto. Distinto del peto supuesto
  (ola 57).
- **Derechos de datos de retail/merchandising**
  (`crossover/retail_merch_data_rights.py`, sección
  `#derechos-datos-retail`). **Ilustrativo etiquetado**
  (licencia supuesta $0,46 M supuestos, bruto supuesto
  inicial $0,40 M supuestos, crecimiento supuesto 12 %
  supuesto, plazo supuesto 5 años supuestos): PV
  supuesto de la participación supuesta **$0,38 M**
  supuestos, bajo supuesto la licencia supuesta; la
  participación supuesta de equilibrio es 24,4 %
  supuesta. Distinto de datos estacionamiento (ola 57).
- **Índice maestro** a **589 piezas, olas 1–68**
  (`docs/catalog.js`): finanzas ola 34 (CLI PCE services
  68,78 nondurable 20,40 durable 10,82; CLII fixed +2,10
  inventories +1,64; CLIII BLOK 1,254x 4,33 BKCH 0,457x
  -13,65; CLIV IJR 8,050x 9,57 VB 8,105x 9,60) y deporte
  ola 67 (260 entropy directness 6+ 5,347 vs <0 5,168;
  261 entry x height Q -1,94 to -3,92; 262 punt
  divisional pin -0,79 interaction +1,16 altitude
  absent; 263 entropy count x score interaction -0,188).
  Finanzas ola 35 y deporte ola 68 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (formato×temporada en la ruta de ensamble; Kelly último
  goleador, fondo de medios y datos retail en la 3; texto
  olas 3–58) y **glosario** a 335 términos.
- **Pulido ronda 55**: escaleras formato-temporada/fondo
  de medios con respiro y salidas Kelly último
  goleador/datos retail sin viuda; `tools/a11y_audit.py`
  ahora exige también la regla de escaleras
  formato-temporada/fondo-medios.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 59: formato×transición, Kelly portería a cero, zona mixta, datos lealtad e índice 597

- **Error del ensamble por formato × transición de
  superficie** (`crossover/ensemble_bestof_surface_transition.py`,
  sección `#formato-transicion`,
  `docs/data/ensemble_bestof_surface_transition.json`
  regenerable con `--export-bestof-surface-transition`).
  **Datos reales derivados**: misma muestra común ATP
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25,
  n=19.732), pesos congelados; best_of real × mes de
  transición declarado (abr/jun/jul/estable, mes de
  inicio). El formato manda: Bo5 test jun a césped
  **+8,62 pp** (n=219), jul mixto +6,34 pp, estable
  +4,94 pp; Bo5 abr a arcilla validación n=9, test n=0.
  Bo3 jul mixto colapsa de −1,76 pp a +0,17 pp.
- **Kelly portería a cero (clean sheet)**
  (`crossover/kelly_clean_sheet.py`, sección
  `#kelly-porteria-cero`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto; local
  supuesto a cero supuesto a cuota supuesta 3,30
  supuesta): portería supuesta local supuesta
  **31,66 %** supuesto con Kelly supuesto **1,95 %**
  supuesto; ambas supuestas 6,72 % supuesto, ninguna
  supuesta 53,83 % supuesto. Los Kelly supuestos no se
  suman supuestos (solape supuesto).
- **Patrocinio de la zona mixta / mixed zone**
  (`crossover/mixed_zone_sponsorship.py`, sección
  `#patrocinio-zona-mixta`). **Ilustrativo etiquetado**
  (fee supuesto $0,26 M supuestos, en-cuadro supuesto
  46 % supuesto, legibilidad supuesta 62 % supuesta,
  atención supuesta 58 % supuesta): visibilidad
  supuesta efectiva 28,5 % supuesto, CPM supuesto atento
  **$28,58** supuesto, sobre supuesta la referencia
  supuesta $25 supuesto. Distinto del fondo supuesto de
  medios supuesto (ola 58).
- **Derechos de datos del programa de lealtad**
  (`crossover/loyalty_program_data_rights.py`, sección
  `#derechos-datos-lealtad`). **Ilustrativo etiquetado**
  (licencia supuesta $0,52 M supuestos, bruto supuesto
  inicial $0,55 M supuestos, crecimiento supuesto 9 %
  supuesto, plazo supuesto 6 años supuestos): PV
  supuesto de la participación supuesta **$0,53 M**
  supuestos, justo sobre supuesta la licencia supuesta;
  la participación supuesta de equilibrio es 17,7 %
  supuesta. Distinto de datos retail (ola 58).
- **Índice maestro** a **597 piezas, olas 1–69**
  (`docs/catalog.js`): deporte ola 68 (264 entropy
  possession width 40-60 5,354 narrow 4,511; 265 entry
  x hand Q lefty -1,89 righty -3,59; 266 punt conference
  pin AFC-NFC +0,43 mapping declared; 267 entropy bases
  x count interaction -0,285). Finanzas ola 35 y deporte
  ola 69 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (formato×transición en la
  ruta de ensamble; Kelly portería a cero, zona mixta y
  datos lealtad en la 3; texto olas 3–59) y **glosario**
  a 341 términos.
- **Pulido ronda 56**: escaleras formato-transición/zona
  mixta con respiro y salidas Kelly portería a
  cero/datos lealtad sin viuda; `tools/a11y_audit.py`
  ahora exige también la regla de escaleras
  formato-transición/zona-mixta.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 60: superficie×entrada, Kelly ganar a cero, tour estadio, datos museo e índice 609

- **Error del ensamble por superficie × entrada**
  (`crossover/ensemble_surface_entry.py`, sección
  `#superficie-entrada`,
  `docs/data/ensemble_surface_entry.json` regenerable con
  `--export-surface-entry`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0,
  corte 2026-05-25, n=19.732), pesos congelados;
  superficie × entrada del favorito, campos reales, sin
  proxy. La prima Q vive en dura y arcilla: test
  **+8,14 pp** dura (n=192) y **+8,90 pp** arcilla
  (n=135); hierba Q +5,43 pp (n=36) y WC hierba voltea
  de +12,12 pp a −21,51 pp (n=22 en ambos).
- **Kelly ganar a cero (win to nil)**
  (`crossover/kelly_win_to_nil.py`, sección
  `#kelly-ganar-cero`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto; local
  supuesto a cero supuesto a cuota supuesta 4,30
  supuesta): ganar supuesto a cero supuesto local
  supuesto **24,94 %** supuesto con Kelly supuesto
  **2,20 %** supuesto; visitante supuesto Kelly
  supuesto 0 % supuesto. El 0-0 supuesto ya no paga
  supuesto, distinto de portería supuesta (ola 59).
- **Patrocinio del tour del estadio / stadium tour**
  (`crossover/stadium_tour_sponsorship.py`, sección
  `#patrocinio-tour-estadio`). **Ilustrativo etiquetado**
  (fee supuesto $0,08 M supuestos, en-cuadro supuesto
  35 % supuesto, legibilidad supuesta 74 % supuesta,
  atención supuesta 68 % supuesta): visibilidad
  supuesta efectiva 25,9 % supuesto, CPM supuesto atento
  **$30,28** supuesto, sobre supuesta la referencia
  supuesta $25 supuesto. Distinto de la zona supuesta
  mixta supuesta (ola 59).
- **Derechos de datos del museo / museum data**
  (`crossover/museum_data_rights.py`, sección
  `#derechos-datos-museo`). **Ilustrativo etiquetado**
  (licencia supuesta $0,40 M supuestos, bruto supuesto
  inicial $0,48 M supuestos, crecimiento supuesto 7 %
  supuesto, plazo supuesto 5 años supuestos): PV
  supuesto de la participación supuesta **$0,37 M**
  supuestos, bajo supuesta la licencia supuesta; la
  participación supuesta de equilibrio es 19,4 %
  supuesta. Distinto de datos lealtad (ola 59).
- **Índice maestro** a **609 piezas, olas 1–70**
  (`docs/catalog.js`): finanzas ola 35 (CLV PCE health
  17,13 housing 17,97; CLVI residential 3,55 % GDP
  nonres 15,01; CLVII FINX 1,578x 4,59 IPAY 1,984x
  6,97; CLVIII IJH 8,467x 9,81 VO 9,049x 10,13) y
  deporte ola 69 (268 entropy depth 80-100 5,335 <20
  4,379; 269 entry x rank Q101+ +0,52 WC +0,17 LL pays;
  270 punt week phase bombazo late-early final +0,60;
  271 entropy inning x bases interaction -0,069).
  Finanzas ola 36 y deporte ola 70 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (superficie×entrada en la ruta de ensamble; Kelly
  ganar a cero, tour estadio y datos museo en la 3;
  texto olas 3–60) y **glosario** a 347 términos.
- **Pulido ronda 57**: escaleras superficie-entrada/tour
  estadio con respiro y salidas Kelly ganar a cero/datos
  museo sin viuda; `tools/a11y_audit.py` ahora exige
  también la regla de escaleras
  superficie-entrada/tour-estadio.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 61: superficie×manos, Kelly empate, academia, datos juveniles e índice 617

- **Error del ensamble por superficie × manos**
  (`crossover/ensemble_surface_handedness.py`, sección
  `#superficie-manos`,
  `docs/data/ensemble_surface_handedness.json` regenerable con
  `--export-surface-handedness`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; superficie × cruce
  de manos favorito-rival, campos reales, sin proxy. El hueco
  L-L se muda: dura **−10,59 pp** en validación (n=65) y
  arcilla **−10,42 pp** en test (n=52); hierba R-R replica
  +3,91 a +4,74 pp.
- **Kelly empate (draw)**
  (`crossover/kelly_draw.py`, sección `#kelly-empate`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto; empate supuesto a cuota supuesta 4,10
  supuesta): empate supuesto **25,22 %** supuesto con Kelly
  supuesto **1,10 %** supuesto; con goles supuestos,
  18,50 % supuesto y 1,52 % supuesto. Distinto de la doble
  oportunidad supuesta (ola 51).
- **Patrocinio de la academia / academy sponsorship**
  (`crossover/academy_sponsorship.py`, sección
  `#patrocinio-academia`). **Ilustrativo etiquetado** (fee
  supuesto $0,05 M supuestos, en cuadro supuesto 38 %
  supuesto, legibilidad supuesta 58 % supuesta, atención
  supuesta 60 % supuesta): visibilidad supuesta efectiva
  22,0 % supuesto, CPM supuesto atento **$21,01** supuesto,
  bajo supuesta la referencia supuesta $25 supuesto.
  Distinto del tour supuesto del estadio supuesto (ola 60).
- **Derechos de datos juveniles / youth data**
  (`crossover/youth_data_rights.py`, sección
  `#derechos-datos-juveniles`). **Ilustrativo etiquetado**
  (licencia supuesta $0,20 M supuestos, bruto supuesto
  inicial $0,35 M supuestos, consentimiento supuesto
  declarado supuesto 72 % supuesto, crecimiento supuesto
  10 % supuesto, plazo supuesto 6 años supuestos): PV
  supuesto de la participación supuesta **$0,22 M**
  supuestos; el consentimiento supuesto de equilibrio es
  65,5 % supuesto. Distinto de datos museo (ola 60).
- **Índice maestro** a **617 piezas, olas 1–71**
  (`docs/catalog.js`): deporte ola 70 (272 entropy area
  1500-3000 5,299 <500 4,408; 273 entry x seed unseeded
  Q -1,08 WC -1,37 LL -2,76; 274 punt year trend landing
  bombazo -0,330/yr; 275 entropy weekday x inning
  interaction -0,021). Finanzas ola 36 (hecha, titulares la
  próxima ola) y deporte ola 71 siguen genéricas (en curso,
  sin inventar). **Ruta guiada** actualizada
  (superficie×manos en la ruta de ensamble; Kelly empate,
  academia y datos juveniles en la 3; texto olas 3–61) y
  **glosario** a 353 términos.
- **Pulido ronda 58**: escaleras superficie-manos/academia
  con respiro y salidas Kelly empate/datos juveniles sin
  viuda; `tools/a11y_audit.py` ahora exige también la regla
  de escaleras superficie-manos/academia.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 62: superficie×edad, Kelly descanso/final, fundación, datos comunitarios e índice 629

- **Error del ensamble por superficie × brecha de edad**
  (`crossover/ensemble_surface_age_gap.py`, sección
  `#superficie-edad`,
  `docs/data/ensemble_surface_age_gap.json` regenerable con
  `--export-surface-age-gap`). **Datos reales derivados**:
  misma muestra común ATP (Sackmann CC BY-NC-SA 4.0, corte
  2026-05-25, n=19.732), pesos congelados; superficie × brecha
  de edad firmada del favorito, campos reales, sin proxy. La
  edad firmada replica en dura/arcilla; hierba viejo voltea a
  **+8,42 pp** en test (n=242) contra arcilla viejo
  **−7,28 pp** en test.
- **Kelly descanso/final (half-time/full-time)**
  (`crossover/kelly_half_full.py`, sección
  `#kelly-descanso-final`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto, lambda
  supuesto rival supuesto 1,15 supuesto, fracción supuesta
  de primer tiempo supuesto 45 % supuesto; 1/1 supuesto a
  cuota supuesta 3,70 supuesta): 1/1 supuesto **28,20 %**
  supuesto con Kelly supuesto **1,60 %** supuesto; X/1
  supuesto, 15,79 % supuesto y 0,75 % supuesto. Distinto del
  empate supuesto (ola 61).
- **Patrocinio de la fundación / foundation sponsorship**
  (`crossover/foundation_sponsorship.py`, sección
  `#patrocinio-fundacion`). **Ilustrativo etiquetado** (fee
  supuesto $0,15 M supuestos, en cuadro supuesto 30 %
  supuesto, legibilidad supuesta 55 % supuesta, atención
  supuesta 68 % supuesta): visibilidad supuesta efectiva
  16,5 % supuesto, CPM supuesto atento **$29,71** supuesto,
  sobre supuesta la referencia supuesta $25 supuesto.
  Distinto de la academia supuesta (ola 61).
- **Derechos de datos comunitarios / community data**
  (`crossover/community_data_rights.py`, sección
  `#derechos-datos-comunitarios`). **Ilustrativo etiquetado**
  (licencia supuesta $0,28 M supuestos, bruto supuesto
  inicial $0,55 M supuestos, adhesión supuesta declarada
  supuesta 58 % supuesto, crecimiento supuesto 8 % supuesto,
  plazo supuesto 7 años supuestos): PV supuesto de la
  participación supuesta **$0,27 M** supuestos; la adhesión
  supuesta de equilibrio es 60,3 % supuesto. Distinto de
  datos juveniles (ola 61).
- **Índice maestro** a **629 piezas, olas 1–72**
  (`docs/catalog.js`): finanzas ola 36 (CLIX PCE food 7,03
  motor 3,58; CLX equipment 41,40% PNFI IP 38,94; CLXI KIE
  5,458x 8,63 IAK 4,578x 7,70; CLXII IVV 8,524x 14,17 VOO
  8,536x 14,18) y deporte ola 71 (276 entropy compactness
  <100 4,213 1000+ 5,421; 277 entry x opp rank LL vs Top10
  -6,73; 278 punt playoff pin -1,04 bombazo +1,11; 279
  entropy month x inning interaction +0,010). Finanzas ola
  37 y deporte ola 72 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (superficie×edad en
  la ruta de ensamble; Kelly descanso/final, fundación y
  datos comunitarios en la 3; texto olas 3–62) y
  **glosario** a 359 términos.
- **Pulido ronda 59**: escaleras superficie-edad/fundación
  con respiro y salidas Kelly descanso/final/datos
  comunitarios sin viuda; `tools/a11y_audit.py` ahora exige
  también la regla de escaleras superficie-edad/fundación.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 63: superficie×altura, Kelly ambas mitades, partido benéfico, datos voluntarios e índice 637

- **Error del ensamble por superficie × brecha de altura**
  (`crossover/ensemble_surface_height_gap.py`, sección
  `#superficie-altura`,
  `docs/data/ensemble_surface_height_gap.json` regenerable
  con `--export-surface-height-gap`). **Datos reales
  derivados**: misma muestra común ATP con altura plausible
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.695),
  pesos congelados; superficie × brecha de altura firmada
  del favorito, campos reales, sin proxy. La altura paga
  donde paga el saque: favorito 7+ cm más alto hierba
  **+7,84 pp** en test (n=358) y dura +2,00 pp, pero
  arcilla **−0,07 pp** en test.
- **Kelly ambas mitades (both halves)**
  (`crossover/kelly_both_halves.py`, sección
  `#kelly-ambas-mitades`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto, fracción
  supuesta de primer tiempo supuesto 45 % supuesto; equipo
  supuesto ambas supuestas a cuota supuesta 7,80
  supuesta): equipo supuesto ambas supuestas **13,35 %**
  supuesto con Kelly supuesto **0,61 %** supuesto; marca
  supuesto ambas supuestas, 28,81 % supuesto y 1,43 %
  supuesto. Distinto del descanso/final supuesto (ola 62).
- **Patrocinio del partido benéfico / charity match**
  (`crossover/charity_match_sponsorship.py`, sección
  `#patrocinio-partido-benefico`). **Ilustrativo
  etiquetado** (fee supuesto $0,22 M supuestos, en cuadro
  supuesto 38 % supuesto, legibilidad supuesta 62 %
  supuesta, atención supuesta 72 % supuesta): visibilidad
  supuesta efectiva 23,6 % supuesto, CPM supuesto atento
  **$21,62** supuesto, bajo supuesta la referencia
  supuesta $25 supuesto. Distinto de la fundación supuesta
  (ola 62).
- **Derechos de datos de voluntarios / volunteer data**
  (`crossover/volunteer_data_rights.py`, sección
  `#derechos-datos-voluntarios`). **Ilustrativo
  etiquetado** (licencia supuesta $0,18 M supuestos, bruto
  supuesto inicial $0,42 M supuestos, adhesión supuesta
  declarada supuesta 66 % supuesto, crecimiento supuesto
  7 % supuesto, plazo supuesto 6 años supuestos): PV
  supuesto de la participación supuesta **$0,18 M**
  supuestos; la adhesión supuesta de equilibrio es 64,7 %
  supuesto. Distinto de datos comunitarios (ola 62).
- **Índice maestro** a **637 piezas, olas 1–73**
  (`docs/catalog.js`): deporte ola 72 (280 entropy
  perimeter <120 4,500 peak 120-200 5,295; 281 entry x opp
  age vs33+ Q -4,12 WC -4,27 LL -4,31; 282 punt playoff
  round late-early medio +5,37 small; 283 entropy month x
  bases interaction 0,000). Finanzas ola 37 y deporte ola
  73 siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (superficie×altura en la ruta de
  ensamble; Kelly ambas mitades, partido benéfico y datos
  voluntarios en la 3; texto olas 3–63) y **glosario** a
  365 términos.
- **Pulido ronda 60**: escaleras superficie-altura/partido
  benéfico con respiro y salidas Kelly ambas
  mitades/datos voluntarios sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras superficie-altura/partido benéfico.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 64: superficie×ranking, Kelly alguna mitad, partido homenaje, datos personal e índice 649

- **Error del ensamble por superficie × brecha de ranking**
  (`crossover/ensemble_surface_rank_gap.py`, sección
  `#superficie-ranking`,
  `docs/data/ensemble_surface_rank_gap.json` regenerable
  con `--export-surface-rank-gap`). **Datos reales
  derivados**: misma muestra común ATP (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732), pesos
  congelados; superficie × brecha de ranking firmada
  del favorito, campos reales, sin proxy. La
  infraponderación del ranking vive en todas: favorito
  ranking 4x+ mejor hierba **+6,73 pp** en test
  (n=362), arcilla +5,18 pp y dura +2,85 pp.
- **Kelly ganar alguna mitad (win either half)**
  (`crossover/kelly_win_either_half.py`, sección
  `#kelly-alguna-mitad`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto, fracción
  supuesta de primer tiempo supuesto 45 % supuesto;
  equipo supuesto alguna supuesta a cuota supuesta 1,69
  supuesta): equipo supuesto alguna supuesta
  **59,79 %** supuesto con Kelly supuesto **1,52 %**
  supuesto; marca supuesto alguna supuesta, 78,78 %
  supuesto y 1,03 % supuesto. Distinto de ambas mitades
  supuestas (ola 63).
- **Patrocinio del partido homenaje / testimonial**
  (`crossover/testimonial_sponsorship.py`, sección
  `#patrocinio-partido-homenaje`). **Ilustrativo
  etiquetado** (fee supuesto $0,18 M supuestos, en cuadro
  supuesto 34 % supuesto, legibilidad supuesta 58 %
  supuesta, atención supuesta 76 % supuesta): visibilidad
  supuesta efectiva 19,7 % supuesto, CPM supuesto atento
  **$26,69** supuesto, sobre supuesta la referencia
  supuesta $25 supuesto. Distinto del partido benéfico
  supuesto (ola 63).
- **Derechos de datos del personal / staff data**
  (`crossover/staff_data_rights.py`, sección
  `#derechos-datos-personal`). **Ilustrativo etiquetado**
  (licencia supuesta $0,30 M supuestos, bruto supuesto
  inicial $0,75 M supuestos, adhesión supuesta declarada
  supuesta 60 % supuesto, crecimiento supuesto 8 %
  supuesto, plazo supuesto 7 años supuestos): PV
  supuesto de la participación supuesta **$0,30 M**
  supuestos; la adhesión supuesta de equilibrio es
  60,3 % supuesto. Distinto de datos voluntarios
  (ola 63).
- **Índice maestro** a **649 piezas, olas 1–74**
  (`docs/catalog.js`): finanzas ola 37 (CLXIII PCE
  recreation 3,86 transport 3,45; CLXIV structures
  manufacturing 17,16 commercial 33,00; CLXV KRE
  2,357x 4,29 IAT 1,986x 3,42; CLXVI SDY 6,242x 9,11
  DVY 5,507x 8,46) y deporte ola 73 (284 entropy shape
  peak 0,4-0,7 5,331; 285 entry x opp height Q -5,19
  to -2,14; 286 punt primetime landing +0,75 medio;
  287 entropy month x outs interaction -0,010).
  Finanzas ola 38 y deporte ola 74 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (superficie×ranking en la ruta de ensamble; Kelly
  alguna mitad, partido homenaje y datos personal en la
  3; texto olas 3–64) y **glosario** a 371 términos.
- **Pulido ronda 61**: escaleras
  superficie-ranking/partido homenaje con respiro y
  salidas Kelly alguna mitad/datos personal sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras superficie-ranking/partido-homenaje.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 65: superficie×siembra, Kelly marca alguna, partido leyendas, datos médicos e índice 657

- **Error del ensamble por superficie × siembra**
  (`crossover/ensemble_surface_seed_gap.py`, sección
  `#superficie-siembra`,
  `docs/data/ensemble_surface_seed_gap.json` regenerable
  con `--export-surface-seed-gap`). **Datos reales
  derivados**: misma muestra común ATP (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732), pesos
  congelados; superficie × categoría de siembra firmada
  del favorito, campos reales, sin proxy; la siembra no
  es componente del ensamble. La prima de siembra vive
  sobre todo en hierba: favorito sembrado contra rival
  sin semilla hierba **+3,74 pp** en test (n=563), dura
  +1,40 pp y arcilla +1,32 pp.
- **Kelly marcar en alguna mitad (score either half)**
  (`crossover/kelly_score_either_half.py`, sección
  `#kelly-marca-alguna-mitad`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto, fracción
  supuesta de primer tiempo supuesto 45 % supuesto;
  equipo supuesto marca supuesto alguna supuesta a cuota
  supuesta 1,273 supuesta): equipo supuesto marca
  supuesto alguna supuesta **78,78 %** supuesto con
  Kelly supuesto **1,03 %** supuesto; nadie supuesto
  marca supuesto alguna supuesta, 6,72 % supuesto y
  0,15 % supuesto. La fracción supuesta no mueve
  supuesta ninguna línea supuesta. Distinto de ganar
  alguna mitad supuesta (ola 64).
- **Patrocinio del partido de leyendas / legends match**
  (`crossover/legends_match_sponsorship.py`, sección
  `#patrocinio-partido-leyendas`). **Ilustrativo
  etiquetado** (fee supuesto $0,21 M supuestos, en cuadro
  supuesto 38 % supuesto, legibilidad supuesta 62 %
  supuesta, atención supuesta 74 % supuesta): visibilidad
  supuesta efectiva 23,6 % supuesto, CPM supuesto atento
  **$19,43** supuesto, bajo supuesta la referencia
  supuesta $25 supuesto. Distinto del partido homenaje
  supuesto (ola 64).
- **Derechos de datos médicos / medical data**
  (`crossover/medical_data_rights.py`, sección
  `#derechos-datos-medicos`). **Ilustrativo etiquetado**
  (licencia supuesta $0,42 M supuestos, bruto supuesto
  inicial $1,10 M supuestos, consentimiento supuesto
  declarado supuesto 45 % supuesto, crecimiento supuesto
  6 % supuesto, plazo supuesto 6 años supuestos): PV
  supuesto de la participación supuesta **$0,35 M**
  supuestos; el consentimiento supuesto de equilibrio es
  54,7 % supuesto. Nada dice supuesto que vender supuesto
  este dato supuesto sea supuesto lícito supuesto ni
  deseable supuesto. Distinto de datos personal
  (ola 64).
- **Índice maestro** a **657 piezas, olas 1–75**
  (`docs/catalog.js`): deporte ola 74 (288 entropy
  centroid mid central 5,230 attack lateral 2,8; 289
  entry x opp hand WC -5,09 vs lefty; 290 punt weekday
  Thu final -0,86 Mon +0,67; 291 entropy month x count
  interaction -0,057). Finanzas ola 38 y deporte ola 75
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (superficie×siembra en la ruta de
  ensamble; Kelly marca alguna, partido leyendas y datos
  médicos en la 3; texto olas 3–65) y **glosario** a 377
  términos.
- **Pulido ronda 62**: escaleras
  superficie-siembra/partido-leyendas con respiro y
  salidas Kelly marca alguna/datos médicos sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras superficie-siembra/partido-leyendas.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 66: superficie×cuadro, Kelly marca ambas, partido reencuentro, datos rendimiento e índice 669

- **Error del ensamble por superficie × tamaño de cuadro**
  (`crossover/ensemble_surface_draw_size.py`, sección
  `#superficie-cuadro`,
  `docs/data/ensemble_surface_draw_size.json` regenerable
  con `--export-surface-draw-size`). **Datos reales
  derivados**: misma muestra común ATP (Sackmann
  CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732), pesos
  congelados; superficie × tamaño de cuadro, campos
  reales, sin proxy; el tamaño de cuadro no es
  componente del ensamble. El cuadro grande infravalora
  al favorito sobre todo en hierba: **+7,47 pp** en test
  (n=444), dura +1,72 pp y arcilla +1,00 pp; el pico de
  arcilla en validación (+9,29 pp) no replica. Celdas
  vacías declaradas: hierba cuadro mediano no existe en
  la muestra y hierba resto no tiene test.
- **Kelly marcar en ambas mitades (score both halves)**
  (`crossover/kelly_score_both_halves.py`, sección
  `#kelly-marca-ambas-mitades`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto, fracción
  supuesta de primer tiempo supuesto 45 % supuesto;
  equipo supuesto marca supuesto ambas supuestas a cuota
  supuesta 3,60 supuesta): equipo supuesto marca
  supuesto ambas supuestas **28,81 %** supuesto con
  Kelly supuesto **1,43 %** supuesto; alguno supuesto
  marca supuesto ambas supuestas, 42,29 % supuesto y
  1,65 % supuesto. La fracción supuesta sí mueve
  supuesta la línea supuesta: máxima supuesta al 50 %
  supuesto y simétrica supuesta. Distinto de marcar
  alguna mitad supuesta (ola 65).
- **Patrocinio del partido reencuentro / reunion match**
  (`crossover/reunion_match_sponsorship.py`, sección
  `#patrocinio-partido-reencuentro`). **Ilustrativo
  etiquetado** (fee supuesto $0,16 M supuestos, en cuadro
  supuesto 36 % supuesto, legibilidad supuesta 60 %
  supuesta, atención supuesta 72 % supuesta): visibilidad
  supuesta efectiva 21,6 % supuesto, CPM supuesto atento
  **$21,43** supuesto, bajo supuesta la referencia
  supuesta $25 supuesto. Distinto del partido de
  leyendas supuesto (ola 65).
- **Derechos de datos del personal de rendimiento /
  performance staff data**
  (`crossover/performance_staff_data_rights.py`, sección
  `#derechos-datos-personal-rendimiento`). **Ilustrativo
  etiquetado** (licencia supuesta $0,34 M supuestos,
  bruto supuesto inicial $0,85 M supuestos, adhesión
  supuesta declarada supuesta 55 % supuesto, crecimiento
  supuesto 7 % supuesto, plazo supuesto 7 años
  supuestos): PV supuesto de la participación supuesta
  **$0,41 M** supuestos; la adhesión supuesta de
  equilibrio es 45,5 % supuesto. Distinto de datos
  médicos (ola 65) y de rendimiento del atleta (ola 50).
- **Índice maestro** a **669 piezas, olas 1–76**
  (`docs/catalog.js`): finanzas ola 38 (CLXVII PCE food
  services 7,11 home 7,03; CLXVIII IP software 43,24
  R&D 50,54; CLXIX IAI 5,140x 8,31 KCE 4,048x 7,06;
  CLXX HDV 4,164x 10,66 SPHD 3,644x 9,62) y deporte
  ola 75 (292 entropy end zone attack central 5,205;
  293 entry x opp seed WC -1,73 vs 1-4; 294 punt rest
  short final -0,75; 295 entropy weekday x bases
  interaction -0,010). Finanzas ola 39 y deporte ola 76
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (superficie×cuadro en la ruta de
  ensamble; Kelly marca ambas, partido reencuentro y
  datos rendimiento en la 3; texto olas 3–66) y
  **glosario** a 383 términos.
- **Pulido ronda 63**: escaleras
  superficie-cuadro/partido-reencuentro con respiro y
  salidas Kelly marca ambas/datos rendimiento sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras superficie-cuadro/partido-reencuentro.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 67: superficie×indoor, Kelly gol ambas, partido despedida, datos cuerpo técnico e índice 677

- **Error del ensamble por superficie × indoor proxy**
  (`crossover/ensemble_surface_indoor_proxy.py`, sección
  `#superficie-indoor`,
  `docs/data/ensemble_surface_indoor_proxy.json`
  regenerable con `--export-surface-indoor-proxy`).
  **Datos reales derivados**: misma muestra común ATP
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732),
  pesos congelados; superficie real e indoor proxy
  declarado por nombre de torneo (lista INDOOR_NAMES de
  la ola 46, resto proxy outdoor/no clasificado); indoor
  no es componente del ensamble. La prima indoor proxy
  vive dentro de dura: **+1,68 pp** en test (n=1.531)
  contra dura resto +0,46 pp (validación +2,77 contra
  +0,72 pp). Cruce casi degenerado declarado: hierba
  indoor proxy no existe y arcilla indoor proxy solo
  tiene n=15 en validación, sin test.
- **Kelly gol en ambas mitades (goal both halves)**
  (`crossover/kelly_goal_both_halves.py`, sección
  `#kelly-gol-ambas-mitades`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto, fracción
  supuesta de primer tiempo supuesto 45 % supuesto; gol
  supuesto en ambas supuestas a cuota supuesta 1,86
  supuesta): gol supuesto en ambas supuestas
  **54,40 %** supuesto con Kelly supuesto **1,38 %**
  supuesto; gol supuesto en alguna supuesta, 93,28 %
  supuesto y 1,22 % supuesto. Gol supuesto en ambas
  supuestas es máxima supuesta al 50 % supuesto y gol
  supuesto en alguna supuesta no se mueve supuesto con
  la fracción supuesta. Distinto de marcar un equipo
  supuesto en ambas supuestas (ola 66).
- **Patrocinio del partido despedida / farewell match**
  (`crossover/farewell_match_sponsorship.py`, sección
  `#patrocinio-partido-despedida`). **Ilustrativo
  etiquetado** (fee supuesto $0,19 M supuestos, en cuadro
  supuesto 38 % supuesto, legibilidad supuesta 64 %
  supuesta, atención supuesta 76 % supuesta): visibilidad
  supuesta efectiva 24,3 % supuesto, CPM supuesto atento
  **$18,69** supuesto, bajo supuesta la referencia
  supuesta $25 supuesto. Distinto del partido reencuentro
  supuesto (ola 66).
- **Derechos de datos del cuerpo técnico / coaching data**
  (`crossover/coaching_data_rights.py`, sección
  `#derechos-datos-cuerpo-tecnico`). **Ilustrativo
  etiquetado** (licencia supuesta $0,38 M supuestos,
  bruto supuesto inicial $0,92 M supuestos, adhesión
  supuesta declarada supuesta 50 % supuesto, crecimiento
  supuesto 8 % supuesto, plazo supuesto 7 años
  supuestos): PV supuesto de la participación supuesta
  **$0,44 M** supuestos; la adhesión supuesta de
  equilibrio es 42,8 % supuesto. Distinto de datos del
  personal de rendimiento (ola 66).
- **Índice maestro** a **677 piezas, olas 1–77**
  (`docs/catalog.js`): deporte ola 76 (296 entropy
  transition def->attack 5,328 attack->attack 4,618; 297
  entry x opp entry WC -5,73 vs Q; 298 punt rest diff pin
  +3,35 disadvantage; 299 entropy weekday x outs
  interaction +0,018). Finanzas ola 39 y deporte ola 77
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (superficie×indoor en la ruta de
  ensamble; Kelly gol ambas, partido despedida y datos
  cuerpo técnico en la 3; texto olas 3–67) y **glosario**
  a 389 términos.
- **Pulido ronda 64**: escaleras
  superficie-indoor/partido-despedida con respiro y
  salidas Kelly gol ambas/datos cuerpo técnico sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras superficie-indoor/partido-despedida.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 68: superficie×mes, Kelly sin gol ambas, partido aniversario, datos analítica e índice 689

- **Error del ensamble por superficie × mes**
  (`crossover/ensemble_surface_month.py`, sección
  `#superficie-mes`). **Real** (misma muestra común ATP,
  Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732),
  pesos congelados; superficie real y mes de inicio del
  torneo declarado (tourney_date, no el día de cada
  partido); el mes no es componente del ensamble.
  Hierba replica en su ventana: jun +2,93/+3,13 pp y jul
  +2,69/**+6,68 pp** en test (n=283, Brier 0,194054).
  Arcilla may replica (+4,43/+2,03 pp) y arcilla feb
  voltea (+3,79 a −3,80 pp); dura feb salta en test
  (+4,50 pp) y dura sep voltea a −3,21 pp. Celdas fuera
  de temporada chicas o vacías, declaradas.
- **Kelly sin gol en ambas mitades (no goal both
  halves)** (`crossover/kelly_no_goal_both_halves.py`,
  sección `#kelly-sin-gol-ambas-mitades`). **Simulación
  etiquetada** (lambda supuesto de equipo supuesto 1,55
  supuesto, lambda supuesto rival supuesto 1,15
  supuesto, fracción supuesta de primer tiempo supuesto
  45 % supuesto; sin gol supuesto en ambas supuestas a
  cuota supuesta 2,25 supuesta): sin gol supuesto en
  ambas supuestas -el NO supuesto, basta una mitad
  supuesta sin gol supuesto- **45,60 %** supuesto con
  Kelly supuesto **2,08 %** supuesto; gol supuesto en
  ambas supuestas, 54,40 % supuesto y 1,38 % supuesto.
  El NO supuesto es mínimo supuesto al 50 % supuesto,
  espejo supuesto del SÍ supuesto (ola 67).
- **Patrocinio del partido aniversario / anniversary
  match** (`crossover/anniversary_match_sponsorship.py`,
  sección `#patrocinio-partido-aniversario`).
  **Ilustrativo etiquetado** (fee supuesto $0,17 M
  supuestos, en cuadro supuesto 35 % supuesto,
  legibilidad supuesta 60 % supuesta, atención supuesta
  72 % supuesta): visibilidad supuesta efectiva 21,0 %
  supuesto, CPM supuesto atento **$23,42** supuesto,
  bajo supuesta la referencia supuesta $25 supuesto.
  Distinto del partido despedida supuesto (ola 67).
- **Derechos de datos del personal de analítica /
  analytics staff data**
  (`crossover/analytics_staff_data_rights.py`, sección
  `#derechos-datos-analitica`). **Ilustrativo
  etiquetado** (licencia supuesta $0,36 M supuestos,
  bruto supuesto inicial $0,98 M supuestos, adhesión
  supuesta declarada supuesta 48 % supuesto, crecimiento
  supuesto 9 % supuesto, plazo supuesto 7 años
  supuestos): PV supuesto de la participación supuesta
  **$0,44 M** supuestos; la adhesión supuesta de
  equilibrio es 39,5 % supuesto. Distinto de datos del
  cuerpo técnico (ola 67).
- **Índice maestro** a **689 piezas, olas 1–78**
  (`docs/catalog.js`): finanzas ola 39 (CLXXI health
  hospitals 45,17 physicians 23,51; CLXXII equipment
  info 45,75 industrial 19,63 transport 17,26; CLXXIII
  REM 1,400x 2,23 MORT 1,394x 2,20; CLXXIV COWZ 3,183x
  13,08 CALF 2,521x 10,32) y deporte ola 77 (300 entropy
  channel central-central 5,311; 301 surface x opp entry
  WC clay +4,95 grass +0,67; 302 punt start window
  morning pin -5,94 small; 303 entropy weekday x count
  interaction -0,007). Finanzas ola 40 y deporte ola 78
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (superficie×mes en la ruta de
  ensamble; Kelly sin gol ambas, partido aniversario y
  datos analítica en la 3; texto olas 3–68) y **glosario**
  a 395 términos.
- **Pulido ronda 65**: escaleras
  superficie-mes/partido-aniversario con respiro y
  salidas Kelly sin gol ambas/datos analítica sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras superficie-mes/partido-aniversario.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 69: superficie×transición, Kelly gol alguna, partido centenario, datos scouting

- **Error del ensamble por superficie × transición**
  (`crossover/ensemble_surface_x_transition.py`, sección
  `#superficie-transicion`). **Real**, misma muestra
  común ATP (Sackmann CC BY-NC-SA, corte 2026-05-25,
  n=19.732, pesos congelados): superficie real × proxy
  declarado de transición (mes de inicio en
  abril/junio/julio, ola 48). Solo hierba replica:
  hierba transición +2,89/**+4,03 pp** en test
  (n=1.113, Brier 0,208834); arcilla transición voltea
  (−2,50 a +0,17 pp), dura transición se apaga (+2,85 a
  +0,29 pp) y hierba estable es degenerada (n=3 en
  validación, vacía en test, declarada).
- **Kelly gol en alguna mitad (goal either half)**
  (`crossover/kelly_goal_either_half.py`, sección
  `#kelly-gol-alguna-mitad`). **Simulación etiquetada**
  (lambda supuesto de equipo supuesto 1,55 supuesto,
  lambda supuesto rival supuesto 1,15 supuesto,
  fracción supuesta de primer tiempo supuesto 45 %
  supuesto; gol supuesto en alguna supuesta a cuota
  supuesta 1,073 supuesta): gol supuesto en alguna
  supuesta -complemento supuesto del 0-0 supuesto-
  **93,28 %** supuesto con Kelly supuesto **1,22 %**
  supuesto, invariante supuesto a la fracción supuesta;
  gol supuesto en ambas supuestas, 54,40 % supuesto y
  1,38 % supuesto (ola 67).
- **Patrocinio del partido centenario / centenary
  match** (`crossover/centenary_match_sponsorship.py`,
  sección `#patrocinio-partido-centenario`).
  **Ilustrativo etiquetado** (fee supuesto $0,21 M
  supuestos, en cuadro supuesto 40 % supuesto,
  legibilidad supuesta 66 % supuesta, atención supuesta
  78 % supuesta): visibilidad supuesta efectiva 26,4 %
  supuesto, CPM supuesto atento **$16,45** supuesto,
  bajo supuesta la referencia supuesta $25 supuesto.
  Distinto del partido aniversario supuesto (ola 68).
- **Derechos de datos del personal de scouting /
  scouting staff data**
  (`crossover/scouting_staff_data_rights.py`, sección
  `#derechos-datos-scouting-personal`). **Ilustrativo
  etiquetado** (licencia supuesta $0,34 M supuestos,
  bruto supuesto inicial $1,05 M supuestos, adhesión
  supuesta declarada supuesta 46 % supuesto, crecimiento
  supuesto 10 % supuesto, plazo supuesto 7 años
  supuestos): PV supuesto de la participación supuesta
  **$0,46 M** supuestos; la adhesión supuesta de
  equilibrio es 33,9 % supuesto. Distinto del feed para
  scouting (ola 49) y de datos analítica (ola 68).
- **Índice maestro** a **697 piezas, olas 1–79**
  (`docs/catalog.js`): deporte ola 78 (304 entropy
  switches 0: 5,141 1: 5,339; 305 level x opp entry Q
  Slam +3,33; 306 punt away-home bombazo +0,99; 307
  entropy weekday x score interaction -0,017). Finanzas
  ola 40 y deporte ola 79 siguen genéricas (en curso,
  sin inventar). **Ruta guiada** actualizada
  (superficie×transición en la ruta de ensamble; Kelly
  gol alguna, partido centenario y datos scouting en
  la 3; texto olas 3–69) y **glosario** a 401 términos.
- **Pulido ronda 66**: escaleras
  superficie-transición/partido-centenario con respiro y
  salidas Kelly gol alguna/datos scouting sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras superficie-transición/partido-centenario.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 70: superficie×entrada rival, Kelly sin gol ninguna, partido exalumnos, datos equipamiento

- **Error del ensamble por superficie × entrada del rival**
  (`crossover/ensemble_surface_opponent_entry.py`, sección
  `#superficie-entrada-rival`). **Real**, misma muestra
  común ATP (Sackmann CC BY-NC-SA, corte 2026-05-25,
  n=19.732, pesos congelados): superficie y entrada del
  rival (no favorito, directo/Q/WC/LL) reales, sin proxy;
  distinto de la entrada del favorito (ola 60). Contra
  rival Q el favorito rinde bajo lo declarado en dura
  (−1,65 a **−3,66 pp** en test, n=881, Brier 0,218412)
  y arcilla (−3,26 a **−3,12 pp**, n=499, Brier
  0,227192), replicando en ambos periodos; en hierba
  rival Q es positivo chico y hierba rival LL voltea
  con celdas chicas (n=24 a n=44, declaradas; ninguna
  celda vacía).
- **Kelly sin gol en ninguna mitad (no goal either half)**
  (`crossover/kelly_no_goal_either_half.py`, sección
  `#kelly-sin-gol-ninguna-mitad`). **Simulación
  etiquetada** (lambda supuesto de equipo supuesto 1,55
  supuesto, lambda supuesto rival supuesto 1,15
  supuesto, fracción supuesta de primer tiempo supuesto
  45 % supuesto; sin gol supuesto en ninguna supuesta a
  cuota supuesta 15,4 supuesta): sin gol supuesto en
  ninguna supuesta -el 0-0 supuesto- **6,72 %**
  supuesto con Kelly supuesto **0,24 %** supuesto,
  invariante supuesto a la fracción supuesta; gol
  supuesto en alguna supuesta, 93,28 % supuesto y
  1,22 % supuesto (ola 69).
- **Patrocinio del partido de exalumnos / alumni match**
  (`crossover/alumni_match_sponsorship.py`, sección
  `#patrocinio-partido-exalumnos`). **Ilustrativo
  etiquetado** (fee supuesto $0,13 M supuestos, en
  cuadro supuesto 33 % supuesto, legibilidad supuesta
  58 % supuesta, atención supuesta 64 % supuesta):
  visibilidad supuesta efectiva 19,1 % supuesto, CPM
  supuesto atento **$31,21** supuesto, sobre supuesta
  la referencia supuesta $25 supuesto. Distinto del
  partido centenario supuesto (ola 69) y del
  reencuentro supuesto (ola 66).
- **Derechos de datos del personal de equipamiento /
  equipment staff data**
  (`crossover/equipment_staff_data_rights.py`, sección
  `#derechos-datos-equipamiento`). **Ilustrativo
  etiquetado** (licencia supuesta $0,22 M supuestos,
  bruto supuesto inicial $0,72 M supuestos, adhesión
  supuesta declarada supuesta 52 % supuesto, crecimiento
  supuesto 7 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,25 M** supuestos; la adhesión supuesta de
  equilibrio es 46,1 % supuesto. Distinto de datos
  scouting (ola 69) y de datos del personal (ola 64).
- **Índice maestro** a **709 piezas, olas 1–80**
  (`docs/catalog.js`): finanzas ola 40 (CLXXV PCE
  housing owner 66,12 tenant 20,23 utilities 12,79;
  CLXXVI structures energy 20,01 mining 11,89; CLXXVII
  WOOD 1,881x CUT 2,184x; CLXXVIII SYLD 3,454x FYLD
  2,583x) y deporte ola 79 (308 switch rate >20% 5,447;
  309 round x opp entry Q +2,81->+1,34; 310 neutral pin
  -7,45 small; 311 month x score interaction +0,045).
  Finanzas ola 41 y deporte ola 80 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (superficie×entrada rival en la ruta de ensamble;
  Kelly sin gol ninguna, partido exalumnos y datos
  equipamiento en la 3; texto olas 3–70) y **glosario**
  a 407 términos.
- **Pulido ronda 67**: escaleras
  superficie-rival/partido-exalumnos con respiro y
  salidas Kelly sin-gol-ninguna/datos-equipamiento sin
  viuda; `tools/a11y_audit.py` ahora exige también la
  regla de escaleras superficie-rival/partido-exalumnos.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 71: transición×entrada rival, Kelly exactamente una, partido veteranos, datos cancha

- **Error del ensamble por transición × entrada del rival**
  (`crossover/ensemble_transition_opponent_entry.py`,
  sección `#transicion-entrada-rival`). **Real**, misma
  muestra común ATP (Sackmann CC BY-NC-SA, corte
  2026-05-25, n=19.732, pesos congelados): transición =
  proxy declarado de mes de inicio en abril/junio/julio
  (ola 48) × entrada real del rival (directo/Q/WC/LL);
  distinto de superficie × entrada del rival (ola 70).
  Contra rival Q el favorito rinde bajo lo declarado en
  las cuatro celdas, pero la brecha vive en estable
  (−1,82 a **−4,15 pp** en test, n=1.088, Brier
  0,221075) y se apaga en transición (−1,91 a −0,18 pp,
  n=441); rival WC parte el signo por transición en
  ambos periodos (transición +7,96 pp test contra
  estable −1,31 pp; ninguna celda vacía).
- **Kelly gol en exactamente una mitad (goal in exactly
  one half)** (`crossover/kelly_goal_exactly_one_half.py`,
  sección `#kelly-gol-exactamente-una-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival
  supuesto 1,15 supuesto, fracción supuesta de primer
  tiempo supuesto 45 % supuesto; exactamente una
  supuesta a cuota supuesta 2,60 supuesta): exactamente
  una supuesta -el XOR supuesto- **38,88 %** supuesto
  con Kelly supuesto **0,68 %** supuesto, mínima
  supuesta al 50 % supuesto de fracción supuesta, al
  revés supuesto de gol supuesto en ambas supuestas
  (54,40 % supuesto, 1,38 % supuesto, ola 67).
- **Patrocinio del partido de veteranos / veterans
  match** (`crossover/veterans_match_sponsorship.py`,
  sección `#patrocinio-partido-veteranos`).
  **Ilustrativo etiquetado** (fee supuesto $0,11 M
  supuestos, en cuadro supuesto 31 % supuesto,
  legibilidad supuesta 55 % supuesta, atención supuesta
  62 % supuesta): visibilidad supuesta efectiva 17,1 %
  supuesto, CPM supuesto atento **$35,88** supuesto,
  sobre supuesta la referencia supuesta $25 supuesto.
  Distinto del partido de exalumnos supuesto (ola 70) y
  del de leyendas supuestas (ola 65).
- **Derechos de datos del personal de cancha / grounds
  staff data** (`crossover/grounds_staff_data_rights.py`,
  sección `#derechos-datos-cancha`). **Ilustrativo
  etiquetado** (licencia supuesta $0,19 M supuestos,
  bruto supuesto inicial $0,64 M supuestos, adhesión
  supuesta declarada supuesta 54 % supuesto, crecimiento
  supuesto 6 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,21 M** supuestos; la adhesión supuesta de
  equilibrio es 49,7 % supuesto. Distinto de datos
  equipamiento (ola 70) y de datos del personal (ola
  64).
- **Índice maestro** a **721 piezas, olas 1–81**
  (`docs/catalog.js`): finanzas ola 41 (CLXXIX PCE
  transport vehicle 56,72 public 43,28; CLXXX IP
  originals 6,22 minimum; CLXXXI PHO 4,192x FIW 6,509x;
  CLXXXII QMOM 2,960x SPMO 5,539x) y deporte ola 80
  (312 backward share peak (0,25%] 5,245; 313 draw x opp
  entry Q +1,62->+2,91; 314 international pin -7,45; 315
  inning x count interaction -0,097). Finanzas ola 42 y
  deporte ola 81 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada
  (transición×entrada rival en la ruta de ensamble;
  Kelly exactamente una, partido veteranos y datos
  cancha en la 3; texto olas 3–71) y **glosario** a 413
  términos.
- **Pulido ronda 68**: escaleras
  transición-rival/partido-veteranos con respiro y
  salidas Kelly exactamente-una/datos-cancha sin viuda;
  `tools/a11y_audit.py` ahora exige también la regla de
  escaleras transición-rival/partido-veteranos.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 72: nivel×entrada rival, Kelly equipo ninguna, partido memorial, datos seguridad y hub visual

- **Error del ensamble por nivel × entrada del rival**
  (`crossover/ensemble_level_opponent_entry.py`,
  sección `#nivel-entrada-rival`). **Real**, misma
  muestra común ATP (Sackmann CC BY-NC-SA, corte
  2026-05-25, n=19.732, pesos congelados): nivel real
  (Grand Slam/Masters 1000/ATP 250/500/Otros) × entrada
  real del rival (directo/Q/WC/LL), sin proxy; distinto
  de transición × entrada del rival (ola 71). Contra
  rival Q el favorito rinde bajo lo declarado en test
  en los tres niveles grandes, y la brecha vive en
  Masters (**−6,29 pp** en test, n=474, Brier
  0,229660, desde −3,10 pp en validación); Grand Slam
  rival Q voltea de +3,40 a −1,52 pp y rival directo en
  Grand Slam replica +6,08 → +6,58 pp. Otros rival
  Q/WC/LL vacías en ambos periodos, declarado. La
  sección abre con el dato grande y una frase llana, la
  metodología va tras divulgación progresiva y la
  gráfica real tiene crosshair con tooltip, toggle
  test/validación y descarga CSV/PNG.
- **Kelly equipo sin gol en ninguna mitad (team goal in
  neither half)** (`crossover/kelly_goal_neither_half.py`,
  sección `#kelly-equipo-sin-gol-ninguna-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival
  supuesto 1,15 supuesto, fracción supuesta de primer
  tiempo supuesto 45 % supuesto; equipo supuesto sin
  gol supuesto en ninguna supuesta a cuota supuesta
  4,85 supuesta): equipo supuesto sin gol supuesto en
  ninguna supuesta **21,22 %** supuesto con Kelly
  supuesto **0,76 %** supuesto, distinto del 0-0
  supuesto de la ola 70 (6,72 % supuesto, 0,24 %
  supuesto); el producto supuesto de ambos equipos
  supuestos en blanco supuesto es exactamente el 0-0
  supuesto.
- **Patrocinio del partido memorial / memorial match**
  (`crossover/memorial_match_sponsorship.py`, sección
  `#patrocinio-partido-memorial`). **Ilustrativo
  etiquetado** (fee supuesto $0,09 M supuestos, en
  cuadro supuesto 28 % supuesto, legibilidad supuesta
  52 % supuesta, atención supuesta 66 % supuesta):
  visibilidad supuesta efectiva 14,6 % supuesto, CPM
  supuesto atento **$39,02** supuesto, sobre supuesta
  la referencia supuesta $25 supuesto; el valor
  supuesto conmemorativo supuesto no entra en el CPM
  supuesto. Distinto del partido de veteranos supuesto
  (ola 71).
- **Derechos de datos del personal de seguridad /
  security staff data**
  (`crossover/security_staff_data_rights.py`, sección
  `#derechos-datos-seguridad`). **Ilustrativo
  etiquetado** (licencia supuesta $0,17 M supuestos,
  bruto supuesto inicial $0,58 M supuestos, adhesión
  supuesta declarada supuesta 58 % supuesto,
  crecimiento supuesto 5 % supuesto, plazo supuesto 6
  años supuestos): PV supuesto de la participación
  supuesta **$0,18 M** supuestos; la adhesión supuesta
  de equilibrio es 54,7 % supuesto. Distinto de datos
  cancha (ola 71).
- **Índice maestro** a **733 piezas, olas 1–82**
  (`docs/catalog.js`): finanzas ola 42 (CLXXXIII PCE
  recreation goods 47,08 services 52,92; CLXXXIV office
  79,24 lodging 20,76; CLXXXV PBW 0,341x QCLN 2,295x;
  CLXXXVI GSLC 4,180x LRGF 3,859x) y deporte ola 81
  (316 forward peak [65,80) 5,256; 317 season x opp
  entry Q +1,81->+3,01; 318 international morning pin
  -6,67; 319 inning x outs 2-0 +0,059 early). Finanzas
  ola 43 y deporte ola 82 siguen genéricas (en curso,
  sin inventar). **Ruta guiada** actualizada
  (nivel×entrada rival en la ruta de ensamble; Kelly
  equipo ninguna, partido memorial y datos seguridad
  en la 3; texto olas 3–72) y **glosario** a 419
  términos.
- **Hub visual mayor** (`docs/hub.js`, pulido ronda
  69): hero animado con la tabla real nivel×rival
  (play/pausa), contadores con count-up (733 piezas,
  82 olas, 419 términos, 19.732 partidos), ticker de
  titulares reales con pausa, barra hub pegajosa con
  los tres sitios y progreso de lectura, tema
  claro/oscuro persistente (AA en ambos), catálogo con
  orden, tarjetas/lista y mini-sparklines de los
  números reales de cada titular, atajos `/` y `t`,
  OG/favicon y pie con los tres sitios. Todo con
  `prefers-reduced-motion`, teclado y móvil en cuenta;
  sin gradientes morados ni plantilla genérica: papel,
  tinta, cobalto y rojo, como siempre.
- **Lectura visual y copy humanizado** (skill
  humanizer): las secciones nuevas abren con el número
  grande y una frase llana, con diagrama o embudo antes
  que párrafos; la metodología va tras «Cómo se
  calculó». Hero, ruta guiada e intros reescritos en
  voz directa, dato concreto primero, sin cambiar
  cifras, fechas, fuentes ni disclaimers.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 73: ronda×entrada rival, Kelly ambos mitad, gala benéfica, datos catering y pulido 70

- **Error del ensamble por ronda × entrada del rival**
  (`crossover/ensemble_round_opponent_entry.py`,
  sección `#ronda-entrada-rival`). **Real**, misma
  muestra común ATP (Sackmann CC BY-NC-SA, corte
  2026-05-25, n=19.732, pesos congelados): ronda real
  agrupada (temprana/media/tardía/resto) × entrada real
  del rival (directo/Q/WC/LL), sin proxy; distinto de
  nivel × entrada del rival (ola 72). Contra rival Q el
  favorito rinde bajo lo declarado en test temprano y en
  el tramo medio, y la brecha vive temprano
  (**−5,73 pp** en test, n=537, Brier 0,223474, desde
  −0,49 pp en validación); media rival Q −1,73 → −1,87 pp
  y tardía rival Q voltea de −5,86 a +0,50 pp (n=138,
  celda chica). Resto rival Q/WC/LL vacías en ambos
  periodos, declarado. La sección abre con el dato
  grande, la metodología va tras «Cómo se calculó» y la
  gráfica real tiene crosshair, toggle test/validación y
  descarga CSV/PNG.
- **Kelly ambos marcan en una mitad (both teams score
  in a half)** (`crossover/kelly_both_score_half.py`,
  sección `#kelly-ambos-marcan-mitad`). **Simulación
  etiquetada** (lambda supuesto de equipo supuesto 1,55
  supuesto, lambda supuesto rival supuesto 1,15
  supuesto, fracción supuesta de primer tiempo supuesto
  45 % supuesto; misma mitad supuesta a cuota supuesta
  2,45 supuesta): ambos supuesto en una misma mitad
  supuesta **41,72 %** supuesto con Kelly supuesto
  **1,53 %** supuesto, distinto del BTTS supuesto de la
  ola 54; cada mitad supuesta baja a 5,46 % supuesto.
- **Patrocinio de la gala benéfica / charity gala
  match** (`crossover/charity_gala_sponsorship.py`,
  sección `#patrocinio-gala-benefica`). **Ilustrativo
  etiquetado** (fee supuesto $0,14 M supuestos, en
  cuadro supuesto 34 % supuesto, legibilidad supuesta
  58 % supuesta, atención supuesta 71 % supuesta):
  visibilidad supuesta efectiva 19,7 % supuesto, CPM
  supuesto atento **$33,33** supuesto, sobre supuesta
  la referencia supuesta $25 supuesto; el valor
  supuesto filantrópico supuesto no entra en el CPM
  supuesto. Distinto del partido benéfico supuesto
  (ola 63).
- **Derechos de datos del personal de catering /
  catering staff data**
  (`crossover/catering_staff_data_rights.py`, sección
  `#derechos-datos-catering`). **Ilustrativo
  etiquetado** (licencia supuesta $0,15 M supuestos,
  bruto supuesto inicial $0,52 M supuestos, adhesión
  supuesta declarada supuesta 52 % supuesto,
  crecimiento supuesto 4 % supuesto, plazo supuesto 6
  años supuestos): PV supuesto de la participación
  supuesta **$0,13 M** supuestos, bajo supuesta la
  licencia supuesta, aquí la adhesión supuesta sí
  voltea supuesto la cuenta supuesta; la de equilibrio
  es 60,6 % supuesto. Distinto de datos seguridad
  (ola 72).
- **Índice maestro** a **745 piezas, olas 1–83**
  (`docs/catalog.js`): finanzas ola 43 (CLXXXVII
  insurance 32,88 imputed 34,93; CLXXXVIII health 70,94
  education 29,06; CLXXXIX KWEB 1,051x CQQQ 1,434x;
  CLXXXX MOAT 4,260x MOTI 1,768x) y deporte ola 82
  (320 lateral peak 5,231; 321 age x opp entry WC
  +4,22->+2,76; 322 international year slope +0,003;
  323 exact inning bases RISP +0,192 1st). Finanzas
  ola 44 y deporte ola 83 siguen genéricas (en curso,
  sin inventar). **Ruta guiada** actualizada
  (ronda×entrada rival en la ruta de ensamble; Kelly
  ambos mitad, gala benéfica y datos catering en la 3;
  texto olas 3–73) y **glosario** a 425 términos.
- **Pulido ronda 70 + hub**: el hero animado pasa a la
  tabla real ronda×rival, con el valor escrito en las
  barras extremas y marca «vacía» en las celdas sin
  partidos; contadores a 745 piezas, 83 olas y 425
  términos; ticker con los titulares reales nuevos;
  cifras tabulares en el dato grande de cada sección,
  foco visible en las gráficas interactivas y reglas de
  impresión para el takeaway. Tema claro/oscuro,
  catálogo con orden/tarjetas/sparklines, atajos y
  `prefers-reduced-motion` se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): standfirst, tarjetas de los sitios hermanos,
  agenda de cruces y método reescritos en voz directa,
  dato concreto primero, sin cambiar cifras, fechas,
  fuentes ni disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub enlaza directo a cada sección de
  Sports Analytics, Fútbol, NFL, MLB, Tenis, F1 y NBA
  (bloqueado, declarado) en
  `sports-analytics/seccion-*.html`, con tira visible
  bajo los contadores y enlaces en el pie. Las secciones
  están construidas en local con el push en cola:
  todavía no en vivo, declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 74: cuadro×entrada rival, Kelly ninguno mitad, tributo, datos hospitality y pulido 71

- **Error del ensamble por cuadro × entrada del rival**
  (`crossover/ensemble_draw_opponent_entry.py`,
  sección `#cuadro-entrada-rival`). **Real**, misma
  muestra común ATP (Sackmann CC BY-NC-SA, corte
  2026-05-25, n=19.732, pesos congelados): cuadro real
  agrupado (grande 96+128, mediano 48-64, chico 28+32,
  resto 24 o menos) × entrada real del rival
  (directo/Q/WC/LL), sin proxy; distinto de ronda ×
  entrada del rival (ola 73). En cuadro grande contra
  rival Q el favorito voltea de +1,35 pp en validación
  a **−7,24 pp** en test (n=523, Brier 0,221549); en
  chico rival Q es negativo en ambos periodos
  (−3,46 → −1,35 pp) y en mediano voltea de −1,28 a
  +1,47 pp. Resto rival Q/WC/LL vacías en ambos
  periodos, declarado. La sección abre con el dato
  grande, la metodología va tras «Cómo se calculó» y la
  gráfica real tiene crosshair, toggle test/validación y
  descarga CSV/PNG.
- **Kelly ningún equipo marca en una mitad (neither
  team scores in a half)**
  (`crossover/kelly_neither_score_half.py`, sección
  `#kelly-ninguno-marcan-mitad`). **Simulación
  etiquetada** (lambda supuesto de equipo supuesto 1,55
  supuesto, lambda supuesto rival supuesto 1,15
  supuesto, fracción supuesta de primer tiempo supuesto
  45 % supuesto; primera mitad supuesta sin gol
  supuesto a cuota supuesta 3,55 supuesta): primera
  mitad supuesta sin gol supuesto **29,67 %** supuesto
  con Kelly supuesto **2,09 %** supuesto, distinto de
  ambos supuesto en una misma mitad supuesta (ola 73);
  cada mitad supuesta baja a 6,72 % supuesto.
- **Patrocinio del partido tributo / tribute match**
  (`crossover/tribute_match_sponsorship.py`, sección
  `#patrocinio-partido-tributo`). **Ilustrativo
  etiquetado** (fee supuesto $0,10 M supuestos, en
  cuadro supuesto 30 % supuesto, legibilidad supuesta
  55 % supuesta, atención supuesta 68 % supuesta):
  visibilidad supuesta efectiva 16,5 % supuesto, CPM
  supuesto atento **$40,51** supuesto, sobre supuesta
  la referencia supuesta $25 supuesto; el valor
  supuesto de homenaje supuesto no entra en el CPM
  supuesto. Distinto de la gala benéfica supuesta
  (ola 73).
- **Derechos de datos del personal de hospitality /
  hospitality staff data**
  (`crossover/hospitality_staff_data_rights.py`,
  sección `#derechos-datos-hospitality`).
  **Ilustrativo etiquetado** (licencia supuesta $0,18 M
  supuestos, bruto supuesto inicial $0,60 M supuestos,
  adhesión supuesta declarada supuesta 55 % supuesto,
  crecimiento supuesto 5 % supuesto, plazo supuesto 6
  años supuestos): PV supuesto de la participación
  supuesta **$0,16 M** supuestos, bajo supuesta la
  licencia supuesta, la adhesión supuesta también
  voltea supuesto la cuenta supuesta; la de equilibrio
  es 61,6 % supuesto. Distinto de datos catering
  (ola 73).
- **Índice maestro** a **757 piezas, olas 1–84**
  (`docs/catalog.js`): finanzas ola 44 (CLXXXXI
  education 20,98 communication 18,45; CLXXXXII power
  84,9 communication 15,1; CLXXXXIII FXI 1,034x MCHI
  1,255x; CLXXXXIV DGRW 4,138x DGRO 4,219x) y deporte
  ola 83 (324 diagonal U 5,249/5,207/5,295; 325 height
  x opp entry WC +4,78->+3,03; 326 international
  stadium Tottenham -2,07 Wembley -4,05; 327 exact
  inning outs +0,143 1st). Finanzas ola 45 y deporte
  ola 84 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (cuadro×entrada rival en
  la ruta de ensamble; Kelly ninguno mitad, tributo y
  datos hospitality en la 3; texto olas 3–74) y
  **glosario** a 431 términos.
- **Pulido ronda 71 + hub**: el hero animado pasa a la
  tabla real cuadro×rival, con el valor escrito en las
  barras extremas y marca «vacía» en las celdas sin
  partidos; contadores a 757 piezas, 84 olas y 431
  términos; ticker con los titulares reales nuevos;
  foco visible en tarjetas del catálogo y enlaces de
  sección, ticker que se pausa al enfocar y pie de hero
  con cifras tabulares. Tema claro/oscuro, catálogo con
  orden/tarjetas/sparklines, atajos y
  `prefers-reduced-motion` se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): subtítulo de rutas, subtítulo del índice
  maestro y disclaimer del pie reescritos en voz
  directa, dato concreto primero, sin cambiar cifras,
  fechas, fuentes ni disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/seccion-*.html`, con tira visible
  bajo los contadores y enlaces en el pie. Las secciones
  están construidas en local con el push en cola:
  todavía no en vivo, declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 75: indoor proxy×entrada rival, Kelly al menos uno mitad, derbi, datos personal ticketing y pulido 72

- **Error del ensamble por indoor proxy × entrada del rival**
  (`crossover/ensemble_indoor_proxy_opponent_entry.py`,
  sección `#indoor-entrada-rival`). **Real**, misma
  muestra común ATP (Sackmann CC BY-NC-SA, corte
  2026-05-25, n=19.732, pesos congelados): indoor proxy
  por nombre del torneo (lista declarada de la ola 46;
  la caché no trae campo indoor/outdoor, **proxy
  declarado**) contra resto (proxy outdoor/no
  clasificado) × entrada real del rival
  (directo/Q/WC/LL); distinto de cuadro × entrada del
  rival (ola 74). La brecha contra rival Q vive en el
  resto: **−3,65 pp** en test (n=1.331, Brier 0,222270),
  replicando desde −1,75 pp en validación; indoor proxy
  rival Q voltea de −2,22 a **+1,29 pp** (n=239/198).
  Rival directo positivo en ambos lados y periodos.
  Ninguna celda vacía; la más chica es indoor proxy
  rival LL en test (n=56), declarado. La sección abre
  con el dato grande, la metodología va tras «Cómo se
  calculó» y la gráfica real tiene crosshair, toggle
  test/validación y descarga CSV/PNG.
- **Kelly al menos un equipo sin gol en una mitad (at
  least one team blank in a half)**
  (`crossover/kelly_at_least_one_team_blank_half.py`,
  sección `#kelly-al-menos-uno-sin-gol-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; primera mitad supuesta a cuota
  supuesta 1,27 supuesta): primera mitad supuesta con al
  menos un equipo supuesto sin gol supuesto **79,71 %**
  supuesto con Kelly supuesto **4,57 %** supuesto,
  distinto de ninguno supuesto en una mitad supuesta
  (ola 74); alguna mitad supuesta 94,54 % supuesto y
  cada mitad supuesta 58,28 % supuesto.
- **Patrocinio del partido derbi / derby match**
  (`crossover/derby_match_sponsorship.py`, sección
  `#patrocinio-partido-derbi`). **Ilustrativo
  etiquetado** (fee supuesto $0,28 M supuestos, en
  cuadro supuesto 42 % supuesto, legibilidad supuesta
  62 % supuesta, atención supuesta 74 % supuesta):
  visibilidad supuesta efectiva 26,0 % supuesto, CPM
  supuesto atento **$30,27** supuesto, sobre supuesta
  la referencia supuesta $25 supuesto; el valor
  supuesto de rivalidad supuesta no entra en el CPM
  supuesto. Distinto del partido tributo supuesto
  (ola 74).
- **Derechos de datos del personal de ticketing /
  ticketing staff data**
  (`crossover/ticketing_staff_data_rights.py`, sección
  `#derechos-datos-personal-ticketing`).
  **Ilustrativo etiquetado** (licencia supuesta $0,21 M
  supuestos, bruto supuesto inicial $0,72 M supuestos,
  adhesión supuesta declarada supuesta 58 % supuesto,
  crecimiento supuesto 6 % supuesto, plazo supuesto 6
  años supuestos): PV supuesto de la participación
  supuesta **$0,21 M** supuestos, apenas bajo supuesta
  la licencia supuesta, la adhesión supuesta deja
  supuesta la cuenta supuesta en el filo supuesto; la
  de equilibrio es 58,5 % supuesto. Distinto de los
  datos supuestos transaccionales supuestos de
  ticketing supuesto y de datos hospitality (ola 74).
- **Índice maestro** a **769 piezas, olas 1–85**
  (`docs/catalog.js`): finanzas ola 45 (CLXXXXV
  nonprofit 2,93 PCE; CLXXXXVI health 67,99 lodging
  32,01; CLXXXXVII INDA 2,367x INDY 2,45x; CLXXXXVIII
  VIG 6,88x VYM 5,799x) y deporte ola 84 (328 long
  share 4,752->5,588; 329 hand x opp entry WC
  +3,01/+3,59; 330 intl designated DiD -1,73; 331 exact
  inning score +0,433 8th). Finanzas ola 46 y deporte
  ola 85 siguen genéricas (en curso, sin inventar).
  **Ruta guiada** actualizada (indoor proxy×entrada
  rival en la ruta de ensamble; Kelly al menos uno
  mitad, derbi y datos personal ticketing en la 3;
  texto olas 3–75) y **glosario** a 437 términos.
- **Pulido ronda 72 + hub**: el hero animado pasa a la
  tabla real indoor proxy×rival, con el valor escrito
  en las barras extremas; contadores a 769 piezas, 85
  olas y 437 términos; ticker con los titulares reales
  nuevos; foco visible en controles de gráfica y
  enlaces del ticker, embudo legible al imprimir y
  cifras tabulares en contadores. Tema claro/oscuro,
  catálogo con orden/tarjetas/sparklines, atajos y
  `prefers-reduced-motion` se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): descripciones de los sitios hermanos,
  subtítulo de la agenda y método reescritos en voz
  directa, dato concreto primero, sin cambiar cifras,
  fechas, fuentes ni disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/seccion-*.html`, con tira visible
  bajo los contadores y enlaces en el pie. Las secciones
  están construidas en local con el push en cola:
  todavía no en vivo, declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 76: mes×entrada rival, Kelly exactamente uno mitad, final de copa, datos personal merchandising y pulido 73

- **Error del ensamble por mes × entrada del rival**
  (`crossover/ensemble_month_opponent_entry.py`,
  sección `#mes-entrada-rival`). **Real**, misma
  muestra común ATP (Sackmann CC BY-NC-SA, corte
  2026-05-25, n=19.732, pesos congelados): mes de
  inicio del torneo (declarado; un torneo que cruza de
  mes atribuye todos sus partidos al mes de inicio) ×
  entrada real del rival (directo/Q/WC/LL); distinto de
  mes/temporada solo (ola 47), superficie × mes
  (ola 68) e indoor proxy × entrada del rival (ola 75).
  Contra rival Q el favorito queda bajo lo declarado en
  **10 de 12 meses** de test: ene **−7,61 pp** (n=170,
  Brier 0,232149) y ago **−7,58 pp** (n=130) son las
  brechas grandes, pero ambas voltean desde validación
  (+0,08 y +2,04 pp); sep replica negativo (−12,43 a
  −6,22 pp) y mar también (−7,07 a −1,40 pp). Ninguna
  celda vacía; la más chica es dic rival LL en test
  (n=2), declarado. La sección abre con el dato grande,
  la metodología va tras «Cómo se calculó» y la gráfica
  real (rival Q por mes) tiene crosshair, toggle
  test/validación y descarga CSV/PNG.
- **Kelly exactamente un equipo sin gol en una mitad
  (exactly one team blank in a half)**
  (`crossover/kelly_exactly_one_team_blank_half.py`,
  sección `#kelly-exactamente-uno-sin-gol-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; primera mitad supuesta a cuota
  supuesta 2,04 supuesta): primera mitad supuesta con
  exactamente un equipo supuesto sin gol supuesto
  **50,04 %** supuesto con Kelly supuesto **2,00 %**
  supuesto, casi un volado supuesto -, distinto de al
  menos uno supuesto en una mitad supuesta (ola 75);
  alguna mitad supuesta 75,25 % supuesto y cada mitad
  supuesta 25,25 % supuesto.
- **Patrocinio de la final de copa / cup final**
  (`crossover/cup_final_sponsorship.py`, sección
  `#patrocinio-final-copa`). **Ilustrativo
  etiquetado** (fee supuesto $0,42 M supuestos, en
  cuadro supuesto 48 % supuesto, legibilidad supuesta
  68 % supuesta, atención supuesta 81 % supuesta):
  visibilidad supuesta efectiva 32,6 % supuesto, CPM
  supuesto atento **$24,82** supuesto, apenas bajo
  supuesta la referencia supuesta $25 supuesto; el valor
  supuesto de trofeo supuesto no entra en el CPM
  supuesto. Distinto del partido derbi supuesto
  (ola 75).
- **Derechos de datos del personal de merchandising /
  merchandise staff data**
  (`crossover/merchandise_staff_data_rights.py`,
  sección `#derechos-datos-personal-merchandising`).
  **Ilustrativo etiquetado** (licencia supuesta $0,19 M
  supuestos, bruto supuesto inicial $0,66 M supuestos,
  adhesión supuesta declarada supuesta 61 % supuesto,
  crecimiento supuesto 5 % supuesto, plazo supuesto 6
  años supuestos): PV supuesto de la participación
  supuesta **$0,20 M** supuestos, apenas sobre supuesta
  la licencia supuesta; la de equilibrio es 59,1 %
  supuesto. Distinto de los datos supuestos de retail
  supuesto y de datos personal ticketing (ola 75).
- **Índice maestro** a **781 piezas, olas 1–86**
  (`docs/catalog.js`): finanzas ola 46 (CLXXXXIX social
  20,33 max; CC office 64,24 health 35,76; CCI EWJ
  2,324x DXJ 5,825x; CCII HDV 5,186x VYM 5,799x) y
  deporte ola 85 (332 short share 5,345->4,502; 333
  entry hand surface WC lefty -5,14 hard; 334 intl
  phase early -2,68; 335 exact inning count +0,191
  1st). Finanzas ola 47 y deporte ola 86 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (mes×entrada rival en la ruta de ensamble;
  Kelly exactamente uno mitad, final de copa y datos
  personal merchandising en la 3; texto olas 3–76) y
  **glosario** a 443 términos.
- **Pulido ronda 73 + hub**: el hero animado pasa a la
  tabla real rival Q por mes, con el valor escrito en
  las barras extremas; contadores a 781 piezas, 86 olas
  y 443 términos; ticker con los titulares reales
  nuevos; escaleras con respiro, foco visible en el
  selector de celda y diagrama legible al imprimir.
  Tema claro/oscuro, catálogo con orden/tarjetas/
  sparklines, atajos y `prefers-reduced-motion` se
  quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): intro de rutas, subtítulo de la agenda y
  método reescritos en voz directa, dato concreto
  primero, sin cambiar cifras, fechas, fuentes ni
  disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/seccion-*.html`, con tira visible
  bajo los contadores y enlaces en el pie. Las secciones
  están construidas en local con el push en cola:
  todavía no en vivo, declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 77: temporada×entrada rival, Kelly ambos sin gol mitad, partido playoff, datos personal retail y pulido 74

- **Error del ensamble por temporada × entrada del rival**
  (`crossover/ensemble_season_opponent_entry.py`, sección
  `#temporada-entrada-rival`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; temporada = trimestre
  del mes de inicio del torneo, declarado): contra rival
  Q el favorito queda bajo lo declarado en las 4
  temporadas de test; jul-sep rival Q **−4,98 pp**
  (n=355) y ene-mar **−3,82 pp** replican desde
  validación, abr-jun y oct-dic voltean. Distinto de
  mes×entrada rival (ola 76).
- **Kelly ambos equipos sin gol en una mitad (both teams
  blank in a half)** (`crossover/kelly_both_teams_blank_half.py`,
  sección `#kelly-ambos-sin-gol-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; primera mitad supuesta a cuota
  supuesta 3,48 supuesta): primera mitad supuesta con
  ambos equipos supuestos sin gol supuesto
  **29,67 %** supuesto con Kelly supuesto **1,31 %**
  supuesto; identidad declarada con ninguno supuesto
  marca supuesto en una mitad supuesta (ola 74);
  alguna mitad supuesta 45,60 % supuesto y cada mitad
  supuesta 6,72 % supuesto.
- **Patrocinio del partido de playoff / playoff match**
  (`crossover/playoff_match_sponsorship.py`, sección
  `#patrocinio-partido-playoff`). **Ilustrativo
  etiquetado** (fee supuesto $0,32 M supuestos, en
  cuadro supuesto 44 % supuesto, legibilidad supuesta
  71 % supuesta, atención supuesta 78 % supuesta):
  visibilidad supuesta efectiva 31,2 % supuesto, CPM
  supuesto atento **$25,25** supuesto, apenas sobre
  supuesta la referencia supuesta $25 supuesto; el valor
  supuesto de avance supuesto no entra en el CPM
  supuesto. Distinto de la final supuesta de copa
  supuesta (ola 76).
- **Derechos de datos del personal de retail /
  retail staff data**
  (`crossover/retail_staff_data_rights.py`,
  sección `#derechos-datos-personal-retail`).
  **Ilustrativo etiquetado** (licencia supuesta $0,17 M
  supuestos, bruto supuesto inicial $0,58 M supuestos,
  adhesión supuesta declarada supuesta 57 % supuesto,
  crecimiento supuesto 6 % supuesto, plazo supuesto 6
  años supuestos): PV supuesto de la participación
  supuesta **$0,16 M** supuestos, apenas bajo supuesta
  la licencia supuesta; la de equilibrio es 58,8 %
  supuesto. Distinto de los datos supuestos de retail
  supuesto del cliente supuesto y de datos personal
  merchandising (ola 76).
- **Índice maestro** a **793 piezas, olas 1–87**
  (`docs/catalog.js`): finanzas ola 47 (CCIII legal
  52,75 accounting 25,72; CCIV commercial 63,22 other
  36,78; CCV EWG 1,921x HEZU 3,235x; CCVI SPYD 2,705x
  VYM 3,296x) y deporte ola 86 (336 medium share peak
  5,309; 337 opp entry hand Q lefty +1,14; 338 intl
  rest 7d -2,88; 339 triple inning bases outs +0,332).
  Finanzas ola 48 y deporte ola 87 siguen genéricas (en
  curso, sin inventar). **Ruta guiada** actualizada
  (temporada×entrada rival en la ruta de ensamble;
  Kelly ambos sin gol mitad, partido playoff y datos
  personal retail en la 3; texto olas 3–77) y
  **glosario** a 449 términos.
- **Pulido ronda 74 + hub**: el hero animado pasa a la
  tabla real rival Q por temporada, con el valor escrito
  en cada barra; contadores a 793 piezas, 87 olas
  y 449 términos; ticker con los titulares reales
  nuevos; foco visible en botones de periodo/descarga y
  tarjetas de ruta, embudo y diagrama legibles al
  imprimir. Tema claro/oscuro, catálogo con orden/
  tarjetas/sparklines, atajos y `prefers-reduced-motion`
  se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): standfirst, tarjetas de sitios hermanos y
  disclaimer reescritos en voz directa, dato concreto
  primero, sin cambiar cifras, fechas, fuentes ni
  disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 78: edad×entrada rival, Kelly al menos uno marca mitad, semifinal, datos personal almacén y pulido 75

- **Error del ensamble por brecha de edad × entrada del rival**
  (`crossover/ensemble_age_gap_opponent_entry.py`, sección
  `#edad-entrada-rival`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; edad y entrada reales,
  sin proxy): el favorito 4+ más viejo queda bajo lo
  declarado contra las 4 entradas del rival en test y el
  4+ más joven por encima contra las 4; viejo rival Q
  **−6,40 pp** (n=370) y viejo rival directo −3,81 pp
  replican negativos, viejo rival WC −6,97 pp y LL
  voltean. Distinto de edad sola (ola 38) y de
  temporada×entrada rival (ola 77).
- **Kelly al menos un equipo marca en una mitad (at
  least one team scores in a half)**
  (`crossover/kelly_at_least_one_team_scores_half.py`,
  sección `#kelly-al-menos-uno-marca-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; primera mitad supuesta a cuota
  supuesta 1,43 supuesta): primera mitad supuesta con
  al menos un equipo supuesto que marca supuesto
  **70,33 %** supuesto con Kelly supuesto **1,33 %**
  supuesto; complemento supuesto exacto de ambos
  equipos supuestos sin gol supuesto (ola 77), declarado;
  alguna mitad supuesta 93,28 % supuesto y cada mitad
  supuesta 54,40 % supuesto.
- **Patrocinio de la semifinal / semifinal**
  (`crossover/semifinal_sponsorship.py`, sección
  `#patrocinio-semifinal`). **Ilustrativo etiquetado**
  (fee supuesto $0,28 M supuestos, en cuadro supuesto
  46 % supuesto, legibilidad supuesta 73 % supuesta,
  atención supuesta 80 % supuesta): visibilidad supuesta
  efectiva 33,6 % supuesto, CPM supuesto atento
  **$23,69** supuesto, bajo supuesta la referencia
  supuesta $25 supuesto; el valor supuesto de llegar
  supuesto a la final supuesta no entra en el CPM
  supuesto. Distinto del partido supuesto de playoff
  supuesto (ola 77).
- **Derechos de datos del personal de almacén /
  warehouse staff data**
  (`crossover/warehouse_staff_data_rights.py`, sección
  `#derechos-datos-personal-almacen`). **Ilustrativo
  etiquetado** (licencia supuesta $0,15 M supuestos,
  bruto supuesto inicial $0,52 M supuestos, adhesión
  supuesta declarada supuesta 59 % supuesto, crecimiento
  supuesto 5 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,149 M** supuestos, apenas bajo supuesta la
  licencia supuesta; la de equilibrio es 59,2 %
  supuesto. Distinto del personal supuesto de retail
  supuesto (ola 77).
- **Índice maestro** a **801 piezas, olas 1–88**
  (`docs/catalog.js`): deporte ola 87 (340 variance
  4,924→5,448; 341 entry surface opp entry clay +4,79;
  342 intl roof outdoors -3,41; 343 triple inning score
  outs +0,336). Finanzas ola 48 y deporte ola 88 siguen
  genéricas (en curso, sin inventar: los titulares de
  finanzas 48 no venían en el brief). **Ruta guiada**
  actualizada (edad×entrada rival en la ruta de
  ensamble; Kelly al menos uno marca mitad, semifinal y
  datos personal almacén en la 3; texto olas 3–78) y
  **glosario** a 455 términos.
- **Pulido ronda 75 + hub**: el hero animado pasa a la
  tabla real veterano por entrada del rival, con el
  valor escrito en cada barra; contadores a 801 piezas,
  88 olas y 455 términos; ticker con los titulares
  reales nuevos; foco visible en enlaces de ruta y del
  pie, embudo y diagrama legibles al imprimir. Tema
  claro/oscuro, catálogo con orden/tarjetas/sparklines,
  atajos y `prefers-reduced-motion` se quedan como
  estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): subtítulo de la agenda de cruces y sección de
  método reescritos en voz directa, dato concreto
  primero, sin cambiar cifras, fechas, fuentes ni
  disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 79: altura×entrada rival, Kelly exactamente uno marca mitad, cuartos de final, datos personal logística y pulido 76

- **Error del ensamble por brecha de altura × entrada del rival**
  (`crossover/ensemble_height_gap_opponent_entry.py`, sección
  `#altura-entrada-rival`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.695
  con altura plausible, pesos congelados 0,50/0,05/0,45;
  altura y entrada reales, sin proxy): la prima del
  favorito 7+ cm más alto solo aparece contra rival
  directo (**+3,06 pp** test, n=2.576, replica desde
  +4,33 pp en validación) y desaparece contra Q/WC/LL;
  contra rival Q las 3 brechas quedan negativas en test
  y bajo rival Q replica **−6,21 pp** (n=263). Distinto
  de altura sola (ola 39) y de edad×entrada rival
  (ola 78).
- **Kelly exactamente un equipo marca en una mitad
  (exactly one team scores in a half)**
  (`crossover/kelly_exactly_one_team_scores_half.py`,
  sección `#kelly-exactamente-uno-marca-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; primera mitad supuesta a cuota
  supuesta 2,06 supuesta): primera mitad supuesta con
  exactamente un equipo supuesto que marca supuesto
  **50,04 %** supuesto con Kelly supuesto **2,91 %**
  supuesto; mismo evento supuesto que exactamente un
  equipo supuesto sin gol supuesto (ola 76), declarado;
  alguna mitad supuesta 75,25 % supuesto y cada mitad
  supuesta 25,25 % supuesto.
- **Patrocinio de los cuartos de final / quarterfinal**
  (`crossover/quarterfinal_sponsorship.py`, sección
  `#patrocinio-cuartos-final`). **Ilustrativo etiquetado**
  (fee supuesto $0,24 M supuestos, en cuadro supuesto
  44 % supuesto, legibilidad supuesta 71 % supuesta,
  atención supuesta 79 % supuesta): visibilidad supuesta
  efectiva 31,2 % supuesto, CPM supuesto atento
  **$25,59** supuesto, sobre supuesta la referencia
  supuesta $25 supuesto; el valor supuesto de avanzar
  supuesto a semifinales supuestas no entra en el CPM
  supuesto. Distinto de la semifinal supuesta (ola 78).
- **Derechos de datos del personal de logística /
  logistics staff data**
  (`crossover/logistics_staff_data_rights.py`, sección
  `#derechos-datos-personal-logistica`). **Ilustrativo
  etiquetado** (licencia supuesta $0,14 M supuestos,
  bruto supuesto inicial $0,50 M supuestos, adhesión
  supuesta declarada supuesta 58 % supuesto, crecimiento
  supuesto 5 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,141 M** supuestos, apenas sobre supuesta la
  licencia supuesta; la de equilibrio es 57,5 %
  supuesto. Distinto del personal supuesto de almacén
  supuesto (ola 78).
- **Índice maestro** a **813 piezas, olas 1–89**
  (`docs/catalog.js`): finanzas ola 48 (CCVII telecom
  58,62 internet 36,45; CCVIII commercial 58,15
  manufacturing 41,85; CCIX EWU 1,880x FLGB 1,965x; CCX
  DIV 1,788x VYM 4,405x) y deporte ola 88 (344 mean
  length 4,363→5,612; 345 entry surface own-hand Q lefty
  -1,57 hard; 346 intl surface grass -1,66; 347 triple
  inning bases score +0,316), titulares tal como se
  suministraron. Finanzas ola 49 y deporte ola 89 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (altura×entrada rival en la ruta de
  ensamble; Kelly exactamente uno marca mitad, cuartos
  de final y datos personal logística en la 3; texto
  olas 3–79) y **glosario** a 461 términos.
- **Pulido ronda 76 + hub**: el hero animado pasa a la
  tabla real alto por entrada del rival, con el valor
  escrito en cada barra; contadores a 813 piezas, 89
  olas y 461 términos; ticker con los titulares reales
  nuevos; foco visible en botones del hub y enlace de
  salto, conteo del catálogo con cifras tabulares y
  takeaway legible al imprimir. Tema claro/oscuro,
  catálogo con orden/tarjetas/sparklines (641
  sparklines de números reales), atajos y
  `prefers-reduced-motion` se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): ruta 1 del tour y disclaimer del pie
  reescritos en voz directa, dato concreto primero, sin
  cambiar cifras, fechas, fuentes ni disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 80: ranking×entrada rival, Kelly ambos marcan exactamente una mitad, fase de grupos, datos personal transporte y pulido 77

- **Error del ensamble por brecha de ranking × entrada del rival**
  (`crossover/ensemble_rank_gap_opponent_entry.py`, sección
  `#ranking-entrada-rival`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; ranking y entrada
  reales, sin proxy): la prima del favorito con ranking
  4x+ mejor vive contra rival directo (**+5,16 pp** test,
  n=2.266, replica desde +4,10 pp en validación) y se
  apaga contra rival Q (−0,08 pp test, en cero en ambos
  periodos); con brecha menor de 4x contra rival Q
  replica **−4,22 pp** (n=778) y el favorito con peor
  ranking queda negativo contra las 4 entradas en test.
  Distinto de brecha de ranking sola (ola 40) y de
  altura×entrada rival (ola 79).
- **Kelly ambos equipos marcan en exactamente una mitad
  (both teams score in exactly one half)**
  (`crossover/kelly_both_teams_score_exactly_one_half.py`,
  sección `#kelly-ambos-marcan-exactamente-una-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; exactamente una mitad supuesta
  a cuota supuesta 2,85 supuesta): ambos equipos
  supuestos marcan supuesto en exactamente una mitad
  supuesta **36,27 %** supuesto con Kelly supuesto
  **1,82 %** supuesto; exactamente primera mitad
  supuesta 14,83 % supuesto y ambas mitades supuestas
  5,46 % supuesto, cuya suma supuesta es el evento
  supuesto de la ola 73, declarado.
- **Patrocinio de la fase de grupos / group stage**
  (`crossover/group_stage_sponsorship.py`, sección
  `#patrocinio-fase-grupos`). **Ilustrativo etiquetado**
  (fee supuesto $0,26 M supuestos, en cuadro supuesto
  41 % supuesto, legibilidad supuesta 70 % supuesta,
  atención supuesta 77 % supuesta): visibilidad supuesta
  efectiva 28,7 % supuesto, CPM supuesto atento de fase
  supuesta de grupos supuestos **$20,28** supuesto, bajo
  supuesta la referencia supuesta $25 supuesto; el valor
  supuesto de clasificar supuesto no entra en el CPM
  supuesto. Distinto de los cuartos supuestos (ola 79).
- **Derechos de datos del personal de transporte /
  transport staff data**
  (`crossover/transport_staff_data_rights.py`, sección
  `#derechos-datos-personal-transporte`). **Ilustrativo
  etiquetado** (licencia supuesta $0,12 M supuestos,
  bruto supuesto inicial $0,46 M supuestos, adhesión
  supuesta declarada supuesta 55 % supuesto, crecimiento
  supuesto 4 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,120 M** supuestos, apenas sobre supuesta la
  licencia supuesta; la de equilibrio es 54,8 %
  supuesto. Distinto del personal supuesto de logística
  supuesta (ola 79).
- **Índice maestro** a **825 piezas, olas 1–90**
  (`docs/catalog.js`): finanzas ola 49 (CCXI higher
  57,58 vocational 24,16; CCXII mining 30,71
  manufacturing 69,29; CCXIII EWA 1,766x FLAU 1,846x;
  CCXIV PEY 3,513x VYM 5,799x) y deporte ola 89 (348
  median length 4,718→5,593; 349 entry surface opp-age
  Q hard -2,97; 350 intl weather rain DiD -0,26; 351
  triple inning count outs +0,178), titulares tal como
  se suministraron. Finanzas ola 50 y deporte ola 90
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (ranking×entrada rival en la ruta
  de ensamble; Kelly ambos exactamente una mitad, fase
  de grupos y datos personal transporte en la 3; texto
  olas 3–80) y **glosario** a 467 términos.
- **Pulido ronda 77 + hub**: el hero animado pasa a la
  tabla real ranking 4x+ mejor por entrada del rival,
  con el valor escrito en cada barra; contadores a 825
  piezas, 90 olas y 467 términos; ticker con los
  titulares reales nuevos; foco visible en filtros del
  catálogo y enlaces de sección, cifras tabulares en
  contadores del hub y embudo/diagrama legibles al
  imprimir. Tema claro/oscuro, catálogo con
  orden/tarjetas/sparklines (650 sparklines de números
  reales), atajos y `prefers-reduced-motion` se quedan
  como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): tarjetas de sitios hermanos y sección de
  método reescritas en voz directa, dato concreto
  primero, sin cambiar cifras, fechas, fuentes ni
  disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 81: siembra×entrada rival, Kelly ninguno marca exactamente una mitad, partido de liga, datos personal conducción y pulido 78

- **Error del ensamble por brecha de siembra × entrada del rival**
  (`crossover/ensemble_seed_gap_opponent_entry.py`, sección
  `#siembra-entrada-rival`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; siembra y entrada
  reales, sin proxy): un rival sembrado siempre entra
  directo, así que las 9 celdas de rival sembrado con
  Q/WC/LL están vacías por construcción (11 celdas con
  partidos de 20 por periodo), declarado. Donde sí hay
  cruce, favorito sembrado contra rival sin semilla
  replica positivo contra rival directo (**+2,29 pp**
  test, n=3.622, Brier 0,193690, desde +1,55 pp en
  validación) y negativo contra rival Q (−3,16 a
  **−2,51 pp**, n=581/758); ninguno sembrado contra
  rival Q pasa a **−3,49 pp** (n=771) y favorito sin
  semilla contra rival sembrado voltea a −3,77 pp.
  Distinto de brecha de siembra sola (ola 41) y de
  ranking×entrada rival (ola 80).
- **Kelly ninguno marca en exactamente una mitad
  (neither team scores in exactly one half)**
  (`crossover/kelly_neither_team_scores_exactly_one_half.py`,
  sección `#kelly-ninguno-marca-exactamente-una-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; exactamente una mitad supuesta
  sin gol supuesto a cuota supuesta 2,70 supuesta):
  ninguno supuesto marca supuesto en exactamente una
  mitad supuesta **38,88 %** supuesto con Kelly supuesto
  **2,93 %** supuesto; exactamente primera mitad
  supuesta 22,95 % supuesto y ambas mitades supuestas
  6,72 % supuesto, cuya suma supuesta es el evento
  supuesto de la ola 74, declarado.
- **Patrocinio del partido de liga / league match**
  (`crossover/league_match_sponsorship.py`, sección
  `#patrocinio-partido-liga`). **Ilustrativo etiquetado**
  (fee supuesto $0,18 M supuestos, en cuadro supuesto
  38 % supuesto, legibilidad supuesta 66 % supuesta,
  atención supuesta 74 % supuesta): visibilidad supuesta
  efectiva 25,1 % supuesto, CPM supuesto atento de
  partido supuesto de liga supuesta **$22,04** supuesto,
  bajo supuesta la referencia supuesta $25 supuesto; el
  valor supuesto de la tabla supuesta no entra en el CPM
  supuesto. Distinto de la fase supuesta de grupos
  supuestos (ola 80).
- **Derechos de datos del personal de conducción /
  driving staff data**
  (`crossover/driving_staff_data_rights.py`, sección
  `#derechos-datos-personal-conduccion`). **Ilustrativo
  etiquetado** (licencia supuesta $0,10 M supuestos,
  bruto supuesto inicial $0,38 M supuestos, adhesión
  supuesta declarada supuesta 52 % supuesto, crecimiento
  supuesto 3 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,092 M** supuestos, bajo supuesta la licencia
  supuesta; la de equilibrio es 56,5 % supuesto.
  Distinto del personal supuesto de transporte supuesto
  (ola 80).
- **Índice maestro** a **837 piezas, olas 1–91**
  (`docs/catalog.js`): finanzas ola 50 (CCXV medical
  85,4 workers 12,89; CCXVI power 53,84 manufacturing
  46,16; CCXVII EWC 2,405x FLCA 2,549x; CCXVIII FVD
  5,133x VYM 5,799x) y deporte ola 90 (352 max length
  4,545→5,467; 353 entry surface opp-height Q hard
  -3,94; 354 intl wind missing 56,9; 355 triple inning
  count score interaction -0,158), titulares tal como
  se suministraron. Finanzas ola 51 y deporte ola 91
  siguen genéricas (en curso, sin inventar). **Ruta
  guiada** actualizada (siembra×entrada rival en la ruta
  de ensamble; Kelly ninguno exactamente una mitad,
  partido de liga y datos personal conducción en la 3;
  texto olas 3–81) y **glosario** a 473 términos.
- **Pulido ronda 78 + hub**: el hero animado pasa a la
  tabla real favorito sembrado, rival sin semilla, por
  entrada del rival, con el valor escrito en cada barra;
  contadores a 837 piezas, 91 olas y 473 términos;
  ticker con los titulares reales nuevos; foco visible
  en enlaces de ruta guiada y botones de periodo y
  descarga, cifras tabulares en el glosario y diagrama
  y embudo legibles al imprimir. Tema claro/oscuro,
  catálogo con orden/tarjetas/sparklines (659 sparklines
  de números reales), atajos y `prefers-reduced-motion`
  se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): intro de la agenda y sección de método
  reescritas en voz directa, dato concreto primero, sin
  cambiar cifras, fechas, fuentes ni disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 82: entrada×entrada rival, Kelly ambos en blanco exactamente una mitad, partido amistoso, datos personal flota y pulido 79

- **Error del ensamble por tipo de entrada × entrada del rival**
  (`crossover/ensemble_entry_opponent_entry.py`, sección
  `#entrada-entrada-rival`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; entrada de favorito y
  rival reales, sin proxy, cruce completo 4×4 sin agrupar
  resto): el qualifier favorito viene en forma y el modelo
  no lo ve. Favorito Q contra rival directo replica
  positivo (**+9,78 pp** test, n=226, Brier 0,238915,
  desde +6,35 pp en validación) y el espejo replica
  negativo (favorito directo contra rival Q −2,10 a
  **−3,02 pp**, n=1.052/1.365); favorito WC contra rival
  directo replica negativo (−3,83 pp test) y directo
  contra rival LL voltea (+3,76 a −0,40 pp). Las 16
  celdas tienen partidos, varias chicas (mínimo n=4):
  ruido declarado. Distinto del tipo de entrada agrupado
  (ola 42) y de siembra×entrada rival (ola 81).
- **Kelly ambos equipos en blanco en exactamente una mitad
  (both teams blank in exactly one half)**
  (`crossover/kelly_both_teams_blank_exactly_one_half.py`,
  sección `#kelly-ambos-en-blanco-exactamente-una-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; cada uno supuesto en blanco
  supuesto en exactamente una mitad supuesta a cuota
  supuesta 4,20 supuesta): cada uno supuesto **24,68 %**
  supuesto con Kelly supuesto **1,15 %** supuesto; misma
  mitad supuesta 12,57 % supuesto y mitades supuestas
  opuestas 12,11 % supuesto suman supuesto el total
  supuesto, declarado.
- **Patrocinio del partido amistoso / friendly match**
  (`crossover/friendly_match_sponsorship.py`, sección
  `#patrocinio-partido-amistoso`). **Ilustrativo etiquetado**
  (fee supuesto $0,12 M supuestos, en cuadro supuesto
  34 % supuesto, legibilidad supuesta 62 % supuesta,
  atención supuesta 68 % supuesta): visibilidad supuesta
  efectiva 21,1 % supuesto, CPM supuesto atento de
  partido supuesto amistoso supuesto **$27,90** supuesto,
  sobre supuesta la referencia supuesta $25 supuesto; sin
  valor supuesto deportivo supuesto. Distinto del partido
  supuesto de liga supuesta (ola 81).
- **Derechos de datos del personal de flota /
  fleet staff data**
  (`crossover/fleet_staff_data_rights.py`, sección
  `#derechos-datos-personal-flota`). **Ilustrativo
  etiquetado** (licencia supuesta $0,09 M supuestos,
  bruto supuesto inicial $0,34 M supuestos, adhesión
  supuesta declarada supuesta 48 % supuesto, crecimiento
  supuesto 3 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,076 M** supuestos, bajo supuesta la licencia
  supuesta; la de equilibrio es 56,8 % supuesto.
  Distinto del personal supuesto de conducción supuesta
  (ola 81).
- **Índice maestro** a **849 piezas, olas 1–92**
  (`docs/catalog.js`): finanzas ola 51 (CCXIX hospitals
  price 52,3 volume 47,7; CCXX manufacturing 87,18
  lodging 12,82; CCXXI FLTW 17,32 EWT 16,77; CCXXII RDVY
  13,31 VYM 11,28) y deporte ola 91 (356 min length
  5,106→5,525; 357 entry surface own-height Q hard
  -2,16/-4,14; 358 intl temp missing 56,9; 359 triple
  inning bases count +0,588), titulares tal como se
  suministraron. Finanzas ola 52 y deporte ola 92 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (entrada×entrada rival en la ruta de
  ensamble; Kelly ambos en blanco exactamente una mitad,
  partido amistoso y datos personal flota en la 3; texto
  olas 3–82) y **glosario** a 479 términos.
- **Pulido ronda 79 + hub**: el hero animado pasa a la
  tabla real favorito Q por entrada del rival, con el
  valor escrito en cada barra; contadores a 849 piezas,
  92 olas y 479 términos; ticker con los titulares
  reales nuevos; foco visible en enlaces de sección e
  índice, cifras tabulares en ticker y dato grande,
  diagrama, embudo y takeaway legibles al imprimir. Tema
  claro/oscuro, catálogo con orden/tarjetas/sparklines
  (669 sparklines de números reales), atajos y
  `prefers-reduced-motion` se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): intro de las rutas guiadas y tarjetas de los
  repos hermanos reescritas en voz directa, dato concreto
  primero, sin cambiar cifras, fechas, fuentes ni
  disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 83: manos×entrada rival, Kelly al menos uno en blanco exactamente una mitad, partido benéfico de vuelta, datos personal mensajería y pulido 80

- **Error del ensamble por cruce de manos × entrada del rival**
  (`crossover/ensemble_handedness_opponent_entry.py`, sección
  `#manos-entrada-rival`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; mano de favorito y rival
  y entrada del rival reales, sin proxy): entre zurdos el
  modelo declara de más. Favorito L contra rival L directo
  replica negativo (**−5,15 pp** test, n=102, Brier
  0,231344, desde −2,30 pp en validación) y contra rival L
  Q también (−6,22 a **−5,41 pp**, n=33/42); favorito R
  contra rival R rival Q replica negativo (−2,41 a
  −2,11 pp) y favorito R contra rival L Q voltea fuerte
  (+1,70 a −7,44 pp). Las 16 celdas tienen partidos,
  L-L contra WC/LL chicas (mínimo n=2): ruido declarado.
  Distinto del cruce de manos solo (ola 43) y de
  entrada×entrada rival (ola 82).
- **Kelly al menos un equipo en blanco en exactamente una
  mitad (at least one team blank in exactly one half)**
  (`crossover/kelly_at_least_one_team_blank_exactly_one_half.py`,
  sección `#kelly-al-menos-uno-en-blanco-exactamente-una-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; al menos uno supuesto en blanco
  supuesto en exactamente una mitad supuesta a cuota
  supuesta 1,36 supuesta): al menos uno supuesto
  **74,68 %** supuesto con Kelly supuesto **4,36 %**
  supuesto; exactamente un equipo supuesto 50,00 %
  supuesto, casi un volado supuesto. Exactamente uno
  supuesto más ambos supuestos suman supuesto al menos
  uno supuesto, declarado.
- **Patrocinio del partido benéfico de vuelta / charity
  match (return fixture)**
  (`crossover/charity_match_sponsorship_return.py`, sección
  `#patrocinio-partido-benefico-vuelta`). **Ilustrativo
  etiquetado** (fee supuesto $0,18 M supuestos, en cuadro
  supuesto 36 % supuesto, legibilidad supuesta 64 %
  supuesta, atención supuesta 70 % supuesta): visibilidad
  supuesta efectiva 23,0 % supuesto, CPM supuesto atento
  de partido supuesto benéfico supuesto de vuelta
  supuesta **$23,25** supuesto, bajo supuesta la
  referencia supuesta $25 supuesto; recaudación supuesta
  fuera supuesta del CPM supuesto. Distinto de la gala
  supuesta benéfica supuesta (ola 73) y del partido
  supuesto benéfico supuesto (ola 63).
- **Derechos de datos del personal de mensajería /
  courier staff data**
  (`crossover/courier_staff_data_rights.py`, sección
  `#derechos-datos-personal-mensajeria`). **Ilustrativo
  etiquetado** (licencia supuesta $0,08 M supuestos,
  bruto supuesto inicial $0,30 M supuestos, adhesión
  supuesta declarada supuesta 46 % supuesto, crecimiento
  supuesto 3 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,064 M** supuestos, bajo supuesta la licencia
  supuesta; la de equilibrio es 57,3 % supuesto.
  Distinto del personal supuesto de flota supuesta
  (ola 82).
- **Índice maestro** a **861 piezas, olas 1–93**
  (`docs/catalog.js`): finanzas ola 52 (CCXXIII physicians
  volume 73 price 27; CCXXIV manufacturing 76,21 health
  23,79; CCXXV EWW 7,24 FLMX 7,20; CCXXVI REGL 9,61 VYM
  10,61) y deporte ola 92 (360 IQR 5,453; 361 entry
  surface own-age WC hard -5,10; 362 designated weather
  rain DiD -5,27 small; 363 exact inning outs half 9th
  -0,145), titulares tal como se suministraron. Finanzas
  ola 53 y deporte ola 93 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (manos×entrada
  rival en la ruta de ensamble; Kelly al menos uno en
  blanco exactamente una mitad, partido benéfico de
  vuelta y datos personal mensajería en la 3; texto olas
  3–83) y **glosario** a 485 términos.
- **Pulido ronda 80 + hub**: el hero animado pasa a la
  tabla real favorito L contra rival L por entrada del
  rival, con el valor escrito en cada barra; contadores a
  861 piezas, 93 olas y 485 términos; ticker con los
  titulares reales nuevos; foco visible en resumen de
  método, tarjetas del catálogo y enlaces por deporte,
  cifras tabulares en contadores y conteos, método y
  takeaway legibles al imprimir. Tema claro/oscuro,
  catálogo con orden/tarjetas/sparklines (678 sparklines
  de números reales), atajos y
  `prefers-reduced-motion` se quedan como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): intro de la agenda de cruces y párrafo de
  método reescritos en voz directa, dato concreto
  primero, sin cambiar cifras, fechas, fuentes ni
  disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 84: manos×nivel, Kelly exactamente uno en blanco exactamente una mitad, partido inaugural, datos personal limpieza y pulido 81

- **Error del ensamble por cruce de manos × nivel de torneo**
  (`crossover/ensemble_handedness_level.py`, sección
  `#manos-nivel`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; mano de favorito y rival
  y nivel de torneo reales, sin proxy; revisado antes:
  manos×nivel no existía, sin pivotar a ronda): en Grand
  Slam el modelo se queda corto con las cuatro manos en
  test. Favorito R contra rival R en Grand Slam replica
  positivo (**+5,86 pp** test, n=1.506, Brier 0,181047,
  desde +5,42 pp en validación); R-L +4,06 pp, L-R
  +4,27 pp y L-L +3,42 pp chico en test. El hueco entre
  zurdos vive en ATP 250/500 (favorito L rival L −4,52 a
  **−3,45 pp**, n=119/100) y en Masters 1000 L-L se
  desploma chico (+6,96 a −16,47 pp, n=25/34). Las 16
  celdas tienen partidos (mínimo n=5): ruido declarado.
  Distinto del cruce de manos solo (ola 43) y de
  manos×entrada rival (ola 83).
- **Kelly exactamente un equipo en blanco en exactamente una
  mitad (exactly one team blank in exactly one half)**
  (`crossover/kelly_exactly_one_team_blank_exactly_one_half.py`,
  sección `#kelly-exactamente-uno-en-blanco-exactamente-una-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo
  supuesto 45 % supuesto; exactamente un equipo supuesto
  en blanco supuesto en exactamente una mitad supuesta a
  cuota supuesta 2,06 supuesta): exactamente uno supuesto
  **50,00 %** supuesto con Kelly supuesto **2,83 %**
  supuesto, casi un volado supuesto; exactamente uno
  supuesto más ambos supuestos suman supuesto al menos
  uno supuesto, declarado.
- **Patrocinio del partido inaugural / opening match**
  (`crossover/opening_match_sponsorship.py`, sección
  `#patrocinio-partido-inaugural`). **Ilustrativo etiquetado**
  (fee supuesto $0,22 M supuestos, en cuadro supuesto
  38 % supuesto, legibilidad supuesta 66 % supuesta,
  atención supuesta 74 % supuesta): visibilidad supuesta
  efectiva 25,1 % supuesto, CPM supuesto atento de
  partido supuesto inaugural supuesto **$21,17** supuesto,
  bajo supuesta la referencia supuesta $25 supuesto; la
  ceremonia supuesta fuera supuesta del CPM supuesto.
  Distinto del partido supuesto de liga supuesta (ola 81).
- **Derechos de datos del personal de limpieza /
  cleaning staff data**
  (`crossover/cleaning_staff_data_rights.py`, sección
  `#derechos-datos-personal-limpieza`). **Ilustrativo
  etiquetado** (licencia supuesta $0,07 M supuestos,
  bruto supuesto inicial $0,26 M supuestos, adhesión
  supuesta declarada supuesta 44 % supuesto, crecimiento
  supuesto 3 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,053 M** supuestos, bajo supuesta la licencia
  supuesta; la de equilibrio es 57,8 % supuesto.
  Distinto del personal supuesto de mensajería supuesta
  (ola 83).
- **Índice maestro** a **873 piezas, olas 1–94**
  (`docs/catalog.js`): finanzas ola 53 (CCXXVII PCE
  nursing price 69,2 volume 30,8 since 2019; CCXXVIII
  manufacturing 88,66% education+manufacturing; CCXXIX
  EWS CAGR 4,65 vs ASEA 4,60 FLSG nonexistent pivot;
  CCXXX SMDV 7,55 vs VYM 10,61) y deporte ola 93 (364
  entropy possession length range <10 4,891 ≥40 5,379;
  365 entry×level×surface Q hard −4,63pp Grand Slam vs
  −3,20 ATP250/500; 366 intl×designated×wind missing
  DiD −3,73 small; 367 entropy exact inning×bases×half
  RISP−empty early +0,165 top), titulares tal como se
  suministraron. Finanzas ola 54 y deporte ola 94 siguen
  genéricas (en curso, sin inventar). **Ruta guiada**
  actualizada (manos×nivel en la ruta de ensamble; Kelly
  exactamente uno en blanco exactamente una mitad,
  partido inaugural y datos personal limpieza en la 3;
  texto olas 3–84) y **glosario** a 491 términos.
- **Pulido ronda 81 + hub**: el hero animado pasa a la
  tabla real favorito R contra rival R por nivel de
  torneo, con el valor escrito en cada barra; contadores
  a 873 piezas, 94 olas y 491 términos; ticker con los
  titulares reales nuevos; foco visible en botones de
  periodo/descarga y enlaces del pie, cifras tabulares
  en ticker y conteos, takeaway y método legibles al
  imprimir. Tema claro/oscuro, catálogo con
  orden/tarjetas/sparklines (687 sparklines de números
  reales), atajos y `prefers-reduced-motion` se quedan
  como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): standfirst lateral y disclaimer del pie
  reescritos en voz directa, dato concreto primero, sin
  cambiar cifras, fechas, fuentes ni disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Ola 85: manos×ronda, Kelly ninguno en blanco exactamente una mitad, partido de clausura, datos personal lavandería y pulido 82

- **Error del ensamble por cruce de manos × ronda del torneo**
  (`crossover/ensemble_handedness_round.py`, sección
  `#manos-ronda`). **Datos reales derivados**
  (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, n=19.732,
  pesos congelados 0,50/0,05/0,45; mano de favorito y rival
  y ronda reales, sin proxy; revisado antes: manos×ronda no
  existía, sin pivotar): temprano, entre diestros el modelo
  se queda corto y entre zurdos declara de más, y replica.
  Favorito R contra rival R temprano (**+1,45 pp** test,
  n=2.508, Brier 0,209373, desde +2,59 pp en validación);
  favorito L contra rival L temprano replica negativo
  (−4,97 a **−5,28 pp**, n=41/49) y en ronda media también
  (−2,04 a **−10,14 pp**, n=98/86). Tarde voltea: R-L tardía
  +2,53 a −4,20 pp y L-L tardía se dispara chico (+1,02 a
  +16,19 pp, n=28/27). Las 16 celdas tienen partidos
  (mínimo n=7): ruido declarado. Distinto del cruce de manos
  solo (ola 43), de ronda sola (ola 44) y de manos×nivel
  (ola 84).
- **Kelly ningún equipo en blanco en exactamente una
  mitad (neither team blank in exactly one half)**
  (`crossover/kelly_neither_team_blank_exactly_one_half.py`,
  sección `#kelly-ninguno-en-blanco-exactamente-una-mitad`).
  **Simulación etiquetada** (lambda supuesto de equipo
  supuesto 1,55 supuesto, lambda supuesto rival supuesto
  1,15 supuesto, fracción supuesta de primer tiempo supuesto
  45 % supuesto; ningún equipo supuesto en blanco supuesto
  en exactamente una mitad supuesta a cuota supuesta 4,12
  supuesta): ninguno supuesto **25,32 %** supuesto con Kelly
  supuesto **1,38 %** supuesto, casi un cuarto supuesto;
  ninguno supuesto más al menos uno supuesto suma supuesto
  uno supuesto, declarado. Distinto de exactamente uno
  supuesto (ola 84).
- **Patrocinio del partido de clausura / closing match**
  (`crossover/closing_match_sponsorship.py`, sección
  `#patrocinio-partido-clausura`). **Ilustrativo etiquetado**
  (fee supuesto $0,20 M supuestos, en cuadro supuesto
  37 % supuesto, legibilidad supuesta 65 % supuesta,
  atención supuesta 72 % supuesta): visibilidad supuesta
  efectiva 24,1 % supuesto, CPM supuesto atento de partido
  supuesto de clausura supuesta **$22,21** supuesto, bajo
  supuesta la referencia supuesta $25 supuesto; la
  ceremonia supuesta fuera supuesta del CPM supuesto.
  Distinto del partido supuesto inaugural supuesto (ola 84).
- **Derechos de datos del personal de lavandería /
  laundry staff data**
  (`crossover/laundry_staff_data_rights.py`, sección
  `#derechos-datos-personal-lavanderia`). **Ilustrativo
  etiquetado** (licencia supuesta $0,06 M supuestos,
  bruto supuesto inicial $0,24 M supuestos, adhesión
  supuesta declarada supuesta 42 % supuesto, crecimiento
  supuesto 3 % supuesto, plazo supuesto 6 años
  supuestos): PV supuesto de la participación supuesta
  **$0,047 M** supuestos, bajo supuesta la licencia
  supuesta; la de equilibrio es 53,7 % supuesto.
  Distinto del personal supuesto de limpieza supuesta
  (ola 84).
- **Índice maestro** a **885 piezas, olas 1–95**
  (`docs/catalog.js`): finanzas ola 54 (CCXXXI dental price
  64,9 vol 35,1; CCXXXII commercial 91,57 education pair;
  CCXXXIII THD 3,24 vs ASEA 4,60; CCXXXIV SDOG 11,53 vs VYM
  11,94) y deporte ola 94 (368 entropy interval variance ≥9
  5,364; 369 entry level own-age WC A −6,04 <25; 370 intl
  designated week DiD mid −4,27; 371 entropy exact inning
  count platoon opposite-same late +0,186 early count),
  titulares tal como se suministraron. Finanzas ola 55 y
  deporte ola 95 siguen genéricas (en curso, sin
  inventar). **Ruta guiada** actualizada (manos×ronda en la
  ruta de ensamble; Kelly ninguno en blanco exactamente una
  mitad, partido de clausura y datos personal lavandería en
  la 3; texto olas 3–85) y **glosario** a 497 términos.
- **Pulido ronda 82 + hub**: el hero animado pasa a la
  tabla real favorito R contra rival R por ronda del torneo,
  con el valor escrito en cada barra; contadores a 885
  piezas, 95 olas y 497 términos; ticker con los titulares
  reales nuevos; foco visible en rutas guiadas, tarjetas
  hermanas y marca del hub, cifras tabulares en números
  grandes y chicos, tarjetas del catálogo y rutas legibles
  al imprimir. Tema claro/oscuro, catálogo con
  orden/tarjetas/sparklines (696 sparklines de números
  reales), atajos y `prefers-reduced-motion` se quedan
  como estaban.
- **Copy legacy humanizado** (skill humanizer, lote
  nuevo): los dos primeros puntos de la agenda de cruces
  reescritos en voz directa, dato concreto primero, sin
  cambiar cifras, fechas, fuentes ni disclaimers.
- **Carpeta madre por deporte** (steer de Eduardo,
  09:58 CST): el hub sigue enlazando directo a cada
  sección de Sports Analytics, Fútbol, NFL, MLB,
  Tenis, F1 y NBA (bloqueado, declarado) en
  `sports-analytics/futbol/`, `/nfl/`, `/mlb/`,
  `/tenis/`, `/f1/` y `/nba/` (URLs limpias, steer
  10:30 CST), con tira visible bajo los contadores y
  enlaces en el pie. Las secciones están construidas
  en local con el push en cola: todavía no en vivo,
  declarado en la propia tira.
  (4, sin publicar; nada se publica sin aprobación de
  Eduardo).

## Estructura

`f1/ football/ nba/ nfl/ mlb/ finance/` dominios · `kelly/` pieza insignia · `calibration/` ola 2 · `draft/` y `franchise/` ola 3 · `crossover/` olas 4–85 · `tools/` auditoría a11y ·
`docs/` sitio · `tests/` tests.

## Disclaimer

Ejercicio académico y educativo sobre probabilidad y tamaño de posición.
**No es consejo de apuesta ni de inversión**, ni recomendación de apostar
o invertir en nada. Las simulaciones suponen probabilidades conocidas que
en la realidad nadie conoce. Datos deportivos con atribución según la
licencia de cada fuente.
