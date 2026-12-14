"use strict";
/* Subasta de naming rights: reserva (ola 30). ILUSTRATIVO
   etiquetado: valores uniformes y Vmax supuestos.
   Idéntico a crossover/naming_auction.py. */
const NA_VMAX=200,NA_LADDER_N=[2,3,5,8];
function naRevenue(n,reserve){
  if(n<1||reserve<0) throw new Error("supuestos");
  if(reserve>=NA_VMAX) return 0;
  const x=reserve/NA_VMAX;
  if(n===1) return reserve*(1-x);
  const steps=2000;let total=0;
  for(let i=0;i<=steps;i++){
    const y=reserve+(NA_VMAX-reserve)*i/steps;
    const cdf=y/NA_VMAX;
    const pdf=n*(n-1)*Math.pow(cdf,n-2)*(1-cdf)/NA_VMAX;
    const w=(i===0||i===steps)?1:(i%2?4:2);
    total+=w*y*pdf;}
  total*=(NA_VMAX-reserve)/steps/3;
  return total+reserve*n*Math.pow(x,n-1)*(1-x);}
function naNoSale(n,reserve){
  if(n<1||reserve<0) throw new Error("supuestos");
  return Math.pow(Math.min(reserve/NA_VMAX,1),n);}
function analyzeNamingAuction(nBidders=3,reserveShare=0.5){
  if(reserveShare<0||reserveShare>1) throw new Error("reserva");
  const reserve=reserveShare*NA_VMAX;
  return {nBidders,vmax:NA_VMAX,reserve,
    expectedRevenue:naRevenue(nBidders,reserve),
    revenueNoReserve:naRevenue(nBidders,0),
    optimalReserve:NA_VMAX/2,
    revenueOptimal:naRevenue(nBidders,NA_VMAX/2),
    noSaleProb:naNoSale(nBidders,reserve),
    ladder:NA_LADDER_N.map((n)=>({nBidders:n,
      revenueNoReserve:naRevenue(n,0),
      revenueOptimal:naRevenue(n,NA_VMAX/2),
      noSaleOptimal:naNoSale(n,NA_VMAX/2)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeNamingAuction,naRevenue,naNoSale,
    NA_VMAX,NA_LADDER_N};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const n=Number($("na-n").value);
    $("val-na-n").textContent=n+" postores supuestos, valor "
      +"uniforme U[0, $200 M supuestos]";
    const a=analyzeNamingAuction(n,0.5);
    $("out-na-main").textContent="reserva óptima $"
      +fmt(a.optimalReserve,0)+" M supuestos (= Vmax/2, sea cual "
      +"sea n): ingreso esperado $"+fmt(a.revenueOptimal)
      +" M supuestos";
    $("out-na-vs").textContent="sin reserva: $"
      +fmt(a.revenueNoReserve)+" M supuestos; la reserva aporta $"
      +fmt(a.revenueOptimal-a.revenueNoReserve)+" M supuestos";
    $("out-na-nosale").textContent="precio del piso: P(no vender) = "
      +fmt(a.noSaleProb*100,1)+" % con la reserva óptima";
    $("out-na-ladder").textContent=a.ladder.map((r)=>
      "n="+r.nBidders+": $"+fmt(r.revenueNoReserve)+" → $"
      +fmt(r.revenueOptimal)+" M (no vender "
      +fmt(r.noSaleOptimal*100,1)+" %)").join(" · ");
  }
  $("na-n").addEventListener("input",render);
  render();
}
