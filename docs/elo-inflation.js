"use strict";
/* Inflación/deflación Elo (ola 11), mecánica etiquetada: el partido
   con igual K es suma cero; la media se mueve por recambio (entrada
   1.500 vs salida media+offset), K asimétrico con novatos
   infravalorados y regresión entre temporadas. No mide ningún pool
   real (el hermano publica solo top-60). Mismas fórmulas que
   crossover/elo_inflation.py. */
function analyzeEloInflation(turnover=0.10,leaverOffset=350,entrant=1500,
    mean0=1500,years=10,kNew=64,kVet=32,ratedP=0.50,trueP=0.60,
    shrink=0.75,top=2200,bottom=1300){
  let mean=mean0;
  for(let t=0;t<years;t++) mean+=turnover*(entrant-mean-leaverOffset);
  return {driftFirstYear:turnover*(entrant-mean0-leaverOffset),
    meanAfter:mean,meanChange:mean-mean0,
    equilibriumMean:entrant-leaverOffset,
    injectionPerMatch:(kNew-kVet)*(trueP-ratedP),
    neutralEntrant:mean0+leaverOffset,
    topShrunk:1500+shrink*(top-1500),
    bottomShrunk:1500+shrink*(bottom-1500),
    spreadBefore:top-bottom,spreadAfter:shrink*(top-bottom)};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEloInflation};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["ei-turnover","ei-offset","ei-years","ei-gap"];
  function render(){
    const turnover=Number($("ei-turnover").value)/100;
    const offset=Number($("ei-offset").value);
    const years=Number($("ei-years").value);
    const gap=Number($("ei-gap").value)/100;
    $("val-ei-turnover").textContent=fmt(turnover*100,0)+" %/año";
    $("val-ei-offset").textContent=(offset>=0?"+":"")+fmt(offset)+" pts";
    $("val-ei-years").textContent=years+" años";
    $("val-ei-gap").textContent=fmt(gap*100,0)+" pp";
    const a=analyzeEloInflation(turnover,offset,1500,1500,years,64,32,
      0.50,0.50+gap,0.75,2200,1300);
    $("out-ei-drift").textContent=(a.driftFirstYear>=0?"+":"")
      +fmt(a.driftFirstYear)+" pts/año";
    $("out-ei-mean").textContent=fmt(a.meanAfter);
    $("out-ei-change").textContent=(a.meanChange>=0?"+":"")
      +fmt(a.meanChange)+" pts";
    $("out-ei-injection").textContent=fmt(a.injectionPerMatch,1)
      +" pts/partido";
    $("out-ei-neutral").textContent=fmt(a.neutralEntrant);
    $("out-ei-shrink").textContent=fmt(a.topShrunk)+" / "
      +fmt(a.bottomShrunk);
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
