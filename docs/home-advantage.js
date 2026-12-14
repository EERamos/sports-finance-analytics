"use strict";
/* Ventaja de localía como precio (ola 12). Ancla REAL derivada:
   NFL temporada regular 2021-2025 (nflverse CC-BY 4.0 vía repo
   hermano, sede no neutral): local 717-612-4 en 1.333 partidos,
   53,9 % = 27,4 puntos Elo entre iguales, margen +2,06.
   Equivalencia descriptiva, no causal. El conversor suma h puntos
   Elo (supuesto del lector) y lee probabilidad, pb y cuota justa.
   Mismas fórmulas que crossover/home_advantage.py. */
const NFL_HOME={games:1333,homeWins:717,awayWins:612,ties:4,
  neutralExcluded:26,pHome:0.5394,eloEquivalent:27.4,
  meanMargin:2.06,sePp:1.37};
function homeWinProb(diff){return 1/(1+Math.pow(10,-diff/400));}
function analyzeHomeAdvantage(homeElo=27,baseDiff=0){
  const pNeutral=homeWinProb(baseDiff);
  const pHome=homeWinProb(baseDiff+homeElo);
  return {homeElo,baseDiff,pNeutral,pHome,
    deltaPp:100*(pHome-pNeutral),deltaBp:10000*(pHome-pNeutral),
    fairOddsNeutral:1/pNeutral,fairOddsHome:1/pHome,
    oddsShorteningPct:100*((1/pHome)/(1/pNeutral)-1)};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeHomeAdvantage,NFL_HOME};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["ha-elo","ha-diff"];
  function render(){
    const h=Number($("ha-elo").value), d=Number($("ha-diff").value);
    $("val-ha-elo").textContent=fmt(h,0)+" pts Elo";
    $("val-ha-diff").textContent=(d>0?"+":"")+fmt(d,0)+" pts";
    const a=analyzeHomeAdvantage(h,d);
    $("out-ha-p").textContent=fmt(a.pHome*100)+" %";
    $("out-ha-delta").textContent="+"+fmt(a.deltaPp,2)+" pp";
    $("out-ha-bp").textContent="+"+fmt(a.deltaBp,0)+" pb";
    $("out-ha-odds").textContent=fmt(a.fairOddsNeutral,2)+" → "
      +fmt(a.fairOddsHome,2);
    $("out-ha-short").textContent=fmt(a.oddsShorteningPct)+" %";
    $("out-ha-neutral").textContent=fmt(a.pNeutral*100)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
