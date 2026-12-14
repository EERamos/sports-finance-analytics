"use strict";
/* Kelly con volatilidad estocastica (ola 31). SIMULACION
   etiquetada: mu, sigma0 y xi supuestos, sin activo real.
   Identico a crossover/kelly_stochastic_vol.py. */
const KSV_MU=0.08,KSV_SIGMA0=0.20,KSV_LADDER=[0,0.25,0.5,0.75,1];
function ksvMeanVariance(xi){
  if(xi<0) throw new Error("supuestos");
  return KSV_SIGMA0*KSV_SIGMA0*Math.exp(xi*xi);}
function ksvGrowth(f,xi){
  return f*KSV_MU-0.5*f*f*ksvMeanVariance(xi);}
function ksvOptimalF(xi){return KSV_MU/ksvMeanVariance(xi);}
function ksvErf(x){ /* Abramowitz-Stegun, como olas previas */
  const s=x<0?-1:1,ax=Math.abs(x);
  const t=1/(1+0.3275911*ax);
  const y=1-((((1.061405429*t-1.453152027)*t+1.421413741)*t
    -0.284496736)*t+0.254829592)*t*Math.exp(-ax*ax);
  return s*y;}
function ksvProbAbove(multiple,xi){
  if(multiple<=0||xi<0) throw new Error("supuestos");
  if(xi===0) return multiple<1?1:0;
  const z=(Math.log(multiple)+0.5*xi*xi)/xi;
  return 0.5*(1-ksvErf(z/Math.sqrt(2)));}
function analyzeKellyStochasticVol(xi=0.5){
  const fStar=ksvOptimalF(xi),fNaive=ksvOptimalF(0);
  return {xi,mu:KSV_MU,sigma0:KSV_SIGMA0,fStar,fNaive,
    growthStar:ksvGrowth(fStar,xi),
    growthNaive:ksvGrowth(fNaive,xi),
    rmsSigma:Math.sqrt(ksvMeanVariance(xi)),
    probSigma15x:ksvProbAbove(1.5,xi),
    ladder:KSV_LADDER.map((x)=>({xi:x,fStar:ksvOptimalF(x),
      growthStar:ksvGrowth(ksvOptimalF(x),x),
      growthNaive:ksvGrowth(fNaive,x)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyStochasticVol,ksvGrowth,
    ksvOptimalF,ksvProbAbove,KSV_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=2)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const xi=Number($("ksv-xi").value)/100;
    $("val-ksv-xi").textContent="vol-of-vol xi supuesta "
      +fmt(xi)+" (mu supuesto 8 %, sigma media supuesta 20 %)";
    const a=analyzeKellyStochasticVol(xi);
    $("out-ksv-main").textContent="f* "+fmt(a.fStar)
      +"× contra ingenuo "+fmt(a.fNaive)
      +"×; sigma RMS supuesta "+fmt(a.rmsSigma*100,1)+" %";
    $("out-ksv-growth").textContent="crecimiento log supuesto "
      +signed(a.growthStar*100)+" %/periodo contra "
      +signed(a.growthNaive*100)+" % del ingenuo";
    $("out-ksv-tail").textContent="P(sigma supuesta > 30 %) = "
      +fmt(a.probSigma15x*100,1)
      +" %; con xi supuesta 1,00 el ingenuo crece -5,75 %";
    $("out-ksv-ladder").textContent=a.ladder.map((r)=>
      "ξ "+fmt(r.xi)+": f* "+fmt(r.fStar)+"×, g "
      +signed(r.growthStar*100)+" % contra ingenuo "
      +signed(r.growthNaive*100)+" %").join(" · ");
  }
  $("ksv-xi").addEventListener("input",render);
  render();
}
