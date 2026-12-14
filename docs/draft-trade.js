"use strict";
/* Tabla de canje del draft (ola 14). Curva REAL ola 3: nflverse
   draft_picks (PFR vía nflverse, CC-BY 4.0), 1980-2015, w_av ≈
   77,2212-13,2226·ln(pick); tabla normalizada pick 1=1.000.
   Canjes HIPOTÉTICOS etiquetados. Mismas fórmulas que
   crossover/draft_trade.py. */
const DRAFT_TRADE_FIT={a:77.2212,b:-13.2226};
const PRO_BOWL=[[1,1,0.6944],[2,5,0.5694],[6,10,0.4722],
  [11,20,0.3833],[21,32,0.2940],[33,64,0.1927],[65,100,0.1119],
  [101,150,0.0611],[151,200,0.0456],[201,256,0.0303]];
function pickValue(pick){
  return Math.max(0,DRAFT_TRADE_FIT.a+DRAFT_TRADE_FIT.b*Math.log(pick));}
function chartPoints(pick){return 1000*pickValue(pick)/pickValue(1);}
function pProBowl(pick){
  for(const [lo,hi,p] of PRO_BOWL)if(pick>=lo&&pick<=hi)return p;
  return 0;
}
function analyzeDraftTrade(give=10,receiveA=20,receiveB=40){
  const received=[receiveA,receiveB].filter((p)=>p>0);
  const giveValue=pickValue(give);
  const receiveValue=received.reduce((s,p)=>s+pickValue(p),0);
  const giveStars=pProBowl(give);
  const receiveStars=received.reduce((s,p)=>s+pProBowl(p),0);
  return {give,received,giveValue,receiveValue,
    surplus:receiveValue-giveValue,
    surplusPct:100*(receiveValue/giveValue-1),
    givePoints:chartPoints(give),
    receivePoints:received.reduce((s,p)=>s+chartPoints(p),0),
    giveStars,receiveStars,starSurplus:receiveStars-giveStars};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDraftTrade,pickValue,chartPoints};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=1)=>(x>0?"+":"")+fmt(x,d);
  const ids=["dt-give","dt-a","dt-b"];
  function render(){
    const g=Number($("dt-give").value), a=Number($("dt-a").value),
      b=Number($("dt-b").value);
    $("val-dt-give").textContent="pick "+g;
    $("val-dt-a").textContent="pick "+a;
    $("val-dt-b").textContent=b?"pick "+b:"ninguno";
    const r=analyzeDraftTrade(g,a,b);
    $("out-dt-surplus").textContent=signed(r.surplus)+" w_av ("
      +signed(r.surplusPct,0)+" %)";
    $("out-dt-values").textContent=fmt(r.giveValue)+" → "
      +fmt(r.receiveValue)+" w_av";
    $("out-dt-points").textContent=fmt(r.givePoints,0)+" → "
      +fmt(r.receivePoints,0)+" pts";
    $("out-dt-stars").textContent=fmt(r.giveStars,2)+" → "
      +fmt(r.receiveStars,2)+" estrellas esp.";
    $("out-dt-star-surplus").textContent=signed(r.starSurplus,2);
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
