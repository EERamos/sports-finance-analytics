"use strict";
/* Indice maestro (ola 86): todas las piezas de los tres
   repos, olas 1-96. Olas 1-2 publicadas; olas 3-86
   construidas y auditadas en local, push en cola de
   aprobacion. Finanzas 55 sigue generica (en curso, sin
   inventar) y deporte 96 es generica: todavia no hay
   titular que mostrar. */
const CATALOG =  [
 {
  "t": "Backtest honesto de SOXL con 3 señales",
  "r": "Finanzas",
  "w": 1,
  "s": "Publicado",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "costos, drawdown, corte 2026-12-11",
  "k": "soxl backtest timing sharpe"
 },
 {
  "t": "El decaimiento del apalancamiento 3×",
  "r": "Finanzas",
  "w": 1,
  "s": "Publicado",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "por qué un ETF 3× no es «3 veces el índice»",
  "k": "decay etf apalancado volatilidad"
 },
 {
  "t": "Rotación sectorial XLP / XLK",
  "r": "Finanzas",
  "w": 1,
  "s": "Publicado",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "defensivas contra tecnología, medido",
  "k": "xlp xlk rotacion sectores"
 },
 {
  "t": "Drawdowns: anatomía de las caídas",
  "r": "Finanzas",
  "w": 2,
  "s": "Publicado",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SPY −55,2 % en 2009; SOXL −90,5 %",
  "k": "drawdown recuperacion spy"
 },
 {
  "t": "Correlaciones que cambian cuando importa",
  "r": "Finanzas",
  "w": 2,
  "s": "Publicado",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "TLT cubre en unas crisis y en otras no",
  "k": "correlacion crisis tlt cobertura"
 },
 {
  "t": "Volatilidad realizada vs. implícita (VIX)",
  "r": "Finanzas",
  "w": 2,
  "s": "Publicado",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "prima de volatilidad desde 1993",
  "k": "vix prima volatilidad implicita"
 },
 {
  "t": "DCF: sensibilidad de una empresa ficticia",
  "r": "Finanzas",
  "w": 3,
  "s": "Ilustrativo · en curso",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "modelo ilustrativo; 55,7 % del valor es terminal",
  "k": "dcf wacc valor terminal"
 },
 {
  "t": "Estructura temporal del VIX y payoffs de opciones",
  "r": "Finanzas",
  "w": 3,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VIX9D…VIX6M reales al 2026-12-11",
  "k": "vix contango opciones payoff"
 },
 {
  "t": "Kelly sobre la estrategia SOXL",
  "r": "Finanzas",
  "w": 3,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "f*≈0,99 in-sample; media Kelly doma el drawdown",
  "k": "kelly soxl tamano posicion"
 },
 {
  "t": "Volatility targeting en SPY y SOXL",
  "r": "Finanzas",
  "w": 4,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "mismo mecanismo, dos veredictos",
  "k": "vol targeting riesgo peso"
 },
 {
  "t": "Griegas Black-Scholes",
  "r": "Finanzas",
  "w": 4,
  "s": "Ilustrativo · en curso",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "modelo etiquetado, sin datos de mercado",
  "k": "griegas delta theta vega opciones"
 },
 {
  "t": "Concentración: HHI y posiciones efectivas",
  "r": "Finanzas",
  "w": 4,
  "s": "Ilustrativo · en curso",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "pesos del lector; HHI ignora correlaciones",
  "k": "hhi concentracion cartera"
 },
 {
  "t": "Momentum sectorial 12-1: la señal y el peaje",
  "r": "Finanzas",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "bate a SPY, pierde contra equiponderar",
  "k": "momentum sectores turnover costos"
 },
 {
  "t": "La curva de tipos y sus inversiones",
  "r": "Finanzas",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "spread 10a−3m +0,64 pp al corte",
  "k": "curva tipos inversion spread"
 },
 {
  "t": "Peso/dólar: SPY en MXN",
  "r": "Finanzas",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "el tipo de cambio como amortiguador (y al revés)",
  "k": "mxn peso dolar spy tipo cambio"
 },
 {
  "t": "Retiro Monte Carlo: cuánto puedes retirar",
  "r": "Finanzas",
  "w": 5,
  "s": "Ilustrativo · en curso",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "modelo lognormal etiquetado, semilla compartida",
  "k": "retiro monte carlo jubilacion"
 },
 {
  "t": "Dividendos vs. recompra, oro/bitcoin, eventos FOMC y tax-loss harvesting",
  "r": "Finanzas",
  "w": 6,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ola 6: datos reales corte 2026-12-11; TLH modelo etiquetado; aún no en vivo",
  "k": "dividendos recompra oro bitcoin fomc tax loss ola 6 finanzas"
 },
 {
  "t": "La final que el xG vio antes que el marcador",
  "r": "Deporte",
  "w": 1,
  "s": "Publicado",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "Argentina–Francia 2022, tiro a tiro (StatsBomb)",
  "k": "xg final mundial argentina francia"
 },
 {
  "t": "El torneo entero en xG",
  "r": "Deporte",
  "w": 1,
  "s": "Publicado",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "los 7 partidos de Argentina y Francia",
  "k": "xg torneo mundial"
 },
 {
  "t": "Redes de pases y progresión",
  "r": "Deporte",
  "w": 2,
  "s": "Publicado",
  "u": "https://eeramos.github.io/sports-analytics/pases.html",
  "n": "560 pases de Argentina contra 434 (StatsBomb)",
  "k": "pases red progresion"
 },
 {
  "t": "NFL: EPA por dropback",
  "r": "Deporte",
  "w": 2,
  "s": "Publicado",
  "u": "https://eeramos.github.io/sports-analytics/nfl.html",
  "n": "2026 semanas 1–14 (nflverse)",
  "k": "nfl epa quarterback purdy"
 },
 {
  "t": "MLB: velocidad de salida vs. resultados",
  "r": "Deporte",
  "w": 2,
  "s": "Publicado",
  "u": "https://eeramos.github.io/sports-analytics/mlb.html",
  "n": "123 430 batazos Statcast 2026",
  "k": "mlb exit velocity statcast"
 },
 {
  "t": "Tenis ATP: Elo, saque y resto",
  "r": "Deporte",
  "w": 3,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "31 860 partidos, Sackmann CC BY-NC-SA, corte 2026-05-25",
  "k": "tenis elo sinner alcaraz saque resto"
 },
 {
  "t": "Expected threat (xT), Mundial 2022",
  "r": "Deporte",
  "w": 3,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "rejilla 16×12, 64 partidos StatsBomb",
  "k": "xt amenaza futbol"
 },
 {
  "t": "NFL: el cuarto down, medido",
  "r": "Deporte",
  "w": 3,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "modelo EP propio 2021–2026 (nflverse)",
  "k": "cuarto down fourth down ep"
 },
 {
  "t": "Presión y definición (PPDA + xG)",
  "r": "Deporte",
  "w": 4,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "México PPDA 8,79; Países Bajos +5,01 goles−xG",
  "k": "ppda presion definicion"
 },
 {
  "t": "Edad y superficie en el tenis ATP",
  "r": "Deporte",
  "w": 4,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pico Elo mediano a los 28,2 años",
  "k": "tenis edad superficie arcilla"
 },
 {
  "t": "La edad del QB (NFL)",
  "r": "Deporte",
  "w": 4,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "116 291 dropbacks por edad exacta",
  "k": "qb edad nfl envejecimiento"
 },
 {
  "t": "Porteros: goles evitados con PSxG propio",
  "r": "Deporte",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "Livaković +2,36; sin penales ni tandas",
  "k": "porteros psxg goles evitados"
 },
 {
  "t": "Clutch ATP: tiebreak y set decisivo",
  "r": "Deporte",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "Djokovic 67,4 % en tiebreaks",
  "k": "clutch tiebreak break points tenis"
 },
 {
  "t": "La edad del RB (NFL)",
  "r": "Deporte",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "mejor temporada mediana a los 25,2 años",
  "k": "rb running back edad"
 },
 {
  "t": "Arsenal y whiff (MLB)",
  "r": "Deporte",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "711 586 lanzamientos Statcast",
  "k": "arsenal whiff slider splitter mlb"
 },
 {
  "t": "F1: ritmo corregido, método y simulador",
  "r": "Deporte",
  "w": 5,
  "s": "Método listo · en curso",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "sin datos F1: falta inyectar credenciales por flujo seguro",
  "k": "f1 formula 1 ritmo fastf1"
 },
 {
  "t": "NBA: eficiencia por zona de tiro",
  "r": "Deporte",
  "w": 2,
  "s": "Bloqueado",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "stats.nba.com bloquea esta red; cero números",
  "k": "nba tiro bloqueado"
 },
 {
  "t": "Balón parado WC2022, segundo saque ATP y targets WR NFL",
  "r": "Deporte",
  "w": 6,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ola 6: StatsBomb, Sackmann CC BY-NC-SA y nflverse; aún no en vivo",
  "k": "corners balon parado segundo saque wr targets ola 6 deporte"
 },
 {
  "t": "Simulador de Kelly y tamaño de posición",
  "r": "Cruces",
  "w": 1,
  "s": "Publicado",
  "u": "#kelly",
  "n": "Monte Carlo con semilla y error de estimación",
  "k": "kelly bankroll apuesta tamano"
 },
 {
  "t": "Probabilidad implícita y overround",
  "r": "Cruces",
  "w": 1,
  "s": "Publicado",
  "u": "#cuotas",
  "n": "qué probabilidad esconde una cuota",
  "k": "cuotas overround margen implicita"
 },
 {
  "t": "Calibración y sesgo favorito-longshot",
  "r": "Cruces",
  "w": 2,
  "s": "Publicado · simulación",
  "u": "#calibracion",
  "n": "verdad conocida; sin cuotas reales por términos de la fuente",
  "k": "calibracion longshot favorito simulacion"
 },
 {
  "t": "Eficiencia salarial: método y calculadora",
  "r": "Cruces",
  "w": 2,
  "s": "Planeado",
  "u": "#nomina",
  "n": "sin rankings hasta verificar licencia de nóminas",
  "k": "nomina salario eficiencia payroll"
 },
 {
  "t": "El draft como opción real",
  "r": "Cruces",
  "w": 3,
  "s": "En curso · push en cola",
  "u": "#draft",
  "n": "curva 1980–2015, nflverse/PFR CC-BY 4.0",
  "k": "draft opcion real nfl w_av"
 },
 {
  "t": "¿Cuánto vale una franquicia?",
  "r": "Cruces",
  "w": 3,
  "s": "Método · en curso",
  "u": "#franquicias",
  "n": "múltiplos ilustrativos; transacciones citadas, sin tabla inventada",
  "k": "franquicia valoracion multiplos chelsea"
 },
 {
  "t": "¿Cómo se califica una probabilidad? Brier y log score",
  "r": "Cruces",
  "w": 4,
  "s": "En curso · push en cola",
  "u": "#scoring",
  "n": "validación real del Elo de tenis citada (n=3 649)",
  "k": "brier log score scoring calibracion"
 },
 {
  "t": "El Elo es un precio",
  "r": "Cruces",
  "w": 4,
  "s": "En curso · push en cola",
  "u": "#elo",
  "n": "volatilidad y drawdown Elo reales derivados",
  "k": "elo precio volatilidad drawdown"
 },
 {
  "t": "El atleta es un activo sin diversificar",
  "r": "Cruces",
  "w": 4,
  "s": "Ilustrativo · en curso",
  "u": "#seguro",
  "n": "seguro de carrera con supuestos del lector",
  "k": "seguro atleta carrera lesion"
 },
 {
  "t": "Un cuadro hipotético, probabilidades exactas",
  "r": "Cruces",
  "w": 5,
  "s": "En curso · push en cola",
  "u": "#cuadro",
  "n": "DP exacto sobre Elo real + 2 comodines ilustrativos",
  "k": "cuadro bracket torneo elo sinner"
 },
 {
  "t": "Salary cap e impuesto de lujo",
  "r": "Cruces",
  "w": 5,
  "s": "Ilustrativo · en curso",
  "u": "#cap",
  "n": "mecánica genérica; ninguna liga ni nómina real",
  "k": "salary cap impuesto lujo nomina"
 },
 {
  "t": "Closing line value (CLV)",
  "r": "Cruces",
  "w": 5,
  "s": "Simulación · en curso",
  "u": "#clv",
  "n": "definición + simulación; sin cuotas reales",
  "k": "clv closing line value cierre"
 },
 {
  "t": "Diversificar con ratings: correlación Elo real",
  "r": "Cruces",
  "w": 6,
  "s": "En curso · push en cola",
  "u": "#portafolio",
  "n": "15 parejas, n=14–52; correlación media −0,04",
  "k": "diversificacion correlacion elo portafolio cartera"
 },
 {
  "t": "El premio esperado de un torneo (EV)",
  "r": "Cruces",
  "w": 6,
  "s": "Ilustrativo · en curso",
  "u": "#premio",
  "n": "probabilidades exactas, bolsa ilustrativa del lector",
  "k": "premio torneo ev valor esperado bolsa"
 },
 {
  "t": "Seguro y cobertura para equipos",
  "r": "Cruces",
  "w": 6,
  "s": "Ilustrativo · en curso",
  "u": "#cobertura",
  "n": "riesgo de base: cubrir no es eliminar",
  "k": "cobertura hedge seguro equipo basis"
 },
 {
  "t": "Glosario quant-deporte",
  "r": "Cruces",
  "w": 6,
  "s": "En curso · push en cola",
  "u": "glosario.html",
  "n": "los términos de los tres sitios, en español llano",
  "k": "glosario definiciones terminos"
 },
 {
  "t": "Índice maestro buscable (esta sección)",
  "r": "Cruces",
  "w": 6,
  "s": "En curso · push en cola",
  "u": "#indice",
  "n": "filtro por texto, repo, ola y estado",
  "k": "indice buscar catalogo"
 },
 {
  "t": "Factores, escalera de bonos, modelo Fed y glidepaths",
  "r": "Finanzas",
  "w": 7,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ola 7: datos reales corte 2026-12-11; Shiller hasta 2023-06; aún no en vivo",
  "k": "ola 7 finanzas"
 },
 {
  "t": "Cambios WC2022, primer saque ATP, línea ofensiva NFL y bullpen MLB",
  "r": "Deporte",
  "w": 7,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ola 7: StatsBomb, Sackmann CC BY-NC-SA, nflverse y Statcast; aún no en vivo",
  "k": "ola 7 deporte"
 },
 {
  "t": "Momentum o reversión en el Elo",
  "r": "Cruces",
  "w": 7,
  "s": "En curso · push en cola",
  "u": "#momentum",
  "n": "real derivado: 1 mes −0,02 (n=197); 3 meses −0,26 (n=75)",
  "k": "momentum reversion media elo tenis"
 },
 {
  "t": "Subastas de draft: sombrear la puja",
  "r": "Cruces",
  "w": 7,
  "s": "Simulación · en curso",
  "u": "#subasta",
  "n": "equilibrio v·(n−1)/n y maldición del ganador, simulador etiquetado",
  "k": "subasta auction draft faab puja maldicion ganador"
 },
 {
  "t": "Derechos de medios: la anualidad de la liga",
  "r": "Cruces",
  "w": 7,
  "s": "Método · en curso",
  "u": "#medios",
  "n": "metodología + calculadora ilustrativa; sin cifras de contratos",
  "k": "derechos medios tv anualidad renovacion"
 },
 {
  "t": "Estacionalidad, REITs/commodities, convertibles/preferentes y TIPS",
  "r": "Finanzas",
  "w": 8,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ola 8 hermana en construcción local; aún no en vivo",
  "k": "ola 8 finanzas"
 },
 {
  "t": "Defensa WC2022, estilos ATP, zona roja NFL y framing proxy MLB",
  "r": "Deporte",
  "w": 8,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ola 8 hermana en construcción local; aún no en vivo",
  "k": "ola 8 deporte"
 },
 {
  "t": "Elo contra el mercado: eficiencia",
  "r": "Cruces",
  "w": 8,
  "s": "Simulación · en curso",
  "u": "#eficiencia",
  "n": "desacuerdo no es ventaja; sin cuotas reales, cuotas del lector",
  "k": "eficiencia mercado elo edge ventaja cierre"
 },
 {
  "t": "Diseñar un torneo: el formato y el mérito",
  "r": "Cruces",
  "w": 8,
  "s": "Simulación · en curso",
  "u": "#formato",
  "n": "eliminatoria vs liga sobre Elo real citado + comodines ilustrativos",
  "k": "formato torneo liga eliminatoria diseno bracket"
 },
 {
  "t": "Capital humano del atleta: VPN ilustrativo",
  "r": "Cruces",
  "w": 8,
  "s": "Ilustrativo · en curso",
  "u": "#capital-humano",
  "n": "flujo corto con riesgo de corte; ningún salario real",
  "k": "capital humano vpn atleta salario duracion"
 },
 {
  "t": "Internacional/EM, efectivo real, covered call y spreads de crédito",
  "r": "Finanzas",
  "w": 9,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ola 9 hermana en construcción local; aún no en vivo",
  "k": "ola 9 finanzas"
 },
 {
  "t": "Formaciones WC2022, zurdos/altura ATP, play-action NFL y robo de base MLB",
  "r": "Deporte",
  "w": 9,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ola 9 hermana en construcción local; aún no en vivo",
  "k": "ola 9 deporte"
 },
 {
  "t": "Futuros y opciones sobre un Elo",
  "r": "Cruces",
  "w": 9,
  "s": "Simulación · en curso",
  "u": "#elo-opciones",
  "n": "mercado hipotético Bachelier; anclas reales citadas, σ 31-42",
  "k": "opciones futuros elo bachelier call put delta"
 },
 {
  "t": "El margen de la casa según el mercado",
  "r": "Cruces",
  "w": 9,
  "s": "Simulación · en curso",
  "u": "#margen-mercado",
  "n": "overround crece con los resultados; sin cuotas reales",
  "k": "margen overround casa futuros hold mercado"
 },
 {
  "t": "El equipo como portafolio de contratos",
  "r": "Cruces",
  "w": 9,
  "s": "Método · en curso",
  "u": "#contratos",
  "n": "concentración HHI, duración y flexibilidad; ilustrativo",
  "k": "contratos portafolio hhi garantizado duracion plantilla"
 },
 {
  "t": "Regímenes de inflación, dólar, prima de volatilidad y convexidad",
  "r": "Finanzas",
  "w": 10,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ola 10 hermana en construcción local; aún no en vivo",
  "k": "ola 10 finanzas"
 },
 {
  "t": "Árbitros WC2022, retiros ATP, dos minutos NFL y ángulo MLB",
  "r": "Deporte",
  "w": 10,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ola 10 hermana en construcción local; aún no en vivo",
  "k": "ola 10 deporte"
 },
 {
  "t": "Diseñar un torneo de predicción",
  "r": "Cruces",
  "w": 10,
  "s": "Simulación · en curso",
  "u": "#torneo-prediccion",
  "n": "premio al ganador premia varianza: el extremo gana el torneo corto",
  "k": "torneo prediccion scoring brier log winner take all diseno"
 },
 {
  "t": "El patrocinio como opción",
  "r": "Cruces",
  "w": 10,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio",
  "n": "base fija + bono call sobre audiencia; ningún contrato real",
  "k": "patrocinio endorsement opcion call bono marca atleta"
 },
 {
  "t": "Paridad competitiva: la NFL medida",
  "r": "Cruces",
  "w": 10,
  "s": "En curso · push en cola",
  "u": "#paridad",
  "n": "Noll-Scully 1,31-1,77 y Gini 2021-2025, nflverse real",
  "k": "paridad liga noll scully gini nfl equilibrio competitivo"
 },
 {
  "t": "Desempleo y recesión: la regla de Sahm",
  "r": "Finanzas",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "UNRATE 4,0 % (2026-11), Sahm −0,03 pp, claims 191,8 mil; 12/14 episodios Sahm con recesión NBER",
  "k": "desempleo unrate sahm recesion claims nber"
 },
 {
  "t": "Vivienda: inicios, permisos e hipoteca",
  "r": "Finanzas",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "starts 1.309 mil SAAR (2026-10), permisos −8,5 % interanual, hipoteca 7,23 %",
  "k": "vivienda housing starts permisos hipoteca mortgage"
 },
 {
  "t": "Sentimiento del consumidor en mínimos",
  "r": "Finanzas",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "UMCSENT 48,0: percentil 0,3 desde 1978",
  "k": "sentimiento consumidor umcsent michigan confianza"
 },
 {
  "t": "Deuda de margen FINRA",
  "r": "Finanzas",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "$1.360,7 mil M (2026-11), −9,4 % vs pico 2026-06; corr. interanual vs SPY 0,80",
  "k": "finra deuda margen margin debt apalancamiento spy"
 },
 {
  "t": "Penales y la espera VAR: Mundial 2022",
  "r": "Deporte",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "23 penales, 17 goles; espera <150 s: 13/13, 150 s o más: 4/10 (StatsBomb)",
  "k": "penales var espera mundial 2022 conversion"
 },
 {
  "t": "Momentum en el set decisivo ATP",
  "r": "Deporte",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "residuo +2,67 por 100 sobre lo esperado por ranking (Sackmann CC BY-NC-SA)",
  "k": "tenis atp set decisivo momentum residuo"
 },
 {
  "t": "NFL: la primera posesión en tiempo extra",
  "r": "Deporte",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "gana 61,9 % sin empates (nflverse); sin dato del sorteo, proxy observable",
  "k": "nfl overtime tiempo extra primera posesion moneda"
 },
 {
  "t": "MLB: efectos de parque en jonrones",
  "r": "Deporte",
  "w": 11,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ATH observado/esperado 1,31; COL residuo de distancia +21,2 ft (Statcast)",
  "k": "mlb jonrones parque park factor distancia statcast"
 },
 {
  "t": "Inflación y deflación del Elo",
  "r": "Cruces",
  "w": 11,
  "s": "Simulación · en curso",
  "u": "#inflacion-elo",
  "n": "suma cero jugando; la media deriva por recambio y K asimétrico",
  "k": "elo inflacion deflacion media pool recambio recentrar deriva"
 },
 {
  "t": "Precio dinámico de boletos",
  "r": "Cruces",
  "w": 11,
  "s": "Ilustrativo · en curso",
  "u": "#boletos",
  "n": "inventario perecedero, demanda isoelástica, precio clearing",
  "k": "boletos tickets precio dinamico elasticidad capacidad clearing estadio"
 },
 {
  "t": "La comisión del agente: la base manda",
  "r": "Cruces",
  "w": 11,
  "s": "Método · en curso",
  "u": "#agente",
  "n": "nominal vs garantizado vs PV esperado: alineación de incentivos",
  "k": "agente comision fee contrato garantizado nominal incentivos"
 },
 {
  "t": "Prima por plazo y la curva: la inversión que no avisó",
  "r": "Finanzas",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "10a−2a +0,14 pp; prima por plazo ACM 0,90 %; inversión 2022–25, falsa alarma de 24 meses",
  "k": "prima plazo term premium curva acm inversion 10y 2y recesion"
 },
 {
  "t": "Prima de riesgo de la bolsa: el modelo de Gordon al revés",
  "r": "Finanzas",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "dividend yield SPY 1,075 %; crecimiento implícito g* 3,855 %; CAPE stale 2023-09 declarado",
  "k": "gordon prima riesgo equity risk premium spy yield crecimiento cape"
 },
 {
  "t": "Small-cap y value: dos décadas de rezago",
  "r": "Finanzas",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "IWM/SPY −44,7 % vs 2011; IWD/IWF −51,9 % vs 2006",
  "k": "small cap value iwm spy iwd iwf factor rezago"
 },
 {
  "t": "Petróleo y energía: el spike que no tumba a la bolsa",
  "r": "Finanzas",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "WTI $84,21; tras spikes de petróleo, SPY mediana +3,03 %",
  "k": "petroleo wti xle energia spike spy sector"
 },
 {
  "t": "Transición en el Mundial 2022: el xG por tiro",
  "r": "Deporte",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "transición 0,114 vs 0,095 xG por tiro (StatsBomb)",
  "k": "futbol mundial 2022 transicion xg tiro contraataque statsbomb"
 },
 {
  "t": "Break points ATP: salvar menos de lo esperado",
  "r": "Deporte",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "salvados 61,1 % vs 64,0 % esperado (Sackmann)",
  "k": "tenis atp break point salvado esperado presion sackmann"
 },
 {
  "t": "Pateadores NFL: el gol de campo de 50 yardas",
  "r": "Deporte",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "desde 50 yardas aciertan 73,4 % (nflverse)",
  "k": "nfl pateador kicker gol de campo field goal 50 yardas distancia"
 },
 {
  "t": "MLB: la tercera vuelta contra el abridor",
  "r": "Deporte",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tercera vuelta +0,019 xwOBA (Statcast)",
  "k": "mlb tercera vuelta orden bateo abridor xwoba statcast"
 },
 {
  "t": "La ventaja de localía, como precio",
  "r": "Cruces",
  "w": 12,
  "s": "En curso · push en cola",
  "u": "#localia",
  "n": "NFL real 2021-2025: 53,9 % = 27,4 pts Elo = +388 pb (nflverse)",
  "k": "localia ventaja casa home elo puntos basicos cuota nfl"
 },
 {
  "t": "Mercado de predicción LMSR: liquidez subsidiada",
  "r": "Cruces",
  "w": 12,
  "s": "Ilustrativo · en curso",
  "u": "#lmsr",
  "n": "precios sin overround; pérdida máxima del creador b·ln(n)",
  "k": "lmsr mercado prediccion creador automatizado liquidez impacto subsidio"
 },
 {
  "t": "El valor de la siembra",
  "r": "Cruces",
  "w": 12,
  "s": "Simulación · en curso",
  "u": "#siembra",
  "n": "DP exacto, ratings hipotéticos: semilla 1 +4,69 pp vs sorteo",
  "k": "siembra seeding cuadro sorteo favorito diseno torneo"
 },
 {
  "t": "Reparto de ingresos e impuesto de equilibrio",
  "r": "Cruces",
  "w": 12,
  "s": "Ilustrativo · en curso",
  "u": "#reparto",
  "n": "fondo común + impuesto al exceso: Gini 0,260 a 0,122, suma cero",
  "k": "reparto ingresos revenue sharing impuesto equilibrio gini liga paridad"
 },
 {
  "t": "Amplitud laboral: empleo en máximos, renuncias primero",
  "r": "Finanzas",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EPOP 80,7 % (percentil 93,7); las renuncias adelantan a los salarios, corr. 0,81",
  "k": "empleo epop amplitud laboral renuncias quits salarios"
 },
 {
  "t": "SLOOS: cuando el crédito se cierra",
  "r": "Finanzas",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "3 de 6 episodios terminaron en recesión; crédito corr. −0,78",
  "k": "sloos credito bancos estandares recesion"
 },
 {
  "t": "Equiponderado (RSP): la reversión que no llega",
  "r": "Finanzas",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "−24 % contra su pico de 2014, sin reversión",
  "k": "rsp equiponderado equal weight concentracion reversión"
 },
 {
  "t": "Cobre/oro: termómetro coincidente, no oráculo",
  "r": "Finanzas",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "percentil 6,0; coincidente, no predictivo",
  "k": "cobre oro ratio cobre-oro coincidente predictivo"
 },
 {
  "t": "Calibración del xG: Mundial 2022",
  "r": "Deporte",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "skill de Brier 19,8 %; autogoles excluidos (StatsBomb)",
  "k": "xg calibracion brier mundial 2022 statsbomb autogoles"
 },
 {
  "t": "Superficies ATP: especialistas de arcilla y de dura",
  "r": "Deporte",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "Darderi +11,86 en arcilla; Medvedev −11,18 (Sackmann)",
  "k": "tenis atp superficies arcilla dura darderi medvedev sackmann"
 },
 {
  "t": "NFL: la conversión de dos puntos",
  "r": "Deporte",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "EV dos puntos 0,964 vs punto extra 0,951 (nflverse)",
  "k": "nfl dos puntos conversion punto extra ev nflverse"
 },
 {
  "t": "MLB: platoon, la ventaja de la mano contraria",
  "r": "Deporte",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "+0,017 xwOBA, asimétrico (Statcast)",
  "k": "mlb platoon zurdo derecho xwoba statcast asimetrico"
 },
 {
  "t": "El descanso, como precio",
  "r": "Cruces",
  "w": 13,
  "s": "En curso · push en cola",
  "u": "#descanso",
  "n": "NFL real 2021-2025: más descanso gana 50,1 %; +0,84 pp/día no significativo (nflverse)",
  "k": "descanso rest diferencial viaje bye semana corta elo nfl precio"
 },
 {
  "t": "Kelly con apuestas correlacionadas",
  "r": "Cruces",
  "w": 13,
  "s": "Simulación · en curso",
  "u": "#kelly-correlacionado",
  "n": "rho=0,5: óptimo 6,6 % c/u vs 10,0 % ingenuo; rho=1 crecimiento ingenuo negativo",
  "k": "kelly correlacion apuestas correlacionadas tamano posicion conjunto rho"
 },
 {
  "t": "Diseñar la estructura de premios",
  "r": "Cruces",
  "w": 13,
  "s": "Simulación · en curso",
  "u": "#premios",
  "n": "convexidad r=2: EV favorito/débil 4,0×; el débil no paga la entrada (DP exacto, hipotético)",
  "k": "premios payout convexidad torneo entrada incentivo diseno bolsa"
 },
 {
  "t": "Incertidumbre del rating: el RD de Glicko",
  "r": "Cruces",
  "w": 13,
  "s": "Simulación · en curso",
  "u": "#incertidumbre-elo",
  "n": "mismo Elo, distinto RD: +100 pts cotiza 64,0 % o 59,5 % según incertidumbre",
  "k": "glicko rd incertidumbre rating desviacion banda precio elo"
 },
 {
  "t": "Reinicios en el Mundial 2022: saque de banda vs córner",
  "r": "Deporte",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "saque de banda 0,0029 xG/15 s vs córner 0,0347 (StatsBomb)",
  "k": "futbol mundial 2022 reinicios saque banda throw-in corner xg statsbomb"
 },
 {
  "t": "Tiebreaks ATP: ¿hay un jugador clutch?",
  "r": "Deporte",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "residual split-half r=0,005: sin habilidad clutch estable (Sackmann)",
  "k": "tenis atp tiebreak clutch split-half residual sackmann"
 },
 {
  "t": "Despejes NFL: el costo de no despejar",
  "r": "Deporte",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "0,098 EP por decisión dejados sobre la mesa (nflverse)",
  "k": "nfl despeje punt cuarta oportunidad ep expected points nflverse"
 },
 {
  "t": "Spray y defensa MLB: dónde cae la bola",
  "r": "Deporte",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "solo 2026, sin comparación con la prohibición del shift (Statcast)",
  "k": "mlb spray defensa shift posicionamiento statcast 2026"
 },
 {
  "t": "Viaje, husos y descanso, apilados como precio",
  "r": "Cruces",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "#viaje",
  "n": "localía 27,4 + descanso 5,9/día reales; precio por huso supuesto (sin coordenadas con licencia)",
  "k": "viaje husos horarios timezone descanso localia elo nfl precio"
 },
 {
  "t": "Parlay del mismo partido: la correlación cotiza",
  "r": "Cruces",
  "w": 14,
  "s": "Simulación · en curso",
  "u": "#parlay",
  "n": "cópula gaussiana: rho=0,4 conjunta 36,7 % vs 30,3 % producto; cuota justa 2,72",
  "k": "parlay mismo partido sgp correlacion copula gaussiana margen"
 },
 {
  "t": "Tabla de canje del draft, replicada de resultados",
  "r": "Cruces",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "#canje-draft",
  "n": "curva real 1980–2015 normalizada pick 1=1.000; canje hipotético 10 por 20+40: +41 % w_av",
  "k": "draft canje trade chart tabla picks valor surplus nflverse"
 },
 {
  "t": "El Elo como cadena de Markov",
  "r": "Cruces",
  "w": 14,
  "s": "Simulación · en curso",
  "u": "#elo-markov",
  "n": "estacionaria SD 99 pts; mezcla 21 periodos; vida media 3,1 (simulador)",
  "k": "elo markov cadena estacionaria mezcla mixing reversion"
 },
 {
  "t": "Compactez en el Mundial 2022: dónde nace el xG",
  "r": "Deporte",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "0,174 vs 0,037 xG/tiro según la compactez (StatsBomb)",
  "k": "futbol mundial 2022 compactez xg tiro statsbomb"
 },
 {
  "t": "Remontadas ATP: perder el primer set no es perder",
  "r": "Deporte",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "remontada 19,7 %; desde 0-2 en BO5, 6,2 % (Sackmann)",
  "k": "tenis atp remontadas comeback bo5 sackmann"
 },
 {
  "t": "Presión al QB en la NFL: el hit también cobra",
  "r": "Deporte",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "hit al QB: −0,234 EPA (nflverse)",
  "k": "nfl presion qb hit sack epa nflverse"
 },
 {
  "t": "Tipo de lanzamiento y conteo en la MLB",
  "r": "Deporte",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "recta de 4 costuras: 0,384 xwOBA al contacto (Statcast)",
  "k": "mlb pitcheo conteo 4-seam xwoba contacto statcast"
 },
 {
  "t": "xG como precio Poisson, con Dixon-Coles",
  "r": "Cruces",
  "w": 15,
  "s": "Simulación · en curso",
  "u": "#xg-poisson",
  "n": "λ 1,6/1,1, ρ=−0,10 supuesto: empate 27,3 % (3,67) vs 24,9 % sin corrección",
  "k": "xg poisson dixon-coles lambda 1x2 over empate precio futbol"
 },
 {
  "t": "Seguro de drawdown: stop-loss y trailing",
  "r": "Cruces",
  "w": 15,
  "s": "Simulación · en curso",
  "u": "#drawdown",
  "n": "trailing: DD mediano 75,0 % → 59,2 % por −12,7 % de crecimiento; stop-loss mediana 0,69×",
  "k": "drawdown stop-loss trailing bankroll kelly seguro prima crecimiento"
 },
 {
  "t": "El factor K óptimo del Elo, fuera de muestra",
  "r": "Cruces",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "#factor-k",
  "n": "ATP real 2015–2026: K=24 de validación, Brier test 0,21855 vs 0,21927 de K=32 (Sackmann)",
  "k": "elo factor k rating diseno brier validacion test tenis atp sackmann"
 },
 {
  "t": "Presupuesto de subasta por posición",
  "r": "Cruces",
  "w": 15,
  "s": "Ilustrativo · en curso",
  "u": "#presupuesto-subasta",
  "n": "marginales iguales: +1,4 % sobre repartir igual; λ precio sombra 0,21 (curvas inventadas)",
  "k": "subasta presupuesto posicion valor marginal water-filling asignacion fantasy"
 },
 {
  "t": "Balance del hogar: deuda tranquila, hipoteca cara",
  "r": "Finanzas",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "TDSP 11,11 %; hipoteca/ingreso 58,4 vs 99,9 en 2007",
  "k": "hogar deuda tdsp hipoteca ingreso balance fed"
 },
 {
  "t": "Manufactura: producción sin señal",
  "r": "Finanzas",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "IP +1,97 %; correlación forward −0,05; ISM muerto, declarado",
  "k": "manufactura produccion industrial ip ism correlacion"
 },
 {
  "t": "Carry en MXN: cobrar el diferencial, temer la correlación",
  "r": "Finanzas",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "diferencial 2,69 pp, percentil 5; correlación con SPY 0,57",
  "k": "carry mxn peso diferencial spy correlacion"
 },
 {
  "t": "VVIX y SKEW: miedo del miedo, sin pronóstico",
  "r": "Finanzas",
  "w": 14,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VVIX 106, SKEW 141; señal forward nula",
  "k": "vvix skew vix volatilidad skew cola"
 },
 {
  "t": "Leverage de win probability: qué jugada pesa",
  "r": "Cruces",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "#leverage-wp",
  "n": "NFL real 2021-2025: Q4 cerrado LI 2,00 vs paliza 0,08; top 1 % concentra 10,1 % del |WPA| (nflverse)",
  "k": "wpa leverage index win probability apalancamiento nfl jugada"
 },
 {
  "t": "Kelly en futuros y longshots",
  "r": "Cruces",
  "w": 16,
  "s": "Simulación · en curso",
  "u": "#kelly-longshot",
  "n": "sesgo supuesto 30 % a cuota 10: EV −27 %, Kelly 0; mismo ROI +5 % manda 20,0 % a 1,25 y 0,56 % a 10",
  "k": "kelly futuros longshot sesgo favorito-longshot tamano cuota"
 },
 {
  "t": "Decaimiento del rating por inactividad",
  "r": "Cruces",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "#decaimiento-elo",
  "n": "ATP real: vida media 8 años elegida en validación, Brier test 0,21771 vs 0,21855 sin decaer (Sackmann)",
  "k": "elo decaimiento inactividad vida media rating tenis atp sackmann"
 },
 {
  "t": "Portafolio de equipos entre ligas",
  "r": "Cruces",
  "w": 16,
  "s": "Ilustrativo · en curso",
  "u": "#portafolio-equipos",
  "n": "correlaciones supuestas: 20 equipos en 4 ligas, σ 0,38× y 6,8 efectivas vs 0,58× en una liga",
  "k": "portafolio equipos ligas diversificacion correlacion efectiva"
 },
 {
  "t": "Estado del marcador en el Mundial 2022: quién ataca tarde",
  "r": "Deporte",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "perdiendo 0,302 vs ganando 0,414 xG por 30 min finales",
  "k": "futbol mundial 2022 estado marcador game state xg trailing leading"
 },
 {
  "t": "Head-to-head ATP: el historial no predice",
  "r": "Deporte",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "resultado nulo: split-half −0,09",
  "k": "tenis atp head-to-head h2h historial nulo split-half"
 },
 {
  "t": "Garbage time en la NFL: jugadas sin palanca",
  "r": "Deporte",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "15,1 % de las jugadas, −0,056 EPA",
  "k": "nfl garbage time paliza epa jugadas"
 },
 {
  "t": "Consistencia de la velocidad de salida en la MLB",
  "r": "Deporte",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "p90 de exit velocity, r=0,91 entre mitades",
  "k": "mlb exit velocity ev consistencia p90 statcast"
 },
 {
  "t": "Cambio de orientación: el switch que vale xT",
  "r": "Deporte",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "switch 0,0040 xT; acarreo de Musiala 1,44",
  "k": "futbol cambio orientacion switch xt musiala acarreo carry"
 },
 {
  "t": "Ranking contra Elo: dos precios, casi el mismo acierto",
  "r": "Deporte",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "64,3 % vs 64,0 %; desacuerdos 49,4 %",
  "k": "tenis ranking elo acierto desacuerdos prediccion"
 },
 {
  "t": "Motion en la NFL: mover antes del snap",
  "r": "Deporte",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "uso 58,5 %; play-action + motion +0,049",
  "k": "nfl motion play-action pa snap epa"
 },
 {
  "t": "Barrel en la MLB: el contacto perfecto, reconstruido",
  "r": "Deporte",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "xwOBA 1,287 reconstruido, declarado",
  "k": "mlb barrel xwoba contacto reconstruido statcast"
 },
 {
  "t": "El margen también informa: multiplicador Elo",
  "r": "Cruces",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "#margen-elo",
  "n": "ATP real: α=0,4 de validación, Brier test 0,21717 vs 0,21771 sin margen (Sackmann)",
  "k": "elo margen victoria multiplicador mov sets tenis atp sackmann"
 },
 {
  "t": "Cobertura escalonada de un futuro de campeonato",
  "r": "Cruces",
  "w": 17,
  "s": "Simulación · en curso",
  "u": "#cobertura-futuro",
  "n": "supuestos del lector: $100 a 9,00, escalera bloquea +$222,6; todo en ronda 1, +$18,2",
  "k": "futuro campeonato cobertura hedge escalera beneficio bloqueado"
 },
 {
  "t": "Vida media de la eficiencia: descubrimiento de precio",
  "r": "Cruces",
  "w": 17,
  "s": "Simulación · en curso",
  "u": "#descubrimiento-precio",
  "n": "noticia supuesta 50 %→65 %, H=30 min: EV +23,8 % en t=0, cero a los 68 min",
  "k": "eficiencia mercado vida media descubrimiento precio clv lmsr"
 },
 {
  "t": "Suavizado del salary cap y escrow",
  "r": "Cruces",
  "w": 17,
  "s": "Ilustrativo · en curso",
  "u": "#suavizado-cap",
  "n": "salto supuesto +35 %, tope 10 %: escrow pico $2,71 mil M, 37,1 % de la nómina",
  "k": "salary cap suavizado escrow deposito ingresos reparto"
 },
 {
  "t": "Duelos del Mundial 2022: el tackle no es el aéreo",
  "r": "Deporte",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "brecha de duelos: 5× en aéreo contra tackle",
  "k": "futbol mundial 2022 duelos tackle aereo statsbomb"
 },
 {
  "t": "Entrada al cuadro ATP: clasificar paga, invitar cuesta",
  "r": "Deporte",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "qualifier +4,25/100; wildcard −2,33",
  "k": "tenis atp cuadro qualifier wildcard entrada"
 },
 {
  "t": "Draft de QB en la NFL: el pick compra paciencia, no EPA",
  "r": "Deporte",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "el pick compra paciencia, no EPA",
  "k": "nfl draft quarterback qb pick epa paciencia"
 },
 {
  "t": "Rodados en la MLB: el suelo no batea jonrones",
  "r": "Deporte",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "HR en rodado 3,68 vs elevado 5,49",
  "k": "mlb rodados groundball flyball jonron hr"
 },
 {
  "t": "El Elo final apilado: K, decaimiento, margen y superficie",
  "r": "Cruces",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "#elo-final",
  "n": "ATP real: w=0,4 de validación, Brier test 0,21559 vs 0,21717 sin superficie (Sackmann)",
  "k": "elo final apilado superficie mezcla stack tenis atp sackmann"
 },
 {
  "t": "Kelly con error de estimación: shrinkage bayesiano",
  "r": "Cruces",
  "w": 18,
  "s": "Simulación · en curso",
  "u": "#kelly-shrinkage",
  "n": "supuestos: p̂ 58 % en n=50, posterior 52,7 %; plug-in 16,0 % crece −0,44 %, shrinkage 5,3 % crece +0,14 %",
  "k": "kelly error estimacion shrinkage bayesiano prior plug-in"
 },
 {
  "t": "El valor del bye en playoffs, exacto",
  "r": "Cruces",
  "w": 18,
  "s": "Simulación · en curso",
  "u": "#bye-playoffs",
  "n": "hipotético DP exacto: bye vale +8,5 pp a la semilla 1 y +9,2 pp a la 2 (paso 50)",
  "k": "playoffs bye descanso cuadro dp exacto siembra"
 },
 {
  "t": "Deducible óptimo para un equipo",
  "r": "Cruces",
  "w": 18,
  "s": "Ilustrativo · en curso",
  "u": "#deducible",
  "n": "ilustrativo: recargo 30 % y γ=2, óptimo d=$30 M, prima $0,78 M vs $3,90 M cobertura total",
  "k": "seguro deducible equipo recargo equivalente cierto crra"
 },
 {
  "t": "Fiscal: la deuda y su factura de intereses",
  "r": "Finanzas",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "deuda 121,19 % del PIB; intereses/ingresos 21,79 %",
  "k": "fiscal deuda pib intereses ingresos tesoro"
 },
 {
  "t": "Comercio: el déficit y su pass-through",
  "r": "Finanzas",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "balanza −921,7 mil M en 12 meses; pass-through 0,174",
  "k": "comercio balanza deficit pass-through aranceles"
 },
 {
  "t": "Energía limpia contra energía fósil",
  "r": "Finanzas",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "XLE 2,497× contra ICLN 0,426×",
  "k": "energia limpia xle icln renovable fosil"
 },
 {
  "t": "Correlación bono-acción según la inflación",
  "r": "Finanzas",
  "w": 15,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "+0,636 con inflación >6 % contra −0,303 en el resto",
  "k": "correlacion bono accion inflacion regimen 60/40"
 },
 {
  "t": "Construcción en el Mundial 2022: el xG llega con el reloj",
  "r": "Deporte",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "xG por tiro con pico 0,113 a los 10–20 s de la jugada (StatsBomb)",
  "k": "futbol mundial 2022 construccion xg tiro reloj posesion statsbomb"
 },
 {
  "t": "Fatiga ATP: la carga selecciona la forma",
  "r": "Deporte",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "carga +3,08/100 selecciona forma; proxy etiquetado",
  "k": "tenis atp fatiga carga forma proxy seleccion"
 },
 {
  "t": "Goal-line en la NFL: correr, no pasar",
  "r": "Deporte",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "carrera +0,140 vs pase −0,081 EPA; sneak +0,500",
  "k": "nfl goal-line carrera pase epa sneak yardas"
 },
 {
  "t": "Popup en la MLB: el elevado que persiste",
  "r": "Deporte",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "popup 7,4 %; persistencia 0,63",
  "k": "mlb popup elevado persistencia bateo"
 },
 {
  "t": "Capa de calibración sobre el Elo final: Platt e isotónica",
  "r": "Cruces",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "#calibracion-elo",
  "n": "ATP real: cruda ya calibrada (ECE test 0,56 pp); Platt e isotónica de validación empeoran el test (0,21565 y 0,21592 vs 0,21559)",
  "k": "elo calibracion platt isotonica pava ece brier tenis atp sackmann"
 },
 {
  "t": "Kelly con límite de stake de la casa",
  "r": "Cruces",
  "w": 19,
  "s": "Simulación · en curso",
  "u": "#kelly-limites",
  "n": "supuestos: tope $500 sobre bankroll $10.000 deja Kelly en 5,0 %; EV a la mitad, crecimiento al 74,9 %",
  "k": "kelly limite stake maximo casa tope bankroll crecimiento"
 },
 {
  "t": "Formato de serie 2-3-2, exacto",
  "r": "Cruces",
  "w": 19,
  "s": "Simulación · en curso",
  "u": "#formato-serie",
  "n": "hipotético DP exacto: el orden vale 0,0 pp y la asignación de sedes +1,9 pp (brecha y localía supuestas 50)",
  "k": "serie playoffs formato 2-3-2 2-2-1-1-1 localia dp exacto"
 },
 {
  "t": "Opción del jugador como put de Black-Scholes",
  "r": "Cruces",
  "w": 19,
  "s": "Ilustrativo · en curso",
  "u": "#opcion-jugador",
  "n": "ilustrativo: S $20 M, K $22 M, σ 35 % supuesta; put $3,46 M y P(ejercer) 63,0 % neutral al riesgo",
  "k": "opcion jugador put black-scholes contrato volatilidad team option call"
 },
 {
  "t": "Tercio final en el Mundial 2022: entrar por el centro",
  "r": "Deporte",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entrada central al tercio final: 0,0265 xG/entrada (StatsBomb)",
  "k": "futbol mundial 2022 tercio final central xg entrada statsbomb"
 },
 {
  "t": "Bajo techo en la ATP: el saque sube, la señal no persiste",
  "r": "Deporte",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "proxy bajo techo etiquetado: saque 65,0 vs 64,0; persistencia 0,05",
  "k": "tenis atp indoor bajo techo saque proxy persistencia"
 },
 {
  "t": "Blitz en la NFL: presión que casi no cobra",
  "r": "Deporte",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "blitz 28 % de las jugadas; EPA 0,006 contra 0,034 sin blitz",
  "k": "nfl blitz presion epa defensa"
 },
 {
  "t": "Velocidad de lanzamiento en la MLB: más rápido, menos daño",
  "r": "Deporte",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "xwOBA 0,373 a 90-93 mph contra 0,338 a 99+ mph",
  "k": "mlb velocidad lanzamiento pitcheo xwoba mph statcast"
 },
 {
  "t": "Ensamble Elo + ranking",
  "r": "Cruces",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "#ensamble-elo",
  "n": "ATP real: ranking solo 0,22222, pero w=0,15 de validación mejora el test 0,21555 → 0,21513",
  "k": "elo ensamble ranking promedio brier tenis atp sackmann"
 },
 {
  "t": "Kelly después de impuestos y comisiones",
  "r": "Cruces",
  "w": 20,
  "s": "Simulación · en curso",
  "u": "#kelly-impuestos",
  "n": "supuestos: impuesto 10 % y comisión 0,5 % dejan Kelly en 4,4 %; el ingenuo crece negativo",
  "k": "kelly impuesto comision drag bankroll crecimiento"
 },
 {
  "t": "El acantilado del descenso (DP)",
  "r": "Cruces",
  "w": 20,
  "s": "Ilustrativo · en curso",
  "u": "#descenso",
  "n": "ilustrativo DP 10 temporadas: acantilado $142,8 M (1,43×); P(descender) 80,3 % con supuestos",
  "k": "descenso ascenso relegation parachute dp valor estado"
 },
 {
  "t": "Piso dinámico de reventa de boletos",
  "r": "Cruces",
  "w": 20,
  "s": "Ilustrativo · en curso",
  "u": "#piso-reventa",
  "n": "ilustrativo: demanda débil supuesta, piso al facial vende 78,0 %; piso dinámico neta +7,4 %",
  "k": "boletos reventa piso precio dinamico sell-through plataforma"
 },
 {
  "t": "Productividad y costo laboral unitario",
  "r": "Finanzas",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "productividad +2,39 %; ULC 1,77 %",
  "k": "productividad costo laboral unitario ulc lxiv"
 },
 {
  "t": "Liquidez: M2 y balance de la Fed",
  "r": "Finanzas",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "M2 5,89 %; Fed 6,74 tn",
  "k": "liquidez m2 fed balance lxv"
 },
 {
  "t": "Asequibilidad de la vivienda en años",
  "r": "Finanzas",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "asequibilidad vivienda: 4,75 años",
  "k": "vivienda asequibilidad anos precio ingreso lxvi"
 },
 {
  "t": "Rendimientos internacionales con cobertura",
  "r": "Finanzas",
  "w": 16,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "hedged: Bund 4,90, JGB 5,31",
  "k": "rendimientos internacionales bund jgb hedged cobertura lxvii"
 },
 {
  "t": "El pase clave en el Mundial 2022: through, cutback o centro",
  "r": "Deporte",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pase clave WC2022: through 0,222 xG, cutback 0,152, centro 0,129",
  "k": "futbol mundial 2022 pase clave through cutback centro xg statsbomb"
 },
 {
  "t": "Formato Bo5 contra Bo3 en la ATP: el favorito cobra",
  "r": "Deporte",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "formato ATP: favorito +1,51 contra −3,00/100",
  "k": "tenis atp formato bo5 bo3 favorito sets"
 },
 {
  "t": "Tiro profundo en la NFL: dónde está el óptimo",
  "r": "Deporte",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tiro profundo NFL: +0,318 EPA; 15-19 óptimo",
  "k": "nfl tiro profundo pase epa optimo"
 },
 {
  "t": "Superficie del hit en la MLB: clasificar el contacto",
  "r": "Deporte",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "superficie del hit MLB: AUC 0,824",
  "k": "mlb hit superficie contacto auc statcast"
 },
 {
  "t": "Ensamble Elo + saque/resto",
  "r": "Cruces",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "#saque-resto",
  "n": "ATP real: saque/resto solo 0,21727, pero w=0,45 de validación mejora el test 0,21559 → 0,21395",
  "k": "elo ensamble saque resto serve return puntos tenis atp sackmann"
 },
 {
  "t": "Kelly con line shopping entre casas",
  "r": "Cruces",
  "w": 21,
  "s": "Simulación · en curso",
  "u": "#line-shopping",
  "n": "supuestos: mejor de 5 cuotas sube EV +7,0 % → +10,2 % y duplica el crecimiento",
  "k": "kelly line shopping mejor cuota casas precio bankroll"
 },
 {
  "t": "Diseño de lotería del draft, DP exacto",
  "r": "Cruces",
  "w": 21,
  "s": "Ilustrativo · en curso",
  "u": "#loteria-draft",
  "n": "ilustrativo DP exacto: prima de tanking 1,35 picks; 1,33 incluso con sorteo plano",
  "k": "draft loteria tanking pesos dp exacto diseno incentivos"
 },
 {
  "t": "Naming rights como anualidad concentrada",
  "r": "Cruces",
  "w": 21,
  "s": "Ilustrativo · en curso",
  "u": "#naming-rights",
  "n": "ilustrativo: fee supuesto $10 M a 20 años, nominal $268,7 M y PV esperado $122,3 M con hazard",
  "k": "naming rights estadio patrocinador anualidad hazard contraparte medios"
 },
 {
  "t": "El pie débil en el Mundial 2022",
  "r": "Deporte",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pie débil WC2022: 0,101 xG de selección",
  "k": "futbol mundial 2022 pie debil xg seleccion statsbomb"
 },
 {
  "t": "Tiebreak final en la ATP: el favorito",
  "r": "Deporte",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tiebreak final ATP: favorito 52,5 %",
  "k": "tenis atp tiebreak final favorito"
 },
 {
  "t": "Screen en la NFL: la jugada que resta",
  "r": "Deporte",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "screen NFL: −0,046 EPA",
  "k": "nfl screen pase epa"
 },
 {
  "t": "Persistencia del sweet spot en la MLB",
  "r": "Deporte",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "persistencia sweet MLB: r 0,265",
  "k": "mlb sweet spot persistencia contacto statcast"
 },
 {
  "t": "Primer toque en el Mundial 2022",
  "r": "Deporte",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "primer toque: 0,135 xG, 15,2 %",
  "k": "futbol mundial 2022 primer toque xg statsbomb"
 },
 {
  "t": "Hold en la ATP: sostener el saque",
  "r": "Deporte",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "hold ATP: 79,4 %, r 0,749",
  "k": "tenis atp hold saque persistencia"
 },
 {
  "t": "Tercer down en la NFL: la caída",
  "r": "Deporte",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tercer down NFL: 69,3 → 9,9 %",
  "k": "nfl tercer down conversion distancia"
 },
 {
  "t": "Fly jalado en la MLB: el daño",
  "r": "Deporte",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "fly jalado MLB: xwOBA 0,608",
  "k": "mlb fly jalado pulled xwoba statcast"
 },
 {
  "t": "Gran ensamble Elo + ranking + saque/resto",
  "r": "Cruces",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "#gran-ensamble",
  "n": "ATP real: pesos 0,50/0,05/0,45 de validación; test 0,21385 vs 0,21555 Elo solo",
  "k": "elo gran ensamble ranking saque resto simplex brier tenis atp sackmann"
 },
 {
  "t": "Kelly correlacionado con límites por casa",
  "r": "Cruces",
  "w": 22,
  "s": "Simulación · en curso",
  "u": "#kelly-limites-casa",
  "n": "supuestos: rho 0,5 y tope $500 dejan 5,00 %/apuesta; crecimiento 93,8 % del libre y el tope rescata al ingenuo",
  "k": "kelly correlacionado limites casa tope rho bankroll"
 },
 {
  "t": "Draft de expansión: a quién proteger",
  "r": "Cruces",
  "w": 22,
  "s": "Ilustrativo · en curso",
  "u": "#expansion-draft",
  "n": "ilustrativo exacto: proteger lo que el rival quiere pierde $10 M vs $15 M de la lista ingenua (K=7 supuesto)",
  "k": "expansion draft proteger lista necesidad rival subconjuntos"
 },
 {
  "t": "Parche de camiseta: impresiones a CPM",
  "r": "Cruces",
  "w": 22,
  "s": "Ilustrativo · en curso",
  "u": "#parche-camiseta",
  "n": "ilustrativo: valor de medios supuesto $0,90 M/año vs fee $1 M; CPM de equilibrio $27,78",
  "k": "parche camiseta jersey patrocinio cpm impresiones visibilidad"
 },
 {
  "t": "Crédito al consumo: nivel y rezago",
  "r": "Finanzas",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "crédito al consumo $5,224 tn; correlación con rezago 0,558",
  "k": "credito consumo hogares rezago lag lxix"
 },
 {
  "t": "Beneficios corporativos: la participación máxima",
  "r": "Finanzas",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "participación de beneficios corporativos: máximo 12,12 %",
  "k": "beneficios corporativos participacion share lxx"
 },
 {
  "t": "Deuda emergente: la beta del EMLC",
  "r": "Finanzas",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EMLC beta −1,105",
  "k": "deuda emergente emlc beta lxxi"
 },
 {
  "t": "Bitcoin: drawdown y correlación con QQQ",
  "r": "Finanzas",
  "w": 17,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "bitcoin −62,4 % desde su máximo; corr. con QQQ 0,466",
  "k": "bitcoin drawdown ath qqq correlacion lxxii"
 },
 {
  "t": "El rebote en el Mundial 2022: el segundo tiro",
  "r": "Deporte",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "rebote WC2022: segundo tiro 0,150 xG; sumar el xG doble-cuenta la jugada",
  "k": "futbol mundial 2022 rebote segundo tiro xg statsbomb"
 },
 {
  "t": "Doble falta en la ATP: el punto regalado",
  "r": "Deporte",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "doble falta ATP: 0,562 pts/DF",
  "k": "tenis atp doble falta saque puntos"
 },
 {
  "t": "Tempo en la NFL: el no-huddle",
  "r": "Deporte",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tempo NFL: residuo no-huddle +0,036",
  "k": "nfl tempo no-huddle residuo epa ritmo"
 },
 {
  "t": "Warning track en la MLB: casi jonrón",
  "r": "Deporte",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "warning track MLB: 3,86/100 flies",
  "k": "mlb warning track flies jonron statcast"
 },
 {
  "t": "¿La ganancia del gran ensamble es señal?",
  "r": "Cruces",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "#incertidumbre-ensamble",
  "n": "ATP real bootstrap pareado: vs Elo IC 95 % [0,000916, 0,002497]; vs Elo+saque/resto cruza cero, P≤0 4,6 %",
  "k": "bootstrap intervalo confianza brier gran ensamble incertidumbre tenis atp"
 },
 {
  "t": "Kelly con retiros fijos",
  "r": "Cruces",
  "w": 23,
  "s": "Simulación · en curso",
  "u": "#kelly-retiros",
  "n": "supuestos: retirar $500 cada 25 apuestas sube la ruina 0,0 % a 1,7 %; mediana $17.568 vs $24.305",
  "k": "kelly retiros bankroll ruina secuencia sequence risk"
 },
 {
  "t": "Agente libre: la maldición del ganador",
  "r": "Cruces",
  "w": 23,
  "s": "Ilustrativo · en curso",
  "u": "#agente-libre-subasta",
  "n": "ilustrativo: 6 postores supuestos, pujar tu señal gana 16,3 % y pierde $2,83 M/año al ganar",
  "k": "agente libre subasta valor comun maldicion ganador sombrear puja"
 },
 {
  "t": "Financiamiento público de un estadio",
  "r": "Cruces",
  "w": 23,
  "s": "Ilustrativo · en curso",
  "u": "#financiamiento-estadio",
  "n": "ilustrativo: aporte supuesto $300 M vs beneficio $15 M/año, VPN −$13,1 M al 5 %; equilibrio $15,68 M/año",
  "k": "estadio financiamiento publico vpn npv subsidio beneficio incremental"
 },
 {
  "t": "Colocación del tiro en el Mundial 2022",
  "r": "Deporte",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "colocación WC2022: poste 66,3 % vs centro 12,2 %",
  "k": "futbol mundial 2022 colocacion tiro poste centro statsbomb"
 },
 {
  "t": "Aces en la ATP: la persistencia",
  "r": "Deporte",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "aces ATP: r 0,936",
  "k": "tenis atp aces saque persistencia"
 },
 {
  "t": "Scramble del QB en la NFL",
  "r": "Deporte",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "scramble QB: +0,404 EPA",
  "k": "nfl scramble quarterback epa carrera"
 },
 {
  "t": "Línea en la MLB: persistencia débil",
  "r": "Deporte",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "línea MLB: persistencia r 0,198",
  "k": "mlb linea line drive persistencia statcast"
 },
 {
  "t": "Portero escoba: reclamar sin tiros",
  "r": "Deporte",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "portero escoba: claim, 0 tiros en 15 s",
  "k": "futbol portero escoba sweeper claim tiros"
 },
 {
  "t": "Ritmo por punto en la ATP",
  "r": "Deporte",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ritmo ATP: 42,3 s/punto, r 0,888",
  "k": "tenis atp ritmo punto segundos persistencia"
 },
 {
  "t": "RPO en la NFL: el pase",
  "r": "Deporte",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "RPO NFL, pase: +0,042",
  "k": "nfl rpo pase run pass option"
 },
 {
  "t": "Campo opuesto en la MLB con dos strikes",
  "r": "Deporte",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "opuesto MLB: 6,06/100 con dos strikes",
  "k": "mlb campo opuesto dos strikes statcast"
 },
 {
  "t": "¿Dónde gana el gran ensamble? Superficie y nivel",
  "r": "Cruces",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "#desglose-ensamble",
  "n": "ATP real test: dura contribuye +0,001154; la migaja vs Elo+S/R vive en arcilla (+0,000224) y es negativa en hierba y Grand Slam",
  "k": "ensamble desglose superficie nivel dura arcilla hierba grand slam brier tenis atp"
 },
 {
  "t": "Kelly fraccional: la tabla de robustez",
  "r": "Cruces",
  "w": 24,
  "s": "Simulación · en curso",
  "u": "#kelly-fraccional",
  "n": "supuestos p 55 % cuota 2,00: medio Kelly retiene 75 % del crecimiento y sobrevive a sobreestimar p 3 pp; el completo crece negativo",
  "k": "kelly fraccional medio cuarto robustez error estimacion crecimiento"
 },
 {
  "t": "Arbitraje salarial de oferta final",
  "r": "Cruces",
  "w": 24,
  "s": "Ilustrativo · en curso",
  "u": "#arbitraje-salarial",
  "n": "ilustrativo μ $10 M σ $2 M supuestos: equilibrio $12,51 M / $7,49 M, esperado $10 M con SD $2,51 M",
  "k": "arbitraje oferta final salario final offer equilibrio moderacion"
 },
 {
  "t": "Precio dinámico de renovación de abonos",
  "r": "Cruces",
  "w": 24,
  "s": "Ilustrativo · en curso",
  "u": "#renovacion-abonos",
  "n": "ilustrativo: subida uniforme +10 % baja el PV5 $2.886 → $2.772; dinámico +12 %/−5 % lo sube a $3.030",
  "k": "abonos renovacion precio dinamico churn segmentos elasticidad pv"
 },
 {
  "t": "Tasa de ahorro: percentil bajo, exceso nulo",
  "r": "Finanzas",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ahorro 4,1 %; percentil 8,6; exceso ≈0 (LXXIV)",
  "k": "ahorro tasa percentil exceso hogares lxxiv"
 },
 {
  "t": "Inventarios: la razón que coincide",
  "r": "Finanzas",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "inventarios 1,33; coincide (LXXV)",
  "k": "inventarios razon coincide empresas lxxv"
 },
 {
  "t": "Bonos municipales: el breakeven fiscal",
  "r": "Finanzas",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "municipales: breakeven 19 % (LXXVI)",
  "k": "municipales bonos breakeven fiscal impuestos lxxvi"
 },
 {
  "t": "High yield contra investment grade",
  "r": "Finanzas",
  "w": 18,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "HY vs IG: carry 6,20, precio −1,14 (LXXVII)",
  "k": "high yield investment grade hy ig carry precio credito lxxvii"
 },
 {
  "t": "Toques en el área en el Mundial 2022",
  "r": "Deporte",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "toques en el área WC2022: 22 % posesión; 92,9 % xG (100)",
  "k": "futbol mundial 2022 toques area posesion xg statsbomb"
 },
 {
  "t": "Dominancia en la ATP: Sinner",
  "r": "Deporte",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "dominancia ATP r 0,771; Sinner 1,482 (101)",
  "k": "tenis atp dominancia sinner rating"
 },
 {
  "t": "Timeouts en la NFL: el residuo proxy",
  "r": "Deporte",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "timeouts NFL: residuo +0,048 (proxy) (102)",
  "k": "nfl timeouts residuo proxy reloj"
 },
 {
  "t": "Primera entrada en la MLB",
  "r": "Deporte",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "primera entrada MLB: 0,379 xwOBA (103)",
  "k": "mlb primera entrada xwoba statcast"
 },
 {
  "t": "Pases progresivos",
  "r": "Deporte",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pases progresivos: 27 % (104)",
  "k": "futbol pases progresivos progresion"
 },
 {
  "t": "Ganar feo (win ugly)",
  "r": "Deporte",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "win ugly: 4,84 %; r 0,209 (105)",
  "k": "ganar feo win ugly persistencia"
 },
 {
  "t": "Jugadas explosivas en la NFL",
  "r": "Deporte",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "explosivas NFL: 9,62 % de jugadas = 38,8 % del EPA+ (106)",
  "k": "nfl jugadas explosivas epa concentracion"
 },
 {
  "t": "Contacto duro en la MLB",
  "r": "Deporte",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "contacto duro MLB: 38,93 % (107)",
  "k": "mlb contacto duro hard hit statcast"
 },
 {
  "t": "Los errores del gran ensamble: calibración por favorito",
  "r": "Cruces",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "#errores-ensamble",
  "n": "ATP real test: favorito 80–90 % predice 84,1 % y gana 88,9 %; peor 1 % = 3,3 % de la suma de Brier; mayor fallo p=4,4 %",
  "k": "ensamble errores calibracion favorito brier concentracion tenis atp"
 },
 {
  "t": "Kelly cuando la casa pone un mínimo",
  "r": "Cruces",
  "w": 25,
  "s": "Simulación · en curso",
  "u": "#kelly-minimo",
  "n": "supuestos bankroll $500 mínimo $100: el piso obliga a 2× Kelly y g cae a −0,014 %/apuesta; saltar gana a forzar",
  "k": "kelly apuesta minima bankroll piso tamano saltar"
 },
 {
  "t": "Reparto colectivo de ingresos (CBA)",
  "r": "Cruces",
  "w": 25,
  "s": "Ilustrativo · en curso",
  "u": "#reparto-cba",
  "n": "ilustrativo ingresos $10.000 M parte 50 % supuestos: cap $166,7 M/equipo; 1 pp = $100 M; shock −20 % con cap fijo sube la parte a 62,5 %",
  "k": "cba reparto ingresos convenio colectivo salary cap jugadores"
 },
 {
  "t": "El spread de la reventa de boletos: market maker",
  "r": "Cruces",
  "w": 25,
  "s": "Ilustrativo · en curso",
  "u": "#reventa-market-maker",
  "n": "ilustrativo valores $160/$60 α=30 % supuestos: ask $125 bid $95 spread $30; viaje redondo $52 con comisión 10 %",
  "k": "reventa boletos market maker spread bid ask seleccion adversa"
 },
 {
  "t": "Condiciones financieras: el NFCI",
  "r": "Finanzas",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "NFCI −0,422; recesión 7,2 → 67,5 % (LXXIX)",
  "k": "nfci condiciones financieras recesion probabilidad lxxix"
 },
 {
  "t": "Curva de Phillips salarial",
  "r": "Finanzas",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "Phillips salarial (ECI): pendiente estable (LXXX)",
  "k": "phillips salarial eci pendiente salarios inflacion lxxx"
 },
 {
  "t": "GDX: una beta que decae",
  "r": "Finanzas",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "GDX beta 1,809, decae (LXXXI)",
  "k": "gdx beta mineras oro decaimiento lxxxi"
 },
 {
  "t": "SCHD: 13,44 contra 14,38",
  "r": "Finanzas",
  "w": 19,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SCHD 13,44 vs 14,38 (LXXXII)",
  "k": "schd dividendos comparacion lxxxii"
 },
 {
  "t": "Salir jugando bajo presión en el Mundial 2022",
  "r": "Deporte",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "salida bajo presión WC2022: 69 vs 85,7 % (108)",
  "k": "futbol mundial 2022 salida presion statsbomb"
 },
 {
  "t": "El saque decisivo en la ATP",
  "r": "Deporte",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "saque decisivo ATP: paridad (proxy) (109)",
  "k": "tenis atp saque decisivo paridad proxy"
 },
 {
  "t": "Targets en zona roja en la NFL",
  "r": "Deporte",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "targets zona roja NFL: TE +0,230 (110)",
  "k": "nfl targets zona roja red zone tight end te"
 },
 {
  "t": "Batear con dos strikes en la MLB",
  "r": "Deporte",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "dos strikes MLB: EV −1,15 (111)",
  "k": "mlb dos strikes ev valor esperado statcast"
 },
 {
  "t": "Recalibrar al favorito: el arreglo fuera de muestra",
  "r": "Cruces",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "#recalibracion-ensamble",
  "n": "ATP real: a=1,15 de validación; test Brier 0,21385 → 0,21366, ECE 1,54 → 1,18 pp, exactitud igual",
  "k": "recalibracion favorito temperatura logit ensamble brier log loss tenis atp"
 },
 {
  "t": "Kelly cuando el stake se redondea a fichas",
  "r": "Cruces",
  "w": 26,
  "s": "Simulación · en curso",
  "u": "#kelly-fichas",
  "n": "supuestos bankroll $850 ficha $25: stake $85 → $75 retiene 98,6 % de g; hacia arriba $100 retiene 96,9 %",
  "k": "kelly fichas redondeo granularidad stake bankroll chip"
 },
 {
  "t": "El umbral del impuesto de lujo nace del reparto",
  "r": "Cruces",
  "w": 26,
  "s": "Ilustrativo · en curso",
  "u": "#impuesto-lujo-umbral",
  "n": "ilustrativo cap $166,7 M umbral $200 M nómina $230 M supuestos: impuesto $71,3 M, próximo $1 cuesta $4,25",
  "k": "impuesto lujo umbral luxury tax reparto cap redistribucion"
 },
 {
  "t": "Amortizar una licencia de asiento (PSL)",
  "r": "Cruces",
  "w": 26,
  "s": "Ilustrativo · en curso",
  "u": "#psl-amortizacion",
  "n": "ilustrativo PSL $25.000 a 30 años supuestos: línea recta $833/año contra costo equivalente $1.626/año",
  "k": "psl licencia asiento personal seat license amortizacion costo anual equivalente"
 },
 {
  "t": "Cabezazos en el Mundial 2022",
  "r": "Deporte",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "cabezazos WC2022: centro abierto 17 goles vs 10,64 xG; córner 2 vs 6,74 (112)",
  "k": "futbol mundial 2022 cabezazos centros corner xg statsbomb"
 },
 {
  "t": "La edad y el saque en la ATP",
  "r": "Deporte",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "edad saque ATP: meseta 21–28, sesgo de supervivencia declarado (113)",
  "k": "tenis atp edad saque servicio supervivencia"
 },
 {
  "t": "Fuera de la bolsa en la NFL",
  "r": "Deporte",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "fuera de la bolsa NFL: −0,130 vs +0,030 (114)",
  "k": "nfl fuera bolsa quarterback scramble epa"
 },
 {
  "t": "Velocidad de bate en la MLB",
  "r": "Deporte",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "velocidad de bate MLB: pendiente 0,917, techo 94,39 (115)",
  "k": "mlb velocidad bate bat speed statcast techo"
 },
 {
  "t": "Field tilt: territorio sin premio",
  "r": "Deporte",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "field tilt: perdiendo 58,9 de territorio, 54,5 de cuota xG (116)",
  "k": "futbol field tilt territorio xg marcador"
 },
 {
  "t": "La edad y el resto en la ATP",
  "r": "Deporte",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "edad resto ATP: meseta 36,4, caída desde los 37 (117)",
  "k": "tenis atp edad resto return envejecimiento"
 },
 {
  "t": "Cuarto cuarto en la NFL",
  "r": "Deporte",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "Q4 NFL: perdiendo, pase 73,1 % (118)",
  "k": "nfl cuarto cuarto q4 pase perdiendo guion"
 },
 {
  "t": "Longitud de swing en la MLB",
  "r": "Deporte",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "longitud de swing MLB: r=0,98, techo 90,89 (119)",
  "k": "mlb longitud swing bat speed correlacion statcast"
 },
 {
  "t": "¿La recalibración es señal? El intervalo",
  "r": "Cruces",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "#ic-recalibracion",
  "n": "ATP real bootstrap pareado: ganancia Brier test +0,000187, IC 95 % cruza cero, P≤0 12,0 %",
  "k": "bootstrap intervalo confianza recalibracion ensamble brier tenis atp"
 },
 {
  "t": "Kelly por tramos de bankroll",
  "r": "Cruces",
  "w": 27,
  "s": "Simulación · en curso",
  "u": "#kelly-tramos",
  "n": "supuestos λ 0,25/0,50/0,75: retiene 43,7/74,9/93,7 % de g; acantilado en $1.000 duplica el stake",
  "k": "kelly tramos bankroll lambda fraccion acantilado stake"
 },
 {
  "t": "Cuota de expansión contra dilución",
  "r": "Cruces",
  "w": 27,
  "s": "Ilustrativo · en curso",
  "u": "#cuota-expansion",
  "n": "ilustrativo fondo $9.000 M supuestos: reparto $300 M → $281,3 M; PV dilución $375 M vs cuota recibida $133,3 M",
  "k": "expansion cuota dilucion fondo comun franquicia incumbentes"
 },
 {
  "t": "Programar las ventanas de televisión",
  "r": "Cruces",
  "w": 27,
  "s": "Ilustrativo · en curso",
  "u": "#ventanas-tv",
  "n": "ilustrativo 16 partidos supuestos: asortativo $184,5 M vs azar $167,7 M (+10,0 %)",
  "k": "ventanas television broadcast prime programacion audiencia matching"
 },
 {
  "t": "PIB y GDPNow: el nowcast contra el dato (LXXXIV)",
  "r": "Finanzas",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PIB/GDPNow finanzas: MAE 1,38 (LXXXIV)",
  "k": "pib gdpnow nowcast mae crecimiento"
 },
 {
  "t": "Michigan: expectativas que extrapolan (LXXXV)",
  "r": "Finanzas",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "Michigan: 4,7 % extrapola (LXXXV)",
  "k": "michigan expectativas inflacion extrapolacion encuesta"
 },
 {
  "t": "XLF contra XLK: la beta cambia de signo (LXXXVI)",
  "r": "Finanzas",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "XLF/XLK: beta con signo roto (LXXXVI)",
  "k": "xlf xlk beta sectorial signo financiero tecnologia"
 },
 {
  "t": "Letras del Tesoro: la parte marketable (LXXXVII)",
  "r": "Finanzas",
  "w": 20,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "Letras del Tesoro: 22,51 % marketable (LXXXVII)",
  "k": "letras tesoro bills marketable deuda"
 },
 {
  "t": "El banquillo tardío en el Mundial 2022",
  "r": "Deporte",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "banquillo tardío WC2022: suplentes 56,8 % del xG desde el 75+ (120)",
  "k": "mundial wc2022 banquillo suplentes xg tardio"
 },
 {
  "t": "Altura, saque y resto en la ATP",
  "r": "Deporte",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "altura-resto ATP: +10 cm saque +2,5, resto −1,74 (121)",
  "k": "tenis atp altura saque resto serve return"
 },
 {
  "t": "Tush push en la NFL: el proxy",
  "r": "Deporte",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tush push proxy NFL: 81,8 % (122)",
  "k": "nfl tush push proxy corto yardaje"
 },
 {
  "t": "Squared-up en la MLB: el proxy",
  "r": "Deporte",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "squared-up MLB: 61,2 % proxy (123)",
  "k": "mlb squared up proxy contacto statcast"
 },
 {
  "t": "¿Los pesos del ensamble son estables por año?",
  "r": "Cruces",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "#pesos-por-ano",
  "n": "ATP real por año: Elo 0,40–0,60 estable; ranking 0,00–0,35 y saque/resto 0,20–0,55 bailan; 2026 parcial óptimo ranking 0,35",
  "k": "pesos ensamble estabilidad ano tenis atp simplex"
 },
 {
  "t": "Kelly cuando el bankroll sufre shocks",
  "r": "Cruces",
  "w": 28,
  "s": "Simulación · en curso",
  "u": "#kelly-shocks",
  "n": "simulación ρ supuesto +0,30: f* 7,55 % contra ingenuo 10 %; ρ −0,30 cobertura f* 11,91 %",
  "k": "kelly shock bankroll correlacion cobertura rho"
 },
 {
  "t": "El play-in mueve los acantilados",
  "r": "Cruces",
  "w": 28,
  "s": "Ilustrativo · en curso",
  "u": "#play-in",
  "n": "ilustrativo DP exacto: suma $44,0 M igual sin play-in; acantilado 8→9 $16,0→$10,2 M, 10→11 $0→$2,9 M",
  "k": "play-in siembra acantilado tanking incentivo dp"
 },
 {
  "t": "Concesiones: la elasticidad decide el signo",
  "r": "Cruces",
  "w": 28,
  "s": "Ilustrativo · en curso",
  "u": "#concesiones",
  "n": "ilustrativo ε supuesto −1,8: P* $6,75 vende 40.577 > cocina 25.000; factible $8,83 beneficio $145.852",
  "k": "concesiones elasticidad precio estadio mark-up capacidad"
 },
 {
  "t": "El primer gol en el Mundial 2022",
  "r": "Deporte",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "primer gol WC2022: quien marca primero gana el 75,4 % (124)",
  "k": "mundial wc2022 primer gol ventaja"
 },
 {
  "t": "Bagels en la ATP: la forma de U",
  "r": "Deporte",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "bagels ATP: sets 6–0 con forma de U (125)",
  "k": "tenis atp bagel 6-0 set forma u"
 },
 {
  "t": "Calibración de win probability en la NFL",
  "r": "Deporte",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "calibración WP NFL: ECE 1,83; Vegas gana (126)",
  "k": "nfl win probability calibracion ece vegas"
 },
 {
  "t": "Extrabases (XBH) en la MLB",
  "r": "Deporte",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "XBH MLB: 1,83 → 47,12 % EV (127)",
  "k": "mlb xbh extrabases ev valor esperado"
 },
 {
  "t": "Re-pesar walk-forward contra pesos congelados",
  "r": "Cruces",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "#walk-forward",
  "n": "ATP real ventana expansiva 2019–2026: nunca gana un año (0/5/3), ganancia Brier −0,000029; tramo limpio 2022–2026 −0,000015",
  "k": "walk-forward ventana expansiva pesos ensamble tenis atp fuera de muestra"
 },
 {
  "t": "Kelly cuando además tienes ingresos",
  "r": "Cruces",
  "w": 29,
  "s": "Simulación · en curso",
  "u": "#kelly-ingresos",
  "n": "simulación y supuesto 5 %: f* 10,50 % por f·(1+y); capital humano H/B=1 supuesto, 20 % del líquido",
  "k": "kelly ingresos capital humano flujo bankroll liquidez"
 },
 {
  "t": "El piso salarial contra el tanking",
  "r": "Cruces",
  "w": 29,
  "s": "Ilustrativo · en curso",
  "u": "#piso-salarial",
  "n": "ilustrativo piso supuesto $90 M: sin penalización tankear gana $2,07 M supuestos; umbral $0,165 por $1",
  "k": "piso salarial salary floor tanking penalizacion nomina draft"
 },
 {
  "t": "Regalías de merch y garantía mínima",
  "r": "Cruces",
  "w": 29,
  "s": "Ilustrativo · en curso",
  "u": "#regalias-merch",
  "n": "ilustrativo 200.000 uds. supuestas: garantía supuesta $2,0 M manda, tasa efectiva 12,5 %; equilibrio 250.000 uds.",
  "k": "regalias merchandising licencia garantia minima royalty marca"
 },
 {
  "t": "Ventas minoristas de control: coincide, no lidera (LXXXIX)",
  "r": "Finanzas",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "retail control +5,52 % interanual coincide, no lidera al PCE (LXXXIX)",
  "k": "retail ventas minoristas control pce consumo"
 },
 {
  "t": "Confianza Philly/Empire como proxy (XC)",
  "r": "Finanzas",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "proxy Philly/Empire (NFIB muerta, declarado): cubetas de recesión 58,7 % → 3,3 % (XC)",
  "k": "philly empire confianza nfib recesion proxy"
 },
 {
  "t": "Utilities XLU: beta contra el 10 años (XCI)",
  "r": "Finanzas",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "XLU beta Δ10y −2,755 %/pp, yield 2,90 % (XCI)",
  "k": "xlu utilities beta tasas 10y yield"
 },
 {
  "t": "VYMI contra VXUS: dividendo internacional (XCII)",
  "r": "Finanzas",
  "w": 21,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VYMI CAGR 10,18 % contra VXUS 8,67 %, yield 3,87 % (XCII)",
  "k": "vymi vxus dividendo internacional cagr yield"
 },
 {
  "t": "Remontar en el Mundial 2022",
  "r": "Deporte",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "equipo que va perdiendo rescata 25,8 % de puntos; déficit 2+ 9,1 %, 0 victorias (128)",
  "k": "mundial wc2022 remontada perdiendo deficit puntos"
 },
 {
  "t": "Retiros ATP por ronda",
  "r": "Deporte",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "retiros ATP: R128 3,75 % → final 1,09 % (129)",
  "k": "tenis atp retiros retirement ronda final"
 },
 {
  "t": "El favorito NFL y el spread",
  "r": "Deporte",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "favorito NFL cubre 49,7 %; MAE del spread 9,69 (130)",
  "k": "nfl favorito spread cubre mae"
 },
 {
  "t": "Dobles MLB: jalar contra centrar",
  "r": "Deporte",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "dobles MLB pull 7,22 % contra centro 4,08 % (131)",
  "k": "mlb dobles pull centro bateo"
 },
 {
  "t": "Porterías a cero contra Poisson",
  "r": "Deporte",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "clean sheets 40 (31,2 %) contra 49,2 esperadas Poisson; Courtois +2,23 (132)",
  "k": "clean sheet porteria cero poisson courtois"
 },
 {
  "t": "Sorpresas de siembra ATP",
  "r": "Deporte",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "upsets ATP: no sembrado 30,8 %; campeón no sembrado 24,5 % (133)",
  "k": "tenis atp upset siembra sembrado campeon"
 },
 {
  "t": "NFL en horario estelar",
  "r": "Deporte",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "primetime NFL 0,018 EPA/jugada contra 0,005; jueves 0,030 (134)",
  "k": "nfl primetime epa jueves horario estelar"
 },
 {
  "t": "Ángulo de salida MLB por pitcheo",
  "r": "Deporte",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "launch angle MLB: recta 20,11° HR 5,42 % contra sinker 5,54° HR 3,10 % (135)",
  "k": "mlb launch angle angulo salida recta sinker hr"
 },
 {
  "t": "El ensamble por brecha de Elo",
  "r": "Cruces",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "#brecha-elo",
  "n": "ATP real test 2022–2026: ganancia Brier +0,0036 en brecha 0–25 y 50–100, −0,0013 en 300+ (n=721); tímido 86,3 % contra 89,7 %",
  "k": "ensamble brecha elo gap favorito calibracion tenis atp"
 },
 {
  "t": "Kelly con deuda y margin call",
  "r": "Cruces",
  "w": 30,
  "s": "Simulación · en curso",
  "u": "#kelly-deuda",
  "n": "simulación spread supuesto 2 %: f* 1,50× contra ingenuo 2,00×; caída al margin call 55,6 % contra 33,3 %",
  "k": "kelly deuda apalancamiento margin call spread merton"
 },
 {
  "t": "Subasta de naming rights: el precio de reserva",
  "r": "Cruces",
  "w": 30,
  "s": "Ilustrativo · en curso",
  "u": "#subasta-naming",
  "n": "ilustrativo n supuesto 3, Vmax supuesto $200 M: reserva óptima $100 M, ingreso $100,0 M → $106,3 M, P(no vender) 12,5 %",
  "k": "naming rights subasta reserva estadio maldicion ganador"
 },
 {
  "t": "Pool de imagen (NIL): cómo se reparte",
  "r": "Cruces",
  "w": 30,
  "s": "Ilustrativo · en curso",
  "u": "#pool-nil",
  "n": "ilustrativo pool supuesto $10 M, α supuesto 1: top-1 26,2 %, mediana $0,20 M contra $0,40 M igualitario, Gini 0,52",
  "k": "nil pool imagen royalty reparto gini zipf atleta"
 },
 {
  "t": "JOLTS: contrataciones y despidos congelados (XCIV)",
  "r": "Finanzas",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "JOLTS real: hires 5,365k y layoffs 1,567k, congelado (XCIV)",
  "k": "jolts hires layoffs contrataciones despidos empleo xciv"
 },
 {
  "t": "Amplitud de la inflación: 6 de 8 sobre 3 % (XCV)",
  "r": "Finanzas",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "inflación real: amplitud 6/8 >3 %, percentil 97,5 (p97.5) (XCV)",
  "k": "inflacion amplitud breadth componentes percentil xcv"
 },
 {
  "t": "PAVE contra IGF: beta de tasas inestable (XCVI)",
  "r": "Finanzas",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PAVE 3.776x contra IGF 2.07x; beta de tasas inestable (XCVI)",
  "k": "pave igf infraestructura beta tasas rates xcvi"
 },
 {
  "t": "MTUM y QUAL contra SPY (XCVII)",
  "r": "Finanzas",
  "w": 22,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "MTUM 5.573x, QUAL 5.262x, SPY 5.431x (XCVII)",
  "k": "mtum qual spy momentum calidad factores xcvii"
 },
 {
  "t": "Tiros libres directos contra indirectos",
  "r": "Deporte",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tiro libre directo: 46 tiros, 2 goles, 0,043 xG contra indirecto 0,089 (136)",
  "k": "futbol tiro libre directo indirecto xg gol"
 },
 {
  "t": "Ganar el primer set en ATP",
  "r": "Deporte",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ganador del primer set gana el partido 80,3 % contra Elo 55,5 % (137)",
  "k": "tenis atp primer set ganador elo"
 },
 {
  "t": "NFL bajo techo contra viento",
  "r": "Deporte",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "NFL indoor 0,013 EPA/jugada y 47,4 puntos contra outdoor 0,005; viento 16+ −0,024 (138)",
  "k": "nfl indoor outdoor viento epa puntos"
 },
 {
  "t": "MLB: jalar el cambio contra la recta",
  "r": "Deporte",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "MLB pull al cambio 55,4 % contra recta 38,1 %; persistencia pull r=0,681 (139)",
  "k": "mlb pull cambio recta persistencia bateo"
 },
 {
  "t": "El ensamble por nivel × brecha de Elo",
  "r": "Cruces",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "#nivel-brecha",
  "n": "ATP real test 2022–2026, brecha 200+: Grand Slam −0,002443 Brier (n=524) contra Masters +0,002939 (n=648)",
  "k": "ensamble nivel torneo brecha elo grand slam masters tenis atp"
 },
 {
  "t": "Kelly con volatilidad estocástica",
  "r": "Cruces",
  "w": 31,
  "s": "Simulación · en curso",
  "u": "#kelly-vol",
  "n": "simulación ξ supuesta 0,50: f* 1,56× contra ingenuo 2,00×; g supuesto 6,23 % contra 5,73 %",
  "k": "kelly volatilidad estocastica vol-of-vol xi merton"
 },
 {
  "t": "Derechos de TV: paquete contra lotes",
  "r": "Cruces",
  "w": 31,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-paquete",
  "n": "ilustrativo n supuesto 2: paquete $76,7 M supuestos contra lotes $66,7 M (+15,0 %); n supuesto 5 se invierte",
  "k": "derechos television broadcast paquete lotes subasta bundling"
 },
 {
  "t": "Cesión con opción de compra",
  "r": "Cruces",
  "w": 31,
  "s": "Ilustrativo · en curso",
  "u": "#cesion-opcion",
  "n": "ilustrativo p supuesta 50 %: la opción vale $6,67 M supuestos en PV, cuota supuesta $2 M, cuota justa $7,62 M",
  "k": "cesion prestamo jugador opcion compra cuota call"
 },
 {
  "t": "El ensamble por superficie × brecha de Elo",
  "r": "Cruces",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "#superficie-brecha",
  "n": "ATP real test 2022–2026: hierba 100–200 −0,004285 Brier (n=309), arcilla 200+ −0,001954; la dura gana en sus seis celdas",
  "k": "ensamble superficie brecha elo dura arcilla hierba tenis atp"
 },
 {
  "t": "Kelly con riesgo de salto",
  "r": "Cruces",
  "w": 32,
  "s": "Simulación · en curso",
  "u": "#kelly-saltos",
  "n": "simulación λ supuesta 0,10, salto supuesto −30 %: f* 0,95× contra ingenuo 2,00×; g supuesto 2,44 % contra −1,16 %",
  "k": "kelly salto jump poisson lambda riesgo cola"
 },
 {
  "t": "Banda de reventa: piso dinámico y tope anti-scalping",
  "r": "Cruces",
  "w": 32,
  "s": "Ilustrativo · en curso",
  "u": "#banda-reventa",
  "n": "ilustrativo día supuesto 0: vendedor $95 supuestos contra $60 con piso fijo; tope supuesto transfiere $40",
  "k": "reventa boletos piso dinamico tope anti-scalping banda"
 },
 {
  "t": "Patrocinio: garantía de audiencia y make-good",
  "r": "Cruces",
  "w": 32,
  "s": "Ilustrativo · en curso",
  "u": "#make-good",
  "n": "ilustrativo fee supuesto $10 M: rebate esperado $0,90 M supuestos contra $0,36 M en especie",
  "k": "patrocinio make-good garantia audiencia rebate impresiones cpm"
 },
 {
  "t": "Capex y NEWORDER: el pedido no lidera",
  "r": "Finanzas",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "XCIX capex NEWORDER +14,27 %; correlación adelantada −0,009",
  "k": "capex neworder pedidos correlacion adelantada xcix"
 },
 {
  "t": "PPI: la brecha que revierte",
  "r": "Finanzas",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "C PPI +12,79 %; brecha 8,71 y reversión",
  "k": "ppi precios productor brecha reversion c"
 },
 {
  "t": "ITA contra XAR: la beta de tasas se voltea",
  "r": "Finanzas",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CI ITA 9,262x contra XAR 10,59x; beta de tasas cambia de signo",
  "k": "ita xar defensa beta tasas ci"
 },
 {
  "t": "USMV: lo que cuesta la baja volatilidad",
  "r": "Finanzas",
  "w": 23,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CII USMV 5,208x, vol 11,16 %, DD −19,1 %; paga 2,82 pp",
  "k": "usmv baja volatilidad drawdown cii"
 },
 {
  "t": "Saque de puerta corto contra largo",
  "r": "Deporte",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "goal kick: corto retiene 60,3 % contra largo 38,1 % (140)",
  "k": "futbol saque puerta goal kick corto largo retencion"
 },
 {
  "t": "Duración de partidos ATP: la mediana y la cola",
  "r": "Deporte",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "duración ATP: mediana 107 min; más de 3 h, 7,1 % (141)",
  "k": "tenis atp duracion minutos mediana cola tres horas"
 },
 {
  "t": "Shotgun en la NFL: la reversión ajustada",
  "r": "Deporte",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "shotgun NFL 67,5 % de jugadas; reversión tras ajuste (142)",
  "k": "nfl shotgun formacion ajuste reversion epa"
 },
 {
  "t": "Distancia de bateo MLB y su persistencia",
  "r": "Deporte",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "distancia media 166,7 ft; persistencia r=0,724; corrección: plate_x/z sí existen (143)",
  "k": "mlb distancia bateo persistencia plate_x plate_z statcast"
 },
 {
  "t": "El ensamble Bo5 contra Bo3: recalibración por formato",
  "r": "Cruces",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "#formato-brecha",
  "n": "ATP real: a Bo5=1,52 y Bo3=1,03 en validación; Brier test Bo5 0,184139 → 0,179632, Bo3 apenas se mueve",
  "k": "ensamble bo5 bo3 formato recalibracion temperatura tenis atp brecha"
 },
 {
  "t": "Kelly con rebalanceo discreto y costos",
  "r": "Cruces",
  "w": 33,
  "s": "Simulación · en curso",
  "u": "#kelly-rebalanceo",
  "n": "simulación κ supuesta 0,50 %, τ mensual supuesto: f* 1,64× contra ingenuo 2,00×; g supuesto 7,27 % contra 6,78 %",
  "k": "kelly rebalanceo discreto costos transaccion turnover deriva tau"
 },
 {
  "t": "Reventa PSL: la cuota de transferencia",
  "r": "Cruces",
  "w": 33,
  "s": "Ilustrativo · en curso",
  "u": "#psl-reventa",
  "n": "ilustrativo reventa supuesta $30.000 con cuota supuesta 10 % + $500: neto $26.500 supuestos; equilibrio $28.333 supuestos",
  "k": "psl reventa cuota transferencia licencia asiento seat license fee"
 },
 {
  "t": "Derechos de medios: el calendario parachute",
  "r": "Cruces",
  "w": 33,
  "s": "Ilustrativo · en curso",
  "u": "#parachute-calendario",
  "n": "ilustrativo 55/45/20 % supuestos: ingreso $65/$55/$30 M supuestos, PV parachute $105,4 M supuestos; año 4, $10 M",
  "k": "parachute calendario descenso derechos medios relegation ventaja"
 },
 {
  "t": "Línea defensiva profunda contra alta",
  "r": "Deporte",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "línea profunda 0,1229 xG contra alta 0,0447 xG (144)",
  "k": "futbol linea defensiva profunda alta xg 144"
 },
 {
  "t": "Partido largo y la siguiente ronda",
  "r": "Deporte",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "partido largo: siguiente ronda −3,42 pp (145)",
  "k": "tenis partido largo siguiente ronda fatiga 145"
 },
 {
  "t": "Hurry-up perdiendo: el reloj manda",
  "r": "Deporte",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "hurry-up perdiendo: mediana 40,7 s (146)",
  "k": "nfl hurry up perdiendo reloj mediana segundos 146"
 },
 {
  "t": "HR de MLB por zona: adentro y abajo",
  "r": "Deporte",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "HR MLB: abajo-adentro 7,24 %, corazón 6,88 %, fuera 0,49 % (147)",
  "k": "mlb home run zona abajo adentro corazon fuera 147"
 },
 {
  "t": "Box entries y xG (148)",
  "r": "Deporte",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "4.233 box entries; 0,0324 xG, through 0,0552 (148)",
  "k": "futbol box entries area xg through 148"
 },
 {
  "t": "Pico de resto: dura contra arcilla",
  "r": "Deporte",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pico de resto: dura 24, arcilla 21,7 (149)",
  "k": "tenis resto return pico dura arcilla 149"
 },
 {
  "t": "Blitz limpio y cobertura no observable",
  "r": "Deporte",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "blitz limpio +0,193; cobertura no observable (150)",
  "k": "nfl blitz limpio cobertura no observable 150"
 },
 {
  "t": "Middle-middle: xwOBA y HR",
  "r": "Deporte",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "middle-middle xwOBA 0,425, HR 6,86 (151)",
  "k": "mlb middle middle xwoba hr zona 151"
 },
 {
  "t": "El ensamble Bo5 por brecha: partir no gana",
  "r": "Cruces",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "#bo5-brecha",
  "n": "ATP real: a por brecha 1,50/1,36/1,60 en validación; Brier test agrupado 0,179955 contra 0,179632 de la a única 1,52",
  "k": "ensamble bo5 brecha temperatura validacion tenis atp"
 },
 {
  "t": "Kelly con restricción de drawdown (CVaR)",
  "r": "Cruces",
  "w": 34,
  "s": "Simulación · en curso",
  "u": "#kelly-cvar",
  "n": "simulación límite CVaR95 supuesto 30 %: f* 0,90× contra pleno 2,00×; g supuesto 5,59 % contra 8,00 %",
  "k": "kelly cvar drawdown restriccion limite cola var"
 },
 {
  "t": "Elasticidad precio de la renovación de abonos",
  "r": "Cruces",
  "w": 34,
  "s": "Ilustrativo · en curso",
  "u": "#elasticidad-renovacion",
  "n": "ilustrativo ε supuesta 0,60 y subida supuesta +10 %: renovación 80,3 % supuesta, ingreso $883 supuestos; umbral ε=1",
  "k": "elasticidad renovacion abonos precio umbral churn"
 },
 {
  "t": "Cláusula sell-on: bruto contra plusvalía",
  "r": "Cruces",
  "w": 34,
  "s": "Ilustrativo · en curso",
  "u": "#clausula-venta",
  "n": "ilustrativo sell-on supuesto 20 % y futura supuesta $30 M: total $16,0 M supuestos en bruto contra $14,0 M en plusvalía",
  "k": "sell-on clausula venta futura plusvalia bruto jugador"
 },
 {
  "t": "El ensamble Bo3 por superficie: partir tampoco gana",
  "r": "Cruces",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "#bo3-superficie",
  "n": "ATP real: a por superficie 1,05/0,95/1,17 en validación; Brier test agrupado 0,220410 contra 0,220410 de la a única 1,03",
  "k": "ensamble bo3 superficie temperatura validacion tenis atp dura arcilla hierba"
 },
 {
  "t": "Kelly: ruina en horizonte finito",
  "r": "Cruces",
  "w": 35,
  "s": "Simulación · en curso",
  "u": "#kelly-ruina",
  "n": "simulación p supuesta 55 %, 200 apuestas supuestas: ruina supuesta 2,55 % pleno contra 0,0017 % medio Kelly supuesto",
  "k": "kelly ruina horizonte finito bankroll trayectoria piso"
 },
 {
  "t": "Concesiones dinámicas por ventana",
  "r": "Cruces",
  "w": 35,
  "s": "Ilustrativo · en curso",
  "u": "#concesiones-dinamicas",
  "n": "ilustrativo inventario supuesto 30.000: precios supuestos $5,97/$19,53/$9,76, beneficio $201.936 supuestos contra $182.442 precio único",
  "k": "concesiones dinamico ventana inventario precio sombra medio tiempo"
 },
 {
  "t": "Traspaso en cuotas y add-ons",
  "r": "Cruces",
  "w": 35,
  "s": "Ilustrativo · en curso",
  "u": "#traspaso-cuotas",
  "n": "ilustrativo titular supuesto $30 M en cuotas: PV $27,83 M supuestos, con add-ons $29,59 M supuestos contra $26 M hoy",
  "k": "traspaso cuotas add-on bonus installment pv titular"
 },
 {
  "t": "Centros: rasos contra altos",
  "r": "Deporte",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "1.486 centros; raso 0,0581 xG, alto 0,0304 (152)",
  "k": "futbol centros crosses raso alto xg 152"
 },
 {
  "t": "Segundo saque: rutina contra tiebreak",
  "r": "Deporte",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "segundo saque: rutina 49,54 %, tiebreak 52,40 %; selección (153)",
  "k": "tenis segundo saque rutina tiebreak seleccion 153"
 },
 {
  "t": "Tiro disputado profundo y middle-deep",
  "r": "Deporte",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "disputado profundo 25,59 %; middle-deep +0,461 (154)",
  "k": "nba tiro disputado profundo middle deep 154"
 },
 {
  "t": "Dispersión de release: Q1 contra Q4",
  "r": "Deporte",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "dispersión de release: Q1 xwOBA 0,362, Q4 0,366; tunneling no observable (155)",
  "k": "mlb release dispersion xwoba tunneling no observable 155"
 },
 {
  "t": "Calibración del ensamble por año: ¿deriva?",
  "r": "Cruces",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "#calibracion-deriva",
  "n": "ATP real: brecha del favorito +0,39 a +2,82 pp en 9 años; deriva −0,088 pp/año (t=−0,58), nivel sin tendencia",
  "k": "ensamble calibracion deriva ano brecha favorito tenis atp"
 },
 {
  "t": "Kelly fraccional robusto al error de estimación",
  "r": "Cruces",
  "w": 36,
  "s": "Simulación · en curso",
  "u": "#kelly-robustez",
  "n": "simulación σ supuesta 3 pp: Kelly pleno supuesto P(g<0) supuesta 20,3 %; λ robusto supuesto 0,23×",
  "k": "kelly fraccional robusto error estimacion sigma cuantil"
 },
 {
  "t": "Precio del estacionamiento de evento",
  "r": "Cruces",
  "w": 36,
  "s": "Ilustrativo · en curso",
  "u": "#estacionamiento-evento",
  "n": "ilustrativo capacidad supuesta 1.800: llenar $23,33 supuesto, beneficio $27,67 supuesto, social $31,67 supuesto",
  "k": "estacionamiento parking evento externalidad ocupacion precio social"
 },
 {
  "t": "Compensación de formación de academia",
  "r": "Cruces",
  "w": 36,
  "s": "Ilustrativo · en curso",
  "u": "#compensacion-academia",
  "n": "ilustrativo 9 años supuestos × $60.000 supuestos = $540.000 supuestos; cubre 4,0 % supuesto de la cohorte supuesta",
  "k": "academia compensacion formacion training cohorte solidaridad"
 },
 {
  "t": "Finanzas CIV: términos 112,42, p99,8",
  "r": "Finanzas",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "términos 112,42, p99,8 (CIV)",
  "k": "finanzas civ terminos 112 42 p99 8"
 },
 {
  "t": "Finanzas CV: auto 16,21 M, sentimiento 48",
  "r": "Finanzas",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "auto 16,21 M; sentimiento 48 (CV)",
  "k": "finanzas cv auto sentimiento 48"
 },
 {
  "t": "Finanzas CVI: SMH 22,70×, SOXX 20,467, beta 1,514",
  "r": "Finanzas",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SMH 22,70×; SOXX 20,467; beta 1,514 (CVI)",
  "k": "finanzas cvi smh soxx beta"
 },
 {
  "t": "Finanzas CVII: DGRO 4,219, VIG 3,989",
  "r": "Finanzas",
  "w": 24,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "DGRO 4,219; VIG 3,989 (CVII)",
  "k": "finanzas cvii dgro vig"
 },
 {
  "t": "Tiros largos: 48,95 % y 0,0374 xG",
  "r": "Deporte",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "tiros largos 48,95 %; 0,0374 xG (156)",
  "k": "futbol tiros largos long shots xg 156"
 },
 {
  "t": "Conversión BP: 38,88",
  "r": "Deporte",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "conversión BP 38,88 (157)",
  "k": "tenis bp conversion 157"
 },
 {
  "t": "RB con 25+ toques: EPA siguiente +0,012",
  "r": "Deporte",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "RB 25+ toques; EPA siguiente +0,012 (158)",
  "k": "nfl rb toques touches epa siguiente 158"
 },
 {
  "t": "Extensión plana: xwOBA 0,361",
  "r": "Deporte",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "extensión plana; xwOBA 0,361 (159)",
  "k": "mlb extension plana flat xwoba 159"
 },
 {
  "t": "Segundo balón: 11,68 % y segundo tiro",
  "r": "Deporte",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "segundo balón 11,68 %; segundo tiro (160)",
  "k": "futbol segundo balon second ball segundo tiro 160"
 },
 {
  "t": "Prima de altura de hold: dura +10,84",
  "r": "Deporte",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "altura de hold: prima dura +10,84 (161)",
  "k": "tenis hold altura height prima hard dura 161"
 },
 {
  "t": "WR con 14+ targets: siguiente 9,1",
  "r": "Deporte",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "WR 14+ targets; siguiente 9,1 (162)",
  "k": "nfl wr targets siguiente next 162"
 },
 {
  "t": "Spin plano (163)",
  "r": "Deporte",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "spin plano (163)",
  "k": "mlb spin plano flat 163"
 },
 {
  "t": "Construcción residencial (CIX)",
  "r": "Finanzas",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "construcción residencial −7,2; participación 39 (CIX)",
  "k": "construccion residencial share cix"
 },
 {
  "t": "Ecommerce (CX)",
  "r": "Finanzas",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ecommerce 17,9, máximo (CX)",
  "k": "ecommerce maximo cx"
 },
 {
  "t": "CIBR contra HACK (CXI)",
  "r": "Finanzas",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CIBR 5,357; HACK 4,397 (CXI)",
  "k": "cibr hack ciberseguridad cxi"
 },
 {
  "t": "IQLT, VIGI y VEA (CXII)",
  "r": "Finanzas",
  "w": 25,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "IQLT 2,517; VIGI 2,320; VEA 2,553 (CXII)",
  "k": "iqlt vigi vea cxii"
 },
 {
  "t": "Pase filtrado / through ball (164)",
  "r": "Deporte",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "through ball 254, completo 31,89; xG 3,75/100 (164)",
  "k": "futbol through ball pase filtrado xg 164"
 },
 {
  "t": "Resto contra zurdos (165)",
  "r": "Deporte",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "return contra zurdo 36,66 vs 36,21 (165)",
  "k": "tenis return resto zurdo lefty 165"
 },
 {
  "t": "QB 45+ intentos (166)",
  "r": "Deporte",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "QB 45+; EPA siguiente +0,029 (166)",
  "k": "nfl qb intentos epa siguiente 166"
 },
 {
  "t": "Movimiento que rompe, Q4 (167)",
  "r": "Deporte",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "movement breaking Q4; xwOBA 0,339 (167)",
  "k": "mlb movement breaking q4 xwoba 167"
 },
 {
  "t": "Deriva del ensamble por superficie × año",
  "r": "Cruces",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "#deriva-superficie-ano",
  "n": "ATP real: hierba deriva +0,407 pp/año (t=1,30), brecha test +4,03 pp; dura y arcilla al revés",
  "k": "ensamble deriva superficie ano hierba brecha calibracion tenis atp"
 },
 {
  "t": "Kelly con impuestos y costos combinados",
  "r": "Cruces",
  "w": 37,
  "s": "Simulación · en curso",
  "u": "#kelly-impuestos-costos",
  "n": "simulación tau supuesto 20 % anual: f* supuesta 9,5 %, g supuesto 0,379 %; retenido por apuesta supuesto, f* cero",
  "k": "kelly impuestos costos combinados compensacion perdidas netting"
 },
 {
  "t": "Precio del paquete hospitality",
  "r": "Cruces",
  "w": 37,
  "s": "Ilustrativo · en curso",
  "u": "#paquete-hospitality",
  "n": "ilustrativo capacidad supuesta 50: precio supuesto $9.000, beneficio supuesto $208.000, incremental supuesto $112.000",
  "k": "hospitality paquete suite bundling canibalizacion precio"
 },
 {
  "t": "Cláusula de recompra (buyback)",
  "r": "Cruces",
  "w": 37,
  "s": "Ilustrativo · en curso",
  "u": "#clausula-recompra",
  "n": "ilustrativo strike supuesto $30 M: opción supuesta PV $5,14 M supuestos, total supuesto $22,14 M",
  "k": "buyback recompra clausula opcion strike traspaso"
 },
 {
  "t": "Error del ensamble por brecha de edad",
  "r": "Cruces",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "#brecha-edad",
  "n": "ATP real: favorito 4+ años más viejo −4,53 pp en test; 4+ más joven +5,12 pp",
  "k": "ensamble edad brecha favorito veterano joven tenis atp"
 },
 {
  "t": "Kelly con bankroll mínimo y regla de parada",
  "r": "Cruces",
  "w": 38,
  "s": "Simulación · en curso",
  "u": "#kelly-parada",
  "n": "simulación piso supuesto $500: desde $1.000 supuestos parada supuesta 7,94 %; mínimo supuesto $1.630 para 1 %",
  "k": "kelly bankroll minimo parada stopping floor"
 },
 {
  "t": "Suite: arrendamiento contra por partido",
  "r": "Cruces",
  "w": 38,
  "s": "Ilustrativo · en curso",
  "u": "#suite-arrendamiento",
  "n": "ilustrativo arrendamiento supuesto $164.000: equilibrio supuesto 25,23 partidos supuestos",
  "k": "suite arrendamiento lease por partido"
 },
 {
  "t": "Cesión con obligación de compra",
  "r": "Cruces",
  "w": 38,
  "s": "Ilustrativo · en curso",
  "u": "#cesion-obligacion",
  "n": "ilustrativo obligación supuesta $18 M: costo PV supuesto $19,14 M supuestos, sobrepago esperado supuesto $3,81 M",
  "k": "cesion obligacion compra loan obligation traspaso"
 },
 {
  "t": "Cambio estricto / strict switch (168)",
  "r": "Deporte",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "strict switch 1.940, 78,87; xT 0,0018 (168)",
  "k": "futbol strict switch cambio xt 168"
 },
 {
  "t": "Hold contra zurdos (169)",
  "r": "Deporte",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "hold contra zurdo 78,81 vs 79,47 (169)",
  "k": "tenis hold zurdo lefty 169"
 },
 {
  "t": "TE 10+ targets (170)",
  "r": "Deporte",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "TE 10+; siguiente 7,4, EPA +0,249 (170)",
  "k": "nfl te targets epa siguiente 170"
 },
 {
  "t": "VAA de la recta, plano Q4 (171)",
  "r": "Deporte",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "VAA FF −4,86 plano Q4; xwOBA 0,340 (171)",
  "k": "mlb vaa recta ff q4 xwoba 171"
 },
 {
  "t": "Diagonal (172)",
  "r": "Deporte",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "diagonal 1.454, completo 52,68 (172)",
  "k": "futbol diagonal completo 172"
 },
 {
  "t": "Hold LL (173)",
  "r": "Deporte",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "LL hold 77,42 (173)",
  "k": "tenis ll hold 173"
 },
 {
  "t": "Defensivo 9+ tackles (174)",
  "r": "Deporte",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "defensivo 9+ tackles; siguiente 6,9 (174)",
  "k": "nfl defensivo tackles siguiente 174"
 },
 {
  "t": "HAA de la recta Q4/Q1 (175)",
  "r": "Deporte",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "HAA FF Q4 0,356, Q1 0,377 (175)",
  "k": "mlb haa recta ff q4 q1 175"
 },
 {
  "t": "Error del ensamble por brecha de altura",
  "r": "Cruces",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "#brecha-altura",
  "n": "ATP real: favorito 7+ cm más alto +1,99 pp en test; 7+ cm más bajo +0,71 pp",
  "k": "ensamble altura brecha favorito alto bajo tenis atp"
 },
 {
  "t": "Kelly correlacionado con límite agregado",
  "r": "Cruces",
  "w": 39,
  "s": "Simulación · en curso",
  "u": "#kelly-limite-agregado",
  "n": "simulación límite agregado supuesto 8 %: reparto supuesto 6 % + 2 % con rho supuesto 0,5",
  "k": "kelly correlacionado limite agregado reparto exposicion"
 },
 {
  "t": "Licencia de asiento club (CSL)",
  "r": "Cruces",
  "w": 39,
  "s": "Ilustrativo · en curso",
  "u": "#licencia-club",
  "n": "ilustrativo CSL supuesta PV supuesto $63.647 supuestos; amenidades supuestas de equilibrio $4.394 supuestos/año",
  "k": "licencia asiento club csl psl amenidades"
 },
 {
  "t": "Cláusula de rescisión (release clause)",
  "r": "Cruces",
  "w": 39,
  "s": "Ilustrativo · en curso",
  "u": "#clausula-rescision",
  "n": "ilustrativo cláusula supuesta $25 M: total PV supuesto $11,78 M supuestos, óptimo supuesto interior",
  "k": "clausula rescision release clause salario traspaso"
 },
 {
  "t": "Inventarios (CXIV)",
  "r": "Finanzas",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "inventarios +0,1 pp (CXIV)",
  "k": "inventarios inventories cxiv"
 },
 {
  "t": "Durables (CXV)",
  "r": "Finanzas",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "durables 10,82; p 17,9 (CXV)",
  "k": "durables bienes cxv"
 },
 {
  "t": "SKYY contra WCLD (CXVI)",
  "r": "Finanzas",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SKYY 2,658; WCLD 1,768 (CXVI)",
  "k": "skyy wcld nube cxvi"
 },
 {
  "t": "QEMM y DGRE (CXVII)",
  "r": "Finanzas",
  "w": 26,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "QEMM 1,805; DGRE 1,827 (CXVII)",
  "k": "qemm dgre cxvii"
 },
 {
  "t": "Backward (176)",
  "r": "Deporte",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "backward 37,66; completo 93,44 (176)",
  "k": "futbol backward completo 176"
 },
 {
  "t": "Huella de aces (177)",
  "r": "Deporte",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "fingerprint ace r 0,942 (177)",
  "k": "tenis fingerprint ace huella 177"
 },
 {
  "t": "Rusher 4+ (178)",
  "r": "Deporte",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "rusher 4+; siguiente 2,37 (178)",
  "k": "nfl rusher siguiente 178"
 },
 {
  "t": "Profundidad PA (179)",
  "r": "Deporte",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "PA depth xwOBA 0,372 a 0,353; tempo no observable (179)",
  "k": "mlb pa depth profundidad xwoba tempo 179"
 },
 {
  "t": "Lateral (180)",
  "r": "Deporte",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "lateral 53,32; xT 0,0023 (180)",
  "k": "futbol lateral xt 180"
 },
 {
  "t": "Split-half de aces (181)",
  "r": "Deporte",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "split-half ace r 0,957 (181)",
  "k": "tenis split half ace 181"
 },
 {
  "t": "Secondary 3+ (182)",
  "r": "Deporte",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "secondary 3+; siguiente 1,64; targets faced no observable (182)",
  "k": "nfl secondary siguiente targets 182"
 },
 {
  "t": "Sinker (183)",
  "r": "Deporte",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "sinker 25,61 a 17,88 (183)",
  "k": "mlb sinker 183"
 },
 {
  "t": "Error del ensamble por brecha de ranking",
  "r": "Cruces",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "#brecha-ranking",
  "n": "ATP real: favorito ranking 4-8x mejor +5,06 pp en test; 8x+ +2,75 pp",
  "k": "ensamble ranking brecha favorito log2 tenis atp"
 },
 {
  "t": "Kelly por tramos con comisiones",
  "r": "Cruces",
  "w": 40,
  "s": "Simulación · en curso",
  "u": "#kelly-tramos-comisiones",
  "n": "simulación comisión supuesta por tramo supuesto: $1.000 supuestos f* supuesta 8,60 %, g supuesto 0,260 %",
  "k": "kelly tramos comisiones comision bankroll acantilado"
 },
 {
  "t": "Escalador de naming rights con collar",
  "r": "Cruces",
  "w": 40,
  "s": "Ilustrativo · en curso",
  "u": "#naming-escalador",
  "n": "ilustrativo collar supuesto 1-4 % supuesto: PV supuesto $131,3 M supuestos contra $135,4 M supuestos sin collar supuesto",
  "k": "naming escalador collar piso techo inflacion"
 },
 {
  "t": "Tope a la comisión del agente",
  "r": "Cruces",
  "w": 40,
  "s": "Ilustrativo · en curso",
  "u": "#tope-comision-agente",
  "n": "ilustrativo tope absoluto supuesto $1,5 M supuestos: muerde desde $25 M supuestos, marginal supuesta cero",
  "k": "agente comision tope cap marginal"
 },
 {
  "t": "Salarios y transferencias (CXIX)",
  "r": "Finanzas",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "wages 48,94; transfers 18,90 (CXIX)",
  "k": "wages salarios transfers transferencias cxix"
 },
 {
  "t": "Patrimonio neto y DPI (CXX)",
  "r": "Finanzas",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "net worth 196,26 T; 810,5 % DPI (CXX)",
  "k": "net worth patrimonio dpi cxx"
 },
 {
  "t": "ROBO contra BOTZ (CXXI)",
  "r": "Finanzas",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ROBO 2,482; BOTZ 2,124 (CXXI)",
  "k": "robo botz robotica cxxi"
 },
 {
  "t": "DGRS contra XSHD (CXXII)",
  "r": "Finanzas",
  "w": 27,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "DGRS 2,143; XSHD 0,864 (CXXII)",
  "k": "dgrs xshd dividendos cxxii"
 },
 {
  "t": "Forward y diagonal (184)",
  "r": "Deporte",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "forward 61,45; diagonal xT 0,0035 (184)",
  "k": "futbol forward diagonal xt 184"
 },
 {
  "t": "Huella por era de aces (185)",
  "r": "Deporte",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "fingerprint era ace r 0,902 (185)",
  "k": "tenis fingerprint era ace huella 185"
 },
 {
  "t": "OL 75+ y siguiente sack (186)",
  "r": "Deporte",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "OL 75+; siguiente sack 5,99 (186)",
  "k": "nfl ol sack siguiente 186"
 },
 {
  "t": "Mezcla de conteo 3-0 (187)",
  "r": "Deporte",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "count mix 3-0 FF 60,82; entropía 1,574 (187)",
  "k": "mlb count mix conteo ff entropia 187"
 },
 {
  "t": "Error del ensamble por brecha de siembra",
  "r": "Cruces",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "#brecha-siembra",
  "n": "ATP real: favorito sembrado contra rival sin semilla +1,63 pp en test; favorito sin semilla contra sembrado −3,77 pp, no replica",
  "k": "ensamble siembra semilla seed favorito tenis atp"
 },
 {
  "t": "Kelly con slippage de ejecución",
  "r": "Cruces",
  "w": 41,
  "s": "Simulación · en curso",
  "u": "#kelly-slippage",
  "n": "simulación slippage supuesto 2 % supuesto: f* supuesta 9,08 % supuesta, g supuesto 0,405 % supuesto",
  "k": "kelly slippage ejecucion cuota efectiva ingenuo"
 },
 {
  "t": "Patrocinio frontal de camiseta: CPM implícito",
  "r": "Cruces",
  "w": 41,
  "s": "Ilustrativo · en curso",
  "u": "#cpm-camiseta",
  "n": "ilustrativo fee supuesto $8 M supuestos: CPM supuesto atento $30,77 supuesto contra referencia supuesta $25 supuesto",
  "k": "camiseta patrocinio cpm implicito atencion frontal"
 },
 {
  "t": "Buyout de derechos de imagen",
  "r": "Cruces",
  "w": 41,
  "s": "Ilustrativo · en curso",
  "u": "#buyout-imagen",
  "n": "ilustrativo buyout supuesto $5 M supuestos: PV supuesto de la regalía supuesta $5,73 M supuestos, equilibrio supuesto 13 años supuestos",
  "k": "imagen derechos buyout regalia royalty pago unico"
 },
 {
  "t": "Pase 30+ y xT (188)",
  "r": "Deporte",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pass 30+ 62,21; xT 0,0047 (188)",
  "k": "futbol pass pase xt 188"
 },
 {
  "t": "Huella 33+ y aces (189)",
  "r": "Deporte",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "fingerprint 33+; ace 9,33 (189)",
  "k": "tenis fingerprint huella ace 189"
 },
 {
  "t": "Kicker 12+ y FG (190)",
  "r": "Deporte",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "kicker 12+; FG 84,96 (190)",
  "k": "nfl kicker fg field goal 190"
 },
 {
  "t": "Entropía y Lugo (191)",
  "r": "Deporte",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy r 0,127; Lugo 2,885 (191)",
  "k": "mlb entropy entropia lugo 191"
 },
 {
  "t": "Error del ensamble por tipo de entrada",
  "r": "Cruces",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "#tipo-entrada",
  "n": "ATP real: favorito Q contra rival directo +9,78 pp en test; favorito directo contra rival Q −3,02 pp",
  "k": "ensamble entrada entry qualifier wildcard q wc tenis atp"
 },
 {
  "t": "Kelly con pago máximo",
  "r": "Cruces",
  "w": 42,
  "s": "Simulación · en curso",
  "u": "#kelly-pago-maximo",
  "n": "simulación pago máximo supuesto $1.000 supuestos: f supuesta 1,11 % supuesta, g supuesto 0,160 % supuesto",
  "k": "kelly pago maximo payout tope ganancia cuota truncada"
 },
 {
  "t": "Patrocinio de ropa de entrenamiento",
  "r": "Cruces",
  "w": 42,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-entrenamiento",
  "n": "ilustrativo fee supuesto $1,8 M supuestos: CPM supuesto incremental atento $30,00 supuesto contra referencia supuesta $25 supuesto",
  "k": "entrenamiento ropa patrocinio cpm incremental solape overlap"
 },
 {
  "t": "Derechos de documental all-access",
  "r": "Cruces",
  "w": 42,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-documental",
  "n": "ilustrativo pago único supuesto $2,5 M supuestos: PV supuesto de la participación supuesta $2,92 M supuestos",
  "k": "documental derechos participacion revenue share cola catalogo"
 },
 {
  "t": "Velocidad de pase y mediana (192)",
  "r": "Deporte",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pass speed; median 13,41 (192)",
  "k": "pass speed velocidad pase mediana 192"
 },
 {
  "t": "Altura 196+ , ace y hold (193)",
  "r": "Deporte",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "height 196+; ace 13,94; hold 85,07 (193)",
  "k": "tenis height altura ace hold 193"
 },
 {
  "t": "Returner 4+ y composición (194)",
  "r": "Deporte",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "returner 4+ 13,52; composition (194)",
  "k": "returner composicion composition 194"
 },
 {
  "t": "Entropía del bateador y Harper (195)",
  "r": "Deporte",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "batter entropy; Harper 3,114 (195)",
  "k": "mlb batter entropy entropia harper 195"
 },
 {
  "t": "Error del ensamble por cruce de manos",
  "r": "Cruces",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "#cruce-manos",
  "n": "ATP real: favorito L contra rival R +0,45 pp en test; favorito L contra rival L −3,76 pp",
  "k": "ensamble manos handedness zurdo diestro lefty tenis atp"
 },
 {
  "t": "Kelly con rezago de liquidación",
  "r": "Cruces",
  "w": 43,
  "s": "Simulación · en curso",
  "u": "#kelly-rezago",
  "n": "simulación rezago supuesto 14 días supuestos: f supuesta 7,14 % supuesta, g supuesto 0,460 % supuesto",
  "k": "kelly rezago liquidacion settlement lag concurrencia bloqueado"
 },
 {
  "t": "Patrocinio de manga (sleeve)",
  "r": "Cruces",
  "w": 43,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-manga",
  "n": "ilustrativo fee supuesto $0,9 M supuestos: CPM supuesto union atento $20,98 supuesto, union supuesta 55 % supuesto",
  "k": "manga sleeve patrocinio cpm union visibilidad camara"
 },
 {
  "t": "Derechos de podcast",
  "r": "Cruces",
  "w": 43,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-podcast",
  "n": "ilustrativo licencia supuesta $1,2 M supuestos: PV supuesto de la participación supuesta $1,48 M supuestos",
  "k": "podcast derechos descargas cpm llenado fill participacion"
 },
 {
  "t": "Error del ensamble por ronda del torneo",
  "r": "Cruces",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "#ronda-torneo",
  "n": "ATP real: temprana +1,24 pp en test, tardía +0,74 pp; la final colapsa de +6,35 a +0,57 pp",
  "k": "ensamble ronda torneo r128 qf sf final round"
 },
 {
  "t": "Kelly con comisiones de retiro",
  "r": "Cruces",
  "w": 44,
  "s": "Simulación · en curso",
  "u": "#kelly-comision-retiro",
  "n": "simulación comisión supuesta fija $15 supuestos: óptimo supuesto trimestral supuesto, PV supuesto $5.569 supuestos",
  "k": "kelly comision retiro withdrawal fee agrupar batching"
 },
 {
  "t": "Patrocinio de shorts",
  "r": "Cruces",
  "w": 44,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-shorts",
  "n": "ilustrativo fee supuesto $0,6 M supuestos: visibilidad supuesta mezclada 28,5 % supuesto, CPM supuesto atento $25,52 supuesto",
  "k": "shorts pantalon patrocinio cpm visibilidad estado camara"
 },
 {
  "t": "Derechos de radio",
  "r": "Cruces",
  "w": 44,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-radio",
  "n": "ilustrativo licencia supuesta $0,8 M supuestos: PV supuesto de la participación supuesta $0,88 M supuestos, AQH supuesto 40 mil supuestos",
  "k": "radio derechos aqh audiencia espacios llenado erosion"
 },
 {
  "t": "196 · Duración (duration)",
  "r": "Deporte",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "duration: mediana 1,34; 3+ s 44,05 (titular tal como se suministro)",
  "k": "196 duration duracion mediana 3+s"
 },
 {
  "t": "197 · Zurdo (lefty): ace y hold",
  "r": "Deporte",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "lefty ace 7,90, hold 79,62 (titular tal como se suministro)",
  "k": "197 lefty zurdo ace hold"
 },
 {
  "t": "198 · Gunner 3+: repetición (repeat)",
  "r": "Deporte",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "gunner 3+ repeat 26,85 (titular tal como se suministro)",
  "k": "198 gunner repeat repeticion"
 },
 {
  "t": "199 · Entropía del bateador (batter entropy)",
  "r": "Deporte",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "batter entropy ahead 2,597, behind 2,968 (titular tal como se suministro)",
  "k": "199 batter entropy entropia bateador ahead behind"
 },
 {
  "t": "Error del ensamble por tamaño del cuadro",
  "r": "Cruces",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "#tamano-cuadro",
  "n": "ATP real: grande +2,13 pp en test, chico +0,16 pp; el 128 solo +3,87 pp y el 96 −2,75 pp",
  "k": "ensamble cuadro draw size 128 96 grande chico atp"
 },
 {
  "t": "Kelly con bono de depósito y rollover",
  "r": "Cruces",
  "w": 45,
  "s": "Simulación · en curso",
  "u": "#kelly-bono-deposito",
  "n": "simulación bono supuesto $500 supuestos a 10x supuesto: valor supuesto neto $250 supuestos, equilibrio supuesto 20x supuesto",
  "k": "kelly bono deposito rollover wagering requisito bloqueo"
 },
 {
  "t": "Patrocinio de calcetines",
  "r": "Cruces",
  "w": 45,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-calcetines",
  "n": "ilustrativo fee supuesto $0,25 M supuestos: visibilidad supuesta efectiva 12 % supuesto, CPM supuesto atento $34,72 supuesto",
  "k": "calcetines medias socks patrocinio cpm oclusion visibilidad"
 },
 {
  "t": "Derechos de archivo audiovisual",
  "r": "Cruces",
  "w": 45,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-archivo",
  "n": "ilustrativo licencia supuesta $1,0 M supuestos: PV supuesto de la participación supuesta $1,54 M supuestos, cola supuesta larga",
  "k": "archivo footage derechos clips cola participacion licencia"
 },
 {
  "t": "CXXIV · Margen (margin)",
  "r": "Finanzas",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "margin 15,20; p99,7 (titular tal como se suministro)",
  "k": "cxxiv margin margen 15,20 p99,7"
 },
 {
  "t": "CXXV · PNFI e IP",
  "r": "Finanzas",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PNFI 15,01; IP 5,85 (titular tal como se suministro)",
  "k": "cxxv pnfi ip 15,01 5,85"
 },
 {
  "t": "CXXVI · ARKG e IDNA",
  "r": "Finanzas",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ARKG 1,318; IDNA 1,597 (titular tal como se suministro)",
  "k": "cxxvi arkg idna 1,318 1,597"
 },
 {
  "t": "CXXVII · XMHQ, DON e IJH",
  "r": "Finanzas",
  "w": 28,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "XMHQ 5,870; DON 5,226; IJH 6,013 (titular tal como se suministro)",
  "k": "cxxvii xmhq don ijh 5,870 5,226 6,013"
 },
 {
  "t": "200 · Receptor (recipient): ataque central y xT",
  "r": "Deporte",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "recipient attack-central xT 0,0160 (titular tal como se suministro)",
  "k": "200 recipient receptor attack central xt 0,0160"
 },
 {
  "t": "201 · Huella (fingerprint) YoY: ace en dura",
  "r": "Deporte",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "fingerprint YoY ace hard r 0,887 (titular tal como se suministro)",
  "k": "201 fingerprint huella yoy ace hard dura 0,887"
 },
 {
  "t": "202 · Snapper: proxy plano (flat)",
  "r": "Deporte",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "snapper proxy flat (titular tal como se suministro)",
  "k": "202 snapper proxy flat plano"
 },
 {
  "t": "203 · Entropía del pitcher (pitcher entropy)",
  "r": "Deporte",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "pitcher entropy ahead 2,968 (titular tal como se suministro)",
  "k": "203 pitcher entropy entropia ahead 2,968"
 },
 {
  "t": "Error del ensamble por indoor/outdoor proxy",
  "r": "Cruces",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "#indoor-proxy",
  "n": "ATP real, proxy por nombre: indoor proxy +1,68 pp en test, resto +0,76 pp; Paris Masters +2,46 pp",
  "k": "ensamble indoor outdoor proxy nombre torneo paris atp techo"
 },
 {
  "t": "Kelly con apuesta gratis (free bet)",
  "r": "Cruces",
  "w": 46,
  "s": "Simulación · en curso",
  "u": "#kelly-apuesta-gratis",
  "n": "simulación token supuesto $100 supuestos a cuota supuesta 4,0 supuesta: valor supuesto $71,25 supuestos, conversión supuesta 71,25 % supuesta",
  "k": "kelly free bet apuesta gratis token conversion stake no devuelto"
 },
 {
  "t": "Patrocinio de ropa de calentamiento",
  "r": "Cruces",
  "w": 46,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-calentamiento",
  "n": "ilustrativo fee supuesto $0,40 M supuestos: tune-in supuesto 35 % supuesto, CPM supuesto atento $47,62 supuesto",
  "k": "calentamiento warmup kit patrocinio cpm tune-in audiencia"
 },
 {
  "t": "Derechos de clips de highlights",
  "r": "Cruces",
  "w": 46,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-highlights",
  "n": "ilustrativo licencia supuesta $0,50 M supuestos: PV supuesto de la participación supuesta $0,75 M supuestos, decaimiento supuesto 40 % supuesto",
  "k": "highlights clips derechos perecedero decaimiento participacion licencia"
 },
 {
  "t": "Error del ensamble por mes/temporada",
  "r": "Cruces",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "#mes-temporada",
  "n": "ATP real, mes de inicio del torneo: abr-jun +1,77 pp en test, jul-sep −0,20 pp; junio replica +3,13 pp",
  "k": "ensamble mes temporada trimestre tourney_date inicio calendario atp"
 },
 {
  "t": "Kelly con cashback (reembolso de pérdida)",
  "r": "Cruces",
  "w": 47,
  "s": "Simulación · en curso",
  "u": "#kelly-cashback",
  "n": "simulación cashback supuesto 10 % supuesto: Kelly supuesto 16,11 % supuesto contra 10,00 % supuesto sin cashback supuesto",
  "k": "kelly cashback reembolso perdida loss rebate efectivo rollover"
 },
 {
  "t": "Patrocinio del balón de partido",
  "r": "Cruces",
  "w": 47,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-balon",
  "n": "ilustrativo fee supuesto $0,45 M supuestos: visibilidad supuesta efectiva 12 % supuesto, CPM supuesto atento $37,50 supuesto",
  "k": "balon patrocinio cpm legibilidad logo en cuadro"
 },
 {
  "t": "Derechos de datos / feed oficial",
  "r": "Cruces",
  "w": 47,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos",
  "n": "ilustrativo licencia supuesta $1,60 M supuestos: PV supuesto de la participación supuesta $1,87 M supuestos, crecimiento supuesto 15 % supuesto",
  "k": "datos feed derechos oficial latencia participacion licencia crecimiento"
 },
 {
  "t": "Error del ensamble por mes de transición de superficie",
  "r": "Cruces",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "#transicion-superficie",
  "n": "ATP real, proxy declarado abr/jun/jul: transición +1,56 pp en test contra +0,63 pp estable; voltea vs validación",
  "k": "ensamble transicion superficie proxy mes atp arcilla cesped"
 },
 {
  "t": "Kelly con odds boost (cuota mejorada)",
  "r": "Cruces",
  "w": 48,
  "s": "Simulación · en curso",
  "u": "#kelly-odds-boost",
  "n": "simulación boost supuesto 25 % supuesto: cuota supuesta 2,25 supuesta, Kelly supuesto 19,00 % supuesto contra 10,00 % supuesto",
  "k": "kelly odds boost cuota mejorada ganancia neta"
 },
 {
  "t": "Patrocinio del guante",
  "r": "Cruces",
  "w": 48,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-guante",
  "n": "ilustrativo fee supuesto $0,30 M supuestos: visibilidad supuesta efectiva 10 % supuesto, CPM supuesto atento $40,00 supuesto",
  "k": "guante patrocinio cpm legibilidad logo en cuadro"
 },
 {
  "t": "Derechos de datos para apuestas",
  "r": "Cruces",
  "w": 48,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-apuestas",
  "n": "ilustrativo licencia supuesta $2,00 M supuestos: PV supuesto de la participación supuesta $2,86 M supuestos, crecimiento supuesto 20 % supuesto",
  "k": "datos apuestas derechos feed latencia integridad participacion licencia"
 },
 {
  "t": "204 · Origen (origin): ataque central y xG",
  "r": "Deporte",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "origin attack-central xG 3,91/100 (titular tal como se suministro)",
  "k": "204 origin origen attack central xg 3,91"
 },
 {
  "t": "205 · Hold Top10 contra 101+",
  "r": "Deporte",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "hold Top10 86,58 vs 101+ 76,54 (titular tal como se suministro)",
  "k": "205 hold top10 86,58 101 76,54"
 },
 {
  "t": "206 · Punt: continuidad neta plana (continuity net flat)",
  "r": "Deporte",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt continuity net flat (titular tal como se suministro)",
  "k": "206 punt continuity continuidad net flat plano"
 },
 {
  "t": "207 · Entropía por inning (entropy)",
  "r": "Deporte",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy inning1 2,773, 9th 2,867 (titular tal como se suministro)",
  "k": "207 entropy entropia inning1 2,773 9th 2,867"
 },
 {
  "t": "208 · Matriz (matrix): canal de ataque a central y xT",
  "r": "Deporte",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "matrix attack channel to central xT 0,0246 (titular tal como se suministro)",
  "k": "208 matrix matriz attack channel canal central xt 0,0246"
 },
 {
  "t": "209 · Hold por siembra (seed hold) 1-4 contra no sembrado",
  "r": "Deporte",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "seed hold 1-4 86,31, unseeded 78,17 (titular tal como se suministro)",
  "k": "209 seed siembra hold 1-4 86,31 unseeded 78,17"
 },
 {
  "t": "210 · Punt return: nuevo contra 60+",
  "r": "Deporte",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt return new 3,87 vs 60+ 4,11 (titular tal como se suministro)",
  "k": "210 punt return new nuevo 3,87 60 4,11"
 },
 {
  "t": "211 · Entropía (entropy): bases vacías contra RISP",
  "r": "Deporte",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy empty 2,822, RISP 2,922 (titular tal como se suministro)",
  "k": "211 entropy entropia empty vacias 2,822 risp 2,922"
 },
 {
  "t": "CXXIX · Fed: receipts contra exp (gastos)",
  "r": "Finanzas",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "fed receipts 18,44, exp 23,91 (titular tal como se suministro)",
  "k": "cxxix fed receipts exp 18,44 23,91"
 },
 {
  "t": "CXXX · Openness (apertura)",
  "r": "Finanzas",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "openness 26,38 (titular tal como se suministro)",
  "k": "cxxx openness apertura 26,38"
 },
 {
  "t": "CXXXI · UFO contra ARKX",
  "r": "Finanzas",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "UFO 1,511, ARKX 1,343 (titular tal como se suministro)",
  "k": "cxxxi ufo arkx 1,511 1,343"
 },
 {
  "t": "CXXXII · QUAL contra SPHQ",
  "r": "Finanzas",
  "w": 29,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "QUAL 5,262, SPHQ 5,380 (titular tal como se suministro)",
  "k": "cxxxii qual sphq 5,262 5,380"
 },
 {
  "t": "212 · Matriz (matrix): entropía Irán contra España",
  "r": "Deporte",
  "w": 55,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "matrix entropy Iran 5,367, Spain 5,034 (titular tal como se suministro)",
  "k": "212 matrix matriz entropy entropia iran espana 5,367 5,034"
 },
 {
  "t": "213 · Entry hold: directo contra LL",
  "r": "Deporte",
  "w": 55,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry hold direct 80,81, LL 75,14 (titular tal como se suministro)",
  "k": "213 entry hold directo direct 80,81 ll 75,14"
 },
 {
  "t": "214 · Punt landing: hang time no observable",
  "r": "Deporte",
  "w": 55,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt landing hang time unobservable (titular tal como se suministro)",
  "k": "214 punt landing hang time unobservable no observable"
 },
 {
  "t": "215 · Entropía (entropy) por outs: peak 1",
  "r": "Deporte",
  "w": 55,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy outs peak 1 (titular tal como se suministro)",
  "k": "215 entropy entropia outs peak 1"
 },
 {
  "t": "216 · Entropía por jugador (player entropy): Amrabat",
  "r": "Deporte",
  "w": 56,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "player entropy Amrabat -0,155, split r 0,875 (titular tal como se suministro)",
  "k": "216 player entropy entropia amrabat -0,155 split 0,875"
 },
 {
  "t": "217 · Hold por ronda (round hold): R128 contra Final",
  "r": "Deporte",
  "w": 56,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "round hold R128 78,99, Final 82,56 (titular tal como se suministro)",
  "k": "217 round hold ronda r128 78,99 final 82,56"
 },
 {
  "t": "218 · Punt landing: split",
  "r": "Deporte",
  "w": 56,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt landing split r 0,800 (titular tal como se suministro)",
  "k": "218 punt landing split 0,800"
 },
 {
  "t": "219 · Entropía (entropy): win5+ contra lose, composición",
  "r": "Deporte",
  "w": 56,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy win5+ 3,041, lose 2,791, composition (titular tal como se suministro)",
  "k": "219 entropy entropia win5+ 3,041 lose 2,791 composition composicion"
 },
 {
  "t": "CXXXIV · Impuestos estatales y locales (state/local taxes): % del PIB",
  "r": "Finanzas",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "state/local taxes 8,51% GDP, property 29,34% of total (titular tal como se suministro)",
  "k": "cxxxiv state local taxes impuestos estatales locales 8,51 gdp pib property propiedad 29,34"
 },
 {
  "t": "CXXXV · Precios del comercio (trade prices): bienes X contra M",
  "r": "Finanzas",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "trade prices X goods +9,95% y/y, M goods +8,94% (titular tal como se suministro)",
  "k": "cxxxv trade prices precios comercio x goods bienes 9,95 m 8,94"
 },
 {
  "t": "CXXXVI · MSOS contra YOLO",
  "r": "Finanzas",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "MSOS 0,157x, CAGR -25,93%, DD -95,0% vs YOLO 0,236x (titular tal como se suministro)",
  "k": "cxxxvi msos 0,157x cagr -25,93 dd -95,0 yolo 0,236x"
 },
 {
  "t": "CXXXVII · VTV contra IVE",
  "r": "Finanzas",
  "w": 30,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VTV 8,173x/9,64% vs IVE 7,023x/8,91% (titular tal como se suministro)",
  "k": "cxxxvii vtv 8,173x 9,64 ive 7,023x 8,91"
 },
 {
  "t": "Error del ensamble por formato × superficie",
  "r": "Cruces",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "#formato-superficie",
  "n": "ATP real: Bo5 +4,90/+5,01/+7,47 pp en test en las tres superficies; Bo3 chica salvo hierba +1,75 pp",
  "k": "ensamble formato superficie bestof bo3 bo5 atp dura arcilla hierba"
 },
 {
  "t": "Kelly con pago anticipado (early payout)",
  "r": "Cruces",
  "w": 49,
  "s": "Simulación · en curso",
  "u": "#kelly-pago-anticipado",
  "n": "simulación rescate supuesto 5 pp supuestos: probabilidad supuesta efectiva supuesta 60 % supuesta, Kelly supuesto 20,00 % supuesto",
  "k": "kelly pago anticipado early payout rescate disparador"
 },
 {
  "t": "Patrocinio de las botas",
  "r": "Cruces",
  "w": 49,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-botas",
  "n": "ilustrativo fee supuesto $0,25 M supuestos: visibilidad supuesta efectiva 6 % supuesto, CPM supuesto atento $41,67 supuesto",
  "k": "botas patrocinio cpm legibilidad logo en cuadro"
 },
 {
  "t": "Derechos de datos para scouting",
  "r": "Cruces",
  "w": 49,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-scouting",
  "n": "ilustrativo licencia supuesta $0,80 M supuestos: PV supuesto de la participación supuesta $0,85 M supuestos, crecimiento supuesto 8 % supuesto",
  "k": "datos scouting derechos captacion participacion licencia crecimiento"
 },
 {
  "t": "220 · Entropía por posición (entropy position): pivots",
  "r": "Deporte",
  "w": 57,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy position pivots 5,128 (titular tal como se suministro)",
  "k": "220 entropy entropia position posicion pivots 5,128"
 },
 {
  "t": "221 · Draw hold 24-32",
  "r": "Deporte",
  "w": 57,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "draw hold 24-32 80,83 (titular tal como se suministro)",
  "k": "221 draw hold 24-32 80,83"
 },
 {
  "t": "222 · Punt cold: residual",
  "r": "Deporte",
  "w": 57,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt cold residual +1,91 (titular tal como se suministro)",
  "k": "222 punt cold residual +1,91"
 },
 {
  "t": "223 · Leverage entropy: alta",
  "r": "Deporte",
  "w": 57,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "leverage entropy alta 2,786 (titular tal como se suministro)",
  "k": "223 leverage entropy entropia alta 2,786"
 },
 {
  "t": "224 · Entropía por formación (entropy formation): 442",
  "r": "Deporte",
  "w": 58,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy formation 442 5,343 (titular tal como se suministro)",
  "k": "224 entropy entropia formation formacion 442 5,343"
 },
 {
  "t": "225 · Indoor hold contra resto",
  "r": "Deporte",
  "w": 58,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "indoor hold 81,67 vs 79,88 (titular tal como se suministro)",
  "k": "225 indoor hold 81,67 79,88"
 },
 {
  "t": "226 · Punt perdiendo por 15 (losing15): gross",
  "r": "Deporte",
  "w": 58,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt losing15 gross 48,7 (titular tal como se suministro)",
  "k": "226 punt losing15 perdiendo gross 48,7"
 },
 {
  "t": "227 · Entropía por parque (park entropy): TOR contra TB",
  "r": "Deporte",
  "w": 58,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "park entropy TOR 2,928, TB 2,764 (titular tal como se suministro)",
  "k": "227 park entropy entropia parque tor 2,928 tb 2,764"
 },
 {
  "t": "228 · Entropía (entropy) +1",
  "r": "Deporte",
  "w": 59,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy +1 5,281 (titular tal como se suministro)",
  "k": "228 entropy entropia +1 5,281"
 },
 {
  "t": "229 · Hold por mes (month): Jun contra Apr",
  "r": "Deporte",
  "w": 59,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "month Jun hold 83,66, Apr 75,82 (titular tal como se suministro)",
  "k": "229 month mes jun hold 83,66 apr 75,82"
 },
 {
  "t": "230 · Punt Q4: gross",
  "r": "Deporte",
  "w": 59,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt Q4 gross 46,5 (titular tal como se suministro)",
  "k": "230 punt q4 gross 46,5"
 },
 {
  "t": "231 · Entropía (entropy): home contra away",
  "r": "Deporte",
  "w": 59,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "home entropy 2,852, away 2,859 (titular tal como se suministro)",
  "k": "231 home entropy entropia 2,852 away 2,859"
 },
 {
  "t": "Error del ensamble por formato × ronda",
  "r": "Cruces",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "#formato-ronda",
  "n": "ATP real: Bo5 +4,11/+10,08/+6,54 pp en test por tramo de ronda; Bo3 chica o negativa",
  "k": "ensamble formato ronda bestof bo3 bo5 atp temprana media tardia"
 },
 {
  "t": "Kelly con anulación / push",
  "r": "Cruces",
  "w": 50,
  "s": "Simulación · en curso",
  "u": "#kelly-push",
  "n": "simulación push supuesto 10 % supuesto: Kelly supuesto 11,11 % supuesto contra 0,00 % supuesto sin push supuesto",
  "k": "kelly push anulacion void empate stake devuelto"
 },
 {
  "t": "Patrocinio de las espinilleras",
  "r": "Cruces",
  "w": 50,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-espinilleras",
  "n": "ilustrativo fee supuesto $0,15 M supuestos: visibilidad supuesta efectiva 2,4 % supuesto, CPM supuesto atento $78,13 supuesto",
  "k": "espinilleras patrocinio cpm legibilidad logo media en cuadro"
 },
 {
  "t": "Derechos de datos de rendimiento",
  "r": "Cruces",
  "w": 50,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-rendimiento",
  "n": "ilustrativo licencia supuesta $1,20 M supuestos: PV supuesto de la participación supuesta $1,48 M supuestos, crecimiento supuesto 12 % supuesto",
  "k": "datos rendimiento derechos tracking wearable participacion licencia crecimiento"
 },
 {
  "t": "232 · Entropía (entropy) por minuto: 90+",
  "r": "Deporte",
  "w": 60,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy minute 90+ 5,322 bits (titular tal como se suministro)",
  "k": "232 entropy entropia minute minuto 90+ 5,322 bits"
 },
 {
  "t": "233 · Fingerprint level hold: G/M contra F",
  "r": "Deporte",
  "w": 60,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "fingerprint level hold G/M 79,32%, F 82,78% (titular tal como se suministro)",
  "k": "233 fingerprint level hold g/m 79,32 f 82,78"
 },
 {
  "t": "234 · Punt origin 41-50: inside-10",
  "r": "Deporte",
  "w": 60,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt origin 41-50 inside-10 51,10% (titular tal como se suministro)",
  "k": "234 punt origin origen 41-50 inside-10 51,10"
 },
 {
  "t": "235 · Entropía (entropy) por weekday: Mon, weekend contra weekday",
  "r": "Deporte",
  "w": 60,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy weekday Mon 2,864, weekend-weekday +0,003 (titular tal como se suministro)",
  "k": "235 entropy entropia weekday mon 2,864 weekend weekday +0,003"
 },
 {
  "t": "Error del ensamble por formato × entrada",
  "r": "Cruces",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "#formato-entrada",
  "n": "ATP real: favorito Q +7,78 pp Bo3 y +11,93 pp Bo5 en test (n=330/33); WC Bo3 -5,31 pp; LL Bo5 inestable, celdas chicas",
  "k": "ensamble formato entrada bestof bo3 bo5 atp qualifier wildcard lucky loser ll"
 },
 {
  "t": "Kelly con doble oportunidad / draw-no-bet",
  "r": "Cruces",
  "w": 51,
  "s": "Simulación · en curso",
  "u": "#kelly-doble-oportunidad",
  "n": "simulación vista supuesta 1X2: Kelly supuesto local supuesta 2,69 % supuesto, doble oportunidad supuesta 5,50 % supuesto, draw-no-bet supuesto 8,93 % supuesto",
  "k": "kelly doble oportunidad double chance draw no bet empate 1x2"
 },
 {
  "t": "Patrocinio del brazalete de capitán",
  "r": "Cruces",
  "w": 51,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-brazalete",
  "n": "ilustrativo fee supuesto $0,60 M supuestos: visibilidad supuesta efectiva 12,5 % supuesto, CPM supuesto atento $35,56 supuesto",
  "k": "brazalete capitan patrocinio cpm legibilidad logo en cuadro"
 },
 {
  "t": "Derechos de datos biométricos / wearable",
  "r": "Cruces",
  "w": 51,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-biometricos",
  "n": "ilustrativo licencia supuesta $0,70 M supuestos: PV supuesto de la participación supuesta $0,86 M supuestos, crecimiento supuesto 15 % supuesto",
  "k": "datos biometricos wearable derechos frecuencia cardiaca sueno participacion licencia crecimiento"
 },
 {
  "t": "CXXXIX · Composición de impuestos federales (federal tax comp)",
  "r": "Finanzas",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "federal tax comp personal 71,32%, corporate 17,55%, customs 7,17% (titular tal como se suministro)",
  "k": "cxxxix federal tax comp impuestos federales personal 71,32 corporate 17,55 customs aduanas 7,17"
 },
 {
  "t": "CXL · Volúmenes de comercio (trade volumes): bienes de importación contra servicios",
  "r": "Finanzas",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "trade volumes import goods +13,71% y/y, services -2,30% (titular tal como se suministro)",
  "k": "cxl trade volumes volumenes comercio import goods bienes importacion +13,71 services servicios -2,30"
 },
 {
  "t": "CXLI · BETZ contra PEJ (LCA/BJK muertos, pivote)",
  "r": "Finanzas",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "BETZ 1,106x, CAGR 1,58%, DD -59% vs PEJ 2,413x; LCA/BJK dead, pivot (titular tal como se suministro)",
  "k": "cxli betz 1,106x cagr 1,58 dd -59 pej 2,413x lca bjk dead muertos pivot pivote"
 },
 {
  "t": "CXLII · VUG contra IVW",
  "r": "Finanzas",
  "w": 31,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VUG 12,512x/11,70% vs IVW 11,939x/11,47% (titular tal como se suministro)",
  "k": "cxlii vug 12,512x 11,70 ivw 11,939x 11,47"
 },
 {
  "t": "236 · Entropía (entropy) estado × minuto: interacción",
  "r": "Deporte",
  "w": 61,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy state x minute interaction +0,096 bits (titular tal como se suministro)",
  "k": "236 entropy entropia state estado minute minuto interaction interaccion +0,096 bits"
 },
 {
  "t": "237 · Entrada × superficie (entry x surface): LL dura, hold",
  "r": "Deporte",
  "w": 61,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x surface LL hard hold -5,67pp (titular tal como se suministro)",
  "k": "237 entry entrada surface superficie ll hard dura hold -5,67pp"
 },
 {
  "t": "238 · Punt diferencial final: resid, perdiendo por 15 (losing15)",
  "r": "Deporte",
  "w": 61,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt differential final resid -1,80, losing15 (titular tal como se suministro)",
  "k": "238 punt differential diferencial final resid -1,80 losing15 perdiendo"
 },
 {
  "t": "239 · Entropía (entropy) por mes: Apr contra Sep",
  "r": "Deporte",
  "w": 61,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy month Apr 2,874, Sep 2,818 (titular tal como se suministro)",
  "k": "239 entropy entropia month mes apr 2,874 sep 2,818"
 },
 {
  "t": "Error del ensamble por formato × cruce de manos",
  "r": "Cruces",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "#formato-manos",
  "n": "ATP real: L-L Bo3 -4,93 pp en test (n=139), replica; Bo5 L-L celda chica (n=32); Bo5 L-R/R-L/R-R +3,73/+3,79/+5,96 pp",
  "k": "ensamble formato manos handedness bestof bo3 bo5 atp zurdo diestro l-r r-l l-l r-r"
 },
 {
  "t": "Kelly con hándicap asiático",
  "r": "Cruces",
  "w": 52,
  "s": "Simulación · en curso",
  "u": "#kelly-handicap-asiatico",
  "n": "simulación margen supuesto: Kelly supuesto -0,5 supuesto 10,00 % supuesto, -0,75 supuesto 9,14 % supuesto, -1,25 supuesto 0,00 % supuesto",
  "k": "kelly handicap asiatico asian cuarto linea margen media perdida push"
 },
 {
  "t": "Patrocinio del kit arbitral",
  "r": "Cruces",
  "w": 52,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-arbitral",
  "n": "ilustrativo fee supuesto $0,35 M supuestos: visibilidad supuesta efectiva 6,3 % supuesto, CPM supuesto atento $34,72 supuesto",
  "k": "kit arbitral arbitro referee patrocinio cpm legibilidad logo en cuadro var"
 },
 {
  "t": "Derechos de datos de arbitraje / VAR",
  "r": "Cruces",
  "w": 52,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-var",
  "n": "ilustrativo licencia supuesta $0,90 M supuestos: PV supuesto de la participación supuesta $1,23 M supuestos, crecimiento supuesto 10 % supuesto",
  "k": "datos arbitraje var officiating derechos decisiones revisiones participacion licencia crecimiento"
 },
 {
  "t": "CXLIII · Gasto federal (fed exp): salud (health), SS, interés, defensa",
  "r": "Finanzas",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "fed exp health 30,96% SS 20,98 interest 16,81 defense 15,59 (titular tal como se suministro)",
  "k": "cxliii fed exp gasto federal health salud ss interest interes defense defensa 30,96% 20,98 16,81 15,59"
 },
 {
  "t": "CXLIV · Exportaciones netas (net exports): contribución (contrib)",
  "r": "Finanzas",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "net exports contrib -3,21pp (titular tal como se suministro)",
  "k": "cxliv net exports exportaciones netas contrib contribucion -3,21pp"
 },
 {
  "t": "CXLV · NERD contra HERO",
  "r": "Finanzas",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "NERD 1,684x 7,64% HERO 2,033x 10,54% (titular tal como se suministro)",
  "k": "cxlv nerd hero 1,684x 7,64% 2,033x 10,54%"
 },
 {
  "t": "CXLVI · VTI contra ITOT",
  "r": "Finanzas",
  "w": 32,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VTI 9,911x 10,57 ITOT 9,624x 10,43 (titular tal como se suministro)",
  "k": "cxlvi vti itot 9,911x 10,57 9,624x 10,43"
 },
 {
  "t": "240 · Entropía (entropy) posesión (possession): pico 4th-5th",
  "r": "Deporte",
  "w": 62,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy possession peak 4th-5th 5,268 bits, 10th+ 5,130 (titular tal como se suministro)",
  "k": "240 entropy entropia possession posesion peak pico 4th-5th 5,268 bits 10th+ 5,130"
 },
 {
  "t": "241 · Entrada × nivel (entry x level): LL Slam, hold",
  "r": "Deporte",
  "w": 62,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x level LL Slam hold -6,07pp (titular tal como se suministro)",
  "k": "241 entry entrada level nivel ll slam hold -6,07pp"
 },
 {
  "t": "242 · Punt viento × origen (wind x origin): pin15+ final, touchbacks",
  "r": "Deporte",
  "w": 62,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt wind x origin pin15+ final +3,93 touchbacks (titular tal como se suministro)",
  "k": "242 punt wind viento origin origen pin15+ final +3,93 touchbacks"
 },
 {
  "t": "243 · Entropía (entropy) count × outs: brecha (gap) interacción",
  "r": "Deporte",
  "w": 62,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy count x outs gap interaction -0,283 (titular tal como se suministro)",
  "k": "243 entropy entropia count conteo outs gap brecha interaction interaccion -0,283"
 },
 {
  "t": "Error del ensamble por formato × brecha de edad",
  "r": "Cruces",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "#formato-edad",
  "n": "ATP real: favorito 4+ viejo Bo3 -5,66 pp en test, Bo5 +0,31 pp; Bo5 desplaza todas las celdas +5 a +6 pp",
  "k": "ensamble formato edad age gap bestof bo3 bo5 atp favorito viejo joven"
 },
 {
  "t": "Kelly over/under de totales",
  "r": "Cruces",
  "w": 53,
  "s": "Simulación · en curso",
  "u": "#kelly-over-under",
  "n": "simulación lambda supuesto 2,70 supuesto: Kelly supuesto over supuesto 2,5 supuesto 3,63 % supuesto, under supuesto 0,00 % supuesto",
  "k": "kelly over under totales totals lambda poisson goles linea"
 },
 {
  "t": "Patrocinio de la mascota",
  "r": "Cruces",
  "w": 53,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-mascota",
  "n": "ilustrativo fee supuesto $0,45 M supuestos: visibilidad supuesta efectiva 7,2 % supuesto, CPM supuesto atento $22,73 supuesto",
  "k": "mascota mascot patrocinio cpm disfraz legibilidad atencion"
 },
 {
  "t": "Derechos de datos del estadio / venue",
  "r": "Cruces",
  "w": 53,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-estadio",
  "n": "ilustrativo licencia supuesta $1,10 M supuestos: PV supuesto de la participación supuesta $1,37 M supuestos, crecimiento supuesto 8 % supuesto",
  "k": "datos estadio venue stadium derechos flujos sensores participacion licencia crecimiento"
 },
 {
  "t": "244 · Entropía posesión × origen (entropy possession origin): ataque contra defensa",
  "r": "Deporte",
  "w": 63,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy possession origin attack 4,799 vs def 5,249 (titular tal como se suministro)",
  "k": "244 entropy entropia possession posesion origin origen attack ataque def defensa 4,799 5,249"
 },
 {
  "t": "245 · Entrada × ronda (entry x round): LL",
  "r": "Deporte",
  "w": 63,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x round LL -5,09 both (titular tal como se suministro)",
  "k": "245 entry entrada round ronda ll -5,09 both ambos"
 },
 {
  "t": "246 · Punt temperatura × origen (temp x origin): frío-cálido, bombazo, pin",
  "r": "Deporte",
  "w": 63,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt temp x origin cold-warm bombazo +3,59 pin -2,45 (titular tal como se suministro)",
  "k": "246 punt temp temperatura origin origen cold frio warm calido bombazo +3,59 pin -2,45"
 },
 {
  "t": "247 · Entropía bases × outs (entropy bases x outs): RISP-empty, interacción",
  "r": "Deporte",
  "w": 63,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy bases x outs RISP-empty interaction -0,062 (titular tal como se suministro)",
  "k": "247 entropy entropia bases outs risp empty interaction interaccion -0,062"
 },
 {
  "t": "Error del ensamble por formato × brecha de altura",
  "r": "Cruces",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "#formato-altura",
  "n": "ATP real: Bo5 test gradiente de altura +3,44 a +6,91 pp; Bo3 test plano -0,92 a +0,84 pp",
  "k": "ensamble formato altura height gap bestof bo3 bo5 atp favorito alto bajo"
 },
 {
  "t": "Kelly ambos equipos marcan (BTTS)",
  "r": "Cruces",
  "w": 54,
  "s": "Simulación · en curso",
  "u": "#kelly-btts",
  "n": "simulación lambdas supuestos 1,55/1,15 supuestos: Kelly supuesto ambos supuestos 5,23 % supuesto, combo supuesto over supuesto 5,51 % supuesto",
  "k": "kelly btts ambos marcan both teams score lambda poisson combo over"
 },
 {
  "t": "Patrocinio del equipo de baile / porras",
  "r": "Cruces",
  "w": 54,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-baile",
  "n": "ilustrativo fee supuesto $0,30 M supuestos: visibilidad supuesta efectiva 9,0 % supuesto, CPM supuesto atento $12,82 supuesto",
  "k": "baile porras dance cheer patrocinio cpm rutina uniforme legibilidad atencion"
 },
 {
  "t": "Derechos de datos de aficionados / CRM",
  "r": "Cruces",
  "w": 54,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-aficionados",
  "n": "ilustrativo licencia supuesta $0,85 M supuestos: PV supuesto de la participación supuesta $0,87 M supuestos, crecimiento supuesto 12 % supuesto",
  "k": "datos aficionados fan crm derechos identidad consentimiento participacion licencia crecimiento"
 },
 {
  "t": "CXLVII · Gasto estatal/local (state/local exp): % del PIB (GDP), consumo (consumption), prestaciones (benefits)",
  "r": "Finanzas",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "state/local exp 14,00%GDP consumption 65,29 benefits 28,74 (titular tal como se suministro)",
  "k": "cxlvii state local exp gasto estatal local gdp pib consumption consumo benefits prestaciones 14,00% 65,29 28,74"
 },
 {
  "t": "CXLVIII · C/I/G: contribución (contrib)",
  "r": "Finanzas",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "C/I/G +7,49pp (titular tal como se suministro)",
  "k": "cxlviii c i g contrib contribucion +7,49pp"
 },
 {
  "t": "CXLIX · QTUM contra QQQ",
  "r": "Finanzas",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "QTUM 5,380x 22,88% QQQ 17,47 (titular tal como se suministro)",
  "k": "cxlix qtum qqq 5,380x 22,88% 17,47"
 },
 {
  "t": "CL · VXF contra SPTM",
  "r": "Finanzas",
  "w": 33,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VXF 10,369x 9,88 SPTM 10,081x 9,75 (titular tal como se suministro)",
  "k": "cl vxf sptm 10,369x 9,88 10,081x 9,75"
 },
 {
  "t": "248 · Entropía posesión × resultado (entropy possession outcome): tiro contra no tiro, selección",
  "r": "Deporte",
  "w": 64,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy possession outcome shot 5,162 vs no 5,245 selection declared (titular tal como se suministro)",
  "k": "248 entropy entropia possession posesion outcome resultado shot tiro no 5,162 5,245 selection seleccion declared declarada"
 },
 {
  "t": "249 · Entrada × cuadro (entry x draw): Q, hold",
  "r": "Deporte",
  "w": 64,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x draw Q hold -3,26 to -4,13 (titular tal como se suministro)",
  "k": "249 entry entrada draw cuadro q hold -3,26 -4,13"
 },
 {
  "t": "250 · Punt precipitación texto (punt precip text): lluvia, nieve, confundido",
  "r": "Deporte",
  "w": 64,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt precip text rain -0,05 final snow +5,60 n82 confounded (titular tal como se suministro)",
  "k": "250 punt precip precipitacion text texto rain lluvia -0,05 final snow nieve +5,60 n82 confounded confundido"
 },
 {
  "t": "251 · Entropía marcador × outs (entropy score x outs): ganando 5+, 0 outs",
  "r": "Deporte",
  "w": 64,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy score x outs winning5+ +0,247/0outs (titular tal como se suministro)",
  "k": "251 entropy entropia score marcador outs winning ganando 5+ +0,247 0outs"
 },
 {
  "t": "Error del ensamble por formato × brecha de ranking",
  "r": "Cruces",
  "w": 55,
  "s": "En curso · push en cola",
  "u": "#formato-ranking",
  "n": "ATP real: Bo5 test monotono +0,71 a +9,16 pp de peor ranking a 4x+ mejor; Bo3 medio plano",
  "k": "ensamble formato ranking rank gap bestof bo3 bo5 atp favorito brecha"
 },
 {
  "t": "Kelly marcador exacto (correct score)",
  "r": "Cruces",
  "w": 55,
  "s": "Simulación · en curso",
  "u": "#kelly-marcador-exacto",
  "n": "simulación lambdas supuestos 1,55/1,15 supuestos: Kelly supuesto 1-0 supuesto 0,99 % supuesto, 1-1 supuesto 0,00 % supuesto",
  "k": "kelly marcador exacto correct score lambda poisson 1-0 1-1 cuota larga"
 },
 {
  "t": "Patrocinio del túnel / entrada al campo",
  "r": "Cruces",
  "w": 55,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-tunel",
  "n": "ilustrativo fee supuesto $0,60 M supuestos: visibilidad supuesta efectiva 8,4 % supuesto, CPM supuesto atento $25,97 supuesto",
  "k": "tunel entrada tunnel entrance patrocinio cpm arco legibilidad atencion"
 },
 {
  "t": "Derechos de datos de boletería / ticketing",
  "r": "Cruces",
  "w": 55,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-boleteria",
  "n": "ilustrativo licencia supuesta $0,68 M supuestos: PV supuesto de la participación supuesta $0,65 M supuestos, crecimiento supuesto 9 % supuesto",
  "k": "datos boleteria ticketing derechos compra reventa no-show participacion licencia crecimiento"
 },
 {
  "t": "252 · Entropía (entropy) posesión (possession) duración (duration): menos de 5s, pico 10-20",
  "r": "Deporte",
  "w": 65,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy possession duration <5s 4,861 peak 10-20 5,286 (titular tal como se suministro)",
  "k": "252 entropy entropia possession posesion duration duracion <5s 4,861 peak pico 10-20 5,286"
 },
 {
  "t": "253 · Entrada × temporada (entry x season): Q",
  "r": "Deporte",
  "w": 65,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x season Q -3,85 to -2,17 (titular tal como se suministro)",
  "k": "253 entry entrada season temporada q -3,85 -2,17"
 },
 {
  "t": "254 · Punt superficie (punt surface): pin, artificial",
  "r": "Deporte",
  "w": 65,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt surface pin artificial -2,47 (titular tal como se suministro)",
  "k": "254 punt surface superficie pin artificial -2,47"
 },
 {
  "t": "255 · Entropía (entropy) entrada × marcador (inning x score): ganando 5+ tarde (winning5+ late)",
  "r": "Deporte",
  "w": 65,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy inning x score winning5+ late +0,348 (titular tal como se suministro)",
  "k": "255 entropy entropia inning entrada score marcador winning ganando 5+ late tarde +0,348"
 },
 {
  "t": "Error del ensamble por formato × brecha de siembra",
  "r": "Cruces",
  "w": 56,
  "s": "En curso · push en cola",
  "u": "#formato-siembra",
  "n": "ATP real: favorito sembrado Bo5 +7,51 pp en test contra Bo3 +0,13 pp; ambos sembrados mejor Bo5 +8,12 pp",
  "k": "ensamble formato siembra seed gap bestof bo3 bo5 atp favorito sembrado"
 },
 {
  "t": "Kelly goleador en cualquier momento (anytime scorer)",
  "r": "Cruces",
  "w": 56,
  "s": "Simulación · en curso",
  "u": "#kelly-goleador",
  "n": "simulación lambda supuesto de equipo supuesto 1,55 supuesto: Kelly supuesto delantero supuesto 0,24 % supuesto, extremo supuesto 2,21 % supuesto",
  "k": "kelly goleador anytime scorer lambda poisson delantero extremo marca"
 },
 {
  "t": "Patrocinio del banquillo / dugout",
  "r": "Cruces",
  "w": 56,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-banquillo",
  "n": "ilustrativo fee supuesto $0,85 M supuestos: visibilidad supuesta efectiva 9,9 % supuesto, CPM supuesto atento $35,77 supuesto",
  "k": "banquillo dugout bench patrocinio cpm respaldo legibilidad atencion"
 },
 {
  "t": "Derechos de datos de concesiones",
  "r": "Cruces",
  "w": 56,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-concesiones",
  "n": "ilustrativo licencia supuesta $0,52 M supuestos: PV supuesto de la participación supuesta $0,44 M supuestos, crecimiento supuesto 11 % supuesto",
  "k": "datos concesiones concessions derechos comida bebida puesto participacion licencia crecimiento"
 },
 {
  "t": "CLI · PCE: servicios (services), no duraderos (nondurable), duraderos (durable)",
  "r": "Finanzas",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PCE services 68,78 nondurable 20,40 durable 10,82 (titular tal como se suministro)",
  "k": "cli pce services servicios nondurable no duraderos durable duraderos 68,78 20,40 10,82"
 },
 {
  "t": "CLII · Fijo (fixed), inventarios (inventories)",
  "r": "Finanzas",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "fixed +2,10 inventories +1,64 (titular tal como se suministro)",
  "k": "clii fixed fijo inventories inventarios +2,10 +1,64"
 },
 {
  "t": "CLIII · BLOK contra BKCH",
  "r": "Finanzas",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "BLOK 1,254x 4,33 BKCH 0,457x -13,65 (titular tal como se suministro)",
  "k": "cliii blok bkch 1,254x 4,33 0,457x -13,65"
 },
 {
  "t": "CLIV · IJR contra VB",
  "r": "Finanzas",
  "w": 34,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "IJR 8,050x 9,57 VB 8,105x 9,60 (titular tal como se suministro)",
  "k": "cliv ijr vb 8,050x 9,57 8,105x 9,60"
 },
 {
  "t": "256 · Entropía (entropy) posesión velocidad (possession speed): <0,20 contra 0,60+",
  "r": "Deporte",
  "w": 66,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy possession speed <0,20 5,398 vs 0,60+ 4,449 (titular tal como se suministro)",
  "k": "256 entropy entropia possession posesion speed velocidad <0,20 5,398 0,60+ 4,449"
 },
 {
  "t": "257 · Entrada × edad (entry x age): WC, LL33+",
  "r": "Deporte",
  "w": 66,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x age WC -5,63 to -1,66, LL33+ -8,26 (titular tal como se suministro)",
  "k": "257 entry entrada age edad wc -5,63 -1,66 ll33+ -8,26"
 },
 {
  "t": "258 · Punt techo × superficie (punt roof x surface): interacción (interaction), final",
  "r": "Deporte",
  "w": 66,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt roof x surface interaction -1,02 final (titular tal como se suministro)",
  "k": "258 punt roof techo surface superficie interaction interaccion -1,02 final"
 },
 {
  "t": "259 · Entropía (entropy) bases × marcador (bases x score): RISP contra bases vacías (RISP-empty)",
  "r": "Deporte",
  "w": 66,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy bases x score RISP-empty +0,098/+0,108 (titular tal como se suministro)",
  "k": "259 entropy entropia bases score marcador risp empty vacias +0,098 +0,108"
 },
 {
  "t": "Error del ensamble por formato × indoor proxy",
  "r": "Cruces",
  "w": 57,
  "s": "En curso · push en cola",
  "u": "#formato-indoor",
  "n": "ATP real, proxy declarado: Bo3 indoor proxy +1,69 pp en test; Bo5 indoor proxy n=0 en validación, 44 NextGen en test",
  "k": "ensamble formato indoor proxy bestof bo3 bo5 atp techo nombre torneo"
 },
 {
  "t": "Kelly primer goleador (first scorer)",
  "r": "Cruces",
  "w": 57,
  "s": "Simulación · en curso",
  "u": "#kelly-primer-goleador",
  "n": "simulación lambda supuesto rival supuesto 1,15 supuesto: Kelly supuesto delantero supuesto 0,80 % supuesto, abre supuesto 16,06 % supuesto",
  "k": "kelly primer goleador first scorer lambda poisson delantero abre marcador"
 },
 {
  "t": "Patrocinio del peto de calentamiento / warmup bib",
  "r": "Cruces",
  "w": 57,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-peto",
  "n": "ilustrativo fee supuesto $0,18 M supuestos: visibilidad supuesta efectiva 10,6 % supuesto, CPM supuesto atento $31,57 supuesto",
  "k": "peto calentamiento warmup bib patrocinio cpm dorsal legibilidad atencion"
 },
 {
  "t": "Derechos de datos de estacionamiento",
  "r": "Cruces",
  "w": 57,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-estacionamiento",
  "n": "ilustrativo licencia supuesta $0,38 M supuestos: PV supuesto de la participación supuesta $0,29 M supuestos, crecimiento supuesto 13 % supuesto",
  "k": "datos estacionamiento parking derechos llegada ocupacion placa participacion licencia crecimiento"
 },
 {
  "t": "260 · Entropía (entropy) directness: 6+ contra <0",
  "r": "Deporte",
  "w": 67,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy directness 6+ 5,347 vs <0 5,168 (titular tal como se suministro)",
  "k": "260 entropy entropia directness 6+ 5,347 <0 5,168"
 },
 {
  "t": "261 · Entrada × altura (entry x height): Q",
  "r": "Deporte",
  "w": 67,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x height Q -1,94 to -3,92 (titular tal como se suministro)",
  "k": "261 entry entrada height altura q -1,94 -3,92"
 },
 {
  "t": "262 · Punt divisional: pin, interacción (interaction), altitud ausente (altitude absent)",
  "r": "Deporte",
  "w": 67,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt divisional pin -0,79 interaction +1,16 altitude absent (titular tal como se suministro)",
  "k": "262 punt divisional pin -0,79 interaction interaccion +1,16 altitude altitud absent ausente"
 },
 {
  "t": "263 · Entropía (entropy) count × marcador (count x score): interacción (interaction)",
  "r": "Deporte",
  "w": 67,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy count x score interaction -0,188 (titular tal como se suministro)",
  "k": "263 entropy entropia count score marcador interaction interaccion -0,188"
 },
 {
  "t": "Error del ensamble por formato × mes/temporada",
  "r": "Cruces",
  "w": 58,
  "s": "En curso · push en cola",
  "u": "#formato-temporada",
  "n": "ATP real: Bo5 test +6,22/+6,03/+4,51 pp por temporada, Bo3 jul-sep -1,70 pp; Bo5 oct-dic n=0 en validación",
  "k": "ensamble formato mes temporada bestof bo3 bo5 atp calendario trimestre"
 },
 {
  "t": "Kelly último goleador (last scorer)",
  "r": "Cruces",
  "w": 58,
  "s": "Simulación · en curso",
  "u": "#kelly-ultimo-goleador",
  "n": "simulación fase supuesta tardía supuesta 25 % supuesto: Kelly supuesto delantero supuesto 0,70 % supuesto, cierra supuesto 17,25 % supuesto",
  "k": "kelly ultimo goleador last scorer lambda poisson fase tardia cierra marcador"
 },
 {
  "t": "Patrocinio del fondo de medios / media backdrop",
  "r": "Cruces",
  "w": 58,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-fondo-medios",
  "n": "ilustrativo fee supuesto $0,42 M supuestos: visibilidad supuesta efectiva 37,4 % supuesto, CPM supuesto atento $24,96 supuesto",
  "k": "fondo medios backdrop patrocinio cpm rueda prensa legibilidad atencion"
 },
 {
  "t": "Derechos de datos de retail/merchandising",
  "r": "Cruces",
  "w": 58,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-retail",
  "n": "ilustrativo licencia supuesta $0,46 M supuestos: PV supuesto de la participación supuesta $0,38 M supuestos, crecimiento supuesto 12 % supuesto",
  "k": "datos retail merchandising derechos compra talla cesta participacion licencia crecimiento"
 },
 {
  "t": "CLV · PCE: salud (health), vivienda (housing)",
  "r": "Finanzas",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PCE health 17,13 housing 17,97 (titular tal como se suministro)",
  "k": "clv pce health salud housing vivienda 17,13 17,97"
 },
 {
  "t": "CLVI · Residencial (residential) % PIB (GDP), no residencial (nonres)",
  "r": "Finanzas",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "residential 3,55 % GDP nonres 15,01 (titular tal como se suministro)",
  "k": "clvi residential residencial gdp pib nonres no residencial 3,55 15,01"
 },
 {
  "t": "CLVII · FINX contra IPAY",
  "r": "Finanzas",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "FINX 1,578x 4,59 IPAY 1,984x 6,97 (titular tal como se suministro)",
  "k": "clvii finx ipay 1,578x 4,59 1,984x 6,97"
 },
 {
  "t": "CLVIII · IJH contra VO",
  "r": "Finanzas",
  "w": 35,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "IJH 8,467x 9,81 VO 9,049x 10,13 (titular tal como se suministro)",
  "k": "clviii ijh vo 8,467x 9,81 9,049x 10,13"
 },
 {
  "t": "264 · Entropía (entropy) posesión × ancho (possession width): 40-60",
  "r": "Deporte",
  "w": 68,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy possession width 40-60 5,354 narrow 4,511 (titular tal como se suministro)",
  "k": "264 entropy entropia possession posesion width ancho 40-60 5,354 narrow estrecho 4,511"
 },
 {
  "t": "265 · Entrada × mano (entry x hand): Q",
  "r": "Deporte",
  "w": 68,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x hand Q lefty -1,89 righty -3,59 (titular tal como se suministro)",
  "k": "265 entry entrada hand mano q lefty zurdo -1,89 righty diestro -3,59"
 },
 {
  "t": "266 · Punt conferencia (punt conference): pin AFC-NFC",
  "r": "Deporte",
  "w": 68,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt conference pin AFC-NFC +0,43 mapping declared (titular tal como se suministro)",
  "k": "266 punt conference conferencia pin afc nfc +0,43 mapping mapeo declared declarado"
 },
 {
  "t": "267 · Entropía (entropy) bases × count (bases x count): interacción (interaction)",
  "r": "Deporte",
  "w": 68,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy bases x count interaction -0,285 (titular tal como se suministro)",
  "k": "267 entropy entropia bases count interaction interaccion -0,285"
 },
 {
  "t": "Error del ensamble por formato × transición de superficie",
  "r": "Cruces",
  "w": 59,
  "s": "En curso · push en cola",
  "u": "#formato-transicion",
  "n": "ATP real: Bo5 test jun a césped +8,62 pp, jul mixto +6,34 pp, estable +4,94 pp; Bo5 abr a arcilla test n=0",
  "k": "ensamble formato transicion superficie bestof bo3 bo5 atp arcilla cesped proxy"
 },
 {
  "t": "Kelly portería a cero (clean sheet)",
  "r": "Cruces",
  "w": 59,
  "s": "Simulación · en curso",
  "u": "#kelly-porteria-cero",
  "n": "simulación lambda supuesto rival supuesto 1,15 supuesto: Kelly supuesto local supuesto 1,95 % supuesto, portería supuesta 31,66 % supuesto",
  "k": "kelly porteria cero clean sheet lambda poisson local visitante ambas ninguna"
 },
 {
  "t": "Patrocinio de la zona mixta / mixed zone",
  "r": "Cruces",
  "w": 59,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-zona-mixta",
  "n": "ilustrativo fee supuesto $0,26 M supuestos: visibilidad supuesta efectiva 28,5 % supuesto, CPM supuesto atento $28,58 supuesto",
  "k": "zona mixta mixed zone patrocinio cpm barreras entrevista legibilidad atencion"
 },
 {
  "t": "Derechos de datos del programa de lealtad",
  "r": "Cruces",
  "w": 59,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-lealtad",
  "n": "ilustrativo licencia supuesta $0,52 M supuestos: PV supuesto de la participación supuesta $0,53 M supuestos, crecimiento supuesto 9 % supuesto",
  "k": "datos lealtad loyalty programa derechos miembro puntos participacion licencia crecimiento"
 },
 {
  "t": "268 · Entropía (entropy) profundidad (depth): 80-100 contra <20",
  "r": "Deporte",
  "w": 69,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy depth 80-100 5,335 <20 4,379 (titular tal como se suministro)",
  "k": "268 entropy entropia depth profundidad 80-100 5,335 <20 4,379"
 },
 {
  "t": "269 · Entrada × ranking (entry x rank): Q101+, WC, LL paga (LL pays)",
  "r": "Deporte",
  "w": 69,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x rank Q101+ +0,52 WC +0,17 LL pays (titular tal como se suministro)",
  "k": "269 entry entrada rank ranking q101+ +0,52 wc +0,17 ll pays paga"
 },
 {
  "t": "270 · Punt semana/fase (punt week phase): bombazo tardío-temprano (late-early) final",
  "r": "Deporte",
  "w": 69,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt week phase bombazo late-early final +0,60 (titular tal como se suministro)",
  "k": "270 punt week semana phase fase bombazo late-early tardio temprano final +0,60"
 },
 {
  "t": "271 · Entropía (entropy) inning × bases (inning x bases): interacción (interaction)",
  "r": "Deporte",
  "w": 69,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy inning x bases interaction -0,069 (titular tal como se suministro)",
  "k": "271 entropy entropia inning bases interaction interaccion -0,069"
 },
 {
  "t": "Error del ensamble por superficie × entrada",
  "r": "Cruces",
  "w": 60,
  "s": "En curso · push en cola",
  "u": "#superficie-entrada",
  "n": "ATP real: Q test dura +8,14 pp, arcilla +8,90 pp, hierba +5,43 pp (n=36); WC hierba voltea +12,12 a -21,51 pp (n=22)",
  "k": "ensamble superficie entrada surface entry q wc ll dura arcilla hierba atp"
 },
 {
  "t": "Kelly ganar a cero (win to nil)",
  "r": "Cruces",
  "w": 60,
  "s": "Simulación · en curso",
  "u": "#kelly-ganar-cero",
  "n": "simulación lambda supuesto rival supuesto 1,15 supuesto: Kelly supuesto local supuesto 2,20 % supuesto, ganar supuesto a cero supuesto 24,94 % supuesto",
  "k": "kelly ganar cero win nil lambda poisson local visitante cualquiera ninguno"
 },
 {
  "t": "Patrocinio del tour del estadio / stadium tour",
  "r": "Cruces",
  "w": 60,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-tour-estadio",
  "n": "ilustrativo fee supuesto $0,08 M supuestos: visibilidad supuesta efectiva 25,9 % supuesto, CPM supuesto atento $30,28 supuesto",
  "k": "tour estadio stadium patrocinio cpm ruta guiada legibilidad atencion alcance"
 },
 {
  "t": "Derechos de datos del museo / museum data",
  "r": "Cruces",
  "w": 60,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-museo",
  "n": "ilustrativo licencia supuesta $0,40 M supuestos: PV supuesto de la participación supuesta $0,37 M supuestos, crecimiento supuesto 7 % supuesto",
  "k": "datos museo museum derechos visita vitrina participacion licencia crecimiento"
 },
 {
  "t": "272 · Entropía (entropy) área (area): 1500-3000 contra <500",
  "r": "Deporte",
  "w": 70,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy area 1500-3000 5,299 <500 4,408 (titular tal como se suministro)",
  "k": "272 entropy entropia area 1500-3000 5,299 <500 4,408"
 },
 {
  "t": "273 · Entrada × siembra (entry x seed): no sembrado (unseeded) Q, WC, LL",
  "r": "Deporte",
  "w": 70,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x seed unseeded Q -1,08 WC -1,37 LL -2,76 (titular tal como se suministro)",
  "k": "273 entry entrada seed siembra unseeded no sembrado q -1,08 wc -1,37 ll -2,76"
 },
 {
  "t": "274 · Punt tendencia por año (punt year trend): bombazo al aterrizar (landing)",
  "r": "Deporte",
  "w": 70,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt year trend landing bombazo -0,330/yr (titular tal como se suministro)",
  "k": "274 punt year ano trend tendencia landing aterrizar bombazo -0,330/yr"
 },
 {
  "t": "275 · Entropía (entropy) weekday × inning: interacción (interaction)",
  "r": "Deporte",
  "w": 70,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy weekday x inning interaction -0,021 (titular tal como se suministro)",
  "k": "275 entropy entropia weekday x inning interaction interaccion -0,021"
 },
 {
  "t": "Error del ensamble por superficie × manos",
  "r": "Cruces",
  "w": 61,
  "s": "En curso · push en cola",
  "u": "#superficie-manos",
  "n": "ATP real: L-L dura -10,59 pp validación, arcilla -10,42 pp test (n=52); hierba R-R replica +3,91 a +4,74 pp",
  "k": "ensamble superficie manos surface handedness zurdo diestro l-l r-r dura arcilla hierba atp"
 },
 {
  "t": "Kelly empate (draw)",
  "r": "Cruces",
  "w": 61,
  "s": "Simulación · en curso",
  "u": "#kelly-empate",
  "n": "simulación lambda supuesto rival supuesto 1,15 supuesto: Kelly supuesto empate supuesto 1,10 % supuesto, empate supuesto 25,22 % supuesto",
  "k": "kelly empate draw lambda poisson con goles uno uno sin empate"
 },
 {
  "t": "Patrocinio de la academia / academy sponsorship",
  "r": "Cruces",
  "w": 61,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-academia",
  "n": "ilustrativo fee supuesto $0,05 M supuestos: visibilidad supuesta efectiva 22,0 % supuesto, CPM supuesto atento $21,01 supuesto",
  "k": "academia academy patrocinio cpm cantera juvenil legibilidad atencion alcance"
 },
 {
  "t": "Derechos de datos juveniles / youth data",
  "r": "Cruces",
  "w": 61,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-juveniles",
  "n": "ilustrativo licencia supuesta $0,20 M supuestos: PV supuesto de la participación supuesta $0,22 M supuestos, consentimiento supuesto declarado supuesto 72 % supuesto",
  "k": "datos juveniles youth derechos menores consentimiento tutores participacion licencia crecimiento"
 },
 {
  "t": "CLIX · PCE: food y motor",
  "r": "Finanzas",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLIX PCE food 7,03 motor 3,58 (titular tal como se suministro)",
  "k": "clix pce food comida motor 7,03 3,58"
 },
 {
  "t": "CLX · Equipment %PNFI e IP",
  "r": "Finanzas",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLX equipment 41,40% PNFI IP 38,94 (titular tal como se suministro)",
  "k": "clx equipment equipo pnfi ip 41,40 38,94"
 },
 {
  "t": "CLXI · KIE e IAK",
  "r": "Finanzas",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXI KIE 5,458x 8,63 IAK 4,578x 7,70 (titular tal como se suministro)",
  "k": "clxi kie iak 5,458x 8,63 4,578x 7,70"
 },
 {
  "t": "CLXII · IVV y VOO",
  "r": "Finanzas",
  "w": 36,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXII IVV 8,524x 14,17 VOO 8,536x 14,18 (titular tal como se suministro)",
  "k": "clxii ivv voo 8,524x 14,17 8,536x 14,18"
 },
 {
  "t": "276 · Entropía (entropy) compactness: <100 y 1000+",
  "r": "Deporte",
  "w": 71,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy compactness <100 4,213 1000+ 5,421 (titular tal como se suministro)",
  "k": "276 entropy entropia compactness compacidad <100 4,213 1000+ 5,421"
 },
 {
  "t": "277 · Entrada × ranking rival (entry x opp rank): LL vs Top10",
  "r": "Deporte",
  "w": 71,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x opp rank LL vs Top10 -6,73 (titular tal como se suministro)",
  "k": "277 entry entrada opp rank ranking rival ll top10 -6,73"
 },
 {
  "t": "278 · Punt playoff: pin y bombazo",
  "r": "Deporte",
  "w": 71,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt playoff pin -1,04 bombazo +1,11 (titular tal como se suministro)",
  "k": "278 punt playoff pin -1,04 bombazo +1,11"
 },
 {
  "t": "279 · Entropía (entropy) month × inning: interacción (interaction)",
  "r": "Deporte",
  "w": 71,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy month x inning interaction +0,010 (titular tal como se suministro)",
  "k": "279 entropy entropia month mes x inning interaction interaccion +0,010"
 },
 {
  "t": "Error del ensamble por superficie × brecha de edad",
  "r": "Cruces",
  "w": 62,
  "s": "En curso · push en cola",
  "u": "#superficie-edad",
  "n": "ATP real: favorito 4+ viejo dura -5,15 pp y arcilla -7,28 pp test, hierba +8,42 pp test (n=242)",
  "k": "ensamble superficie edad surface age gap brecha joven viejo dura arcilla hierba atp"
 },
 {
  "t": "Kelly descanso/final (half-time/full-time)",
  "r": "Cruces",
  "w": 62,
  "s": "Simulación · en curso",
  "u": "#kelly-descanso-final",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto 1/1 supuesto 1,60 % supuesto, 1/1 supuesto 28,20 % supuesto",
  "k": "kelly descanso final half time full time ht ft poisson primer tiempo"
 },
 {
  "t": "Patrocinio de la fundación / foundation sponsorship",
  "r": "Cruces",
  "w": 62,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-fundacion",
  "n": "ilustrativo fee supuesto $0,15 M supuestos: visibilidad supuesta efectiva 16,5 % supuesto, CPM supuesto atento $29,71 supuesto",
  "k": "fundacion foundation patrocinio cpm causa legibilidad atencion alcance"
 },
 {
  "t": "Derechos de datos comunitarios / community data",
  "r": "Cruces",
  "w": 62,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-comunitarios",
  "n": "ilustrativo licencia supuesta $0,28 M supuestos: PV supuesto de la participación supuesta $0,27 M supuestos, adhesión supuesta declarada supuesta 58 % supuesto",
  "k": "datos comunitarios community derechos comunidad adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "280 · Entropía (entropy) perimeter: <120 y peak 120-200",
  "r": "Deporte",
  "w": 72,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy perimeter <120 4,500 peak 120-200 5,295 (titular tal como se suministro)",
  "k": "280 entropy entropia perimeter perimetro <120 4,500 peak 120-200 5,295"
 },
 {
  "t": "281 · Entrada × edad rival (entry x opp age): vs 33+",
  "r": "Deporte",
  "w": 72,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x opp age vs33+ Q -4,12 WC -4,27 LL -4,31 (titular tal como se suministro)",
  "k": "281 entry entrada opp age edad rival vs33+ q -4,12 wc -4,27 ll -4,31"
 },
 {
  "t": "282 · Punt playoff round: late-early",
  "r": "Deporte",
  "w": 72,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt playoff round late-early medio +5,37 small (titular tal como se suministro)",
  "k": "282 punt playoff round ronda late early medio +5,37 small"
 },
 {
  "t": "283 · Entropía (entropy) month × bases: interacción (interaction)",
  "r": "Deporte",
  "w": 72,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy month x bases interaction 0,000 (titular tal como se suministro)",
  "k": "283 entropy entropia month mes x bases interaction interaccion 0,000"
 },
 {
  "t": "Error del ensamble por superficie × brecha de altura",
  "r": "Cruces",
  "w": 63,
  "s": "En curso · push en cola",
  "u": "#superficie-altura",
  "n": "ATP real: favorito 7+ cm más alto hierba +7,84 pp test (n=358), dura +2,00 pp, arcilla -0,07 pp",
  "k": "ensamble superficie altura surface height gap brecha alto bajo dura arcilla hierba atp"
 },
 {
  "t": "Kelly ambas mitades (both halves)",
  "r": "Cruces",
  "w": 63,
  "s": "Simulación · en curso",
  "u": "#kelly-ambas-mitades",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto equipo supuesto ambas supuestas 0,61 % supuesto, 13,35 % supuesto",
  "k": "kelly ambas mitades both halves ganar empatar marcar poisson primer tiempo"
 },
 {
  "t": "Patrocinio del partido benéfico / charity match",
  "r": "Cruces",
  "w": 63,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-benefico",
  "n": "ilustrativo fee supuesto $0,22 M supuestos: visibilidad supuesta efectiva 23,6 % supuesto, CPM supuesto atento $21,62 supuesto",
  "k": "partido benefico charity match patrocinio cpm causa legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos de voluntarios / volunteer data",
  "r": "Cruces",
  "w": 63,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-voluntarios",
  "n": "ilustrativo licencia supuesta $0,18 M supuestos: PV supuesto de la participación supuesta $0,18 M supuestos, adhesión supuesta declarada supuesta 66 % supuesto",
  "k": "datos voluntarios volunteer derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXIII · PCE: recreation y transport",
  "r": "Finanzas",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXIII PCE recreation 3,86 transport 3,45 (titular tal como se suministro)",
  "k": "clxiii pce recreation recreacion 3,86 transport transporte 3,45"
 },
 {
  "t": "CLXIV · Structures: manufacturing y commercial",
  "r": "Finanzas",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXIV structures manufacturing 17,16 commercial 33,00 (titular tal como se suministro)",
  "k": "clxiv structures estructuras manufacturing manufactura 17,16 commercial comercial 33,00"
 },
 {
  "t": "CLXV · KRE e IAT",
  "r": "Finanzas",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXV KRE 2,357x 4,29 IAT 1,986x 3,42 (titular tal como se suministro)",
  "k": "clxv kre 2,357x 4,29 iat 1,986x 3,42"
 },
 {
  "t": "CLXVI · SDY y DVY",
  "r": "Finanzas",
  "w": 37,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXVI SDY 6,242x 9,11 DVY 5,507x 8,46 (titular tal como se suministro)",
  "k": "clxvi sdy 6,242x 9,11 dvy 5,507x 8,46"
 },
 {
  "t": "284 · Entropía (entropy) shape: peak 0,4-0,7",
  "r": "Deporte",
  "w": 73,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy shape peak 0,4-0,7 5,331 (titular tal como se suministro)",
  "k": "284 entropy entropia shape forma peak 0,4-0,7 5,331"
 },
 {
  "t": "285 · Entrada × altura rival (entry x opp height): Q",
  "r": "Deporte",
  "w": 73,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x opp height Q -5,19 to -2,14 (titular tal como se suministro)",
  "k": "285 entry entrada opp height altura rival q -5,19 to -2,14"
 },
 {
  "t": "286 · Punt primetime: landing",
  "r": "Deporte",
  "w": 73,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt primetime landing +0,75 medio (titular tal como se suministro)",
  "k": "286 punt primetime landing +0,75 medio"
 },
 {
  "t": "287 · Entropía (entropy) month × outs: interacción (interaction)",
  "r": "Deporte",
  "w": 73,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy month x outs interaction -0,010 (titular tal como se suministro)",
  "k": "287 entropy entropia month mes x outs interaction interaccion -0,010"
 },
 {
  "t": "Error del ensamble por superficie × brecha de ranking",
  "r": "Cruces",
  "w": 64,
  "s": "En curso · push en cola",
  "u": "#superficie-ranking",
  "n": "ATP real: favorito ranking 4x+ mejor hierba +6,73 pp test (n=362), arcilla +5,18 pp, dura +2,85 pp",
  "k": "ensamble superficie ranking surface rank gap brecha dura arcilla hierba atp"
 },
 {
  "t": "Kelly ganar alguna mitad (win either half)",
  "r": "Cruces",
  "w": 64,
  "s": "Simulación · en curso",
  "u": "#kelly-alguna-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto equipo supuesto alguna supuesta 1,52 % supuesto, 59,79 % supuesto",
  "k": "kelly alguna mitad win either half ganar empatar marcar poisson primer tiempo"
 },
 {
  "t": "Patrocinio del partido homenaje / testimonial",
  "r": "Cruces",
  "w": 64,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-homenaje",
  "n": "ilustrativo fee supuesto $0,18 M supuestos: visibilidad supuesta efectiva 19,7 % supuesto, CPM supuesto atento $26,69 supuesto",
  "k": "partido homenaje testimonial patrocinio cpm nostalgia legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal / staff data",
  "r": "Cruces",
  "w": 64,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal",
  "n": "ilustrativo licencia supuesta $0,30 M supuestos: PV supuesto de la participación supuesta $0,30 M supuestos, adhesión supuesta declarada supuesta 60 % supuesto",
  "k": "datos personal staff derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "288 · Entropía (entropy) centroid: mid central",
  "r": "Deporte",
  "w": 74,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy centroid mid central 5,230 attack lateral 2,8 (titular tal como se suministro)",
  "k": "288 entropy entropia centroid centroide mid central 5,230 attack ataque lateral 2,8"
 },
 {
  "t": "289 · Entrada × mano rival (entry x opp hand): WC",
  "r": "Deporte",
  "w": 74,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x opp hand WC -5,09 vs lefty (titular tal como se suministro)",
  "k": "289 entry entrada opp hand mano rival wc -5,09 vs lefty zurdo"
 },
 {
  "t": "290 · Punt weekday: Thu final",
  "r": "Deporte",
  "w": 74,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt weekday Thu final -0,86 Mon +0,67 (titular tal como se suministro)",
  "k": "290 punt weekday dia semana thu jueves final -0,86 mon lunes +0,67"
 },
 {
  "t": "291 · Entropía (entropy) month × count: interacción (interaction)",
  "r": "Deporte",
  "w": 74,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy month x count interaction -0,057 (titular tal como se suministro)",
  "k": "291 entropy entropia month mes x count cuenta interaction interaccion -0,057"
 },
 {
  "t": "Error del ensamble por superficie × siembra",
  "r": "Cruces",
  "w": 65,
  "s": "En curso · push en cola",
  "u": "#superficie-siembra",
  "n": "ATP real: favorito sembrado contra rival sin semilla hierba +3,74 pp test (n=563), dura +1,40 pp, arcilla +1,32 pp",
  "k": "ensamble superficie siembra seed gap brecha dura arcilla hierba atp sembrado"
 },
 {
  "t": "Kelly marcar en alguna mitad (score either half)",
  "r": "Cruces",
  "w": 65,
  "s": "Simulación · en curso",
  "u": "#kelly-marca-alguna-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto equipo supuesto marca supuesto alguna supuesta 1,03 % supuesto, 78,78 % supuesto",
  "k": "kelly marca alguna mitad score either half gol poisson primer tiempo"
 },
 {
  "t": "Patrocinio del partido de leyendas / legends match",
  "r": "Cruces",
  "w": 65,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-leyendas",
  "n": "ilustrativo fee supuesto $0,21 M supuestos: visibilidad supuesta efectiva 23,6 % supuesto, CPM supuesto atento $19,43 supuesto",
  "k": "partido leyendas legends patrocinio cpm nostalgia legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos médicos / medical data",
  "r": "Cruces",
  "w": 65,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-medicos",
  "n": "ilustrativo licencia supuesta $0,42 M supuestos: PV supuesto de la participación supuesta $0,35 M supuestos, consentimiento supuesto declarado supuesto 45 % supuesto",
  "k": "datos medicos medical derechos consentimiento opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXVII · PCE food services y home",
  "r": "Finanzas",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXVII PCE food services 7,11 home 7,03 (titular tal como se suministro)",
  "k": "clxvii pce food services 7,11 home 7,03"
 },
 {
  "t": "CLXVIII · IP software y R&D",
  "r": "Finanzas",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXVIII IP software 43,24 R&D 50,54 (titular tal como se suministro)",
  "k": "clxviii ip software 43,24 r&d 50,54"
 },
 {
  "t": "CLXIX · IAI y KCE",
  "r": "Finanzas",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXIX IAI 5,140x 8,31 KCE 4,048x 7,06 (titular tal como se suministro)",
  "k": "clxix iai 5,140x 8,31 kce 4,048x 7,06"
 },
 {
  "t": "CLXX · HDV y SPHD",
  "r": "Finanzas",
  "w": 38,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "CLXX HDV 4,164x 10,66 SPHD 3,644x 9,62 (titular tal como se suministro)",
  "k": "clxx hdv 4,164x 10,66 sphd 3,644x 9,62"
 },
 {
  "t": "292 · Entropía (entropy) end zone: attack central",
  "r": "Deporte",
  "w": 75,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy end zone attack central 5,205 (titular tal como se suministro)",
  "k": "292 entropy entropia end zone attack ataque central 5,205"
 },
 {
  "t": "293 · Entrada × siembra rival (entry x opp seed): WC",
  "r": "Deporte",
  "w": 75,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x opp seed WC -1,73 vs 1-4 (titular tal como se suministro)",
  "k": "293 entry entrada opp seed siembra rival wc -1,73 vs 1-4"
 },
 {
  "t": "294 · Punt rest: short final",
  "r": "Deporte",
  "w": 75,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt rest short final -0,75 (titular tal como se suministro)",
  "k": "294 punt rest descanso short final -0,75"
 },
 {
  "t": "295 · Entropía (entropy) weekday × bases: interacción (interaction)",
  "r": "Deporte",
  "w": 75,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy weekday x bases interaction -0,010 (titular tal como se suministro)",
  "k": "295 entropy entropia weekday dia semana x bases interaction interaccion -0,010"
 },
 {
  "t": "Error del ensamble por superficie × tamaño de cuadro",
  "r": "Cruces",
  "w": 66,
  "s": "En curso · push en cola",
  "u": "#superficie-cuadro",
  "n": "ATP real: cuadro grande hierba +7,47 pp test (n=444), dura +1,72 pp, arcilla +1,00 pp",
  "k": "ensamble superficie cuadro draw size brecha dura arcilla hierba atp tamano"
 },
 {
  "t": "Kelly marcar en ambas mitades (score both halves)",
  "r": "Cruces",
  "w": 66,
  "s": "Simulación · en curso",
  "u": "#kelly-marca-ambas-mitades",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto equipo supuesto marca supuesto ambas supuestas 1,43 % supuesto, 28,81 % supuesto",
  "k": "kelly marca ambas mitades score both halves gol poisson primer tiempo"
 },
 {
  "t": "Patrocinio del partido reencuentro / reunion match",
  "r": "Cruces",
  "w": 66,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-reencuentro",
  "n": "ilustrativo fee supuesto $0,16 M supuestos: visibilidad supuesta efectiva 21,6 % supuesto, CPM supuesto atento $21,43 supuesto",
  "k": "partido reencuentro reunion patrocinio cpm nostalgia legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de rendimiento / performance staff data",
  "r": "Cruces",
  "w": 66,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-rendimiento",
  "n": "ilustrativo licencia supuesta $0,34 M supuestos: PV supuesto de la participación supuesta $0,41 M supuestos, adhesión supuesta declarada supuesta 55 % supuesto",
  "k": "datos personal rendimiento performance staff derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "296 · Entropía (entropy) transición (transition): def→attack / attack→attack",
  "r": "Deporte",
  "w": 76,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy transition def->attack 5,328 attack->attack 4,618 (titular tal como se suministro)",
  "k": "296 entropy entropia transition transicion def attack 5,328 4,618"
 },
 {
  "t": "297 · Entrada × entrada rival (entry x opp entry): WC vs Q",
  "r": "Deporte",
  "w": 76,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry x opp entry WC -5,73 vs Q (titular tal como se suministro)",
  "k": "297 entry entrada opp rival wc -5,73 vs q"
 },
 {
  "t": "298 · Punt rest diff: pin, desventaja (disadvantage)",
  "r": "Deporte",
  "w": 76,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt rest diff pin +3,35 disadvantage (titular tal como se suministro)",
  "k": "298 punt rest diff pin +3,35 disadvantage desventaja"
 },
 {
  "t": "299 · Entropía (entropy) weekday × outs: interacción (interaction)",
  "r": "Deporte",
  "w": 76,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy weekday x outs interaction +0,018 (titular tal como se suministro)",
  "k": "299 entropy entropia weekday dia semana x outs interaction interaccion +0,018"
 },
 {
  "t": "Error del ensamble por superficie × indoor proxy",
  "r": "Cruces",
  "w": 67,
  "s": "En curso · push en cola",
  "u": "#superficie-indoor",
  "n": "ATP real: dura indoor proxy +1,68 pp test (n=1.531) contra dura resto +0,46 pp; hierba indoor proxy no existe",
  "k": "ensamble superficie indoor proxy brecha dura arcilla hierba atp nombre torneo"
 },
 {
  "t": "Kelly gol en ambas mitades (goal both halves)",
  "r": "Cruces",
  "w": 67,
  "s": "Simulación · en curso",
  "u": "#kelly-gol-ambas-mitades",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto gol supuesto ambas supuestas 1,38 % supuesto, 54,40 % supuesto",
  "k": "kelly gol ambas mitades goal both halves poisson primer tiempo exactamente una"
 },
 {
  "t": "Patrocinio del partido despedida / farewell match",
  "r": "Cruces",
  "w": 67,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-despedida",
  "n": "ilustrativo fee supuesto $0,19 M supuestos: visibilidad supuesta efectiva 24,3 % supuesto, CPM supuesto atento $18,69 supuesto",
  "k": "partido despedida farewell patrocinio cpm retiro legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del cuerpo técnico / coaching data",
  "r": "Cruces",
  "w": 67,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-cuerpo-tecnico",
  "n": "ilustrativo licencia supuesta $0,38 M supuestos: PV supuesto de la participación supuesta $0,44 M supuestos, adhesión supuesta declarada supuesta 50 % supuesto",
  "k": "datos cuerpo tecnico coaching derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXI · Salud (health): hospitals / physicians",
  "r": "Finanzas",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "health hospitals 45,17 physicians 23,51 (titular tal como se suministro)",
  "k": "clxxi health salud hospitals hospitales physicians medicos 45,17 23,51"
 },
 {
  "t": "CLXXII · Equipment: info / industrial / transport",
  "r": "Finanzas",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "equipment info 45,75 industrial 19,63 transport 17,26 (titular tal como se suministro)",
  "k": "clxxii equipment equipo info industrial transport transporte 45,75 19,63 17,26"
 },
 {
  "t": "CLXXIII · REM / MORT",
  "r": "Finanzas",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "REM 1,400x 2,23 MORT 1,394x 2,20 (titular tal como se suministro)",
  "k": "clxxiii rem mort 1,400x 2,23 1,394x 2,20"
 },
 {
  "t": "CLXXIV · COWZ / CALF",
  "r": "Finanzas",
  "w": 39,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "COWZ 3,183x 13,08 CALF 2,521x 10,32 (titular tal como se suministro)",
  "k": "clxxiv cowz calf 3,183x 13,08 2,521x 10,32"
 },
 {
  "t": "300 · Entropía (entropy) canal (channel): central-central",
  "r": "Deporte",
  "w": 77,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy channel central-central 5,311 (titular tal como se suministro)",
  "k": "300 entropy entropia channel canal central-central 5,311"
 },
 {
  "t": "301 · Superficie × entrada rival (surface x opp entry): WC clay / grass",
  "r": "Deporte",
  "w": 77,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "surface x opp entry WC clay +4,95 grass +0,67 (titular tal como se suministro)",
  "k": "301 surface superficie opp entry entrada wc clay arcilla +4,95 grass hierba +0,67"
 },
 {
  "t": "302 · Punt start window: morning pin, small",
  "r": "Deporte",
  "w": 77,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt start window morning pin -5,94 small (titular tal como se suministro)",
  "k": "302 punt start window ventana morning manana pin -5,94 small pequeno"
 },
 {
  "t": "303 · Entropía (entropy) weekday × count: interacción (interaction)",
  "r": "Deporte",
  "w": 77,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy weekday x count interaction -0,007 (titular tal como se suministro)",
  "k": "303 entropy entropia weekday dia semana x count conteo interaction interaccion -0,007"
 },
 {
  "t": "Error del ensamble por superficie × mes",
  "r": "Cruces",
  "w": 68,
  "s": "En curso · push en cola",
  "u": "#superficie-mes",
  "n": "ATP real: hierba jul +6,68 pp test (n=283), hierba jun +3,13 pp; mes de inicio declarado",
  "k": "ensamble superficie mes calendario hierba arcilla dura atp inicio torneo"
 },
 {
  "t": "Kelly sin gol en ambas mitades (no goal both halves)",
  "r": "Cruces",
  "w": 68,
  "s": "Simulación · en curso",
  "u": "#kelly-sin-gol-ambas-mitades",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto sin gol supuesto en ambas supuestas 2,08 % supuesto, 45,60 % supuesto",
  "k": "kelly sin gol ambas mitades no goal both halves poisson primer tiempo no"
 },
 {
  "t": "Patrocinio del partido aniversario / anniversary match",
  "r": "Cruces",
  "w": 68,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-aniversario",
  "n": "ilustrativo fee supuesto $0,17 M supuestos: visibilidad supuesta efectiva 21,0 % supuesto, CPM supuesto atento $23,42 supuesto",
  "k": "partido aniversario anniversary patrocinio cpm nostalgia legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de analítica / analytics staff data",
  "r": "Cruces",
  "w": 68,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-analitica",
  "n": "ilustrativo licencia supuesta $0,36 M supuestos: PV supuesto de la participación supuesta $0,44 M supuestos, adhesión supuesta declarada supuesta 48 % supuesto",
  "k": "datos analitica analytics staff personal derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "304 · Entropía (entropy) switches: 0 contra 1",
  "r": "Deporte",
  "w": 78,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy switches 0: 5,141 1: 5,339 (titular tal como se suministro)",
  "k": "304 entropy entropia switches cambios 0 5,141 1 5,339"
 },
 {
  "t": "305 · Nivel × entrada rival (level x opp entry): Q contra Slam",
  "r": "Deporte",
  "w": 78,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "level x opp entry Q Slam +3,33 (titular tal como se suministro)",
  "k": "305 level nivel x opp entry entrada rival q slam +3,33"
 },
 {
  "t": "306 · Punt away-home: bombazo",
  "r": "Deporte",
  "w": 78,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "punt away-home bombazo +0,99 (titular tal como se suministro)",
  "k": "306 punt away home visita casa bombazo +0,99"
 },
 {
  "t": "307 · Entropía (entropy) weekday × score: interacción (interaction)",
  "r": "Deporte",
  "w": 78,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy weekday x score interaction -0,017 (titular tal como se suministro)",
  "k": "307 entropy entropia weekday dia semana x score marcador interaction interaccion -0,017"
 },
 {
  "t": "Error del ensamble por superficie × transición",
  "r": "Cruces",
  "w": 69,
  "s": "En curso · push en cola",
  "u": "#superficie-transicion",
  "n": "ATP real: hierba transición +4,03 pp test (n=1.113) replica; hierba estable degenerada, proxy declarado",
  "k": "ensamble superficie transicion hierba arcilla dura atp proxy calendario degenerada"
 },
 {
  "t": "Kelly gol en alguna mitad (goal either half)",
  "r": "Cruces",
  "w": 69,
  "s": "Simulación · en curso",
  "u": "#kelly-gol-alguna-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto gol supuesto en alguna supuesta 1,22 % supuesto, 93,28 % supuesto, invariante supuesto",
  "k": "kelly gol alguna mitad goal either half poisson primer tiempo invariante complemento"
 },
 {
  "t": "Patrocinio del partido centenario / centenary match",
  "r": "Cruces",
  "w": 69,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-centenario",
  "n": "ilustrativo fee supuesto $0,21 M supuestos: visibilidad supuesta efectiva 26,4 % supuesto, CPM supuesto atento $16,45 supuesto",
  "k": "partido centenario centenary patrocinio cpm historico legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de scouting / scouting staff data",
  "r": "Cruces",
  "w": 69,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-scouting-personal",
  "n": "ilustrativo licencia supuesta $0,34 M supuestos: PV supuesto de la participación supuesta $0,46 M supuestos, adhesión supuesta declarada supuesta 46 % supuesto",
  "k": "datos scouting staff personal ojeadores derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXV · PCE housing: owner / tenant / utilities",
  "r": "Finanzas",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PCE housing owner 66,12 tenant 20,23 utilities 12,79 (titular tal como se suministro)",
  "k": "clxxv pce housing vivienda owner propietario tenant inquilino utilities servicios 66,12 20,23 12,79"
 },
 {
  "t": "CLXXVI · Structures: energy / mining",
  "r": "Finanzas",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "structures energy 20,01 mining 11,89 (titular tal como se suministro)",
  "k": "clxxvi structures estructuras energy energia mining mineria 20,01 11,89"
 },
 {
  "t": "CLXXVII · WOOD / CUT",
  "r": "Finanzas",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "WOOD 1,881x CUT 2,184x (titular tal como se suministro)",
  "k": "clxxvii wood cut 1,881x 2,184x"
 },
 {
  "t": "CLXXVIII · SYLD / FYLD",
  "r": "Finanzas",
  "w": 40,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SYLD 3,454x FYLD 2,583x (titular tal como se suministro)",
  "k": "clxxviii syld fyld 3,454x 2,583x"
 },
 {
  "t": "308 · Switch rate >20%",
  "r": "Deporte",
  "w": 79,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "switch rate >20% 5,447 (titular tal como se suministro)",
  "k": "308 switch rate tasa cambio >20% 5,447"
 },
 {
  "t": "309 · Ronda × entrada rival (round x opp entry): Q",
  "r": "Deporte",
  "w": 79,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "round x opp entry Q +2,81->+1,34 (titular tal como se suministro)",
  "k": "309 round ronda x opp entry entrada rival q +2,81 +1,34"
 },
 {
  "t": "310 · Neutral pin, small",
  "r": "Deporte",
  "w": 79,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "neutral pin -7,45 small (titular tal como se suministro)",
  "k": "310 neutral pin -7,45 small pequeno"
 },
 {
  "t": "311 · Mes × marcador (month x score): interacción (interaction)",
  "r": "Deporte",
  "w": 79,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "month x score interaction +0,045 (titular tal como se suministro)",
  "k": "311 month mes x score marcador interaction interaccion +0,045"
 },
 {
  "t": "Error del ensamble por superficie × entrada del rival",
  "r": "Cruces",
  "w": 70,
  "s": "En curso · push en cola",
  "u": "#superficie-entrada-rival",
  "n": "ATP real: rival Q dura -3,66 pp test (n=881) y arcilla -3,12 pp (n=499) replica; hierba rival LL chica",
  "k": "ensamble superficie entrada rival opponent entry q wc ll atp favorito no favorito"
 },
 {
  "t": "Kelly sin gol en ninguna mitad (no goal either half)",
  "r": "Cruces",
  "w": 70,
  "s": "Simulación · en curso",
  "u": "#kelly-sin-gol-ninguna-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto sin gol supuesto en ninguna supuesta 0,24 % supuesto, 6,72 % supuesto, invariante supuesto",
  "k": "kelly sin gol ninguna mitad no goal either half poisson primer tiempo invariante 0-0"
 },
 {
  "t": "Patrocinio del partido de exalumnos / alumni match",
  "r": "Cruces",
  "w": 70,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-exalumnos",
  "n": "ilustrativo fee supuesto $0,13 M supuestos: visibilidad supuesta efectiva 19,1 % supuesto, CPM supuesto atento $31,21 supuesto",
  "k": "partido exalumnos alumni patrocinio cpm egresados legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de equipamiento / equipment staff data",
  "r": "Cruces",
  "w": 70,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-equipamiento",
  "n": "ilustrativo licencia supuesta $0,22 M supuestos: PV supuesto de la participación supuesta $0,25 M supuestos, adhesión supuesta declarada supuesta 52 % supuesto",
  "k": "datos equipamiento equipment staff personal utileros derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXIX · PCE transport: vehicle / public",
  "r": "Finanzas",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PCE transport vehicle 56,72 public 43,28 (titular tal como se suministro)",
  "k": "clxxix pce transport transporte vehicle vehiculo public publico 56,72 43,28"
 },
 {
  "t": "CLXXX · IP originals, minimum",
  "r": "Finanzas",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "IP originals 6,22 minimum (titular tal como se suministro)",
  "k": "clxxx ip originals originales 6,22 minimum minimo"
 },
 {
  "t": "CLXXXI · PHO / FIW",
  "r": "Finanzas",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PHO 4,192x FIW 6,509x (titular tal como se suministro)",
  "k": "clxxxi pho fiw 4,192x 6,509x"
 },
 {
  "t": "CLXXXII · QMOM / SPMO",
  "r": "Finanzas",
  "w": 41,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "QMOM 2,960x SPMO 5,539x (titular tal como se suministro)",
  "k": "clxxxii qmom spmo 2,960x 5,539x"
 },
 {
  "t": "312 · Backward share peak (0,25%]",
  "r": "Deporte",
  "w": 80,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "backward share peak (0,25%] 5,245 (titular tal como se suministro)",
  "k": "312 backward share participacion peak pico (0,25%] 5,245"
 },
 {
  "t": "313 · Cuadro × entrada rival (draw x opp entry): Q",
  "r": "Deporte",
  "w": 80,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "draw x opp entry Q +1,62->+2,91 (titular tal como se suministro)",
  "k": "313 draw cuadro x opp entry entrada rival q +1,62 +2,91"
 },
 {
  "t": "314 · International pin",
  "r": "Deporte",
  "w": 80,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "international pin -7,45 (titular tal como se suministro)",
  "k": "314 international internacional pin -7,45"
 },
 {
  "t": "315 · Entrada × conteo (inning x count): interacción (interaction)",
  "r": "Deporte",
  "w": 80,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "inning x count interaction -0,097 (titular tal como se suministro)",
  "k": "315 inning entrada x count conteo interaction interaccion -0,097"
 },
 {
  "t": "Error del ensamble por transición × entrada del rival",
  "r": "Cruces",
  "w": 71,
  "s": "En curso · push en cola",
  "u": "#transicion-entrada-rival",
  "n": "ATP real: estable rival Q -4,15 pp test (n=1.088) y transición rival Q -0,18 pp; proxy declarado",
  "k": "ensamble transicion entrada rival opponent entry q wc ll atp proxy calendario estable"
 },
 {
  "t": "Kelly gol en exactamente una mitad (goal in exactly one half)",
  "r": "Cruces",
  "w": 71,
  "s": "Simulación · en curso",
  "u": "#kelly-gol-exactamente-una-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto exactamente una supuesta 0,68 % supuesto, 38,88 % supuesto, mínima supuesta al 50 % supuesto",
  "k": "kelly gol exactamente una mitad goal exactly one half poisson xor minima primer tiempo"
 },
 {
  "t": "Patrocinio del partido de veteranos / veterans match",
  "r": "Cruces",
  "w": 71,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-veteranos",
  "n": "ilustrativo fee supuesto $0,11 M supuestos: visibilidad supuesta efectiva 17,1 % supuesto, CPM supuesto atento $35,88 supuesto",
  "k": "partido veteranos veterans patrocinio cpm exhibicion legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de cancha / grounds staff data",
  "r": "Cruces",
  "w": 71,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-cancha",
  "n": "ilustrativo licencia supuesta $0,19 M supuestos: PV supuesto de la participación supuesta $0,21 M supuestos, adhesión supuesta declarada supuesta 54 % supuesto",
  "k": "datos cancha grounds staff personal cancheros cesped derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXXIII · PCE recreation: goods / services",
  "r": "Finanzas",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PCE recreation goods 47,08 services 52,92 (titular tal como se suministro)",
  "k": "clxxxiii pce recreation recreacion goods bienes services servicios 47,08 52,92"
 },
 {
  "t": "CLXXXIV · Office / lodging",
  "r": "Finanzas",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "office 79,24 lodging 20,76 (titular tal como se suministro)",
  "k": "clxxxiv office oficina lodging hospedaje alojamiento 79,24 20,76"
 },
 {
  "t": "CLXXXV · PBW / QCLN",
  "r": "Finanzas",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PBW 0,341x QCLN 2,295x (titular tal como se suministro)",
  "k": "clxxxv pbw qcln 0,341x 2,295x"
 },
 {
  "t": "CLXXXVI · GSLC / LRGF",
  "r": "Finanzas",
  "w": 42,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "GSLC 4,180x LRGF 3,859x (titular tal como se suministro)",
  "k": "clxxxvi gslc lrgf 4,180x 3,859x"
 },
 {
  "t": "316 · Forward peak [65,80)",
  "r": "Deporte",
  "w": 81,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "forward peak [65,80) 5,256 (titular tal como se suministro)",
  "k": "316 forward peak pico [65,80) 5,256"
 },
 {
  "t": "317 · Temporada × entrada rival (season x opp entry): Q",
  "r": "Deporte",
  "w": 81,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "season x opp entry Q +1,81->+3,01 (titular tal como se suministro)",
  "k": "317 season temporada x opp entry entrada rival q +1,81 +3,01"
 },
 {
  "t": "318 · International morning pin",
  "r": "Deporte",
  "w": 81,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "international morning pin -6,67 (titular tal como se suministro)",
  "k": "318 international internacional morning manana pin -6,67"
 },
 {
  "t": "319 · Entrada × outs (inning x outs): 2-0 early",
  "r": "Deporte",
  "w": 81,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "inning x outs 2-0 +0,059 early (titular tal como se suministro)",
  "k": "319 inning entrada x outs 2-0 +0,059 early temprano"
 },
 {
  "t": "Error del ensamble por nivel × entrada del rival",
  "r": "Cruces",
  "w": 72,
  "s": "En curso · push en cola",
  "u": "#nivel-entrada-rival",
  "n": "ATP real: Masters rival Q -6,29 pp test (n=474), Grand Slam rival directo +6,58 pp; Otros rival Q/WC/LL vacías",
  "k": "ensamble nivel entrada rival opponent entry masters grand slam q wc ll atp tourney_level"
 },
 {
  "t": "Kelly equipo sin gol en ninguna mitad (team goal in neither half)",
  "r": "Cruces",
  "w": 72,
  "s": "Simulación · en curso",
  "u": "#kelly-equipo-sin-gol-ninguna-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto equipo supuesto sin gol supuesto en ninguna supuesta 0,76 % supuesto, 21,22 % supuesto, distinto del 0-0 supuesto",
  "k": "kelly equipo sin gol ninguna mitad team goal neither half poisson 0-0 primer tiempo"
 },
 {
  "t": "Patrocinio del partido memorial / memorial match",
  "r": "Cruces",
  "w": 72,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-memorial",
  "n": "ilustrativo fee supuesto $0,09 M supuestos: visibilidad supuesta efectiva 14,6 % supuesto, CPM supuesto atento $39,02 supuesto",
  "k": "partido memorial patrocinio cpm conmemorativo legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de seguridad / security staff data",
  "r": "Cruces",
  "w": 72,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-seguridad",
  "n": "ilustrativo licencia supuesta $0,17 M supuestos: PV supuesto de la participación supuesta $0,18 M supuestos, adhesión supuesta declarada supuesta 58 % supuesto",
  "k": "datos seguridad security staff personal guardias rondas derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXXVII · Insurance / imputed",
  "r": "Finanzas",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "insurance 32,88 imputed 34,93 (titular tal como se suministro)",
  "k": "clxxxvii insurance seguro imputed imputado 32,88 34,93"
 },
 {
  "t": "CLXXXVIII · Health / education",
  "r": "Finanzas",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "health 70,94 education 29,06 (titular tal como se suministro)",
  "k": "clxxxviii health salud education educacion 70,94 29,06"
 },
 {
  "t": "CLXXXIX · KWEB / CQQQ",
  "r": "Finanzas",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "KWEB 1,051x CQQQ 1,434x (titular tal como se suministro)",
  "k": "clxxxix kweb cqqq 1,051x 1,434x"
 },
 {
  "t": "CLXXXX · MOAT / MOTI",
  "r": "Finanzas",
  "w": 43,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "MOAT 4,260x MOTI 1,768x (titular tal como se suministro)",
  "k": "clxxxx moat moti 4,260x 1,768x"
 },
 {
  "t": "320 · Lateral peak",
  "r": "Deporte",
  "w": 82,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "lateral peak 5,231 (titular tal como se suministro)",
  "k": "320 lateral peak pico 5,231"
 },
 {
  "t": "321 · Edad × entrada rival (age x opp entry): WC",
  "r": "Deporte",
  "w": 82,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "age x opp entry WC +4,22->+2,76 (titular tal como se suministro)",
  "k": "321 age edad x opp entry entrada rival wc +4,22 +2,76"
 },
 {
  "t": "322 · International year slope",
  "r": "Deporte",
  "w": 82,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "international year slope +0,003 (titular tal como se suministro)",
  "k": "322 international internacional year ano slope pendiente +0,003"
 },
 {
  "t": "323 · Entrada exacta × bases (exact inning bases): RISP 1st",
  "r": "Deporte",
  "w": 82,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "exact inning bases RISP +0,192 1st (titular tal como se suministro)",
  "k": "323 exact exacta inning entrada bases risp +0,192 1st primera"
 },
 {
  "t": "Error del ensamble por ronda × entrada del rival",
  "r": "Cruces",
  "w": 73,
  "s": "En curso · push en cola",
  "u": "#ronda-entrada-rival",
  "n": "ATP real: temprana rival Q -5,73 pp test (n=537), media rival Q -1,87 pp; resto rival Q/WC/LL vacías",
  "k": "ensamble ronda entrada rival opponent entry temprana media tardia q wc ll atp round"
 },
 {
  "t": "Kelly ambos marcan en una mitad (both teams score in a half)",
  "r": "Cruces",
  "w": 73,
  "s": "Simulación · en curso",
  "u": "#kelly-ambos-marcan-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto misma mitad supuesta 1,53 % supuesto, 41,72 % supuesto, distinto del BTTS supuesto",
  "k": "kelly ambos marcan misma mitad both teams score half poisson btts primer tiempo"
 },
 {
  "t": "Patrocinio de la gala benéfica / charity gala match",
  "r": "Cruces",
  "w": 73,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-gala-benefica",
  "n": "ilustrativo fee supuesto $0,14 M supuestos: visibilidad supuesta efectiva 19,7 % supuesto, CPM supuesto atento $33,33 supuesto",
  "k": "gala benefica charity patrocinio cpm cena subasta legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de catering / catering staff data",
  "r": "Cruces",
  "w": 73,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-catering",
  "n": "ilustrativo licencia supuesta $0,15 M supuestos: PV supuesto de la participación supuesta $0,13 M supuestos, adhesión supuesta declarada supuesta 52 % supuesto",
  "k": "datos catering staff personal cocina servicio derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXXXI · Education / communication",
  "r": "Finanzas",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "education 20,98 communication 18,45 (titular tal como se suministro)",
  "k": "clxxxxi education educacion communication comunicacion 20,98 18,45"
 },
 {
  "t": "CLXXXXII · Power / communication",
  "r": "Finanzas",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "power 84,9 communication 15,1 (titular tal como se suministro)",
  "k": "clxxxxii power energia communication comunicacion 84,9 15,1"
 },
 {
  "t": "CLXXXXIII · FXI / MCHI",
  "r": "Finanzas",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "FXI 1,034x MCHI 1,255x (titular tal como se suministro)",
  "k": "clxxxxiii fxi mchi 1,034x 1,255x"
 },
 {
  "t": "CLXXXXIV · DGRW / DGRO",
  "r": "Finanzas",
  "w": 44,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "DGRW 4,138x DGRO 4,219x (titular tal como se suministro)",
  "k": "clxxxxiv dgrw dgro 4,138x 4,219x"
 },
 {
  "t": "324 · Diagonal U",
  "r": "Deporte",
  "w": 83,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "diagonal U 5,249 / 5,207 / 5,295 (titular tal como se suministro)",
  "k": "324 diagonal u 5,249 5,207 5,295"
 },
 {
  "t": "325 · Altura × entrada rival (height x opp entry): WC",
  "r": "Deporte",
  "w": 83,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "height x opp entry WC +4,78->+3,03 (titular tal como se suministro)",
  "k": "325 height altura x opp entry entrada rival wc +4,78 +3,03"
 },
 {
  "t": "326 · Estadio internacional (international stadium): Tottenham / Wembley",
  "r": "Deporte",
  "w": 83,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "international stadium Tottenham -2,07 Wembley -4,05 (titular tal como se suministro)",
  "k": "326 international internacional stadium estadio tottenham -2,07 wembley -4,05"
 },
 {
  "t": "327 · Entrada exacta × outs (exact inning outs) 1st",
  "r": "Deporte",
  "w": 83,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "exact inning outs +0,143 1st (titular tal como se suministro)",
  "k": "327 exact exacta inning entrada outs +0,143 1st primera"
 },
 {
  "t": "Error del ensamble por cuadro × entrada del rival",
  "r": "Cruces",
  "w": 74,
  "s": "En curso · push en cola",
  "u": "#cuadro-entrada-rival",
  "n": "ATP real: grande rival Q -7,24 pp test (n=523), chico rival Q -1,35 pp; resto rival Q/WC/LL vacías",
  "k": "ensamble cuadro entrada rival opponent entry grande mediano chico q wc ll atp draw_size"
 },
 {
  "t": "Kelly ningún equipo marca en una mitad (neither team scores in a half)",
  "r": "Cruces",
  "w": 74,
  "s": "Simulación · en curso",
  "u": "#kelly-ninguno-marcan-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto primera mitad supuesta sin gol supuesto 2,09 % supuesto, 29,67 % supuesto, distinto de ambos supuesto en una misma mitad supuesta",
  "k": "kelly ningun equipo marca mitad neither team scores half poisson primer tiempo 0-0"
 },
 {
  "t": "Patrocinio del partido tributo / tribute match",
  "r": "Cruces",
  "w": 74,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-tributo",
  "n": "ilustrativo fee supuesto $0,10 M supuestos: visibilidad supuesta efectiva 16,5 % supuesto, CPM supuesto atento $40,51 supuesto",
  "k": "partido tributo tribute patrocinio cpm homenaje legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de hospitality / hospitality staff data",
  "r": "Cruces",
  "w": 74,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-hospitality",
  "n": "ilustrativo licencia supuesta $0,18 M supuestos: PV supuesto de la participación supuesta $0,16 M supuestos, adhesión supuesta declarada supuesta 55 % supuesto",
  "k": "datos hospitality staff personal palcos invitados derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXXXV · Nonprofit / PCE",
  "r": "Finanzas",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "nonprofit 2,93 PCE (titular tal como se suministro)",
  "k": "clxxxxv nonprofit pce 2,93"
 },
 {
  "t": "CLXXXXVI · Health / lodging",
  "r": "Finanzas",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "health 67,99 lodging 32,01 (titular tal como se suministro)",
  "k": "clxxxxvi health salud lodging alojamiento 67,99 32,01"
 },
 {
  "t": "CLXXXXVII · INDA / INDY",
  "r": "Finanzas",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "INDA 2,367x INDY 2,45x (titular tal como se suministro)",
  "k": "clxxxxvii inda indy 2,367x 2,45x"
 },
 {
  "t": "CLXXXXVIII · VIG / VYM",
  "r": "Finanzas",
  "w": 45,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "VIG 6,88x VYM 5,799x (titular tal como se suministro)",
  "k": "clxxxxviii vig vym 6,88x 5,799x"
 },
 {
  "t": "328 · Long share",
  "r": "Deporte",
  "w": 84,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "long share 4,752->5,588 (titular tal como se suministro)",
  "k": "328 long share largo 4,752 5,588"
 },
 {
  "t": "329 · Mano × entrada rival (hand x opp entry): WC",
  "r": "Deporte",
  "w": 84,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "hand x opp entry WC +3,01/+3,59 (titular tal como se suministro)",
  "k": "329 hand mano x opp entry entrada rival wc +3,01 +3,59"
 },
 {
  "t": "330 · Designado internacional (intl designated) DiD",
  "r": "Deporte",
  "w": 84,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl designated DiD -1,73 (titular tal como se suministro)",
  "k": "330 intl internacional designated designado did -1,73"
 },
 {
  "t": "331 · Entrada exacta × marcador (exact inning score) 8th",
  "r": "Deporte",
  "w": 84,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "exact inning score +0,433 8th (titular tal como se suministro)",
  "k": "331 exact exacta inning entrada score marcador +0,433 8th octava"
 },
 {
  "t": "Error del ensamble por indoor proxy × entrada del rival",
  "r": "Cruces",
  "w": 75,
  "s": "En curso · push en cola",
  "u": "#indoor-entrada-rival",
  "n": "ATP real, proxy declarado: resto rival Q -3,65 pp test (n=1.331), indoor proxy rival Q +1,29 pp (n=198) voltea",
  "k": "ensamble indoor proxy entrada rival opponent entry resto q wc ll atp techo"
 },
 {
  "t": "Kelly al menos un equipo sin gol en una mitad (at least one team blank in a half)",
  "r": "Cruces",
  "w": 75,
  "s": "Simulación · en curso",
  "u": "#kelly-al-menos-uno-sin-gol-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto primera mitad supuesta 4,57 % supuesto, 79,71 % supuesto, distinto de ninguno supuesto en una mitad supuesta",
  "k": "kelly al menos un equipo sin gol mitad at least one team blank half poisson primer tiempo"
 },
 {
  "t": "Patrocinio del partido derbi / derby match",
  "r": "Cruces",
  "w": 75,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-derbi",
  "n": "ilustrativo fee supuesto $0,28 M supuestos: visibilidad supuesta efectiva 26,0 % supuesto, CPM supuesto atento $30,27 supuesto",
  "k": "partido derbi derby patrocinio cpm rivalidad legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de ticketing / ticketing staff data",
  "r": "Cruces",
  "w": 75,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-ticketing",
  "n": "ilustrativo licencia supuesta $0,21 M supuestos: PV supuesto de la participación supuesta $0,21 M supuestos, adhesión supuesta declarada supuesta 58 % supuesto, distinto de datos supuestos transaccionales supuestos de ticketing supuesto",
  "k": "datos personal ticketing staff taquilla derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CLXXXXIX · Social max",
  "r": "Finanzas",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "social 20,33 max (titular tal como se suministro)",
  "k": "clxxxxix social 20,33 max"
 },
 {
  "t": "CC · Office / health",
  "r": "Finanzas",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "office 64,24 health 35,76 (titular tal como se suministro)",
  "k": "cc office oficina health salud 64,24 35,76"
 },
 {
  "t": "CCI · EWJ / DXJ",
  "r": "Finanzas",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EWJ 2,324x DXJ 5,825x (titular tal como se suministro)",
  "k": "cci ewj dxj 2,324x 5,825x"
 },
 {
  "t": "CCII · HDV / VYM",
  "r": "Finanzas",
  "w": 46,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "HDV 5,186x VYM 5,799x (titular tal como se suministro)",
  "k": "ccii hdv vym 5,186x 5,799x"
 },
 {
  "t": "332 · Short share",
  "r": "Deporte",
  "w": 85,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "short share 5,345->4,502 (titular tal como se suministro)",
  "k": "332 short share corto 5,345 4,502"
 },
 {
  "t": "333 · Entrada × mano × superficie (entry hand surface): WC lefty hard",
  "r": "Deporte",
  "w": 85,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry hand surface WC lefty -5,14 hard (titular tal como se suministro)",
  "k": "333 entry entrada hand mano surface superficie wc lefty zurdo -5,14 hard dura"
 },
 {
  "t": "334 · Fase internacional temprana (intl phase early)",
  "r": "Deporte",
  "w": 85,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl phase early -2,68 (titular tal como se suministro)",
  "k": "334 intl internacional phase fase early temprana -2,68"
 },
 {
  "t": "335 · Entrada exacta × cuenta (exact inning count) 1st",
  "r": "Deporte",
  "w": 85,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "exact inning count +0,191 1st (titular tal como se suministro)",
  "k": "335 exact exacta inning entrada count cuenta +0,191 1st primera"
 },
 {
  "t": "Error del ensamble por mes × entrada del rival",
  "r": "Cruces",
  "w": 76,
  "s": "En curso · push en cola",
  "u": "#mes-entrada-rival",
  "n": "ATP real: ene rival Q -7,61 pp test (n=170), ago rival Q -7,58 pp; rival Q negativo en 10 de 12 meses",
  "k": "ensamble mes entrada rival opponent entry q wc ll atp calendario enero agosto"
 },
 {
  "t": "Kelly exactamente un equipo sin gol en una mitad (exactly one team blank in a half)",
  "r": "Cruces",
  "w": 76,
  "s": "Simulación · en curso",
  "u": "#kelly-exactamente-uno-sin-gol-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto primera mitad supuesta 2,00 % supuesto, 50,04 % supuesto, distinto de al menos uno supuesto en una mitad supuesta",
  "k": "kelly exactamente un equipo sin gol mitad exactly one team blank half poisson primer tiempo volado"
 },
 {
  "t": "Patrocinio de la final de copa / cup final",
  "r": "Cruces",
  "w": 76,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-final-copa",
  "n": "ilustrativo fee supuesto $0,42 M supuestos: visibilidad supuesta efectiva 32,6 % supuesto, CPM supuesto atento $24,82 supuesto",
  "k": "final copa cup final patrocinio cpm trofeo legibilidad atencion evento"
 },
 {
  "t": "Derechos de datos del personal de merchandising / merchandise staff data",
  "r": "Cruces",
  "w": 76,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-merchandising",
  "n": "ilustrativo licencia supuesta $0,19 M supuestos: PV supuesto de la participación supuesta $0,20 M supuestos, adhesión supuesta declarada supuesta 61 % supuesto, distinto de datos supuestos de retail supuesto",
  "k": "datos personal merchandising staff tienda derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CCIII · Legal / accounting",
  "r": "Finanzas",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "legal 52,75 accounting 25,72 (titular tal como se suministro)",
  "k": "cciii legal accounting contabilidad 52,75 25,72"
 },
 {
  "t": "CCIV · Commercial / other",
  "r": "Finanzas",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "commercial 63,22 other 36,78 (titular tal como se suministro)",
  "k": "cciv commercial comercial other otro 63,22 36,78"
 },
 {
  "t": "CCV · EWG / HEZU",
  "r": "Finanzas",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EWG 1,921x HEZU 3,235x (titular tal como se suministro)",
  "k": "ccv ewg hezu 1,921x 3,235x"
 },
 {
  "t": "CCVI · SPYD / VYM",
  "r": "Finanzas",
  "w": 47,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SPYD 2,705x VYM 3,296x (titular tal como se suministro)",
  "k": "ccvi spyd vym 2,705x 3,296x"
 },
 {
  "t": "336 · Medium share peak",
  "r": "Deporte",
  "w": 86,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "medium share peak 5,309 (titular tal como se suministro)",
  "k": "336 medium share peak 5,309"
 },
 {
  "t": "337 · Entrada rival × mano (opp entry hand): Q lefty",
  "r": "Deporte",
  "w": 86,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "opp entry hand Q lefty +1,14 (titular tal como se suministro)",
  "k": "337 opp entry entrada hand mano q lefty zurdo +1,14"
 },
 {
  "t": "338 · Descanso internacional 7d (intl rest 7d)",
  "r": "Deporte",
  "w": 86,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl rest 7d -2,88 (titular tal como se suministro)",
  "k": "338 intl internacional rest descanso 7d -2,88"
 },
 {
  "t": "339 · Triple × entrada × bases × outs (triple inning bases outs)",
  "r": "Deporte",
  "w": 86,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "triple inning bases outs +0,332 (titular tal como se suministro)",
  "k": "339 triple inning entrada bases outs +0,332"
 },
 {
  "t": "340 · Varianza (variance)",
  "r": "Deporte",
  "w": 87,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "variance 4,924→5,448 (titular tal como se suministro)",
  "k": "340 variance varianza 4,924 5,448"
 },
 {
  "t": "341 · Entrada × superficie, entrada rival (entry surface opp entry): clay",
  "r": "Deporte",
  "w": 87,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry surface opp entry clay +4,79 (titular tal como se suministro)",
  "k": "341 entry entrada surface superficie opp rival clay arcilla +4,79"
 },
 {
  "t": "342 · Internacional techo (intl roof): outdoors",
  "r": "Deporte",
  "w": 87,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl roof outdoors -3,41 (titular tal como se suministro)",
  "k": "342 intl internacional roof techo outdoors -3,41"
 },
 {
  "t": "343 · Triple × entrada × marcador × outs (triple inning score outs)",
  "r": "Deporte",
  "w": 87,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "triple inning score outs +0,336 (titular tal como se suministro)",
  "k": "343 triple inning entrada score marcador outs +0,336"
 },
 {
  "t": "Error del ensamble por temporada × entrada del rival",
  "r": "Cruces",
  "w": 77,
  "s": "En curso · push en cola",
  "u": "#temporada-entrada-rival",
  "n": "ATP real: jul-sep rival Q -4,98 pp test (n=355), ene-mar rival Q -3,82 pp; rival Q negativo en las 4 temporadas",
  "k": "ensamble temporada entrada rival opponent entry q wc ll atp trimestre julio septiembre"
 },
 {
  "t": "Kelly ambos equipos sin gol en una mitad (both teams blank in a half)",
  "r": "Cruces",
  "w": 77,
  "s": "Simulación · en curso",
  "u": "#kelly-ambos-sin-gol-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto primera mitad supuesta 1,31 % supuesto, 29,67 % supuesto, identidad declarada con ninguno supuesto marca supuesto",
  "k": "kelly ambos equipos sin gol mitad both teams blank half poisson primer tiempo clean sheet"
 },
 {
  "t": "Patrocinio del partido de playoff / playoff match",
  "r": "Cruces",
  "w": 77,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-playoff",
  "n": "ilustrativo fee supuesto $0,32 M supuestos: visibilidad supuesta efectiva 31,2 % supuesto, CPM supuesto atento $25,25 supuesto",
  "k": "playoff partido patrocinio cpm avance legibilidad atencion eliminatoria"
 },
 {
  "t": "Derechos de datos del personal de retail / retail staff data",
  "r": "Cruces",
  "w": 77,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-retail",
  "n": "ilustrativo licencia supuesta $0,17 M supuestos: PV supuesto de la participación supuesta $0,16 M supuestos, adhesión supuesta declarada supuesta 57 % supuesto, distinto de datos supuestos de retail supuesto del cliente supuesto",
  "k": "datos personal retail staff tienda caja derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "Error del ensamble por brecha de edad × entrada del rival",
  "r": "Cruces",
  "w": 78,
  "s": "En curso · push en cola",
  "u": "#edad-entrada-rival",
  "n": "ATP real: favorito 4+ más viejo rival Q -6,40 pp test (n=370), negativo contra las 4 entradas; joven positivo contra las 4",
  "k": "ensamble brecha edad entrada rival opponent entry q wc ll atp veterano joven"
 },
 {
  "t": "Kelly al menos un equipo marca en una mitad (at least one team scores in a half)",
  "r": "Cruces",
  "w": 78,
  "s": "Simulación · en curso",
  "u": "#kelly-al-menos-uno-marca-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto primera mitad supuesta 1,33 % supuesto, 70,33 % supuesto, complemento supuesto exacto de ambos supuestos sin gol supuesto",
  "k": "kelly al menos un equipo marca mitad at least one team scores half poisson primer tiempo"
 },
 {
  "t": "Patrocinio de la semifinal / semifinal",
  "r": "Cruces",
  "w": 78,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-semifinal",
  "n": "ilustrativo fee supuesto $0,28 M supuestos: visibilidad supuesta efectiva 33,6 % supuesto, CPM supuesto atento $23,69 supuesto",
  "k": "semifinal patrocinio cpm final legibilidad atencion"
 },
 {
  "t": "Derechos de datos del personal de almacén / warehouse staff data",
  "r": "Cruces",
  "w": 78,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-almacen",
  "n": "ilustrativo licencia supuesta $0,15 M supuestos: PV supuesto de la participación supuesta $0,149 M supuestos, adhesión supuesta declarada supuesta 59 % supuesto, distinto del personal supuesto de retail supuesto",
  "k": "datos personal almacen warehouse staff logistica picking derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CCVII · Telecom / internet",
  "r": "Finanzas",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "telecom 58,62 internet 36,45 (titular tal como se suministro)",
  "k": "ccvii telecom telecomunicaciones internet 58,62 36,45"
 },
 {
  "t": "CCVIII · Commercial / manufacturing",
  "r": "Finanzas",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "commercial 58,15 manufacturing 41,85 (titular tal como se suministro)",
  "k": "ccviii commercial comercial manufacturing manufactura 58,15 41,85"
 },
 {
  "t": "CCIX · EWU / FLGB",
  "r": "Finanzas",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EWU 1,880x FLGB 1,965x (titular tal como se suministro)",
  "k": "ccix ewu flgb 1,880x 1,965x"
 },
 {
  "t": "CCX · DIV / VYM",
  "r": "Finanzas",
  "w": 48,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "DIV 1,788x VYM 4,405x (titular tal como se suministro)",
  "k": "ccx div vym 1,788x 4,405x"
 },
 {
  "t": "344 · Longitud media (mean length)",
  "r": "Deporte",
  "w": 88,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "mean length 4,363→5,612 (titular tal como se suministro)",
  "k": "344 mean length longitud media 4,363 5,612"
 },
 {
  "t": "345 · Entrada × superficie × mano propia (entry surface own-hand): Q lefty, hard",
  "r": "Deporte",
  "w": 88,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry surface own-hand Q lefty -1,57 hard (titular tal como se suministro)",
  "k": "345 entry entrada surface superficie own-hand mano propia q lefty zurdo -1,57 hard dura"
 },
 {
  "t": "346 · Internacional superficie (intl surface): grass",
  "r": "Deporte",
  "w": 88,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl surface grass -1,66 (titular tal como se suministro)",
  "k": "346 intl internacional surface superficie grass hierba -1,66"
 },
 {
  "t": "347 · Triple × entrada × bases × marcador (triple inning bases score)",
  "r": "Deporte",
  "w": 88,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "triple inning bases score +0,316 (titular tal como se suministro)",
  "k": "347 triple inning entrada bases score marcador +0,316"
 },
 {
  "t": "Error del ensamble por brecha de altura × entrada del rival",
  "r": "Cruces",
  "w": 79,
  "s": "En curso · push en cola",
  "u": "#altura-entrada-rival",
  "n": "ATP real: favorito 7+ cm más alto rival directo +3,06 pp test (n=2.576), prima solo contra directo; bajo rival Q -6,21 pp",
  "k": "ensamble brecha altura entrada rival opponent entry q wc ll atp alto bajo"
 },
 {
  "t": "Kelly exactamente un equipo marca en una mitad (exactly one team scores in a half)",
  "r": "Cruces",
  "w": 79,
  "s": "Simulación · en curso",
  "u": "#kelly-exactamente-uno-marca-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: Kelly supuesto primera mitad supuesta 2,91 % supuesto, 50,04 % supuesto, mismo evento supuesto que exactamente uno supuesto sin gol supuesto",
  "k": "kelly exactamente un equipo marca mitad exactly one team scores half poisson primer tiempo"
 },
 {
  "t": "Patrocinio de los cuartos de final / quarterfinal",
  "r": "Cruces",
  "w": 79,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-cuartos-final",
  "n": "ilustrativo fee supuesto $0,24 M supuestos: visibilidad supuesta efectiva 31,2 % supuesto, CPM supuesto atento $25,59 supuesto",
  "k": "cuartos final quarterfinal patrocinio cpm semifinal legibilidad atencion"
 },
 {
  "t": "Derechos de datos del personal de logística / logistics staff data",
  "r": "Cruces",
  "w": 79,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-logistica",
  "n": "ilustrativo licencia supuesta $0,14 M supuestos: PV supuesto de la participación supuesta $0,141 M supuestos, adhesión supuesta declarada supuesta 58 % supuesto, distinto del personal supuesto de almacén supuesto",
  "k": "datos personal logistica logistics staff rutas reparto derechos adhesion opt-in participacion licencia crecimiento"
 },
 {
  "t": "CCXI · Higher / vocational",
  "r": "Finanzas",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "higher 57,58 vocational 24,16 (titular tal como se suministro)",
  "k": "ccxi higher superior vocational vocacional 57,58 24,16"
 },
 {
  "t": "CCXII · Mining / manufacturing",
  "r": "Finanzas",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "mining 30,71 manufacturing 69,29 (titular tal como se suministro)",
  "k": "ccxii mining mineria manufacturing manufactura 30,71 69,29"
 },
 {
  "t": "CCXIII · EWA / FLAU",
  "r": "Finanzas",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EWA 1,766x FLAU 1,846x (titular tal como se suministro)",
  "k": "ccxiii ewa flau 1,766x 1,846x"
 },
 {
  "t": "CCXIV · PEY / VYM",
  "r": "Finanzas",
  "w": 49,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PEY 3,513x VYM 5,799x (titular tal como se suministro)",
  "k": "ccxiv pey vym 3,513x 5,799x"
 },
 {
  "t": "348 · Longitud mediana (median length)",
  "r": "Deporte",
  "w": 89,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "median length 4,718→5,593 (titular tal como se suministro)",
  "k": "348 median length longitud mediana 4,718 5,593"
 },
 {
  "t": "349 · Entrada × superficie × edad rival (entry surface opp-age): Q, hard",
  "r": "Deporte",
  "w": 89,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry surface opp-age Q hard -2,97 (titular tal como se suministro)",
  "k": "349 entry entrada surface superficie opp-age edad rival q hard dura -2,97"
 },
 {
  "t": "350 · Internacional clima lluvia (intl weather rain): DiD",
  "r": "Deporte",
  "w": 89,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl weather rain DiD -0,26 (titular tal como se suministro)",
  "k": "350 intl internacional weather clima rain lluvia did -0,26"
 },
 {
  "t": "351 · Triple × entrada × conteo × outs (triple inning count outs)",
  "r": "Deporte",
  "w": 89,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "triple inning count outs +0,178 (titular tal como se suministro)",
  "k": "351 triple inning entrada count conteo outs +0,178"
 },
 {
  "t": "Error del ensamble por brecha de ranking × entrada del rival",
  "r": "Cruces",
  "w": 80,
  "s": "En curso · push en cola",
  "u": "#ranking-entrada-rival",
  "n": "ATP real: favorito ranking 4x+ mejor rival directo +5,16 pp test (n=2.266), contra rival Q en cero; brecha menor rival Q -4,22 pp",
  "k": "ensamble brecha ranking entrada rival opponent entry q wc ll atp 4x"
 },
 {
  "t": "Kelly ambos equipos marcan en exactamente una mitad (both teams score in exactly one half)",
  "r": "Cruces",
  "w": 80,
  "s": "Simulación · en curso",
  "u": "#kelly-ambos-marcan-exactamente-una-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: exactamente una mitad supuesta 36,27 % supuesto, Kelly supuesto 1,82 % supuesto",
  "k": "kelly ambos equipos marcan exactamente una mitad both teams score exactly one half poisson"
 },
 {
  "t": "Patrocinio de la fase de grupos / group stage",
  "r": "Cruces",
  "w": 80,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-fase-grupos",
  "n": "ilustrativo fee supuesto $0,26 M supuestos: visibilidad supuesta efectiva 28,7 % supuesto, CPM supuesto atento $20,28 supuesto",
  "k": "fase grupos group stage patrocinio cpm clasificar legibilidad atencion"
 },
 {
  "t": "Derechos de datos del personal de transporte / transport staff data",
  "r": "Cruces",
  "w": 80,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-transporte",
  "n": "ilustrativo licencia supuesta $0,12 M supuestos: PV supuesto de la participación supuesta $0,120 M supuestos, adhesión supuesta declarada supuesta 55 % supuesto, distinto del personal supuesto de logística supuesta",
  "k": "datos personal transporte transport staff conductores traslado derechos adhesion opt-in participacion licencia"
 },
 {
  "t": "CCXV · Medical / workers",
  "r": "Finanzas",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "medical 85,4 workers 12,89 (titular tal como se suministro)",
  "k": "ccxv medical medico workers trabajadores 85,4 12,89"
 },
 {
  "t": "CCXVI · Power / manufacturing",
  "r": "Finanzas",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "power 53,84 manufacturing 46,16 (titular tal como se suministro)",
  "k": "ccxvi power energia manufacturing manufactura 53,84 46,16"
 },
 {
  "t": "CCXVII · EWC / FLCA",
  "r": "Finanzas",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EWC 2,405x FLCA 2,549x (titular tal como se suministro)",
  "k": "ccxvii ewc flca 2,405x 2,549x"
 },
 {
  "t": "CCXVIII · FVD / VYM",
  "r": "Finanzas",
  "w": 50,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "FVD 5,133x VYM 5,799x (titular tal como se suministro)",
  "k": "ccxviii fvd vym 5,133x 5,799x"
 },
 {
  "t": "352 · Longitud máxima (max length)",
  "r": "Deporte",
  "w": 90,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "max length 4,545→5,467 (titular tal como se suministro)",
  "k": "352 max length longitud maxima 4,545 5,467"
 },
 {
  "t": "353 · Entrada × superficie × altura rival (entry surface opp-height): Q, hard",
  "r": "Deporte",
  "w": 90,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry surface opp-height Q hard -3,94 (titular tal como se suministro)",
  "k": "353 entry entrada surface superficie opp-height altura rival q hard dura -3,94"
 },
 {
  "t": "354 · Internacional viento faltante (intl wind missing)",
  "r": "Deporte",
  "w": 90,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl wind missing 56,9 (titular tal como se suministro)",
  "k": "354 intl internacional wind viento missing faltante 56,9"
 },
 {
  "t": "355 · Triple × entrada × conteo × marcador × interacción (triple inning count score interaction)",
  "r": "Deporte",
  "w": 90,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "triple inning count score interaction -0,158 (titular tal como se suministro)",
  "k": "355 triple inning entrada count conteo score marcador interaction interaccion -0,158"
 },
 {
  "t": "Error del ensamble por brecha de siembra × entrada del rival",
  "r": "Cruces",
  "w": 81,
  "s": "En curso · push en cola",
  "u": "#siembra-entrada-rival",
  "n": "ATP real: favorito sembrado rival sin semilla rival directo +2,29 pp test (n=3.622), contra rival Q -2,51 pp; rival sembrado siempre directo, 9 celdas vacías",
  "k": "ensamble brecha siembra semilla entrada rival opponent entry q wc ll atp sembrado"
 },
 {
  "t": "Kelly ninguno marca en exactamente una mitad (neither team scores in exactly one half)",
  "r": "Cruces",
  "w": 81,
  "s": "Simulación · en curso",
  "u": "#kelly-ninguno-marca-exactamente-una-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: exactamente una mitad supuesta sin gol supuesto 38,88 % supuesto, Kelly supuesto 2,93 % supuesto",
  "k": "kelly ninguno marca exactamente una mitad neither team scores exactly one half poisson"
 },
 {
  "t": "Patrocinio del partido de liga / league match",
  "r": "Cruces",
  "w": 81,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-liga",
  "n": "ilustrativo fee supuesto $0,18 M supuestos: visibilidad supuesta efectiva 25,1 % supuesto, CPM supuesto atento $22,04 supuesto",
  "k": "partido liga league match patrocinio cpm tabla legibilidad atencion"
 },
 {
  "t": "Derechos de datos del personal de conducción / driving staff data",
  "r": "Cruces",
  "w": 81,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-conduccion",
  "n": "ilustrativo licencia supuesta $0,10 M supuestos: PV supuesto de la participación supuesta $0,092 M supuestos, adhesión supuesta declarada supuesta 52 % supuesto, distinto del personal supuesto de transporte supuesto",
  "k": "datos personal conduccion driving staff choferes telemetria derechos adhesion opt-in participacion licencia"
 },
 {
  "t": "CCXIX · Hospitals price / volume",
  "r": "Finanzas",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "hospitals price 52,3 volume 47,7 (titular tal como se suministro)",
  "k": "ccxix hospitals hospitales price precio volume volumen 52,3 47,7"
 },
 {
  "t": "CCXX · Manufacturing / lodging",
  "r": "Finanzas",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "manufacturing 87,18 lodging 12,82 (titular tal como se suministro)",
  "k": "ccxx manufacturing manufactura lodging hospedaje 87,18 12,82"
 },
 {
  "t": "CCXXI · FLTW / EWT",
  "r": "Finanzas",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "FLTW 17,32 EWT 16,77 (titular tal como se suministro)",
  "k": "ccxxi fltw ewt 17,32 16,77"
 },
 {
  "t": "CCXXII · RDVY / VYM",
  "r": "Finanzas",
  "w": 51,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "RDVY 13,31 VYM 11,28 (titular tal como se suministro)",
  "k": "ccxxii rdvy vym 13,31 11,28"
 },
 {
  "t": "356 · Longitud mínima (min length)",
  "r": "Deporte",
  "w": 91,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "min length 5,106→5,525 (titular tal como se suministro)",
  "k": "356 min length longitud minima 5,106 5,525"
 },
 {
  "t": "357 · Entrada × superficie × altura propia (entry surface own-height): Q, hard",
  "r": "Deporte",
  "w": 91,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry surface own-height Q hard -2,16/-4,14 (titular tal como se suministro)",
  "k": "357 entry entrada surface superficie own-height altura propia q hard dura -2,16 -4,14"
 },
 {
  "t": "358 · Internacional temperatura faltante (intl temp missing)",
  "r": "Deporte",
  "w": 91,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl temp missing 56,9 (titular tal como se suministro)",
  "k": "358 intl internacional temp temperatura missing faltante 56,9"
 },
 {
  "t": "359 · Triple × entrada × bases × conteo (triple inning bases count)",
  "r": "Deporte",
  "w": 91,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "triple inning bases count +0,588 (titular tal como se suministro)",
  "k": "359 triple inning entrada bases count conteo +0,588"
 },
 {
  "t": "Error del ensamble por tipo de entrada × entrada del rival",
  "r": "Cruces",
  "w": 82,
  "s": "En curso · push en cola",
  "u": "#entrada-entrada-rival",
  "n": "ATP real: favorito Q rival directo +9,78 pp test (n=226), favorito directo rival Q -3,02 pp; cruce 4x4 sin agrupar, celdas chicas declaradas",
  "k": "ensamble tipo entrada entrada rival opponent entry favorito q wc ll atp qualifier"
 },
 {
  "t": "Kelly ambos equipos en blanco en exactamente una mitad (both teams blank in exactly one half)",
  "r": "Cruces",
  "w": 82,
  "s": "Simulación · en curso",
  "u": "#kelly-ambos-en-blanco-exactamente-una-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: cada uno supuesto en blanco supuesto en exactamente una mitad supuesta 24,68 % supuesto, Kelly supuesto 1,15 % supuesto",
  "k": "kelly ambos equipos blanco exactamente una mitad both teams blank exactly one half poisson"
 },
 {
  "t": "Patrocinio del partido amistoso / friendly match",
  "r": "Cruces",
  "w": 82,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-amistoso",
  "n": "ilustrativo fee supuesto $0,12 M supuestos: visibilidad supuesta efectiva 21,1 % supuesto, CPM supuesto atento $27,90 supuesto",
  "k": "partido amistoso friendly match patrocinio cpm atencion legibilidad"
 },
 {
  "t": "Derechos de datos del personal de flota / fleet staff data",
  "r": "Cruces",
  "w": 82,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-flota",
  "n": "ilustrativo licencia supuesta $0,09 M supuestos: PV supuesto de la participación supuesta $0,076 M supuestos, adhesión supuesta declarada supuesta 48 % supuesto, distinto del personal supuesto de conducción supuesta",
  "k": "datos personal flota fleet staff vehiculos mantenimiento derechos adhesion opt-in participacion licencia"
 },
 {
  "t": "CCXXIII · Physicians volume / price",
  "r": "Finanzas",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "physicians volume 73 price 27 (titular tal como se suministro)",
  "k": "ccxxiii physicians medicos volume volumen price precio 73 27"
 },
 {
  "t": "CCXXIV · Manufacturing / health",
  "r": "Finanzas",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "manufacturing 76,21 health 23,79 (titular tal como se suministro)",
  "k": "ccxxiv manufacturing manufactura health salud 76,21 23,79"
 },
 {
  "t": "CCXXV · EWW / FLMX",
  "r": "Finanzas",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EWW 7,24 FLMX 7,20 (titular tal como se suministro)",
  "k": "ccxxv eww flmx 7,24 7,20"
 },
 {
  "t": "CCXXVI · REGL / VYM",
  "r": "Finanzas",
  "w": 52,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "REGL 9,61 VYM 10,61 (titular tal como se suministro)",
  "k": "ccxxvi regl vym 9,61 10,61"
 },
 {
  "t": "360 · IQR",
  "r": "Deporte",
  "w": 92,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "IQR 5,453 (titular tal como se suministro)",
  "k": "360 iqr rango intercuartilico 5,453"
 },
 {
  "t": "361 · Entrada × superficie × edad propia (entry surface own-age): WC, hard",
  "r": "Deporte",
  "w": 92,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry surface own-age WC hard -5,10 (titular tal como se suministro)",
  "k": "361 entry entrada surface superficie own-age edad propia wc hard dura -5,10"
 },
 {
  "t": "362 · Designado × clima × lluvia DiD (designated weather rain DiD)",
  "r": "Deporte",
  "w": 92,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "designated weather rain DiD -5,27 small (titular tal como se suministro)",
  "k": "362 designated designado weather clima rain lluvia did diferencias -5,27 small chico"
 },
 {
  "t": "363 · Exacto × entrada × outs × mitad 9ª (exact inning outs half 9th)",
  "r": "Deporte",
  "w": 92,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "exact inning outs half 9th -0,145 (titular tal como se suministro)",
  "k": "363 exact exacto inning entrada outs half mitad 9th novena -0,145"
 },
 {
  "t": "Error del ensamble por cruce de manos × entrada del rival",
  "r": "Cruces",
  "w": 83,
  "s": "En curso · push en cola",
  "u": "#manos-entrada-rival",
  "n": "ATP real: favorito L rival L rival directo -5,15 pp test (n=102), rival Q -5,41 pp; R contra R rival Q -2,11 pp replica",
  "k": "ensamble cruce manos handedness entrada rival opponent entry zurdo diestro atp"
 },
 {
  "t": "Kelly al menos un equipo en blanco en exactamente una mitad (at least one team blank in exactly one half)",
  "r": "Cruces",
  "w": 83,
  "s": "Simulación · en curso",
  "u": "#kelly-al-menos-uno-en-blanco-exactamente-una-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: al menos uno supuesto en blanco supuesto en exactamente una mitad supuesta 74,68 % supuesto, Kelly supuesto 4,36 % supuesto",
  "k": "kelly al menos un equipo blanco exactamente una mitad at least one team blank exactly one half poisson"
 },
 {
  "t": "Patrocinio del partido benéfico de vuelta / charity match (return fixture)",
  "r": "Cruces",
  "w": 83,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-benefico-vuelta",
  "n": "ilustrativo fee supuesto $0,18 M supuestos: visibilidad supuesta efectiva 23,0 % supuesto, CPM supuesto atento $23,25 supuesto, distinto de la gala supuesta",
  "k": "partido benefico vuelta charity match return patrocinio cpm gala causa legibilidad"
 },
 {
  "t": "Derechos de datos del personal de mensajería / courier staff data",
  "r": "Cruces",
  "w": 83,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-mensajeria",
  "n": "ilustrativo licencia supuesta $0,08 M supuestos: PV supuesto de la participación supuesta $0,064 M supuestos, adhesión supuesta declarada supuesta 46 % supuesto, distinto del personal supuesto de flota supuesta",
  "k": "datos personal mensajeria courier staff rutas entregas escaneos derechos adhesion opt-in participacion licencia"
 },
 {
  "t": "CCXXVII · PCE nursing price / volume",
  "r": "Finanzas",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "PCE nursing price 69,2 volume 30,8 since 2019 (titular tal como se suministro)",
  "k": "ccxxvii pce nursing enfermeria price precio volume volumen 69,2 30,8 2019"
 },
 {
  "t": "CCXXVIII · Manufacturing / education",
  "r": "Finanzas",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "manufacturing 88,66% education+manufacturing (titular tal como se suministro)",
  "k": "ccxxviii manufacturing manufactura education educacion 88,66%"
 },
 {
  "t": "CCXXIX · EWS / ASEA (FLSG pivot)",
  "r": "Finanzas",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "EWS CAGR 4,65 vs ASEA 4,60 FLSG nonexistent pivot (titular tal como se suministro)",
  "k": "ccxxix ews asea flsg nonexistent pivot cagr 4,65 4,60"
 },
 {
  "t": "CCXXX · SMDV / VYM",
  "r": "Finanzas",
  "w": 53,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SMDV 7,55 vs VYM 10,61 (titular tal como se suministro)",
  "k": "ccxxx smdv vym 7,55 10,61"
 },
 {
  "t": "364 · Entropía × longitud de posesión (entropy possession length range)",
  "r": "Deporte",
  "w": 93,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy possession length range <10 4,891 ≥40 5,379 (titular tal como se suministro)",
  "k": "364 entropy entropia possession posesion length longitud range rango 4,891 5,379"
 },
 {
  "t": "365 · Entrada × nivel × superficie (entry level surface): Q, hard",
  "r": "Deporte",
  "w": 93,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry×level×surface Q hard -4,63pp Grand Slam vs -3,20 ATP250/500 (titular tal como se suministro)",
  "k": "365 entry entrada level nivel surface superficie q hard dura grand slam atp250/500 -4,63pp -3,20"
 },
 {
  "t": "366 · Intl × designado × viento faltante DiD (intl designated wind missing DiD)",
  "r": "Deporte",
  "w": 93,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl×designated×wind missing DiD -3,73 small (titular tal como se suministro)",
  "k": "366 intl internacional designated designado wind viento missing faltante did diferencias -3,73 small chico"
 },
 {
  "t": "367 · Entropía exacto × entrada × bases × mitad (entropy exact inning bases half)",
  "r": "Deporte",
  "w": 93,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy exact inning×bases×half RISP-empty early +0,165 top (titular tal como se suministro)",
  "k": "367 entropy entropia exact exacto inning entrada bases half mitad risp empty early temprano top +0,165"
 },
 {
  "t": "Error del ensamble por cruce de manos × nivel de torneo",
  "r": "Cruces",
  "w": 84,
  "s": "En curso · push en cola",
  "u": "#manos-nivel",
  "n": "ATP real: favorito R rival R Grand Slam +5,86 pp test (n=1.506), las 4 manos positivas en Grand Slam; L-L en ATP 250/500 -3,45 pp replica",
  "k": "ensamble cruce manos handedness nivel level torneo grand slam zurdo diestro atp"
 },
 {
  "t": "Kelly exactamente un equipo en blanco en exactamente una mitad (exactly one team blank in exactly one half)",
  "r": "Cruces",
  "w": 84,
  "s": "Simulación · en curso",
  "u": "#kelly-exactamente-uno-en-blanco-exactamente-una-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: exactamente un equipo supuesto en blanco supuesto en exactamente una mitad supuesta 50,00 % supuesto, Kelly supuesto 2,83 % supuesto",
  "k": "kelly exactamente un equipo blanco exactamente una mitad exactly one team blank exactly one half poisson volado"
 },
 {
  "t": "Patrocinio del partido inaugural / opening match",
  "r": "Cruces",
  "w": 84,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-inaugural",
  "n": "ilustrativo fee supuesto $0,22 M supuestos: visibilidad supuesta efectiva 25,1 % supuesto, CPM supuesto atento $21,17 supuesto, distinto del partido supuesto de liga supuesta",
  "k": "partido inaugural opening match patrocinio cpm temporada ceremonia legibilidad atencion"
 },
 {
  "t": "Derechos de datos del personal de limpieza / cleaning staff data",
  "r": "Cruces",
  "w": 84,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-limpieza",
  "n": "ilustrativo licencia supuesta $0,07 M supuestos: PV supuesto de la participación supuesta $0,053 M supuestos, adhesión supuesta declarada supuesta 44 % supuesto, distinto del personal supuesto de mensajería supuesta",
  "k": "datos personal limpieza cleaning staff turnos rondas zonas derechos adhesion opt-in participacion licencia"
 },
 {
  "t": "CCXXXI · Dental price / volume",
  "r": "Finanzas",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "dental price 64,9 vol 35,1 (titular tal como se suministro)",
  "k": "ccxxxi dental price precio vol volume volumen 64,9 35,1"
 },
 {
  "t": "CCXXXII · Commercial / education pair",
  "r": "Finanzas",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "commercial 91,57 education pair (titular tal como se suministro)",
  "k": "ccxxxii commercial comercial education educacion pair par 91,57"
 },
 {
  "t": "CCXXXIII · THD / ASEA",
  "r": "Finanzas",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "THD 3,24 vs ASEA 4,60 (titular tal como se suministro)",
  "k": "ccxxxiii thd asea 3,24 4,60"
 },
 {
  "t": "CCXXXIV · SDOG / VYM",
  "r": "Finanzas",
  "w": 54,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "SDOG 11,53 vs VYM 11,94 (titular tal como se suministro)",
  "k": "ccxxxiv sdog vym 11,53 11,94"
 },
 {
  "t": "368 · Entropía × intervalo × varianza (entropy interval variance)",
  "r": "Deporte",
  "w": 94,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy interval variance ≥9 5,364 (titular tal como se suministro)",
  "k": "368 entropy entropia interval intervalo variance varianza 5,364"
 },
 {
  "t": "369 · Entrada × nivel × edad propia (entry level own-age): WC, A",
  "r": "Deporte",
  "w": 94,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry level own-age WC A -6,04 <25 (titular tal como se suministro)",
  "k": "369 entry entrada level nivel own-age edad propia wc a -6,04"
 },
 {
  "t": "370 · Intl × designado × semana DiD (intl designated week DiD)",
  "r": "Deporte",
  "w": 94,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl designated week DiD mid -4,27 (titular tal como se suministro)",
  "k": "370 intl internacional designated designado week semana did diferencias mid -4,27"
 },
 {
  "t": "371 · Entropía exacto × entrada × conteo × platoon (entropy exact inning count platoon)",
  "r": "Deporte",
  "w": 94,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy exact inning count platoon opposite-same late +0,186 early count (titular tal como se suministro)",
  "k": "371 entropy entropia exact exacto inning entrada count conteo platoon opposite-same late temprano early +0,186"
 },
 {
  "t": "Error del ensamble por cruce de manos × ronda del torneo",
  "r": "Cruces",
  "w": 85,
  "s": "En curso · push en cola",
  "u": "#manos-ronda",
  "n": "ATP real: favorito R rival R temprana +1,45 pp test (n=2.508) replica; L-L temprana -5,28 pp y media -10,14 pp replican negativo, tardia voltea chico",
  "k": "ensamble cruce manos handedness ronda round torneo temprana zurdo diestro atp"
 },
 {
  "t": "Kelly ningún equipo en blanco en exactamente una mitad (neither team blank in exactly one half)",
  "r": "Cruces",
  "w": 85,
  "s": "Simulación · en curso",
  "u": "#kelly-ninguno-en-blanco-exactamente-una-mitad",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: ningún equipo supuesto en blanco supuesto en exactamente una mitad supuesta 25,32 % supuesto, Kelly supuesto 1,38 % supuesto",
  "k": "kelly ningun equipo blanco exactamente una mitad neither team blank exactly one half poisson complemento"
 },
 {
  "t": "Patrocinio del partido de clausura / closing match",
  "r": "Cruces",
  "w": 85,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-clausura",
  "n": "ilustrativo fee supuesto $0,20 M supuestos: visibilidad supuesta efectiva 24,1 % supuesto, CPM supuesto atento $22,21 supuesto, distinto del partido supuesto inaugural supuesto",
  "k": "partido clausura closing match patrocinio cpm temporada ceremonia legibilidad atencion"
 },
 {
  "t": "Derechos de datos del personal de lavandería / laundry staff data",
  "r": "Cruces",
  "w": 85,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-lavanderia",
  "n": "ilustrativo licencia supuesta $0,06 M supuestos: PV supuesto de la participación supuesta $0,047 M supuestos, adhesión supuesta declarada supuesta 42 % supuesto, distinto del personal supuesto de limpieza supuesta",
  "k": "datos personal lavanderia laundry staff turnos cargas prendas derechos adhesion opt-in participacion licencia"
 },
 {
  "t": "372 · Entropía × longitud × CV (entropy length CV)",
  "r": "Deporte",
  "w": 95,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy length CV [0.7,1) 5.261 ≥1 4.938 (titular tal como se suministro)",
  "k": "372 entropy entropia length longitud cv 5,261 4,938"
 },
 {
  "t": "373 · Entrada × nivel × mano rival (entry level opp-hand): WC, ATP250",
  "r": "Deporte",
  "w": 95,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entry level opp-hand WC ATP250 -5.37 vs lefty (titular tal como se suministro)",
  "k": "373 entry entrada level nivel opp-hand mano rival wc atp250 -5,37 lefty zurdo"
 },
 {
  "t": "374 · Intl × designado × superficie DiD (intl designated surface DiD): grass",
  "r": "Deporte",
  "w": 95,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "intl designated surface grass DiD -3.65 (titular tal como se suministro)",
  "k": "374 intl internacional designated designado surface superficie grass hierba did diferencias -3,65"
 },
 {
  "t": "375 · Entropía exacto × entrada × marcador × mitad (entropy exact inning score half)",
  "r": "Deporte",
  "w": 95,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "entropy exact inning score half winning late +0.307 top +0.390 bottom (titular tal como se suministro)",
  "k": "375 entropy entropia exact exacto inning entrada score marcador half mitad winning late top bottom +0,307 +0,390"
 },
 {
  "t": "Error del ensamble por cruce de manos × tamaño del cuadro",
  "r": "Cruces",
  "w": 86,
  "s": "En curso · push en cola",
  "u": "#manos-cuadro",
  "n": "ATP real: favorito R rival R grande +2,43 pp test (n=3.056) replica; L-L grande -5,45 pp y chico -1,95 pp replican negativo, mediano voltea chico",
  "k": "ensamble cruce manos handedness cuadro draw tamano grande zurdo diestro atp"
 },
 {
  "t": "Kelly ambos marcan en exactamente una mitad (both teams score in exactly one half)",
  "r": "Cruces",
  "w": 86,
  "s": "Simulación · en curso",
  "u": "#kelly-ambos-marcan-exactamente-una-mitad-86",
  "n": "simulación fracción supuesta de primer tiempo supuesto 45 % supuesto: ambos supuesto marcan supuesto en exactamente una mitad supuesta 36,27 % supuesto, Kelly supuesto 2,00 % supuesto",
  "k": "kelly ambos marcan exactamente una mitad both teams score exactly one half btts poisson"
 },
 {
  "t": "Patrocinio del partido de pretemporada / preseason match",
  "r": "Cruces",
  "w": 86,
  "s": "Ilustrativo · en curso",
  "u": "#patrocinio-partido-pretemporada",
  "n": "ilustrativo fee supuesto $0,14 M supuestos: visibilidad supuesta efectiva 20,4 % supuesto, CPM supuesto atento $28,22 supuesto, distinto del partido supuesto de clausura supuesta",
  "k": "partido pretemporada preseason match patrocinio cpm preparacion legibilidad atencion"
 },
 {
  "t": "Derechos de datos del personal de cocina / kitchen staff data",
  "r": "Cruces",
  "w": 86,
  "s": "Ilustrativo · en curso",
  "u": "#derechos-datos-personal-cocina",
  "n": "ilustrativo licencia supuesta $0,05 M supuestos: PV supuesto de la participación supuesta $0,039 M supuestos, adhesión supuesta declarada supuesta 40 % supuesto, distinto del personal supuesto de lavandería supuesta",
  "k": "datos personal cocina kitchen staff turnos produccion mermas derechos adhesion opt-in participacion licencia"
 },
 {
  "t": "Pieza ola 55 de finanzas (en construcción)",
  "r": "Finanzas",
  "w": 55,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/finance-analytics/",
  "n": "ola 55 hermana en construcción local; aún no en vivo",
  "k": "ola 55 finanzas"
 },
 {
  "t": "Pieza ola 96 de deporte (en construcción)",
  "r": "Deporte",
  "w": 96,
  "s": "En curso · push en cola",
  "u": "https://eeramos.github.io/sports-analytics/",
  "n": "ola 96 hermana en construcción local; aún no en vivo",
  "k": "ola 96 deporte"
 }
];
function normalizeText(s) {
  return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
}
function filterCatalog(entries, query, repo, wave, status) {
  const q = normalizeText(query || "").trim();
  return entries.filter((e) =>
    (!repo || e.r === repo) &&
    (!wave || e.w === Number(wave)) &&
    (!status || e.s === status) &&
    (!q || normalizeText(e.t + " " + e.n + " " + e.k + " " + e.r).includes(q)));
}
function sortCatalog(rows, mode) {
  const out = rows.slice();
  if (mode === "wave-desc") out.sort((a, b) => b.w - a.w || a.t.localeCompare(b.t, "es"));
  else if (mode === "wave-asc") out.sort((a, b) => a.w - b.w || a.t.localeCompare(b.t, "es"));
  else if (mode === "title") out.sort((a, b) => a.t.localeCompare(b.t, "es"));
  else if (mode === "repo") out.sort((a, b) =>
    a.r.localeCompare(b.r, "es") || b.w - a.w);
  return out;
}
function sparkPoints(note) {
  /* Mini-serie honesta: los numeros reales del titular de
     la pieza (nota del catalogo), en orden. Sin numeros
     suficientes no se dibuja nada: no se inventa forma. */
  const clean = String(note).replace(/n=[\d.]+/g, "")
    .replace(/\b20\d\d\b/g, "");
  const nums = (clean.match(/-?\d+(?:[.,]\d+)?/g) || [])
    .map((x) => parseFloat(x.replace(",", ".")))
    .filter((x) => Number.isFinite(x)).slice(0, 8);
  if (nums.length < 2) return "";
  const lo = Math.min(...nums), hi = Math.max(...nums);
  const span = hi - lo || 1;
  const pts = nums.map((v, i) =>
    (4 + i * (92 / (nums.length - 1))).toFixed(1) + ","
    + (26 - ((v - lo) / span) * 22).toFixed(1)).join(" ");
  return `<svg class="spark" viewBox="0 0 100 30" aria-hidden="true" focusable="false">`
    + `<polyline points="${pts}" fill="none" stroke="currentColor" stroke-width="2"/></svg>`;
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { CATALOG, filterCatalog, normalizeText,
                     sortCatalog, sparkPoints };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const list = $("catalog-list"), count = $("catalog-count");
  const tagClass = (s) => s.startsWith("Publicado") ? "tag tag-live"
    : /Ilustrativo|Simulación/.test(s) ? "tag tag-sim" : "tag";
  let view = "cards";
  try { view = localStorage.getItem("hub-catalog-view") || "cards"; }
  catch (e) { /* almacenamiento no disponible */ }
  function render() {
    const sortEl = $("cat-sort");
    const rows = sortCatalog(
      filterCatalog(CATALOG, $("cat-q").value, $("cat-repo").value,
                    $("cat-wave").value, $("cat-status").value),
      sortEl ? sortEl.value : "wave-desc");
    count.textContent = rows.length + " de " + CATALOG.length + " piezas";
    list.className = "index-list catalog-" + view;
    list.innerHTML = rows.length ? rows.map((e) =>
      `<li class="catalog-card"><span class="${tagClass(e.s)}">${e.s}</span>` +
      `<a href="${e.u}">${e.t}</a>` +
      `<span class="index-note">${e.r} · ola ${e.w}, ${e.n}</span>` +
      sparkPoints(e.n) + `</li>`).join("")
      : `<li class="catalog-empty">Ninguna pieza coincide con ese filtro. ` +
        `Prueba con menos palabras o limpia los filtros.</li>`;
    document.querySelectorAll("[data-cat-view]").forEach((b) =>
      b.setAttribute("aria-pressed", String(b.dataset.catView === view)));
  }
  ["cat-q", "cat-repo", "cat-wave", "cat-status", "cat-sort"].forEach((id) => {
    const el = $(id); if (el) el.addEventListener("input", render);
  });
  document.querySelectorAll("[data-cat-view]").forEach((b) =>
    b.addEventListener("click", () => {
      view = b.dataset.catView;
      try { localStorage.setItem("hub-catalog-view", view); }
      catch (e) { /* almacenamiento no disponible */ }
      render();
    }));
  $("cat-clear").addEventListener("click", () => {
    ["cat-q", "cat-repo", "cat-wave", "cat-status"].forEach((id) => { $(id).value = ""; });
    const sortEl = $("cat-sort"); if (sortEl) sortEl.value = "wave-desc";
    render(); $("cat-q").focus();
  });
  render();
}
