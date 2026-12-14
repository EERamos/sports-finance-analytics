"use strict";
/* Mercado de predicción LMSR (ola 12), SIMULADOR ILUSTRATIVO:
   ningún mercado ni precio real. Precios softmax que suman 1 (sin
   overround); el creador subsidia la liquidez con pérdida máxima
   acotada b*ln(n). Comprar q acciones desde el arranque uniforme
   cuesta b*ln((exp(q/b)+n-1)/n). Mismas fórmulas que
   crossover/lmsr.py. */
function analyzeLmsr(nOutcomes=2,liquidity=100,shares=50){
  const b=liquidity,n=nOutcomes,q=shares;
  const cost=b*Math.log((Math.exp(q/b)+n-1)/n);
  const marginalAfter=Math.exp(q/b)/(Math.exp(q/b)+n-1);
  return {nOutcomes:n,liquidityB:b,shares:q,priceBefore:1/n,
    cost,avgPrice:cost/q,marginalAfter,
    impactPp:100*(marginalAfter-1/n),
    avgVsInitialPp:100*(cost/q-1/n),
    maxMakerLoss:b*Math.log(n),pricesSum:1};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLmsr};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["lm-n","lm-b","lm-q"];
  function render(){
    const n=Number($("lm-n").value), b=Number($("lm-b").value),
      q=Number($("lm-q").value);
    $("val-lm-n").textContent=fmt(n,0);
    $("val-lm-b").textContent=fmt(b,0);
    $("val-lm-q").textContent=fmt(q,0)+" acciones";
    const a=analyzeLmsr(n,b,q);
    $("out-lm-cost").textContent="$"+fmt(a.cost,2);
    $("out-lm-avg").textContent=fmt(a.avgPrice*100)+" %";
    $("out-lm-marginal").textContent=fmt(a.marginalAfter*100)+" %";
    $("out-lm-impact").textContent="+"+fmt(a.impactPp)+" pp";
    $("out-lm-maxloss").textContent="$"+fmt(a.maxMakerLoss,2);
    $("out-lm-before").textContent=fmt(a.priceBefore*100)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
