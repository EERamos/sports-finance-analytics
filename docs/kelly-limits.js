"use strict";
/* Kelly con límite de stake (ola 19). SIMULACIÓN etiquetada:
   p, cuota, bankroll y tope son supuestos del lector; ninguna
   casa ni límite real. Idéntico a crossover/kelly_limits.py. */
function klimGrowth(f,p,odds){
  if(f<=0)return 0;
  return p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f);}
function analyzeKellyLimits(p=0.55,odds=2,bankroll=10000,maxStake=500){
  if(!(p>0&&p<1)||odds<=1||bankroll<=0||maxStake<=0)
    throw new Error("rango");
  const b=odds-1;
  const fStar=Math.max(0,(b*p-(1-p))/b);
  const fCap=maxStake/bankroll;
  const fUsed=Math.min(fStar,fCap);
  const gFree=klimGrowth(fStar,p,odds),gUsed=klimGrowth(fUsed,p,odds);
  const edge=p*odds-1;
  const ladder=[0.5,1,2,4].map((mult)=>{
    const bank=bankroll*mult;
    const f=Math.min(fStar,maxStake/bank);
    return {bankroll:bank,fUsed:f,stake:f*bank,
      growth:klimGrowth(f,p,odds),
      binds:maxStake/bank<fStar-1e-12};});
  return {p,odds,bankroll,maxStake,edge,fStar,
    stakeStar:fStar*bankroll,fCap,fUsed,
    stakeUsed:fUsed*bankroll,binds:fCap<fStar,
    growthFree:gFree,growthUsed:gUsed,
    growthRatio:gFree>0?gUsed/gFree:1,
    evFree:fStar*bankroll*edge,evUsed:fUsed*bankroll*edge,
    betsToDoubleFree:gFree>0?Math.log(2)/gFree:Infinity,
    betsToDoubleUsed:gUsed>0?Math.log(2)/gUsed:Infinity,
    bankrollNoBind:fStar>0?maxStake/fStar:Infinity,ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyLimits};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const p=Number($("km-p").value)/100;
    const odds=Number($("km-odds").value)/100;
    const bankroll=Number($("km-bankroll").value);
    const maxStake=Number($("km-cap").value);
    $("val-km-p").textContent=fmt(p*100,0)+" %";
    $("val-km-odds").textContent=fmt(odds,2);
    $("val-km-bankroll").textContent="$"+fmt(bankroll,0);
    $("val-km-cap").textContent="$"+fmt(maxStake,0);
    const a=analyzeKellyLimits(p,odds,bankroll,maxStake);
    $("out-km-stake").textContent="Kelly $"+fmt(a.stakeStar,0)
      +" ("+fmt(a.fStar*100)+" %) → usado $"+fmt(a.stakeUsed,0)
      +" ("+fmt(a.fUsed*100)+" %)"
      +(a.binds?" · el tope muerde":" · el tope no muerde");
    $("out-km-growth").textContent="g "+fmt(a.growthUsed*100,3)
      +" % vs "+fmt(a.growthFree*100,3)+" % libre ("
      +fmt(a.growthRatio*100)+" %)";
    $("out-km-ev").textContent="EV $"+fmt(a.evUsed,0)
      +" vs $"+fmt(a.evFree,0)+" libre · duplicar: ~"
      +fmt(a.betsToDoubleUsed,0)+" vs ~"
      +fmt(a.betsToDoubleFree,0)+" apuestas";
    $("out-km-ladder").textContent=a.ladder.map((r)=>
      "bankroll $"+fmt(r.bankroll,0)+": f "+fmt(r.fUsed*100,2)
      +" % g "+fmt(r.growth*100,3)+" %").join(" · ");
  }
  ["km-p","km-odds","km-bankroll","km-cap"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
