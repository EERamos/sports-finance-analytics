"use strict";
/* Valor del play-in (ola 28). ILUSTRATIVO etiquetado:
   ratings y valores supuestos, DP exacto.
   Idéntico a crossover/playin_value.py. */
const PI_RATINGS={6:1620,7:1580,8:1550,9:1520,10:1490,11:1460};
const PI_VALUES={6:30,7:22,8:18,0:2};
function piWin(a,b){return 1/(1+Math.pow(10,-(a-b)/400));}
function piOutcomes(seed,ratings){
  if(seed===6) return {6:1,7:0,8:0,0:0};
  if(seed===11) return {6:0,7:0,8:0,0:1};
  if(seed===7||seed===8){
    const other=seed===7?8:7;
    const pFirst=piWin(ratings[seed],ratings[other]);
    const p9=piWin(ratings[9],ratings[10]);
    const pSecond=p9*piWin(ratings[seed],ratings[9])
      +(1-p9)*piWin(ratings[seed],ratings[10]);
    return {6:0,7:pFirst,8:(1-pFirst)*pSecond,
      0:(1-pFirst)*(1-pSecond)};}
  const other=seed===9?10:9;
  const pFirst=piWin(ratings[seed],ratings[other]);
  const p7=piWin(ratings[7],ratings[8]);
  const pSecond=p7*piWin(ratings[seed],ratings[8])
    +(1-p7)*piWin(ratings[seed],ratings[7]);
  return {6:0,7:0,8:pFirst*pSecond,0:1-pFirst*pSecond};}
function analyzePlayinValue(gapScale=1){
  if(gapScale<0) throw new Error("escala no negativa");
  const base=PI_RATINGS[8],ratings={};
  for(const s of [6,7,8,9,10,11])
    ratings[s]=base+(PI_RATINGS[s]-base)*gapScale;
  const rows=[6,7,8,9,10,11].map((seed)=>{
    const probs=piOutcomes(seed,ratings);
    const ev=Object.entries(probs).reduce(
      (s,[d,p])=>s+PI_VALUES[d]*p,0);
    const evNoPlayin=(seed===6||seed===7||seed===8)
      ?PI_VALUES[seed]:PI_VALUES[0];
    return {seed,rating:ratings[seed],probs,
      pQualify:probs[6]+probs[7]+probs[8],ev,evNoPlayin,
      delta:ev-evNoPlayin};});
  const cliffs=[[6,7],[7,8],[8,9],[9,10],[10,11]].map(
    ([u,l])=>({from:u,to:l,
      cliff:rows[u-6].ev-rows[l-6].ev,
      cliffNoPlayin:rows[u-6].evNoPlayin
        -rows[l-6].evNoPlayin}));
  return {gapScale,ratings,rows,cliffs,
    totalEvPlayin:rows.slice(1,5).reduce((s,r)=>s+r.ev,0),
    totalEvNoPlayin:rows.slice(1,5).reduce(
      (s,r)=>s+r.evNoPlayin,0)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePlayinValue,PI_RATINGS,PI_VALUES};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const scale=Number($("pi-gap").value)/100;
    $("val-pi-gap").textContent="brechas Elo supuestas ×"
      +fmt(scale,2);
    const a=analyzePlayinValue(scale);
    $("out-pi-main").textContent=a.rows.slice(1,5).map((r)=>
      "siembra "+r.seed+" clasifica "+fmt(100*r.pQualify)
      +" %, EV $"+fmt(r.ev,2)+" M supuestos").join(" · ");
    $("out-pi-total").textContent="suma siembras 7–10: $"
      +fmt(a.totalEvPlayin,2)+" M con play-in contra $"
      +fmt(a.totalEvNoPlayin,2)+" M sin él: redistribuye, "
      +"no crea valor de siembra";
    $("out-pi-cliffs").textContent=a.cliffs.map((c)=>
      c.from+"→"+c.to+": $"+fmt(c.cliff,2)+" M (sin play-in $"
      +fmt(c.cliffNoPlayin,2)+" M)").join(" · ");
    $("out-pi-ladder").textContent=a.rows.map((r)=>
      "siembra "+r.seed+": EV $"+fmt(r.ev,2)+" M (Δ $"
      +fmt(r.delta,2)+" M)").join(" · ");
  }
  $("pi-gap").addEventListener("input",render);
  render();
}
