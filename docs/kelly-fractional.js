"use strict";
/* Kelly fraccional: tabla de robustez (ola 24). SIMULADOR
   etiquetado: p, cuota y error supuestos; g(f) exacto.
   Idéntico a crossover/kelly_fractional.py. */
const KF_LAMBDAS=[1,0.75,0.5,0.25,0.1];
const KF_ERRORS=[0,0.01,0.02,0.03,0.04,0.05];
function kfKellyFull(p,odds){
  if(odds<=1||!(p>0&&p<1))throw new Error("cuota > 1 y p en (0,1)");
  const b=odds-1;return Math.max(0,(b*p-(1-p))/b);}
function kfGrowth(f,p,odds){
  if(f<=0)return 0;
  if(f>=1)return -Infinity;
  return p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f);}
function kfLogSd(f,p,odds){
  if(f<=0)return 0;
  const mu=kfGrowth(f,p,odds);
  const up=Math.log(1+(odds-1)*f),down=Math.log(1-f);
  return Math.sqrt(p*(up-mu)**2+(1-p)*(down-mu)**2);}
function analyzeKellyFractional(pHat=0.55,odds=2,error=0.03,
    nBets=250){
  if(!(pHat>0&&pHat<1)||odds<=1)throw new Error("supuestos");
  if(!(error>=0&&error<pHat)||nBets<1)throw new Error("error");
  const fFull=kfKellyFull(pHat,odds),pTrue=pHat-error;
  const gMaxHat=kfGrowth(fFull,pHat,odds);
  const gMaxTrue=kfGrowth(kfKellyFull(pTrue,odds),pTrue,odds);
  const rows=KF_LAMBDAS.map((lam)=>{
    const f=lam*fFull;
    const gHat=kfGrowth(f,pHat,odds);
    const gTrue=kfGrowth(f,pTrue,odds);
    return {lambda:lam,f,gIfRight:gHat,
      shareOfMaxIfRight:gMaxHat>0?gHat/gMaxHat:0,
      gTrue,shareOfMaxTrue:gMaxTrue>0?gTrue/gMaxTrue:0,
      sdTrue:kfLogSd(f,pTrue,odds),
      medianMultiplier:Math.exp(nBets*gTrue)};});
  const table=KF_ERRORS.map((err)=>({error:err,pTrue:pHat-err,
    gByLambda:KF_LAMBDAS.map((lam)=>
      kfGrowth(lam*fFull,pHat-err,odds))}));
  return {pHat,odds,error,pTrue,nBets,fFull,gMaxHat,gMaxTrue,
    fTrueOptimal:kfKellyFull(pTrue,odds),rows,table,
    full:rows[0],half:rows[2],quarter:rows[3]};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyFractional,KF_LAMBDAS,KF_ERRORS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=3)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const pHat=Number($("kf-phat").value)/100;
    const error=Number($("kf-error").value)/100;
    $("val-kf-phat").textContent=fmt(100*pHat,0)+" % supuesta";
    $("val-kf-error").textContent=fmt(100*error,0)
      +" pp de sobreestimación";
    const a=analyzeKellyFractional(pHat,2,error);
    $("out-kf-full").textContent="completo f="
      +fmt(100*a.full.f,1)+" %: g="+fmt(100*a.full.gTrue)
      +" %/apuesta si la verdad es "+fmt(100*a.pTrue,0)+" %";
    $("out-kf-half").textContent="medio f="
      +fmt(100*a.half.f,1)+" %: g="+fmt(100*a.half.gTrue)
      +" %/apuesta, retiene "
      +fmt(100*a.half.shareOfMaxIfRight,0)
      +" % del máximo si p acierta";
    $("out-kf-quarter").textContent="cuarto f="
      +fmt(100*a.quarter.f,1)+" %: g="
      +fmt(100*a.quarter.gTrue)+" %/apuesta, SD "
      +fmt(100*a.quarter.sdTrue,1)+" % contra "
      +fmt(100*a.full.sdTrue,1)+" % del completo";
    $("out-kf-ladder").textContent=a.rows.map((r)=>
      "λ="+fmt(r.lambda,2)+": g "+fmt(100*r.gTrue)
      +" %/apuesta, mediana ×"+fmt(r.medianMultiplier,2)
      +" en 250").join(" · ");
  }
  ["kf-phat","kf-error"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
