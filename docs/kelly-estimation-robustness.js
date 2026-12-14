"use strict";
/* Kelly fracciónal robusto al error de estimación
   (ola 36). SIMULACION etiquetada: p-hat, cuota y
   sigma del error supuestos. Identico a
   crossover/kelly_estimation_robustness.py. */
const KER_PHAT=0.55,KER_Z10=-1.2815515655446004;
function kerCdf(x){
  const t=1/(1+0.2316419*Math.abs(x));
  const d=Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);
  const p=d*t*(0.31938153+t*(-0.356563782
    +t*(1.781477937+t*(-1.821255978+t*1.330274429))));
  return x>=0?1-p:p;}
function kerFull(p){return Math.max(0,2*p-1);}
function kerGrowth(f,p){
  return f===0?0:p*Math.log(1+f)+(1-p)*Math.log(1-f);}
function kerRow(lam,sigma){
  const f=lam*kerFull(KER_PHAT);
  const pBe=-Math.log(1-f)/(Math.log(1+f)-Math.log(1-f));
  return {lambda:lam,f,expectedG:kerGrowth(f,KER_PHAT),
    sdG:sigma*(Math.log(1+f)-Math.log(1-f)),
    pNegative:sigma>0?kerCdf((pBe-KER_PHAT)/sigma):0,
    q10G:kerGrowth(f,KER_PHAT+KER_Z10*sigma),
    breakevenP:pBe,tolerance:KER_PHAT-pBe};}
function kerRobust(sigma){
  const pPess=KER_PHAT+KER_Z10*sigma;
  return pPess<=0.5?0:kerFull(pPess)/kerFull(KER_PHAT);}
function analyzeKellyEstimationRobustness(sigma=0.03){
  if(sigma<0) throw new Error("sigma supuesta >= 0");
  const rows=[1,0.75,0.5,0.25,0.1].map(
    (lam)=>kerRow(lam,sigma));
  return {sigma,pHat:KER_PHAT,fFull:kerFull(KER_PHAT),rows,
    full:rows[0],half:rows[2],quarter:rows[3],
    lambdaQ10:kerRobust(sigma),
    pPessimistic:KER_PHAT+KER_Z10*sigma,
    ladder:[0.01,0.02,0.03,0.04].map((s)=>({sigma:s,
      lambdaQ10:kerRobust(s),
      pNegativeFull:kerRow(1,s).pNegative,
      pNegativeHalf:kerRow(0.5,s).pNegative}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyEstimationRobustness};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const sigma=Number($("ker-sigma").value)/1000;
    const a=analyzeKellyEstimationRobustness(sigma);
    $("val-ker-sigma").textContent="sigma supuesta "
      +fmt(sigma*100,1)+" pp (p-hat supuesta 55 %, cuota "
      +"supuesta 2,00)";
    $("out-ker-main").textContent="Kelly pleno supuesto: "
      +"E[g] supuesto "+fmt(a.full.expectedG*100,3)
      +" %/apuesta, pero P(g<0) supuesta "
      +fmt(a.full.pNegative*100,1)+" % y cuantil 10 % "
      +"supuesto "+fmt(a.full.q10G*100,3)+" %";
    $("out-ker-contrast").textContent="medio Kelly supuesto: "
      +"P(g<0) supuesta "+fmt(a.half.pNegative*100,1)
      +" %, E[g] supuesto "+fmt(a.half.expectedG*100,3)
      +" %; un cuarto supuesto: "
      +fmt(a.quarter.pNegative*100,1)+" % y "
      +fmt(a.quarter.expectedG*100,3)+" %";
    $("out-ker-robust").textContent="lambda robusto supuesto "
      +"(maximiza cuantil 10 % supuesto): "
      +fmt(a.lambdaQ10)+"x, el Kelly de la p pesimista "
      +"supuesta "+fmt(a.pPessimistic*100,1)+" %";
    $("out-ker-ladder").textContent=a.ladder.map((r)=>
      "sigma supuesta "+fmt(r.sigma*100,0)+" pp: lambda "
      +fmt(r.lambdaQ10)+"x, P(g<0) pleno supuesto "
      +fmt(r.pNegativeFull*100,1)+" %").join(" · ");
  }
  $("ker-sigma").addEventListener("input",render);
  render();
}
