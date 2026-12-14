"use strict";
/* Comisiones del agente (ola 11), metodología + ejemplo
   ILUSTRATIVO: ofertas A (5 años, $100 M, $50 M garantizados) y B
   (4 años, $80 M, $70 M garantizados). La base de la comisión
   (nominal / garantizado / PV esperado) cambia qué oferta le
   conviene al agente. Ningún atleta/agente real ni tasa «típica».
   Mismas fórmulas que crossover/agent_fees.py. */
const AGENT_OFFERS={A:{years:5,nominal:100,guaranteed:50},
                    B:{years:4,nominal:80,guaranteed:70}};
function agentOffer(o,feeRate,discount,pPaid){
  const annual=o.nominal/o.years, guarAnnual=o.guaranteed/o.years;
  const expectedAnnual=guarAnnual+pPaid*(annual-guarAnnual);
  let pv=0;
  for(let t=1;t<=o.years;t++)
    pv+=expectedAnnual/Math.pow(1+discount,t);
  return {years:o.years,nominal:o.nominal,guaranteed:o.guaranteed,
    expectedAnnual,pvExpected:pv,feeOnNominal:feeRate*o.nominal,
    feeOnGuaranteed:feeRate*o.guaranteed,feeOnPv:feeRate*pv,
    feePvAsPaid:feeRate*pv,athletePvNetOfFee:pv-feeRate*pv};
}
function analyzeAgentFees(feeRate=0.03,discount=0.08,pPaid=0.5){
  const A=agentOffer(AGENT_OFFERS.A,feeRate,discount,pPaid);
  const B=agentOffer(AGENT_OFFERS.B,feeRate,discount,pPaid);
  const pref=(x,y)=>y>x?"B":"A";
  return {A,B,athletePrefers:pref(A.pvExpected,B.pvExpected),
    feeNominalPrefers:pref(A.feeOnNominal,B.feeOnNominal),
    feeGuaranteedPrefers:pref(A.feeOnGuaranteed,B.feeOnGuaranteed),
    feePvPrefers:pref(A.feeOnPv,B.feeOnPv)};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAgentFees,AGENT_OFFERS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["af-rate","af-discount","af-ppaid"];
  function render(){
    const rate=Number($("af-rate").value)/10/100;
    const discount=Number($("af-discount").value)/100;
    const pPaid=Number($("af-ppaid").value)/100;
    $("val-af-rate").textContent=fmt(rate*100,1)+" %";
    $("val-af-discount").textContent=fmt(discount*100,0)+" %";
    $("val-af-ppaid").textContent=fmt(pPaid*100,0)+" %";
    const a=analyzeAgentFees(rate,discount,pPaid);
    $("out-af-pv-a").textContent="$"+fmt(a.A.pvExpected)+" M";
    $("out-af-pv-b").textContent="$"+fmt(a.B.pvExpected)+" M";
    $("out-af-athlete").textContent="Oferta "+a.athletePrefers;
    $("out-af-fee-nominal").textContent="$"+fmt(a.A.feeOnNominal,2)
      +" M vs $"+fmt(a.B.feeOnNominal,2)+" M → "+a.feeNominalPrefers;
    $("out-af-fee-guar").textContent="$"+fmt(a.A.feeOnGuaranteed,2)
      +" M vs $"+fmt(a.B.feeOnGuaranteed,2)+" M → "
      +a.feeGuaranteedPrefers;
    $("out-af-fee-pv").textContent="$"+fmt(a.A.feeOnPv,2)
      +" M vs $"+fmt(a.B.feeOnPv,2)+" M → "+a.feePvPrefers;
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
