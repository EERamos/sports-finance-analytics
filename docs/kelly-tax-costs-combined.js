"use strict";
/* Kelly impuestos + costos combinados (ola 37).
   SIMULACION etiquetada: impuesto anual supuesto con
   compensacion, comision y costo fijo supuestos.
   Identico a crossover/kelly_tax_costs_combined.py. */
const KTCC_P=0.55,KTCC_ODDS=2,KTCC_N=200,KTCC_FEE=0.005,
  KTCC_FIXED=2,KTCC_BANKROLL=10000;
const KTCC_PROBS=(()=>{const probs=[Math.pow(1-KTCC_P,KTCC_N)];
  for(let k=1;k<=KTCC_N;k++)probs.push(probs[k-1]
    *(KTCC_N-k+1)/k*KTCC_P/(1-KTCC_P));return probs;})();
function ktccLog(f,tau,fee,fixed){
  const c=fixed/KTCC_BANKROLL;
  const win=1+f*((KTCC_ODDS-1)-fee)-c;
  const loss=1-f*(1+fee)-c;
  if(win<=0||loss<=0)return -Infinity;
  let total=0;
  for(let k=0;k<=KTCC_N;k++){
    const m=Math.pow(win,k)*Math.pow(loss,KTCC_N-k);
    total+=KTCC_PROBS[k]*Math.log(m-tau*Math.max(m-1,0));}
  return total/KTCC_N;}
function ktccOptimal(tau,fee,fixed){
  let bestG=0,bestF=0;
  for(let i=0;i<=600;i++){const f=i*0.00025;
    const g=ktccLog(f,tau,fee,fixed);
    if(g>bestG){bestG=g;bestF=f;}}
  return {fStar:bestF,growth:bestG};}
function analyzeKellyTaxCostsCombined(tau=0.20){
  if(!(tau>=0&&tau<1))throw new Error("tau supuesto en [0,1)");
  const none=ktccOptimal(0,0,0);
  const taxOnly=ktccOptimal(tau,0,0);
  const costsOnly=ktccOptimal(0,KTCC_FEE,KTCC_FIXED);
  const both=ktccOptimal(tau,KTCC_FEE,KTCC_FIXED);
  const a=(KTCC_ODDS-1)*(1-tau)-KTCC_FEE;
  const evPerBet=KTCC_P*a-(1-KTCC_P)*(1+KTCC_FEE);
  return {tau,none,taxOnly,costsOnly,both,
    lossTax:none.growth-taxOnly.growth,
    lossCosts:none.growth-costsOnly.growth,
    lossBoth:none.growth-both.growth,
    interaction:(none.growth-both.growth)
      -(none.growth-taxOnly.growth)
      -(none.growth-costsOnly.growth),
    evPerBetWithholding:evPerBet,
    fPerBetWithholding:a>0
      ?Math.max(0,evPerBet/(a*(1+KTCC_FEE))):0,
    ladder:[0,0.10,0.20,0.30,0.40].map((t)=>{
      const r=ktccOptimal(t,KTCC_FEE,KTCC_FIXED);
      return {tau:t,fStar:r.fStar,growth:r.growth};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyTaxCostsCombined};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const tau=Number($("ktcc-tau").value)/100;
    const a=analyzeKellyTaxCostsCombined(tau);
    $("val-ktcc-tau").textContent="tau supuesto "
      +fmt(tau*100,0)+" % anual supuesto (p supuesta 55 %, "
      +"200 apuestas supuestas)";
    $("out-ktcc-main").textContent="sin drag supuesto: f* "
      +"supuesta "+fmt(a.none.fStar*100,1)+" %, g supuesto "
      +fmt(a.none.growth*100,3)+" %/apuesta; impuesto anual "
      +"supuesto solo: f* supuesta "
      +fmt(a.taxOnly.fStar*100,1)+" %, g supuesto "
      +fmt(a.taxOnly.growth*100,3)+" %";
    $("out-ktcc-both").textContent="costos supuestos solos: "
      +"f* supuesta "+fmt(a.costsOnly.fStar*100,1)
      +" %, g supuesto "+fmt(a.costsOnly.growth*100,3)
      +" %; combinados supuestos: f* supuesta "
      +fmt(a.both.fStar*100,1)+" %, g supuesto "
      +fmt(a.both.growth*100,3)+" %/apuesta";
    $("out-ktcc-interaction").textContent="perdida "
      +"combinada supuesta "+fmt(a.lossBoth*100,3)
      +" pp contra suma supuesta "
      +fmt((a.lossTax+a.lossCosts)*100,3)
      +" pp (interaccion supuesta "
      +fmt(a.interaction*100,3)
      +" pp); retenido por apuesta supuesto: EV neto "
      +"supuesto "+fmt(a.evPerBetWithholding*100,1)
      +" %, f* supuesta "+fmt(a.fPerBetWithholding*100,1)+" %";
    $("out-ktcc-ladder").textContent=a.ladder.map((r)=>
      "tau supuesto "+fmt(r.tau*100,0)+" %: f* supuesta "
      +fmt(r.fStar*100,1)+" %, g supuesto "
      +fmt(r.growth*100,3)+" %").join(" · ");
  }
  $("ktcc-tau").addEventListener("input",render);
  render();
}
