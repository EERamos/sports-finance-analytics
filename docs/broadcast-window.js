"use strict";
/* Valor de programar ventanas de TV (ola 27). ILUSTRATIVO
   etiquetado: calidades, ventanas y valor supuestos.
   Idéntico a crossover/broadcast_window.py. */
const BW_QUALITIES=Array.from({length:16},
  (_,i)=>Math.round((1.6-0.07*i)*100)/100);
const BW_LADDER=[1,1.2,1.5,1.8,2.1];
function bwAssign(qualities,windows){
  const rows=[];let idx=0,total=0;
  for(const [name,capacity,multiplier] of windows){
    const chunk=qualities.slice(idx,idx+capacity);
    idx+=capacity;
    const quality=chunk.reduce((s,x)=>s+x,0);
    const indexPoints=quality*multiplier;
    total+=indexPoints;
    rows.push({window:name,capacity,multiplier,quality,
      indexPoints});}
  return {rows,total};}
function analyzeBroadcastWindow(primeMultiplier=1.5,
    unitValue=10){
  if(primeMultiplier<=0||unitValue<=0)
    throw new Error("supuestos positivos");
  const windows=[["prime",4,primeMultiplier],
    ["fin de semana",6,1],["tarde",6,0.6]];
  const {rows,total:assortative}=bwAssign(BW_QUALITIES,windows);
  const reverse=bwAssign([...BW_QUALITIES].reverse(),
    windows).total;
  const meanMult=windows.reduce((s,[,c,m])=>s+c*m,0)
    /BW_QUALITIES.length;
  const qualitySum=BW_QUALITIES.reduce((s,x)=>s+x,0);
  const randomExpected=qualitySum*meanMult;
  return {primeMultiplier,unitValue,qualities:BW_QUALITIES,
    windows:rows,assortative,randomExpected,reverse,
    gainVsRandom:assortative-randomExpected,
    gainPctVsRandom:assortative/randomExpected-1,
    fullRange:assortative-reverse,
    valueAssortative:assortative*unitValue,
    valueRandom:randomExpected*unitValue,
    valueReverse:reverse*unitValue,
    valueGain:(assortative-randomExpected)*unitValue,
    ladder:BW_LADDER.map((mult)=>{
      const w=[["prime",4,mult],["fin de semana",6,1],
        ["tarde",6,0.6]];
      const total=bwAssign(BW_QUALITIES,w).total;
      const rnd=qualitySum*w.reduce((s,[,c,m])=>s+c*m,0)/16;
      return {primeMultiplier:mult,assortative:total,
        randomExpected:rnd,gainVsRandom:total-rnd};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeBroadcastWindow,BW_QUALITIES,
    BW_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const prime=Number($("bw-prime").value)/100;
    $("val-bw-prime").textContent=fmt(prime,2)+"× supuesto";
    const a=analyzeBroadcastWindow(prime);
    $("out-bw-main").textContent="asortativo "
      +fmt(a.assortative,2)+" puntos ($"
      +fmt(a.valueAssortative)+" M supuestos) contra azar "
      +fmt(a.randomExpected,2)+" ($"+fmt(a.valueRandom)
      +" M) y al revés "+fmt(a.reverse,2)+" ($"
      +fmt(a.valueReverse)+" M)";
    $("out-bw-gain").textContent="programar bien vale +$"
      +fmt(a.valueGain)+" M supuestos (+"
      +fmt(100*a.gainPctVsRandom)
      +" %) sobre el azar; rango completo $"
      +fmt(a.fullRange*a.unitValue)+" M";
    $("out-bw-windows").textContent=a.windows.map((w)=>
      w.window+" ("+w.capacity+" partidos, "
      +fmt(w.multiplier,2)+"×): calidad "+fmt(w.quality,2)
      +" → "+fmt(w.indexPoints,2)+" puntos").join(" · ");
    $("out-bw-ladder").textContent=a.ladder.map((r)=>
      "prime "+fmt(r.primeMultiplier,2)+"×: ganancia "
      +fmt(r.gainVsRandom,2)+" puntos").join(" · ");
  }
  $("bw-prime").addEventListener("input",render);
  render();
}
