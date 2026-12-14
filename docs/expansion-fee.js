"use strict";
/* Cuota de expansión y dilución (ola 27). ILUSTRATIVO
   etiquetado: fondo, equipos, cuota y descuento supuestos.
   Idéntico a crossover/expansion_fee.py. */
const EF_LADDER=[500,1000,2000,4000,5625,8000];
function analyzeExpansionFee(pool=9000,teams=30,newTeams=2,
    fee=2000,discount=0.05,poolGrowth=0){
  if(pool<=0||teams<1||newTeams<1||fee<0)
    throw new Error("supuestos positivos");
  if(discount<=0)throw new Error("descuento positivo");
  const before=pool/teams;
  const after=pool*(1+poolGrowth)/(teams+newTeams);
  const annualLoss=before-after,pvLoss=annualLoss/discount;
  const feeShare=newTeams*fee/teams;
  const breakevenPool=pool*(teams+newTeams)/teams;
  return {pool,teams,newTeams,fee,discount,poolGrowth,
    perTeamBefore:before,perTeamAfter:after,
    dilutionPct:after/before-1,annualLoss,pvLoss,feeShare,
    netPv:feeShare-pvLoss,
    breakevenFee:poolGrowth===0?teams*pvLoss/newTeams:null,
    breakevenPool,breakevenPoolGrowth:breakevenPool/pool-1,
    ladder:EF_LADDER.map((f)=>{
      const share=newTeams*f/teams;
      return {fee:f,feeShare:share,netPv:share-pvLoss};}),
    feeCovers:feeShare>=pvLoss};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeExpansionFee,EF_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const fee=Number($("exf-fee").value);
    const growth=Number($("exf-growth").value)/100;
    $("val-exf-fee").textContent="$"+fmt(fee)+" M supuestos";
    $("val-exf-growth").textContent=fmt(100*growth)+" % supuesto";
    const a=analyzeExpansionFee(9000,30,2,fee,0.05,growth);
    $("out-exf-main").textContent="reparto por equipo $"
      +fmt(a.perTeamBefore)+" M → $"+fmt(a.perTeamAfter)
      +" M ("+fmt(100*a.dilutionPct,2)
      +" %); pérdida anual $"+fmt(a.annualLoss)
      +" M, valor presente $"+fmt(a.pvLoss)+" M";
    $("out-exf-fee").textContent="cada incumbente recibe $"
      +fmt(a.feeShare)+" M de cuota: neto en valor presente $"
      +fmt(a.netPv)+" M, "
      +(a.feeCovers?"la cuota compensa":"no compensa");
    $("out-exf-breakeven").textContent="equilibrio: cuota de $"
      +fmt(30*(300-9000/32)/0.05/2)
      +" M por equipo nuevo, o fondo creciendo "
      +fmt(100*a.breakevenPoolGrowth,2)+" % (a $"
      +fmt(a.breakevenPool)+" M) antes de repartir";
    $("out-exf-ladder").textContent=a.ladder.map((r)=>
      "cuota $"+fmt(r.fee)+" M: neto $"+fmt(r.netPv)+" M")
      .join(" · ");
  }
  ["exf-fee","exf-growth"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
