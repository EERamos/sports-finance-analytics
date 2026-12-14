"use strict";
/* Kelly tras impuestos y comisiones (ola 20). SIMULADOR
   etiquetado: impuesto y comisión son supuestos del lector,
   ninguna jurisdicción ni casa real. Idéntico a
   crossover/kelly_tax.py. */
function ktGrowth(f,p,odds){
  if(f<=0)return 0;
  return p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f);}
function ktNetGrowth(f,p,odds,tax,fee){
  if(f<=0)return 0;
  const a=(odds-1)*(1-tax)-fee,bLoss=1+fee;
  if(1+f*a<=0||1-f*bLoss<=0)return -Infinity;
  return p*Math.log(1+f*a)+(1-p)*Math.log(1-f*bLoss);}
function analyzeKellyTax(p=0.55,odds=2,tax=0.10,fee=0.005){
  if(!(p>0&&p<1)||odds<=1||!(tax>=0&&tax<1)||fee<0)
    throw new Error("rango");
  const b=odds-1,a=b*(1-tax)-fee,bLoss=1+fee;
  const fGross=Math.max(0,(b*p-(1-p))/b);
  const evNet=p*a-(1-p)*bLoss;
  const fNet=a>0?Math.max(0,evNet/(a*bLoss)):0;
  const gGross=ktGrowth(fGross,p,odds);
  const gNet=ktNetGrowth(fNet,p,odds,tax,fee);
  const ladder=[0,0.05,0.10,0.15,0.20,0.30].map((tau)=>{
    const aa=b*(1-tau)-fee,ev=p*aa-(1-p)*bLoss;
    const f=aa>0?Math.max(0,ev/(aa*bLoss)):0;
    return {tax:tau,fNet:f,
      growthNet:ktNetGrowth(f,p,odds,tau,fee),evNet:ev};});
  return {p,odds,tax,fee,payoffWin:a,payoffLoss:bLoss,
    edgeGross:p*odds-1,evNetPerStake:evNet,fGross,fNet,
    growthGross:gGross,growthNet:gNet,
    growthNaiveAfterDrag:ktNetGrowth(fGross,p,odds,tax,fee),
    growthRatio:gGross>0?gNet/gGross:1,
    taxBreakeven:1-(fee+(1-p)*bLoss/p)/b,
    betsToDoubleNet:gNet>0?Math.log(2)/gNet:Infinity,
    betsToDoubleGross:gGross>0?Math.log(2)/gGross:Infinity,
    ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyTax};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const p=Number($("kt-p").value)/100;
    const odds=Number($("kt-odds").value)/100;
    const tax=Number($("kt-tax").value)/100;
    const fee=Number($("kt-fee").value)/1000;
    $("val-kt-p").textContent=fmt(p*100,0)+" %";
    $("val-kt-odds").textContent=fmt(odds,2);
    $("val-kt-tax").textContent=fmt(tax*100,0)+" % supuesto";
    $("val-kt-fee").textContent=fmt(fee*100,1)+" % del stake";
    const a=analyzeKellyTax(p,odds,tax,fee);
    $("out-kt-f").textContent="Kelly bruto "+fmt(a.fGross*100)
      +" % → neto "+fmt(a.fNet*100)+" %";
    $("out-kt-growth").textContent="g neto "+fmt(a.growthNet*100,3)
      +" % vs "+fmt(a.growthGross*100,3)+" % bruto ("
      +fmt(a.growthRatio*100)+"%); ingenuo tras drag: "
      +fmt(a.growthNaiveAfterDrag*100,3)+" %";
    $("out-kt-ev").textContent="EV neto "+fmt(a.evNetPerStake*100)
      +" % del stake · impuesto de equilibrio "
      +fmt(a.taxBreakeven*100)+" %";
    $("out-kt-ladder").textContent=a.ladder.map((r)=>
      "tau "+fmt(r.tax*100,0)+"%: f "+fmt(r.fNet*100,1)
      +"% g "+fmt(r.growthNet*100,3)+"%").join(" · ");
  }
  ["kt-p","kt-odds","kt-tax","kt-fee"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
