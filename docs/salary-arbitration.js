"use strict";
/* Arbitraje salarial de oferta final (ola 24). ILUSTRATIVO
   etiquetado: mu, sigma y ofertas supuestos; árbitro normal
   que elige la oferta más cercana. Idéntico a
   crossover/salary_arbitration.py. */
function saPhi(z){
  /* erf vía aproximación de Abramowitz-Stegun 7.1.26. */
  const t=1/(1+0.3275911*Math.abs(z)/Math.SQRT2);
  const y=1-((((1.061405429*t-1.453152027)*t+1.421413741)*t
    -0.284496736)*t+0.254829592)*t
    *Math.exp(-z*z/2);
  return 0.5*(1+(z<0?-y:y));}
function saExpectedSalary(high,low,mu=10,sigma=2){
  if(sigma<=0||high<low)throw new Error("supuestos");
  const midpoint=0.5*(high+low);
  const pPlayer=1-saPhi((midpoint-mu)/sigma);
  return low+(high-low)*pPlayer;}
function analyzeSalaryArbitration(mu=10,sigma=2,
    gapSigma=2.5066){
  if(mu<=0||sigma<=0||gapSigma<0)throw new Error("supuestos");
  const halfGap=0.5*gapSigma*sigma;
  const high=mu+halfGap,low=mu-halfGap;
  const midpoint=0.5*(high+low);
  const pPlayer=1-saPhi((midpoint-mu)/sigma);
  const expected=low+(high-low)*pPlayer;
  const sdOutcome=(high-low)*Math.sqrt(pPlayer*(1-pPlayer));
  const eqHalfGap=sigma*Math.sqrt(2*Math.PI)/2;
  const grid=[];
  for(let x=Math.max(0,Math.floor((mu-4*sigma)*100));
      x<=Math.floor((mu+4*sigma)*100);x++)grid.push(x/100);
  const bestHigh=grid.filter((h)=>h>=low).reduce((a,h)=>
    saExpectedSalary(h,low,mu,sigma)
    >saExpectedSalary(a,low,mu,sigma)?h:a,low);
  const bestLow=grid.filter((l)=>l<=high).reduce((a,l)=>
    saExpectedSalary(high,l,mu,sigma)
    <saExpectedSalary(high,a,mu,sigma)?l:a,high);
  const ladder=[1,2,2.5066,3.5,5].map((g)=>{
    const hg=0.5*g*sigma;
    return {gapSigma:g,high:mu+hg,low:mu-hg,
      expected:saExpectedSalary(mu+hg,mu-hg,mu,sigma),
      sdOutcome:hg};});
  return {mu,sigma,gapSigma,high,low,midpoint,pPlayer,
    expected,sdOutcome,eqHigh:mu+eqHalfGap,
    eqLow:mu-eqHalfGap,eqGap:2*eqHalfGap,eqSd:eqHalfGap,
    bestHigh,bestHighExpected:saExpectedSalary(bestHigh,low,
      mu,sigma),
    bestLow,bestLowExpected:saExpectedSalary(high,bestLow,
      mu,sigma),
    ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSalaryArbitration,saExpectedSalary};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const sigma=Number($("sa-sigma").value)/10;
    const gapSigma=Number($("sa-gap").value)/100;
    $("val-sa-sigma").textContent="$"+fmt(sigma,1)
      +" M supuesta";
    $("val-sa-gap").textContent=fmt(gapSigma,2)+"σ de brecha";
    const a=analyzeSalaryArbitration(10,sigma,gapSigma);
    $("out-sa-offers").textContent="ofertas $"+fmt(a.high)
      +" M contra $"+fmt(a.low)+" M (μ supuesta $10 M)";
    $("out-sa-expected").textContent="esperado $"
      +fmt(a.expected)+" M, P(jugador) "
      +fmt(100*a.pPlayer,1)+" %, SD $"+fmt(a.sdOutcome)+" M";
    $("out-sa-eq").textContent="equilibrio $"+fmt(a.eqHigh)
      +" M / $"+fmt(a.eqLow)+" M; mejor respuesta: jugador $"
      +fmt(a.bestHigh)+" M, equipo $"+fmt(a.bestLow)+" M";
    $("out-sa-ladder").textContent=a.ladder.map((r)=>
      "brecha "+fmt(r.gapSigma,1)+"σ: SD $"
      +fmt(r.sdOutcome)+" M").join(" · ");
  }
  ["sa-sigma","sa-gap"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
