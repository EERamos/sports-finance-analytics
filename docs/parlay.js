"use strict";
/* Parlay mismo partido (ola 14). Simulador etiquetado: cópula
   gaussiana, integral Simpson determinista idéntica a
   crossover/parlay.py (Acklam para la inversa normal). p=55 %/55 %,
   rho=0,4: conjunta 36,7 % vs 30,3 % independiente; la casa ingenua
   que multiplicara con 5 % de margen/pata ofrecería 2,98 (EV
   +9,5 %): por eso cotiza el conjunto. Sin cuotas reales. */
function parlayPhi(x){return Math.exp(-x*x/2)/Math.sqrt(2*Math.PI);}
function parlayPhiCdf(x){
  const t=1/(1+0.2316419*Math.abs(x));
  const poly=t*(0.319381530+t*(-0.356563782+t*(1.781477937
    +t*(-1.821255978+t*1.330274429))));
  const cdf=1-parlayPhi(x)*poly;
  return x>=0?cdf:1-cdf;
}
function parlayNormsinv(p){
  const a=[-3.969683028665376e+01,2.209460984245205e+02,
    -2.759285984469534e+02,1.383577518672690e+02,
    -3.066479806614716e+01,2.506628277459239e+00];
  const b=[-5.447609879822406e+01,1.615858368580409e+02,
    -1.556989798598866e+02,6.680131188771972e+01,
    -1.328068155288572e+01];
  const c=[-7.784894002430293e-03,-3.223964580411365e-01,
    -2.400758277161838e+00,-2.549732539343734e+00,
    4.374664141464968e+00,2.938163982698783e+00];
  const d=[7.784695709041462e-03,3.224671290700398e-01,
    2.445134137142996e+00,3.754408661907416e+00];
  const plow=0.02425, phigh=1-plow;
  if(p<plow){const q=Math.sqrt(-2*Math.log(p));
    return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])
      /((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1);}
  if(p>phigh){const q=Math.sqrt(-2*Math.log(1-p));
    return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])
      /((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1);}
  const q=p-0.5, r=q*q;
  return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q
    /(((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1);
}
function parlayJoint(p1,p2,rho){
  if(rho===0)return p1*p2;
  const A=parlayNormsinv(p1), B=parlayNormsinv(p2);
  const s=Math.sqrt(1-rho*rho), lo=-8, n=400, h=(A-lo)/n;
  const f=(x)=>parlayPhi(x)*parlayPhiCdf((B-rho*x)/s);
  let total=f(lo)+f(A);
  for(let i=1;i<n;i++)total+=(i%2?4:2)*f(lo+i*h);
  return total*h/3;
}
function analyzeParlay(p1=0.55,p2=0.55,rho=0.4,margin=0.05){
  const joint=parlayJoint(p1,p2,rho), indep=p1*p2;
  const offered=((1-margin)/p1)*((1-margin)/p2);
  return {p1,p2,rho,margin,joint,independent:indep,
    upliftPct:100*(joint/indep-1),fairOdds:1/joint,
    productFairOdds:1/indep,offeredNaive:offered,
    evNaive:joint*offered-1};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeParlay,parlayJoint};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=1)=>(x>0?"+":"")+fmt(x,d);
  const ids=["pa-p1","pa-p2","pa-rho","pa-margin"];
  function render(){
    const p1=Number($("pa-p1").value)/100,
      p2=Number($("pa-p2").value)/100,
      rho=Number($("pa-rho").value)/100,
      m=Number($("pa-margin").value)/100;
    $("val-pa-p1").textContent=fmt(p1*100,0)+" %";
    $("val-pa-p2").textContent=fmt(p2*100,0)+" %";
    $("val-pa-rho").textContent=fmt(rho,2);
    $("val-pa-margin").textContent=fmt(m*100,0)+" % por pata";
    const a=analyzeParlay(p1,p2,rho,m);
    $("out-pa-joint").textContent=fmt(a.joint*100)+" %";
    $("out-pa-fair").textContent=fmt(a.fairOdds,2);
    $("out-pa-ev").textContent=signed(a.evNaive*100)+" %";
    $("out-pa-indep").textContent=fmt(a.independent*100)+" % (cuota "
      +fmt(a.productFairOdds,2)+")";
    $("out-pa-offered").textContent=fmt(a.offeredNaive,2);
    $("out-pa-uplift").textContent=signed(a.upliftPct)+" % vs. producto";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
