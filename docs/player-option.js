"use strict";
/* Opción del jugador como put Black-Scholes (ola 19).
   ILUSTRATIVO: S, K, volatilidad y tasa supuestos; ningún
   contrato real. Idéntico a crossover/player_option.py. */
function poNormCdf(x){
  const t=1/(1+0.2316419*Math.abs(x));
  const poly=t*(0.319381530+t*(-0.356563782
    +t*(1.781477937+t*(-1.821255978+t*1.330274429))));
  const pdf=Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);
  const cdf=1-pdf*poly;
  return x>=0?cdf:1-cdf;}
function analyzePlayerOption(spot=20,strike=22,vol=0.35,years=1,rate=0.04){
  if(spot<=0||strike<=0||vol<=0||years<=0)throw new Error("rango");
  const d1=(Math.log(spot/strike)+(rate+vol*vol/2)*years)
    /(vol*Math.sqrt(years));
  const d2=d1-vol*Math.sqrt(years);
  const disc=Math.exp(-rate*years);
  const call=spot*poNormCdf(d1)-strike*disc*poNormCdf(d2);
  const put=strike*disc*poNormCdf(-d2)-spot*poNormCdf(-d1);
  const intrinsic=Math.max(strike*disc-spot,0);
  return {spot,strike,vol,years,rate,d1,d2,playerPut:put,
    teamCall:call,putShareSpot:put/spot,
    pExercisePlayer:poNormCdf(-d2),pExerciseTeam:poNormCdf(d2),
    intrinsicPutDisc:intrinsic,timeValuePut:put-intrinsic,
    parityResidual:(call-put)-(spot-strike*disc),
    expectedSalaryIfPlayerOption:spot+put};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePlayerOption};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const spot=Number($("po-spot").value);
    const strike=Number($("po-strike").value);
    const vol=Number($("po-vol").value)/100;
    const years=Number($("po-years").value)/10;
    $("val-po-spot").textContent="$"+fmt(spot,0)+" M";
    $("val-po-strike").textContent="$"+fmt(strike,0)+" M";
    $("val-po-vol").textContent=fmt(vol*100,0)+" % (supuesta)";
    $("val-po-years").textContent=fmt(years,1)+" años";
    const a=analyzePlayerOption(spot,strike,vol,years);
    $("out-po-put").textContent="put del jugador $"
      +fmt(a.playerPut,2)+" M ("+fmt(a.putShareSpot*100)
      +" % de S)";
    $("out-po-exercise").textContent="P(ejercer) neutral al riesgo "
      +fmt(a.pExercisePlayer*100)+" % · call del equipo $"
      +fmt(a.teamCall,2)+" M";
    $("out-po-decomp").textContent="intrínseco descontado $"
      +fmt(a.intrinsicPutDisc,2)+" M + valor tiempo $"
      +fmt(a.timeValuePut,2)+" M";
    $("out-po-parity").textContent="paridad put-call: residuo $"
      +fmt(a.parityResidual,4)+" M · r supuesta 4 %";
  }
  ["po-spot","po-strike","po-vol","po-years"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
