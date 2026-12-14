"use strict";
/* Errores del gran ensamble (ola 25). DATOS REALES: misma
   muestra común de la ola 22, pesos congelados; calibración
   por fuerza del favorito, concentración del error y
   mayores fallos. Idéntico a crossover/ensemble_errors.py. */
const EE_ROWS=[{"period": "test 2022-2026", "bin": "50–55 %", "lo": 0.5, "hi": 0.55, "n": 2419, "share": 0.2143, "mean_p_fav": 0.525, "fav_win_rate": 0.5097, "gap": -0.0153, "brier": 0.24996, "error_share": 0.2505}, {"period": "test 2022-2026", "bin": "55–60 %", "lo": 0.55, "hi": 0.6, "n": 2182, "share": 0.1933, "mean_p_fav": 0.5749, "fav_win_rate": 0.5807, "gap": 0.0057, "brier": 0.24293, "error_share": 0.2196}, {"period": "test 2022-2026", "bin": "60–70 %", "lo": 0.6, "hi": 0.7, "n": 3572, "share": 0.3165, "mean_p_fav": 0.6473, "fav_win_rate": 0.6604, "gap": 0.0131, "brier": 0.22377, "error_share": 0.3312}, {"period": "test 2022-2026", "bin": "70–80 %", "lo": 0.7, "hi": 0.8, "n": 2132, "share": 0.1889, "mean_p_fav": 0.7441, "fav_win_rate": 0.7603, "gap": 0.0162, "brier": 0.18156, "error_share": 0.1604}, {"period": "test 2022-2026", "bin": "80–90 %", "lo": 0.8, "hi": 0.9, "n": 830, "share": 0.0735, "mean_p_fav": 0.8409, "fav_win_rate": 0.8892, "gap": 0.0482, "brier": 0.10138, "error_share": 0.0349}, {"period": "test 2022-2026", "bin": "90+ %", "lo": 0.9, "hi": 1.0, "n": 152, "share": 0.0135, "mean_p_fav": 0.9246, "fav_win_rate": 0.9408, "gap": 0.0162, "brier": 0.05554, "error_share": 0.0035}, {"period": "validación 2018-2021", "bin": "50–55 %", "lo": 0.5, "hi": 0.55, "n": 1918, "share": 0.2271, "mean_p_fav": 0.525, "fav_win_rate": 0.5224, "gap": -0.0026, "brier": 0.24928, "error_share": 0.2645}, {"period": "validación 2018-2021", "bin": "55–60 %", "lo": 0.55, "hi": 0.6, "n": 1715, "share": 0.2031, "mean_p_fav": 0.5748, "fav_win_rate": 0.5866, "gap": 0.0118, "brier": 0.24254, "error_share": 0.2301}, {"period": "validación 2018-2021", "bin": "60–70 %", "lo": 0.6, "hi": 0.7, "n": 2577, "share": 0.3052, "mean_p_fav": 0.6457, "fav_win_rate": 0.6616, "gap": 0.0159, "brier": 0.22374, "error_share": 0.319}, {"period": "validación 2018-2021", "bin": "70–80 %", "lo": 0.7, "hi": 0.8, "n": 1501, "share": 0.1777, "mean_p_fav": 0.744, "fav_win_rate": 0.7588, "gap": 0.0148, "brier": 0.18224, "error_share": 0.1513}, {"period": "validación 2018-2021", "bin": "80–90 %", "lo": 0.8, "hi": 0.9, "n": 608, "share": 0.072, "mean_p_fav": 0.8407, "fav_win_rate": 0.8947, "gap": 0.0541, "brier": 0.09568, "error_share": 0.0322}, {"period": "validación 2018-2021", "bin": "90+ %", "lo": 0.9, "hi": 1.0, "n": 126, "share": 0.0149, "mean_p_fav": 0.9213, "fav_win_rate": 0.9603, "gap": 0.039, "brier": 0.0396, "error_share": 0.0028}];
const EE_MISSES=[{"period": "test 2022-2026", "p_winner": 0.044, "tourney_start": "2026-05-25", "tourney": "Roland Garros", "surface": "Clay", "level": "G", "round": "R64", "winner": "Juan Manuel Cerundolo", "loser": "Jannik Sinner", "score": "3-6 2-6 7-5 6-1 6-1"}, {"period": "test 2022-2026", "p_winner": 0.052, "tourney_start": "2024-03-04", "tourney": "Indian Wells Masters", "surface": "Hard", "level": "M", "round": "R32", "winner": "Luca Nardi", "loser": "Novak Djokovic", "score": "6-4 3-6 6-3"}, {"period": "test 2022-2026", "p_winner": 0.0814, "tourney_start": "2025-10-01", "tourney": "Shanghai Masters", "surface": "Hard", "level": "M", "round": "R32", "winner": "Tallon Griekspoor", "loser": "Jannik Sinner", "score": "6-7(3) 7-5 3-2 RET"}, {"period": "test 2022-2026", "p_winner": 0.0869, "tourney_start": "2026-02-23", "tourney": "Acapulco", "surface": "Hard", "level": "A", "round": "R32", "winner": "Patrick Kypson", "loser": "Alex De Minaur", "score": "6-1 6-7(4) 7-6(4)"}, {"period": "test 2022-2026", "p_winner": 0.0871, "tourney_start": "2023-10-16", "tourney": "Tokyo", "surface": "Hard", "level": "A", "round": "R16", "winner": "Shintaro Mochizuki", "loser": "Taylor Fritz", "score": "0-6 6-4 7-6(2)"}, {"period": "test 2022-2026", "p_winner": 0.0914, "tourney_start": "2025-02-17", "tourney": "Rio de Janeiro", "surface": "Clay", "level": "A", "round": "QF", "winner": "Francisco Comesana", "loser": "Alexander Zverev", "score": "4-6 6-3 6-4"}, {"period": "test 2022-2026", "p_winner": 0.0914, "tourney_start": "2022-02-21", "tourney": "Dubai", "surface": "Hard", "level": "A", "round": "QF", "winner": "Jiri Vesely", "loser": "Novak Djokovic", "score": "6-4 7-6(4)"}, {"period": "test 2022-2026", "p_winner": 0.0979, "tourney_start": "2024-08-26", "tourney": "Us Open", "surface": "Hard", "level": "G", "round": "R64", "winner": "Botic Van De Zandschulp", "loser": "Carlos Alcaraz", "score": "6-1 7-5 6-4"}, {"period": "test 2022-2026", "p_winner": 0.0992, "tourney_start": "2025-10-27", "tourney": "Paris Masters", "surface": "Hard", "level": "M", "round": "R32", "winner": "Cameron Norrie", "loser": "Carlos Alcaraz", "score": "4-6 6-3 6-4"}, {"period": "test 2022-2026", "p_winner": 0.1026, "tourney_start": "2023-05-29", "tourney": "Roland Garros", "surface": "Clay", "level": "G", "round": "R128", "winner": "Thiago Seyboth Wild", "loser": "Daniil Medvedev", "score": "7-6(5) 6-7(6) 2-6 6-3 6-4"}, {"period": "validación 2018-2021", "p_winner": 0.0598, "tourney_start": "2018-03-19", "tourney": "Miami Masters", "surface": "Hard", "level": "M", "round": "R64", "winner": "Thanasi Kokkinakis", "loser": "Roger Federer", "score": "3-6 6-3 7-6(4)"}, {"period": "validación 2018-2021", "p_winner": 0.0845, "tourney_start": "2021-03-08", "tourney": "Doha", "surface": "Hard", "level": "A", "round": "QF", "winner": "Nikoloz Basilashvili", "loser": "Roger Federer", "score": "3-6 6-1 7-5"}, {"period": "validación 2018-2021", "p_winner": 0.0865, "tourney_start": "2020-10-26", "tourney": "Vienna", "surface": "Hard", "level": "A", "round": "QF", "winner": "Lorenzo Sonego", "loser": "Novak Djokovic", "score": "6-2 6-1"}, {"period": "validación 2018-2021", "p_winner": 0.0883, "tourney_start": "2021-03-01", "tourney": "Rotterdam", "surface": "Hard", "level": "A", "round": "R32", "winner": "Dusan Lajovic", "loser": "Daniil Medvedev", "score": "7-6(4) 6-4"}, {"period": "validación 2018-2021", "p_winner": 0.0924, "tourney_start": "2018-03-05", "tourney": "Indian Wells Masters", "surface": "Hard", "level": "M", "round": "R64", "winner": "Taro Daniel", "loser": "Novak Djokovic", "score": "7-6(3) 4-6 6-1"}, {"period": "validación 2018-2021", "p_winner": 0.1074, "tourney_start": "2019-04-15", "tourney": "Monte Carlo Masters", "surface": "Clay", "level": "M", "round": "SF", "winner": "Fabio Fognini", "loser": "Rafael Nadal", "score": "6-4 6-2"}, {"period": "validación 2018-2021", "p_winner": 0.1123, "tourney_start": "2019-08-12", "tourney": "Cincinnati Masters", "surface": "Hard", "level": "M", "round": "R16", "winner": "Andrey Rublev", "loser": "Roger Federer", "score": "6-3 6-4"}, {"period": "validación 2018-2021", "p_winner": 0.1127, "tourney_start": "2019-03-04", "tourney": "Indian Wells Masters", "surface": "Hard", "level": "M", "round": "R32", "winner": "Philipp Kohlschreiber", "loser": "Novak Djokovic", "score": "6-4 6-4"}, {"period": "validación 2018-2021", "p_winner": 0.1295, "tourney_start": "2019-08-26", "tourney": "US Open", "surface": "Hard", "level": "G", "round": "QF", "winner": "Grigor Dimitrov", "loser": "Roger Federer", "score": "3-6 6-4 3-6 6-4 6-2"}, {"period": "validación 2018-2021", "p_winner": 0.13, "tourney_start": "2020-09-14", "tourney": "Rome Masters", "surface": "Clay", "level": "M", "round": "QF", "winner": "Diego Schwartzman", "loser": "Rafael Nadal", "score": "6-2 7-5"}];
const EE_CONC={"test 2022-2026": {"top10": {"k": 10, "error_share": 0.0035}, "top50": {"k": 50, "error_share": 0.0159}, "top100": {"k": 100, "error_share": 0.0298}, "top1pct": {"k": 113, "error_share": 0.0332}, "top5pct": {"k": 564, "error_share": 0.1365}, "top10pct": {"k": 1129, "error_share": 0.2437}}, "validación 2018-2021": {"top10": {"k": 10, "error_share": 0.0045}, "top50": {"k": 50, "error_share": 0.0199}, "top100": {"k": 100, "error_share": 0.0375}, "top1pct": {"k": 84, "error_share": 0.032}, "top5pct": {"k": 422, "error_share": 0.1343}, "top10pct": {"k": 844, "error_share": 0.2393}}};
const EE_TOTALS={"test 2022-2026": {"n": 11287, "brier_grand": 0.21385, "accuracy": 0.6522, "ece_bins": 0.01535}, "validación 2018-2021": {"n": 8445, "brier_grand": 0.21402, "accuracy": 0.6533, "ece_bins": 0.01495}};
const EE_PERIODS=["test 2022-2026","validación 2018-2021"];
function analyzeEnsembleErrors(index=0){
  if(!Number.isInteger(index)||index<0||index>=EE_PERIODS.length)
    throw new Error("periodo fuera de la tabla");
  const period=EE_PERIODS[index];
  const rows=EE_ROWS.filter((r)=>r.period===period);
  const misses=EE_MISSES.filter((m)=>m.period===period);
  const worstGap=rows.reduce((a,r)=>
    Math.abs(r.gap)>Math.abs(a.gap)?r:a,rows[0]);
  return {index,period,rows,allRows:EE_ROWS,misses,
    concentration:EE_CONC[period],totals:EE_TOTALS[period],
    worstGap,strongBin:rows.find((r)=>r.bin==="80–90 %"),
    coinBin:rows[0],biggestMiss:misses[0]};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleErrors,EE_ROWS,EE_MISSES,
    EE_CONC,EE_TOTALS,EE_PERIODS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const labels=["test 2022–2026","validación 2018–2021"];
  function render(){
    const idx=Number($("ee-period").value);
    const a=analyzeEnsembleErrors(idx);
    $("val-ee-period").textContent=labels[idx];
    const s=a.strongBin,c=a.coinBin,m=a.biggestMiss;
    $("out-ee-strong").textContent="favorito 80–90 %: predice "
      +fmt(100*s.mean_p_fav)+" % y gana "+fmt(100*s.fav_win_rate)
      +" % (brecha +"+fmt(100*s.gap)+" pp, n="
      +s.n.toLocaleString("es-MX")+")";
    $("out-ee-coin").textContent="moneda 50–55 %: predice "
      +fmt(100*c.mean_p_fav)+" % y gana "+fmt(100*c.fav_win_rate)
      +" % (n="+c.n.toLocaleString("es-MX")+"); ECE por tramos "
      +fmt(100*a.totals.ece_bins,2)+" pp";
    $("out-ee-conc").textContent="peor 1 % de partidos: "
      +fmt(100*a.concentration.top1pct.error_share)
      +" % de la suma de Brier; peor 10 %: "
      +fmt(100*a.concentration.top10pct.error_share)+" %";
    $("out-ee-ladder").textContent=a.rows.map((r)=>
      r.bin+" n="+r.n.toLocaleString("es-MX")+": brecha "
      +(r.gap>=0?"+":"−")+fmt(100*Math.abs(r.gap))+" pp")
      .join(" · ")+" · mayor fallo: p="
      +fmt(100*m.p_winner)+" % a "+m.winner+" contra "
      +m.loser+" ("+m.tourney+", inicio "+m.tourney_start+")";
  }
  $("ee-period").addEventListener("input",render);
  render();
}
