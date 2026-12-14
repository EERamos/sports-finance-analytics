"use strict";
/* Financiamiento público de un estadio (ola 23).
   ILUSTRATIVO etiquetado: aporte, beneficio, tasa y hazard
   supuestos; anualidad con hazard como naming rights
   (ola 21). Idéntico a crossover/stadium_financing.py. */
function sfExpectedPv(first,growth,discount,years,hazard){
  let s=0;
  for(let t=0;t<years;t++)
    s+=first*Math.pow(1+growth,t)*Math.pow(1-hazard,t)
      /Math.pow(1+discount,t);
  return s;}
function analyzeStadiumFinancing(publicM=300,benefit=15,
    growth=0.02,discount=0.05,years=30,hazard=0.005,
    privateM=200){
  if(publicM<0||benefit<0||privateM<0||years<1
     ||Math.floor(years)!==years||!(hazard>=0&&hazard<1)
     ||discount<=-1||growth<=-1)throw new Error("supuestos");
  const pvBenefit=sfExpectedPv(benefit,growth,discount,years,
    hazard);
  const unitPv=sfExpectedPv(1,growth,discount,years,hazard);
  let nominalBenefit=0;
  for(let t=0;t<years;t++)
    nominalBenefit+=benefit*Math.pow(1+growth,t);
  const ladder=[0.03,0.05,0.07].map((r)=>{
    const pv=sfExpectedPv(benefit,growth,r,years,hazard);
    return {discount:r,pvBenefit:pv,npv:pv-publicM};});
  return {public:publicM,benefit,growth,discount,years,hazard,
    private:privateM,
    publicShare:publicM+privateM
      ?publicM/(publicM+privateM):0,
    pvBenefit,npv:pvBenefit-publicM,nominalBenefit,
    pvPerPublicDollar:publicM?pvBenefit/publicM:0,
    breakevenBenefit:unitPv?publicM/unitPv:0,
    breakevenPublic:pvBenefit,ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeStadiumFinancing};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const pub=Number($("sf-public").value);
    const discount=Number($("sf-discount").value)/10/100;
    $("val-sf-public").textContent="$"+fmt(pub,0)
      +" M supuesto";
    $("val-sf-discount").textContent=fmt(100*discount,1)
      +" % supuesta";
    const a=analyzeStadiumFinancing(pub,15,0.02,discount);
    $("out-sf-npv").textContent="VPN público $"
      +fmt(a.npv,1)+" M (PV beneficios $"+fmt(a.pvBenefit,1)
      +" M vs aporte $"+fmt(a.public,0)+" M)";
    $("out-sf-breakeven").textContent="beneficio de equilibrio $"
      +fmt(a.breakevenBenefit,2)+" M/año vs $"
      +fmt(a.benefit,0)+" M supuesto";
    $("out-sf-share").textContent="parte pública "
      +fmt(100*a.publicShare,0)+" % · $"
      +fmt(a.pvPerPublicDollar,2)+" de PV por $1 público";
    $("out-sf-ladder").textContent=a.ladder.map((r)=>
      "r="+fmt(100*r.discount,0)+" %: VPN $"+fmt(r.npv,1)
      +"M").join(" · ");
  }
  ["sf-public","sf-discount"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
