"use strict";
/* Piso dinámico de reventa (ola 20). ILUSTRATIVO etiquetado:
   ningún equipo ni plataforma real; misma demanda isoelástica
   supuesta de la ola 11. Idéntico a crossover/resale_floor.py. */
function rfClearing(face,multiplier,elasticity){
  return face*Math.pow(26000*multiplier/20000,1/elasticity);}
function analyzeResaleFloor(demandMultiplier=0.6,floorPct=1.0,
    platformFee=0.15,face=50,elasticity=1.4){
  if(demandMultiplier<=0||floorPct<=0||face<=0
     ||!(platformFee>=0&&platformFee<1)||elasticity<=1)
    throw new Error("rango");
  const clearing=rfClearing(face,demandMultiplier,elasticity);
  const floor=face*floorPct;
  const price=Math.max(floor,clearing);
  const sellThrough=price>clearing
    ?Math.min(1,Math.pow(price/clearing,-elasticity)):1;
  const sellerNet=price*(1-platformFee)*sellThrough;
  const dynamicNet=clearing*(1-platformFee);
  const ladder=[0.4,0.6,0.8,1.0,1.3].map((m)=>{
    const c=rfClearing(face,m,elasticity);
    const pr=Math.max(floor,c);
    const sell=pr>c?Math.min(1,Math.pow(pr/c,-elasticity)):1;
    return {multiplier:m,clearing:c,sellThrough:sell,
      sellerNet:pr*(1-platformFee)*sell,floorBinds:floor>c};});
  return {face,floor,floorPct,demandMultiplier,platformFee,
    elasticity,clearing,price,floorBinds:floor>clearing,
    sellThrough,unsoldShare:1-sellThrough,sellerNet,
    dynamicFloor:Math.min(floor,clearing),
    dynamicSellerNet:dynamicNet,
    dynamicGain:dynamicNet-sellerNet,
    dynamicGainPct:sellerNet>0?dynamicNet/sellerNet-1:0,
    ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeResaleFloor};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const m=Number($("rf-m").value)/100;
    const floorPct=Number($("rf-floor").value)/100;
    const fee=Number($("rf-fee").value)/100;
    $("val-rf-m").textContent="×"+fmt(m,2)+" supuesta";
    $("val-rf-floor").textContent=fmt(floorPct*100,0)
      +" % del facial";
    $("val-rf-fee").textContent=fmt(fee*100,0)+" % supuesta";
    const a=analyzeResaleFloor(m,floorPct,fee);
    $("out-rf-price").textContent="clearing $"+fmt(a.clearing,2)
      +" → precio $"+fmt(a.price,2)
      +(a.floorBinds?" (el piso muerde)":" (piso irrelevante)");
    $("out-rf-sell").textContent="se vende "
      +fmt(a.sellThrough*100)+" % · sin vender "
      +fmt(a.unsoldShare*100)+" %";
    $("out-rf-net").textContent="vendedor neto $"
      +fmt(a.sellerNet,2)+" vs piso dinámico $"
      +fmt(a.dynamicSellerNet,2)+" (+"
      +fmt(a.dynamicGainPct*100)+" %)";
    $("out-rf-ladder").textContent=a.ladder.map((r)=>
      "m ×"+fmt(r.multiplier,1)+": clearing $"+fmt(r.clearing,0)
      +" vende "+fmt(r.sellThrough*100,0)+"%").join(" · ");
  }
  ["rf-m","rf-floor","rf-fee"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
