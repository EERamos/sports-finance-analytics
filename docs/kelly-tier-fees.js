"use strict";
/* Kelly por tramos con comisiones (ola 40).
   SIMULADOR etiquetado: comision supuesta por tramo
   supuesto y costo fijo supuesto $1. Identico a
   crossover/kelly_tier_fees.py. */
const KTF_P=0.55,KTF_ODDS=2.0,KTF_FIXED=1.0;
const KTF_TIERS=[[0,0.05],[1000,0.03],[5000,0.015]];
const KTF_LADDER=[250,500,999,1000,2500,4999,5000,10000];
function ktfCommission(bankroll){
  if(!(bankroll>0)) throw new Error("bankroll supuesto positivo");
  let comm=KTF_TIERS[0][1];
  for(const [floor,value] of KTF_TIERS)
    if(bankroll>=floor) comm=value;
  return comm;}
function ktfGrowth(f,bankroll,commission,fixed=KTF_FIXED){
  const b=(KTF_ODDS-1)*(1-commission),c=fixed/bankroll;
  const win=1+f*b-c,loss=1-f-c;
  if(win<=0||loss<=0) return -Infinity;
  return KTF_P*Math.log(win)+(1-KTF_P)*Math.log(loss);}
function ktfOptimal(bankroll,commission=null,fixed=KTF_FIXED){
  if(!(bankroll>0)) throw new Error("bankroll supuesto positivo");
  if(commission===null) commission=ktfCommission(bankroll);
  let bestF=0,bestG=ktfGrowth(0,bankroll,commission,fixed);
  for(let i=1;i<=2000;i++){
    const f=i*0.0001,g=ktfGrowth(f,bankroll,commission,fixed);
    if(g>bestG){bestF=f;bestG=g;}}
  return {bankroll,commission,fStar:bestF,
    stake:bestF*bankroll,growth:bestG};}
function analyzeKellyTierFees(bankroll=1000){
  const chosen=ktfOptimal(bankroll);
  const ladder=KTF_LADDER.map((b)=>ktfOptimal(b));
  return {bankroll,chosen,ladder,
    noFee:ktfOptimal(10000,0,0),
    breakevenCommission:1-(1-KTF_P)/KTF_P,
    cliff1000:ladder[3].stake/ladder[2].stake-1,
    cliff5000:ladder[6].stake/ladder[5].stake-1};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyTierFees};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const bankroll=Number($("ktf-bankroll").value);
    const a=analyzeKellyTierFees(bankroll);
    $("val-ktf-bankroll").textContent="bankroll supuesto $"
      +fmt(bankroll,0)+" supuestos";
    $("out-ktf-main").textContent="comision supuesta "
      +fmt(a.chosen.commission*100,1)+"% supuesta: f* "
      +"supuesta "+fmt(a.chosen.fStar*100)+"% supuesta, "
      +"stake supuesto $"+fmt(a.chosen.stake)+" supuestos, "
      +"g supuesto "+fmt(a.chosen.growth*100,3)
      +"% supuesto/apuesta supuesta";
    $("out-ktf-cliff").textContent="acantilado supuesto: "
      +"$999 supuestos stake supuesto $"
      +fmt(a.ladder[2].stake)+" supuestos, $1.000 supuestos "
      +"$"+fmt(a.ladder[3].stake)+" supuestos (+"
      +fmt(a.cliff1000*100,1)+"% supuesto); comision "
      +"supuesta que mata la ventaja supuesta: "
      +fmt(a.breakevenCommission*100)+" % supuesta";
    $("out-ktf-nofee").textContent="sin comisiones "
      +"supuestas: f* supuesta "+fmt(a.noFee.fStar*100)
      +"% supuesta, g supuesto "+fmt(a.noFee.growth*100,3)
      +"% supuesto/apuesta supuesta";
    $("out-ktf-ladder").textContent=a.ladder.map((r)=>
      "$"+fmt(r.bankroll,0)+" supuestos: f* supuesta "
      +fmt(r.fStar*100)+"% supuesta, g supuesto "
      +fmt(r.growth*100,3)+"% supuesto").join(" · ");
  }
  $("ktf-bankroll").addEventListener("input",render);
  render();
}
