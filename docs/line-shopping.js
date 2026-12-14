"use strict";
/* Kelly con line shopping (ola 21). SIMULACIÓN etiquetada:
   ninguna casa ni cuota real; distribución de cotización
   supuesta e independiente entre casas. Idéntico a
   crossover/line_shopping.py. */
const LS_QUOTES=[[1.91,0.60],[1.98,0.30],[2.05,0.10]];
function lsBestDist(n){
  if(n<1||Math.floor(n)!==n)throw new Error("N");
  const out=[];let cdf=0;
  for(const [odds,prob] of LS_QUOTES){
    const cdfNew=cdf+prob;
    out.push([odds,Math.pow(cdfNew,n)-Math.pow(cdf,n)]);
    cdf=cdfNew;}
  return out;}
function lsGrowth(f,p,dist){
  if(f<=0)return 0;
  if(f>=1)return -Infinity;
  return dist.reduce((s,[odds,prob])=>s+prob*(
    p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f)),0);}
function lsOptimalF(p,dist){
  const deriv=(f)=>dist.reduce((s,[odds,prob])=>s+prob*(
    p*(odds-1)/(1+(odds-1)*f)-(1-p)/(1-f)),0);
  if(deriv(0)<=0)return 0;
  let lo=0,hi=0.999999;
  for(let i=0;i<200;i++){const mid=0.5*(lo+hi);
    if(deriv(mid)>0)lo=mid;else hi=mid;}
  return 0.5*(lo+hi);}
function analyzeLineShopping(p=0.55,nBooks=5){
  if(!(p>0&&p<1))throw new Error("p");
  const dist=lsBestDist(nBooks),dist1=lsBestDist(1);
  const eBest=dist.reduce((s,[o,q])=>s+o*q,0);
  const eOne=dist1.reduce((s,[o,q])=>s+o*q,0);
  const fStar=lsOptimalF(p,dist),fOne=lsOptimalF(p,dist1);
  const ladder=[1,2,3,5,10].map((n)=>{
    const d=lsBestDist(n);
    const e=d.reduce((s,[o,q])=>s+o*q,0);
    return {nBooks:n,expectedBest:e,ev:p*e-1,
      pTop:d[d.length-1][1]};});
  return {p,nBooks,distribution:dist,expectedBest:eBest,
    expectedOne:eOne,ev:p*eBest-1,evOne:p*eOne-1,
    pTop:dist[dist.length-1][1],pTopOne:dist1[dist1.length-1][1],
    breakevenP:1/eBest,fStar,fOne,
    growth:lsGrowth(fStar,p,dist),
    growthOne:lsGrowth(fOne,p,dist1),ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLineShopping};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const p=Number($("ls-p").value)/100;
    const n=Number($("ls-books").value);
    $("val-ls-p").textContent=fmt(p*100,0)+" % supuesta";
    $("val-ls-books").textContent=n+(n===1?" casa":" casas");
    const a=analyzeLineShopping(p,n);
    $("out-ls-odds").textContent="mejor cuota esperada "
      +fmt(a.expectedBest,3)+" vs "+fmt(a.expectedOne,3)
      +" con una casa · P(ver 2,05) "+fmt(a.pTop*100)+" %";
    $("out-ls-ev").textContent="EV "+fmt(a.ev*100)+" % del stake"
      +" vs "+fmt(a.evOne*100)+" % · equilibrio p="
      +fmt(a.breakevenP*100)+" %";
    $("out-ls-kelly").textContent="Kelly óptimo "
      +fmt(a.fStar*100)+" % vs "+fmt(a.fOne*100)
      +" % · crecimiento "+fmt(a.growth*100,3)
      +" %/apuesta vs "+fmt(a.growthOne*100,3)+" %";
    $("out-ls-ladder").textContent=a.ladder.map((r)=>
      r.nBooks+" casas: "+fmt(r.expectedBest,3)
      +" (EV "+fmt(r.ev*100)+" %)").join(" · ");
  }
  ["ls-p","ls-books"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
