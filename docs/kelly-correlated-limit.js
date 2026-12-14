"use strict";
/* Kelly correlacionado con limite agregado (ola 39).
   SIMULADOR etiquetado: p, cuota, rho y limite
   supuestos. Identico a
   crossover/kelly_correlated_limit.py. */
const KCL_P1=0.55,KCL_P2=0.54,KCL_STEP=0.001;
function kclJoint(rho){
  const cov=rho*Math.sqrt(KCL_P1*(1-KCL_P1)
    *KCL_P2*(1-KCL_P2));
  const probs=[KCL_P1*KCL_P2+cov,
    KCL_P1*(1-KCL_P2)-cov,(1-KCL_P1)*KCL_P2-cov,
    (1-KCL_P1)*(1-KCL_P2)+cov];
  if(Math.min(...probs)<-1e-12)
    throw new Error("rho supuesto no factible");
  return probs;}
function kclGrowth(f1,f2,rho){
  if(f1<0||f2<0||f1+f2>=1)
    throw new Error("fracciones supuestas en [0,1)");
  const [p11,p10,p01,p00]=kclJoint(rho);
  return p11*Math.log(1+f1+f2)+p10*Math.log(1+f1-f2)
    +p01*Math.log(1-f1+f2)+p00*Math.log(1-f1-f2);}
function kclOptimum(rho,limit){
  const cap=limit===null?0.30:limit;
  const n=Math.round(cap/KCL_STEP);
  let best={growth:-1e9,f1:0,f2:0,total:0};
  for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++){
    const f1=i*KCL_STEP,f2=j*KCL_STEP;
    const g=kclGrowth(f1,f2,rho);
    if(g>best.growth)best={growth:g,f1,f2,total:f1+f2};}
  return best;}
function analyzeKellyCorrelatedLimit(rho=0.5,limit=0.08){
  if(!(rho>=-1&&rho<=1)||!(limit>0&&limit<1))
    throw new Error("rho/limite supuestos fuera de rango");
  kclJoint(rho);
  const k1=2*KCL_P1-1,k2=2*KCL_P2-1;
  const naive={f1:limit*k1/(k1+k2),f2:limit*k2/(k1+k2)};
  naive.growth=kclGrowth(naive.f1,naive.f2,rho);
  return {rho,limit,p1:KCL_P1,p2:KCL_P2,
    independent:[k1,k2],capped:kclOptimum(rho,limit),
    free:kclOptimum(rho,null),naiveScaled:naive,
    allBest:{f1:limit,f2:0,
      growth:kclGrowth(limit,0,rho)},
    equal:{f1:limit/2,f2:limit/2,
      growth:kclGrowth(limit/2,limit/2,rho)},
    ladderRho:[-0.3,0,0.3,0.5,0.8].map((r)=>
      ({rho:r,...kclOptimum(r,limit)})),
    ladderLimit:[0.04,0.06,0.08,0.10,0.14].map((lim)=>
      ({limit:lim,...kclOptimum(rho,lim)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyCorrelatedLimit};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const pct=(x)=>fmt(x*100)+"% supuestos";
  function render(){
    const rho=Number($("kcl-rho").value)/100;
    const a=analyzeKellyCorrelatedLimit(rho,0.08);
    $("val-kcl-rho").textContent="rho supuesto "
      +fmt(rho,2);
    $("out-kcl-main").textContent="limite agregado "
      +"supuesto 8%: reparto optimo supuesto "
      +pct(a.capped.f1)+" + "+pct(a.capped.f2)
      +", g supuesto "+fmt(a.capped.growth*100,3)
      +"%/ronda supuesta; sin limite supuesto "
      +pct(a.free.f1)+" + "+pct(a.free.f2);
    $("out-kcl-naive").textContent="reparto "
      +"proporcional supuesto "+pct(a.naiveScaled.f1)
      +" + "+pct(a.naiveScaled.f2)+": g supuesto "
      +fmt(a.naiveScaled.growth*100,3)
      +"%/ronda supuesta; todo a la mejor supuesta: "
      +fmt(a.allBest.growth*100,3)+"% supuestos";
    $("out-kcl-ladder-rho").textContent=a.ladderRho.map(
      (r)=>"rho supuesto "+fmt(r.rho,1)+": "
      +pct(r.f1)+" + "+pct(r.f2)).join(" · ");
    $("out-kcl-ladder").textContent=a.ladderLimit.map(
      (r)=>"limite supuesto "+pct(r.limit)+": "
      +pct(r.f1)+" + "+pct(r.f2)).join(" · ");
  }
  $("kcl-rho").addEventListener("input",render);
  render();
}
