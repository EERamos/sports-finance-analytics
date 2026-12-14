"use strict";
/* Kelly con deuda y margin call (ola 30). SIMULACIÓN
   etiquetada: mu, sigma, spread y mantenimiento supuestos.
   Idéntico a crossover/kelly_borrowing.py. */
const KB_MU=0.08,KB_SIGMA=0.20,KB_MAINT=0.25;
const KB_LADDER=[0,0.01,0.02,0.04,0.08];
function kbGrowth(f,spread){
  if(f<0||spread<0) throw new Error("supuestos");
  return f*KB_MU-0.5*f*f*KB_SIGMA*KB_SIGMA
    -spread*Math.max(f-1,0);}
function kbOptimalF(spread){
  if(spread<0) throw new Error("supuestos");
  const fUnlev=KB_MU/(KB_SIGMA*KB_SIGMA);
  if(fUnlev<=1) return Math.max(fUnlev,0);
  const fLev=(KB_MU-spread)/(KB_SIGMA*KB_SIGMA);
  return fLev<1?1:fLev;}
function kbDrop(f){
  if(f<=0) throw new Error("supuestos");
  if(f<=1) return 1;
  return (1-KB_MAINT*f)/(f*(1-KB_MAINT));}
function kbErf(x){ /* Abramowitz-Stegun 7.1.26 */
  const s=x<0?-1:1,a=Math.abs(x);
  const t=1/(1+0.3275911*a);
  const y=1-((((1.061405429*t-1.453152027)*t+1.421413741)*t
    -0.284496736)*t+0.254829592)*t*Math.exp(-a*a);
  return s*y;}
function kbCallProb(f){
  return 0.5*(1+kbErf(-kbDrop(f)/(KB_SIGMA*Math.SQRT2)));}
function analyzeKellyBorrowing(spread=0.02){
  const fStar=kbOptimalF(spread),fNaive=kbOptimalF(0);
  return {spread,fStar,fNaive,
    growthStar:kbGrowth(fStar,spread),
    growthNaive:kbGrowth(fNaive,spread),
    dropStar:kbDrop(fStar),dropNaive:kbDrop(fNaive),
    callProbStar:kbCallProb(fStar),
    callProbNaive:kbCallProb(fNaive),
    ladder:KB_LADDER.map((s)=>{const f=kbOptimalF(s);
      return {spread:s,fStar:f,growth:kbGrowth(f,s),
        drop:kbDrop(f),callProb:kbCallProb(f)};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBorrowing,kbGrowth,kbOptimalF,
    kbDrop,kbCallProb,KB_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const s=Number($("kb-spread").value)/100;
    $("val-kb-spread").textContent="spread supuesto "
      +fmt(s*100,0)+" %/periodo sobre la parte apalancada";
    const a=analyzeKellyBorrowing(s);
    $("out-kb-main").textContent="f* = "+fmt(a.fStar)+"× capital "
      +"contra ingenuo sin spread "+fmt(a.fNaive)+"× (mu supuesto "
      +"8 %, sigma supuesta 20 %)";
    $("out-kb-growth").textContent="crecimiento log supuesto "
      +fmt(a.growthStar*100)+" %/periodo contra "
      +fmt(a.growthNaive*100)+" % apostando el ingenuo con deuda";
    $("out-kb-call").textContent="margin call (mantenimiento "
      +"supuesto 25 %): caída de "+fmt(a.dropStar*100,1)
      +" % dispara la llamada, prob. supuesta normal "
      +fmt(a.callProbStar*100,2)+" %/periodo; al ingenuo basta "
      +fmt(a.dropNaive*100,1)+" % ("+fmt(a.callProbNaive*100,1)
      +" %)";
    $("out-kb-ladder").textContent=a.ladder.map((r)=>
      "s "+fmt(r.spread*100,0)+" %: f* "+fmt(r.fStar)+"×, caída "
      +fmt(r.drop*100,1)+" %").join(" · ");
  }
  $("kb-spread").addEventListener("input",render);
  render();
}
