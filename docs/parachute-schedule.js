"use strict";
/* Calendario parachute de medios (ola 33). ILUSTRATIVO
   etiquetado: reparto, porcentajes y nomina supuestos,
   sin liga real. Identico a
   crossover/parachute_schedule.py. */
const PS_TOP=100,PS_SECOND=10,PS_DISCOUNT=0.08;
const PS_SCHEDULE=[0.55,0.45,0.20];
const PS_WAGE=70,PS_WAGE_CUT=0.40;
function analyzeParachuteSchedule(scale=1){
  if(scale<0) throw new Error("escala supuesta >= 0");
  const wageAfter=PS_WAGE*(1-PS_WAGE_CUT);
  const years=PS_SCHEDULE.map((pct,i)=>{
    const parachute=PS_TOP*pct*scale;
    const income=PS_SECOND+parachute;
    return {year:i+1,pct:pct*scale,parachute,income,
      advantage:income/PS_SECOND,
      wageCoverage:income/wageAfter,
      pv:parachute/Math.pow(1+PS_DISCOUNT,i+1)};});
  const pv=years.reduce((s,y)=>s+y.pv,0);
  return {scale,topShare:PS_TOP,secondShare:PS_SECOND,
    discount:PS_DISCOUNT,wage:PS_WAGE,wageCut:PS_WAGE_CUT,
    wageAfter,years,pvParachute:pv,year4Income:PS_SECOND,
    year4Coverage:PS_SECOND/wageAfter,
    cliffNoParachutePct:PS_SECOND/PS_TOP-1,
    cliffYear4Pct:years[2].income
      ?PS_SECOND/years[2].income-1:0,
    ladder:[0,0.5,1,1.5].map((x)=>({scale:x,
      pvParachute:PS_SCHEDULE.reduce((s,p,i)=>s
        +PS_TOP*p*x/Math.pow(1+PS_DISCOUNT,i+1),0)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeParachuteSchedule,PS_SCHEDULE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const scale=Number($("ps-scale").value)/100;
    const a=analyzeParachuteSchedule(scale);
    $("val-ps-scale").textContent="calendario supuesto "
      +fmt(scale*100,0)+" % del titular (55/45/20 % "
      +"supuestos de $100 M supuestos; segunda supuesta "
      +"$10 M)";
    $("out-ps-main").textContent="ingreso de medios "
      +"supuesto: "+a.years.map((y)=>"$"+fmt(y.income,0)
      +" M").join(" / ")+" y ano 4 supuesto $"
      +fmt(a.year4Income,0)+" M";
    $("out-ps-pv").textContent="PV supuesto del "
      +"parachute $"+fmt(a.pvParachute,1)+" M; ventaja "
      +"supuesta "+a.years.map((y)=>fmt(y.advantage,1)
      +"x").join(" / ");
    $("out-ps-wage").textContent="cobertura de nomina "
      +"supuesta ($"+fmt(a.wageAfter,0)+" M tras recorte "
      +"supuesto): "+a.years.map((y)=>
      fmt(y.wageCoverage*100,0)+" %").join(" / ")
      +" y ano 4 "+fmt(a.year4Coverage*100,0)+" %";
    $("out-ps-ladder").textContent=a.ladder.map((r)=>
      fmt(r.scale*100,0)+" %: PV supuesto $"
      +fmt(r.pvParachute,1)+" M").join(" · ");
  }
  $("ps-scale").addEventListener("input",render);
  render();
}
