"use strict";
/* Kelly correlacionado con límites por casa (ola 22).
   SIMULACIÓN etiquetada: dos apuestas simétricas supuestas
   (ola 13) con tope por casa supuesto (ola 19) repartido
   entre N casas. Idéntico a crossover/kelly_book_limits.py. */
function kblJoint(p,rho){
  const cov=rho*p*(1-p);
  const p11=p*p+cov,p10=p*(1-p)-cov,p00=(1-p)*(1-p)+cov;
  if(Math.min(p11,p10,p00)<-1e-12)throw new Error("rho");
  return [p11,2*p10,p00];}
function kblGrowth(f,p,rho){
  if(f<0||2*f>=1)throw new Error("f");
  const [p11,,p00]=kblJoint(p,rho);
  return p11*Math.log(1+2*f)+p00*Math.log(1-2*f);}
function kblOptimal(p,rho){
  let lo=0,hi=0.49;
  const invPhi=(Math.sqrt(5)-1)/2;
  let c=hi-invPhi*(hi-lo),d=lo+invPhi*(hi-lo);
  for(let i=0;i<200;i++){
    if(kblGrowth(c,p,rho)<kblGrowth(d,p,rho))lo=c;else hi=d;
    c=hi-invPhi*(hi-lo);d=lo+invPhi*(hi-lo);}
  return (lo+hi)/2;}
function analyzeKellyBookLimits(p=0.55,rho=0.5,bankroll=10000,
    capPerBook=500,nBooks=1){
  if(!(p>0&&p<1)||bankroll<=0||capPerBook<=0||nBooks<1
     ||Math.floor(nBooks)!==nBooks)throw new Error("supuestos");
  const capFrac=nBooks*capPerBook/bankroll;
  const fOptimal=kblOptimal(p,rho);
  const fUsed=Math.min(fOptimal,capFrac);
  const fNaive=Math.max(0,2*p-1);
  const fNaiveCapped=Math.min(fNaive,capFrac);
  const growthFree=kblGrowth(fOptimal,p,rho);
  const growthUsed=kblGrowth(fUsed,p,rho);
  const ladder=[1,2,3,5].map((n)=>{
    const capN=n*capPerBook/bankroll;
    const fN=Math.min(fOptimal,capN);
    return {nBooks:n,capFrac:capN,fUsed:fN,
      growth:kblGrowth(fN,p,rho),binds:capN<fOptimal-1e-12};});
  return {p,rho,bankroll,capPerBook,nBooks,capFrac,
    capDollars:capFrac*bankroll,fOptimal,fUsed,
    stakeUsed:fUsed*bankroll,binds:capFrac<fOptimal-1e-12,
    booksToUnbind:Math.ceil(fOptimal*bankroll/capPerBook-1e-12),
    growthFree,growthUsed,
    growthRatio:growthFree>0?growthUsed/growthFree:1,
    fNaive,fNaiveCapped,growthNaive:kblGrowth(fNaive,p,rho),
    growthNaiveCapped:kblGrowth(fNaiveCapped,p,rho),ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBookLimits};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const rho=Number($("kbl-rho").value)/100;
    const n=Number($("kbl-books").value);
    $("val-kbl-rho").textContent="ρ="+fmt(rho,2)+" supuesta";
    $("val-kbl-books").textContent=n+(n===1?" casa":" casas");
    const a=analyzeKellyBookLimits(0.55,rho,10000,500,n);
    $("out-kbl-size").textContent="óptimo correlacionado "
      +fmt(a.fOptimal*100,2)+" %/apuesta → usado "
      +fmt(a.fUsed*100,2)+" % ($"+fmt(a.stakeUsed,0)
      +") con tope $"+fmt(a.capDollars,0);
    $("out-kbl-growth").textContent="crecimiento "
      +fmt(a.growthUsed*100,3)+" %/ronda, "
      +fmt(a.growthRatio*100)+" % del libre ("
      +fmt(a.growthFree*100,3)+" %)";
    $("out-kbl-naive").textContent="ingenuo 10,0 % sin tope: "
      +fmt(a.growthNaive*100,3)+" %/ronda · con tope: "
      +fmt(a.growthNaiveCapped*100,3)+" %";
    $("out-kbl-ladder").textContent=a.ladder.map((r)=>
      r.nBooks+" casas: "+fmt(r.fUsed*100,2)+"% (g "
      +fmt(r.growth*100,3)+"%)").join(" · ");
  }
  ["kbl-rho","kbl-books"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
