"use strict";
/* Viaje/husos/descanso apilados (ola 14). Anclas reales: localía
   27,4 pts Elo (ola 12) y descanso 5,9 pts/día no significativo
   (ola 13), NFL 2021-2025 nflverse CC-BY 4.0. La caché no trae
   coordenadas ni husos del estadio y no hay fuente de coordenadas
   con licencia verificada: el precio por huso (defecto 4 pts/h) es
   SUPUESTO del lector, no medido. Mismas fórmulas que
   crossover/travel_edge.py. */
function travelWinProb(diff){return 1/(1+Math.pow(10,-diff/400));}
function analyzeTravelEdge(baseDiff=0,home=0,restDiff=-3,tzHours=3,eloPerTz=4){
  const homeShift=home?27.4:0, restShift=restDiff*5.9,
    travelShift=-tzHours*eloPerTz;
  const shift=homeShift+restShift+travelShift;
  const pBase=travelWinProb(baseDiff), p=travelWinProb(baseDiff+shift);
  return {baseDiff,home,restDiff,tzHours,eloPerTz,homeShift,restShift,
    travelShift,shift,pBase,p,deltaPp:100*(p-pBase),
    deltaBp:10000*(p-pBase),fairOddsBase:1/pBase,fairOdds:1/p};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTravelEdge};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=0)=>(x>0?"+":"")+fmt(x,d);
  const ids=["tv-base","tv-home","tv-rest","tv-tz","tv-price"];
  function render(){
    const b=Number($("tv-base").value), h=Number($("tv-home").value),
      r=Number($("tv-rest").value), z=Number($("tv-tz").value),
      e=Number($("tv-price").value);
    $("val-tv-base").textContent=signed(b)+" pts";
    $("val-tv-home").textContent=h?"local":"visitante";
    $("val-tv-rest").textContent=signed(r)+" días";
    $("val-tv-tz").textContent=fmt(z,0)+" husos";
    $("val-tv-price").textContent=fmt(e,0)+" pts Elo/huso (supuesto)";
    const a=analyzeTravelEdge(b,h,r,z,e);
    $("out-tv-p").textContent=fmt(a.p*100)+" %";
    $("out-tv-shift").textContent=signed(a.shift,1)+" pts Elo";
    $("out-tv-delta").textContent=signed(a.deltaBp,0)+" pb";
    $("out-tv-parts").textContent="localía "+signed(a.homeShift,1)
      +" · descanso "+signed(a.restShift,1)
      +" · viaje "+signed(a.travelShift,1);
    $("out-tv-odds").textContent=fmt(a.fairOddsBase,2)+" → "
      +fmt(a.fairOdds,2);
    $("out-tv-base").textContent=fmt(a.pBase*100)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
