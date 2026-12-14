"use strict";
/* Descanso como precio (ola 13). Ancla REAL derivada: NFL temporada
   regular 2021-2025 (nflverse CC-BY 4.0 vía repo hermano, sede no
   neutral, descanso desde game_date, 1.256 partidos): el equipo con
   más descanso ganó 50,1 % (n=493); |diferencial|>=3 días, 54,3 %
   (n=293); pendiente +0,84 pp/día (EE 0,57, no significativa) =
   ~5,9 pts Elo/día. Descriptivo, no causal; cubos no monótonos.
   Conversor igual que localía (ola 12). Mismas fórmulas que
   crossover/rest_edge.py. */
const NFL_REST={gamesWithRest:1256,moreRestWinPct:0.501,moreRestN:493,
  bigDiffWinPct:0.5427,bigDiffN:293,slopePpPerDay:0.84,
  slopeSePp:0.57,eloPerDay:5.9};
function restWinProb(diff){return 1/(1+Math.pow(10,-diff/400));}
function analyzeRestEdge(restDiff=3,eloPerDay=6,baseDiff=0){
  const eloShift=restDiff*eloPerDay;
  const pBase=restWinProb(baseDiff);
  const pRest=restWinProb(baseDiff+eloShift);
  return {restDiff,eloPerDay,baseDiff,eloShift,pBase,pRest,
    deltaPp:100*(pRest-pBase),deltaBp:10000*(pRest-pBase),
    fairOddsBase:1/pBase,fairOddsRest:1/pRest};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRestEdge,NFL_REST};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=0)=>(x>0?"+":"")+fmt(x,d);
  const ids=["re-diff","re-elo","re-base"];
  function render(){
    const d=Number($("re-diff").value), e=Number($("re-elo").value),
      b=Number($("re-base").value);
    $("val-re-diff").textContent=signed(d)+" días";
    $("val-re-elo").textContent=fmt(e,0)+" pts Elo/día";
    $("val-re-base").textContent=signed(b)+" pts";
    const a=analyzeRestEdge(d,e,b);
    $("out-re-p").textContent=fmt(a.pRest*100)+" %";
    $("out-re-delta").textContent=signed(a.deltaPp,2)+" pp";
    $("out-re-bp").textContent=signed(a.deltaBp,0)+" pb";
    $("out-re-elo").textContent=signed(a.eloShift,0)+" pts Elo";
    $("out-re-odds").textContent=fmt(a.fairOddsBase,2)+" → "
      +fmt(a.fairOddsRest,2);
    $("out-re-base").textContent=fmt(a.pBase*100)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
