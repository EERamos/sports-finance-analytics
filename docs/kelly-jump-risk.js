"use strict";
/* Kelly con riesgo de salto (ola 32). SIMULACION etiquetada:
   mu, sigma, lambda y salto supuestos, sin activo real.
   Identico a crossover/kelly_jump_risk.py. */
const KJR_MU=0.08,KJR_SIGMA=0.20,KJR_JUMP=-0.30;
const KJR_LADDER=[0,0.05,0.10,0.20,0.30];
function kjrGrowth(f,lam){
  if(f<0||lam<0) throw new Error("supuestos");
  if(1+f*KJR_JUMP<=0) return -Infinity;
  return f*KJR_MU-0.5*f*f*KJR_SIGMA*KJR_SIGMA
    +lam*Math.log(1+f*KJR_JUMP);}
function kjrDerivative(f,lam){
  return KJR_MU-f*KJR_SIGMA*KJR_SIGMA
    +lam*KJR_JUMP/(1+f*KJR_JUMP);}
function kjrOptimalF(lam){
  if(lam<0) throw new Error("supuestos");
  if(KJR_MU+lam*KJR_JUMP<=0) return 0;
  let lo=0,hi=Math.min(KJR_MU/(KJR_SIGMA*KJR_SIGMA),
    0.999/Math.abs(KJR_JUMP));
  for(let i=0;i<200;i++){const mid=0.5*(lo+hi);
    if(kjrDerivative(mid,lam)>0) lo=mid; else hi=mid;}
  return 0.5*(lo+hi);}
function analyzeKellyJumpRisk(lam=0.10){
  const fStar=kjrOptimalF(lam),fNaive=kjrOptimalF(0);
  return {lam,mu:KJR_MU,sigma:KJR_SIGMA,jump:KJR_JUMP,
    fStar,fNaive,growthStar:kjrGrowth(fStar,lam),
    growthNaive:kjrGrowth(fNaive,lam),
    wealthAfterJumpStar:1+fStar*KJR_JUMP,
    wealthAfterJumpNaive:1+fNaive*KJR_JUMP,
    ruinF:1/Math.abs(KJR_JUMP),
    lambdaNoBet:KJR_MU/Math.abs(KJR_JUMP),
    ladder:KJR_LADDER.map((x)=>({lam:x,fStar:kjrOptimalF(x),
      growthStar:kjrGrowth(kjrOptimalF(x),x),
      growthNaive:kjrGrowth(fNaive,x)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyJumpRisk,kjrGrowth,
    kjrOptimalF,KJR_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=2)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const lam=Number($("kjr-lam").value)/100;
    $("val-kjr-lam").textContent="lambda supuesta "
      +fmt(lam)+" saltos/periodo (salto supuesto -30 %, "
      +"mu supuesto 8 %, sigma supuesta 20 %)";
    const a=analyzeKellyJumpRisk(lam);
    $("out-kjr-main").textContent="f* "+fmt(a.fStar)
      +"× contra ingenuo "+fmt(a.fNaive)
      +"×; tras el salto supuesto queda "
      +fmt(a.wealthAfterJumpStar*100,1)+" % contra "
      +fmt(a.wealthAfterJumpNaive*100,1)+" %";
    $("out-kjr-growth").textContent="crecimiento log supuesto "
      +signed(a.growthStar*100)+" %/periodo contra "
      +signed(a.growthNaive*100)+" % del ingenuo";
    $("out-kjr-tail").textContent="con lambda supuesta "
      +"0,2667 o mas, f* = 0: no apostar tambien es Kelly; "
      +"ruina en un salto desde f = "+fmt(a.ruinF)+"×";
    $("out-kjr-ladder").textContent=a.ladder.map((r)=>
      "λ "+fmt(r.lam)+": f* "+fmt(r.fStar)+"×, g "
      +signed(r.growthStar*100)+" % contra ingenuo "
      +signed(r.growthNaive*100)+" %").join(" · ");
  }
  $("kjr-lam").addEventListener("input",render);
  render();
}
