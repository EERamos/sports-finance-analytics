"use strict";
/* Amortización de una PSL (ola 26). ILUSTRATIVO etiquetado:
   precio, plazo, abono, descuento y partidos supuestos;
   ningún equipo ni estadio real. Idéntico a
   crossover/psl_amortization.py. */
const PSL_LADDER=[10,20,30,40];
function pslAnnuityFactor(rate,years){
  if(years<1||rate<0)throw new Error("años/tasa");
  if(rate===0)return 1/years;
  return rate/(1-Math.pow(1+rate,-years));}
function pslTermRow(price,rate,years){
  return {years,straightLine:price/years,
    equivalentAnnual:price*pslAnnuityFactor(rate,years)};}
function analyzePslAmortization(price=25000,years=30,rate=0.05,
    ticket=2000,ticketGrowth=0.03,games=10,resaleYear=10,
    resalePrice=25000,loanRate=0.08,loanYears=10){
  if(price<0||ticket<0||games<1)throw new Error("supuestos");
  if(resaleYear<1||resalePrice<0)throw new Error("supuestos");
  const main=pslTermRow(price,rate,years);
  let pvTickets=0;
  for(let t=1;t<=years;t++)
    pvTickets+=ticket*Math.pow(1+ticketGrowth,t-1)
      /Math.pow(1+rate,t);
  const netPvResale=price-resalePrice/Math.pow(1+rate,resaleYear);
  const eacHolding=netPvResale
    *pslAnnuityFactor(rate,resaleYear);
  const breakevenResale=price*Math.pow(1+rate,resaleYear);
  const loanPayment=price*pslAnnuityFactor(loanRate,loanYears);
  return {price,years,rate,ticket,ticketGrowth,games,main,
    pvTickets,pvTotal:price+pvTickets,
    costPerGameYear1:(main.equivalentAnnual+ticket)/games,
    resaleYear,resalePrice,netPvResale,eacHolding,
    breakevenResale,loanRate,loanYears,loanPayment,
    loanInterestTotal:loanPayment*loanYears-price,
    ladder:PSL_LADDER.map((n)=>pslTermRow(price,rate,n))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePslAmortization,PSL_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const price=Number($("psl-price").value);
    const rate=Number($("psl-rate").value)/100;
    $("val-psl-price").textContent="$"+fmt(price)+" supuesta";
    $("val-psl-rate").textContent=fmt(100*rate,1)
      +" % supuesto";
    const a=analyzePslAmortization(price,30,rate);
    $("out-psl-main").textContent="línea recta $"
      +fmt(a.main.straightLine)+"/año contra costo anual "
      +"equivalente $"+fmt(a.main.equivalentAnnual)
      +"/año a 30 años supuestos";
    $("out-psl-total").textContent="valor presente total con "
      +"abono supuesto: $"+fmt(a.pvTotal)+"; primer año $"
      +fmt(a.costPerGameYear1)+" por partido supuesto "
      +"(10 en casa)";
    $("out-psl-resale").textContent="revender a los 10 años "
      +"supuestos al mismo nominal deja $"
      +fmt(a.eacHolding)+"/año; recuperar en valor presente "
      +"exige vender a $"+fmt(a.breakevenResale);
    $("out-psl-ladder").textContent=a.ladder.map((r)=>
      r.years+" años: $"+fmt(r.equivalentAnnual)+"/año")
      .join(" · ")+" · financiar al 8 % supuesto a 10 años: $"
      +fmt(a.loanPayment)+"/año";
  }
  ["psl-price","psl-rate"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
