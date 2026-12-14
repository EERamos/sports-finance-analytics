"use strict";
/* Kelly con apuestas correlacionadas (ola 13). Simulador ilustrativo
   etiquetado: dos apuestas simétricas inventadas, cuota 2,00, p
   supuesta conocida y correlación rho del lector. Óptimo conjunto
   por sección áurea, idéntico a crossover/kelly_correlated.py.
   p=55 %, rho=0,5: óptimo 6,6 % c/u vs 10,0 % ingenuo; rho=1 el
   crecimiento ingenuo es negativo. Educación, no consejo. */
function jointProbs(p,rho){
  const cov=rho*p*(1-p);
  return [p*p+cov,2*(p*(1-p)-cov),(1-p)*(1-p)+cov];
}
function kellyGrowth(f,p,rho){
  const j=jointProbs(p,rho);
  return j[0]*Math.log(1+2*f)+j[2]*Math.log(1-2*f);
}
function analyzeKellyCorrelated(p=0.55,rho=0.5){
  let lo=0,hi=0.49;
  const invPhi=(Math.sqrt(5)-1)/2;
  for(let i=0;i<200;i++){
    const c=hi-invPhi*(hi-lo), d=lo+invPhi*(hi-lo);
    if(kellyGrowth(c,p,rho)<kellyGrowth(d,p,rho)) lo=c; else hi=d;
  }
  const fEach=(lo+hi)/2;
  const fNaive=Math.max(0,2*p-1);
  const j=jointProbs(p,rho);
  return {p,rho,pBoth:j[0],pSplit:j[1],pNone:j[2],fEach,
    fTotal:2*fEach,fNaiveEach:fNaive,fNaiveTotal:2*fNaive,
    growthOptimal:kellyGrowth(fEach,p,rho),
    growthNaive:kellyGrowth(fNaive,p,rho),
    shrinkPct:fNaive?100*(1-fEach/fNaive):0};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyCorrelated,jointProbs};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["kc-p","kc-rho"];
  function render(){
    const p=Number($("kc-p").value)/100,
      rho=Number($("kc-rho").value)/100;
    $("val-kc-p").textContent=fmt(p*100,0)+" %";
    $("val-kc-rho").textContent=fmt(rho,2);
    const a=analyzeKellyCorrelated(p,rho);
    $("out-kc-f").textContent=fmt(a.fEach*100)+" % c/u";
    $("out-kc-total").textContent=fmt(a.fTotal*100)+" %";
    $("out-kc-naive").textContent=fmt(a.fNaiveEach*100)+" % c/u ("
      +fmt(a.fNaiveTotal*100)+" % total)";
    $("out-kc-shrink").textContent=fmt(a.shrinkPct,0)+" % menos";
    $("out-kc-growth").textContent=fmt(a.growthOptimal,4)+" vs "
      +fmt(a.growthNaive,4);
    $("out-kc-joint").textContent=fmt(a.pBoth*100)+" % / "
      +fmt(a.pNone*100)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
