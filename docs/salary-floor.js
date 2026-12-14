"use strict";
/* Piso salarial y tanking (ola 29). ILUSTRATIVO etiquetado:
   ingreso, draft, piso y penalización supuestos.
   Idéntico a crossover/salary_floor.py. */
const SLF_FLOOR=90,SLF_LADDER=[0,0.10,0.25,1.0];
function slfRevenue(payroll){
  if(payroll<=0) throw new Error("supuestos");
  return 170+100*Math.log(payroll/SLF_FLOOR);}
function slfDraft(payroll){
  if(payroll<=0) throw new Error("supuestos");
  return 30*Math.exp(-(payroll-50)/40);}
function slfProfit(payroll,penalty=0){
  if(penalty<0) throw new Error("supuestos");
  return slfRevenue(payroll)+slfDraft(payroll)-payroll
    -penalty*Math.max(0,SLF_FLOOR-payroll);}
function slfOptimal(penalty=0){
  let bestPayroll=40,bestProfit=-Infinity;
  for(let i=0;i<=1600;i++){
    const p=40+i/10,v=slfProfit(p,penalty);
    if(v>bestProfit){bestProfit=v;bestPayroll=p;}}
  return {payroll:bestPayroll,profit:bestProfit};}
function analyzeSalaryFloor(penalty=0.10){
  const opt=slfOptimal(penalty),free=slfOptimal(0);
  const deriv=100/SLF_FLOOR-slfDraft(SLF_FLOOR)/40-1;
  return {penalty,floor:SLF_FLOOR,payroll:opt.payroll,
    profit:opt.profit,profitAtFloor:slfProfit(SLF_FLOOR,penalty),
    freePayroll:free.payroll,freeProfit:free.profit,
    tankingGain:free.profit-slfProfit(SLF_FLOOR,0),
    penaltyThreshold:Math.max(0,-deriv),
    profitTank60Penalty1:slfProfit(60,1),
    ladder:SLF_LADDER.map((pen)=>{
      const o=slfOptimal(pen);
      return {penalty:pen,payroll:o.payroll,profit:o.profit};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSalaryFloor,slfProfit,slfOptimal,
    SLF_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const pen=Number($("slf-penalty").value)/100;
    $("val-slf-penalty").textContent="$"+fmt(pen)
      +" supuesto por $1 bajo el piso supuesto de $90 M";
    const a=analyzeSalaryFloor(pen);
    $("out-slf-main").textContent="nómina óptima supuesta $"
      +fmt(a.payroll,1)+" M, beneficio $"+fmt(a.profit)
      +" M supuestos contra $"+fmt(a.profitAtFloor)
      +" M cumpliendo el piso";
    $("out-slf-tank").textContent="sin penalización tankear a $"
      +fmt(a.freePayroll,1)+" M gana $"+fmt(a.tankingGain)
      +" M supuestos; con penalización de $1 por $1, tankear a "
      +"$60 M deja $"+fmt(a.profitTank60Penalty1)+" M";
    $("out-slf-threshold").textContent="umbral: penalización "
      +"supuesta mayor que $"+fmt(a.penaltyThreshold,3)
      +" por $1 ya mueve el óptimo exactamente al piso";
    $("out-slf-ladder").textContent=a.ladder.map((r)=>
      "pen. $"+fmt(r.penalty)+": nómina $"+fmt(r.payroll,1)
      +" M, beneficio $"+fmt(r.profit)+" M").join(" · ");
  }
  $("slf-penalty").addEventListener("input",render);
  render();
}
