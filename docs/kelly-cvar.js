"use strict";
/* Kelly con restriccion CVaR (ola 34). SIMULACION
   etiquetada: mu, sigma y limite supuestos, un periodo
   normal supuesto. Identico a crossover/kelly_cvar.py. */
const KC_MU=0.08,KC_SIGMA=0.20,KC_ALPHA=0.95;
const KC_Z95=1.6448536269514722;
function kcPhi(z){return Math.exp(-z*z/2)/Math.sqrt(2*Math.PI);}
function kcCdf(x){
  const t=1/(1+0.2316419*Math.abs(x));
  const d=Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);
  const p=d*t*(0.319381530+t*(-0.356563782
    +t*(1.781477937+t*(-1.821255978+t*1.330274429))));
  return x>=0?1-p:p;}
function kcTail(){return KC_SIGMA*kcPhi(KC_Z95)/(1-KC_ALPHA)-KC_MU;}
function kcvGrowth(f){return f*KC_MU-0.5*f*f*KC_SIGMA*KC_SIGMA;}
function kcOptimal(limit){
  if(limit<0) throw new Error("limite CVaR supuesto >= 0");
  return Math.min(KC_MU/(KC_SIGMA*KC_SIGMA),limit/kcTail());}
function analyzeKellyCvar(limit=0.30){
  if(limit<0) throw new Error("limite CVaR supuesto >= 0");
  const fKelly=KC_MU/(KC_SIGMA*KC_SIGMA);
  const fStar=kcOptimal(limit);
  const pLoss=(f)=>f<=0?0:kcCdf((-0.30/f-KC_MU)/KC_SIGMA);
  return {limit,mu:KC_MU,sigma:KC_SIGMA,tailPerUnit:kcTail(),
    fKelly,fStar,binding:fStar<fKelly,
    growthStar:kcvGrowth(fStar),growthKelly:kcvGrowth(fKelly),
    growthCost:kcvGrowth(fKelly)-kcvGrowth(fStar),
    cvarStar:fStar*kcTail(),cvarKelly:fKelly*kcTail(),
    varStar:fStar*(KC_Z95*KC_SIGMA-KC_MU),
    varKelly:fKelly*(KC_Z95*KC_SIGMA-KC_MU),
    pLoss30Star:pLoss(fStar),pLoss30Kelly:pLoss(fKelly),
    ladder:[0.10,0.20,0.30,0.40,0.50].map((x)=>({
      limit:x,fStar:kcOptimal(x),
      growthStar:kcvGrowth(kcOptimal(x))}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyCvar};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const limit=Number($("kcv-limit").value)/100;
    const a=analyzeKellyCvar(limit);
    $("val-kcv-limit").textContent="limite CVaR95 supuesto "
      +fmt(limit*100,0)+" % (mu supuesta 8 %, sigma "
      +"supuesta 20 %, un periodo supuesto)";
    $("out-kcv-main").textContent="f* supuesto "
      +fmt(a.fStar)+"x contra Kelly pleno supuesto "
      +fmt(a.fKelly)+"x";
    $("out-kcv-growth").textContent="crecimiento log "
      +"supuesto "+fmt(a.growthStar*100)+" % contra "
      +fmt(a.growthKelly*100)+" % pleno: la regla cuesta "
      +fmt(a.growthCost*100)+" pp supuestos";
    $("out-kcv-tail").textContent="CVaR95 supuesto "
      +fmt(a.cvarStar*100,1)+" % contra "
      +fmt(a.cvarKelly*100,1)+" % pleno; VaR95 supuesto "
      +fmt(a.varStar*100,1)+" % contra "
      +fmt(a.varKelly*100,1)+" %; P(perder >30 % "
      +"supuesto) "+fmt(a.pLoss30Star*100,1)+" % contra "
      +fmt(a.pLoss30Kelly*100,1)+" %";
    $("out-kcv-ladder").textContent=a.ladder.map((r)=>
      "limite supuesto "+fmt(r.limit*100,0)+" %: f* "
      +fmt(r.fStar)+"x, g supuesto "
      +fmt(r.growthStar*100)+" %").join(" · ");
  }
  $("kcv-limit").addEventListener("input",render);
  render();
}
