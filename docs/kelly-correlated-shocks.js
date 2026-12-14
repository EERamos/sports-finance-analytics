"use strict";
/* Kelly con shocks correlacionados (ola 28). SIMULACIÓN
   etiquetada: p, cuota y shock supuestos. rho = corr(perder,
   shock). Idéntico a crossover/kelly_correlated_shocks.py. */
const KCS_LADDER=[-0.3,-0.15,0,0.15,0.3];
function kcsJoint(rho,p=0.55,shockProb=0.10){
  const pl=1-p;
  const pls=pl*shockProb+rho*Math.sqrt(pl*p*shockProb
    *(1-shockProb));
  const pws=shockProb-pls;
  const rows=[[p-pws,1,0],[pws,1,1],[pl-pls,-1,0],[pls,-1,1]];
  if(rows.some(([prob])=>prob<-1e-12||prob>1+1e-12))
    throw new Error("rho no factible");
  return rows;}
function kcsGrowth(f,rho,p=0.55,shockProb=0.10,shockSize=0.20){
  let total=0;
  for(const [prob,ret,shock] of kcsJoint(rho,p,shockProb)){
    const wealth=1+f*ret-shockSize*shock;
    if(wealth<=0) return -Infinity;
    total+=prob*Math.log(wealth);}
  return total;}
function kcsOptimal(rho){
  let lo=0,hi=0.6;
  const invphi=(Math.sqrt(5)-1)/2;
  for(let i=0;i<200;i++){
    const c=hi-invphi*(hi-lo),d=lo+invphi*(hi-lo);
    if(kcsGrowth(c,rho)<kcsGrowth(d,rho)) lo=c; else hi=d;}
  return (lo+hi)/2;}
function analyzeKellyCorrelatedShocks(rho=0.3){
  const naiveF=0.10,fStar=kcsOptimal(rho);
  return {rho,naiveF,fStar,
    growthStar:kcsGrowth(fStar,rho),
    growthNaive:kcsGrowth(naiveF,rho),
    growthNoBet:kcsGrowth(0,rho),
    joint:kcsJoint(rho),
    ladder:KCS_LADDER.map((r)=>{
      const f=kcsOptimal(r);
      return {rho:r,fStar:f,growthStar:kcsGrowth(f,r),
        growthNaive:kcsGrowth(naiveF,r)};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyCorrelatedShocks,kcsGrowth,
    kcsJoint,KCS_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const rho=Number($("kcs-rho").value)/100;
    $("val-kcs-rho").textContent="ρ = "+fmt(rho,2)
      +" supuesto (perder × shock)";
    const a=analyzeKellyCorrelatedShocks(rho);
    $("out-kcs-main").textContent="f* = "+fmt(100*a.fStar,2)
      +" % contra Kelly ingenuo 10,00 % (p y cuota supuestas)";
    $("out-kcs-growth").textContent="crecimiento log/periodo: "
      +"óptimo "+fmt(100*a.growthStar,3)+" %, ingenuo "
      +fmt(100*a.growthNaive,3)+" %, sin apostar "
      +fmt(100*a.growthNoBet,3)+" % (shock supuesto −20 % "
      +"con prob. 10 %)";
    $("out-kcs-joint").textContent="P(perder y shock) = "
      +fmt(100*a.joint[3][0])+" %; P(ganar y shock) = "
      +fmt(100*a.joint[1][0])+" %";
    $("out-kcs-ladder").textContent=a.ladder.map((r)=>
      "ρ "+fmt(r.rho,2)+": f* "+fmt(100*r.fStar,2)+" %")
      .join(" · ");
  }
  $("kcs-rho").addEventListener("input",render);
  render();
}
