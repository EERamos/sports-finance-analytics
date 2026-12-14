"use strict";
/* Suavizado del salary cap y escrow (ola 17). ILUSTRATIVO
   ETIQUETADO: ninguna liga ni ingreso real; trayectoria,
   reparto y tope de crecimiento son supuestos del lector.
   Idéntico a crossover/cap_smoothing.py. Por defecto: ingreso
   $10 mil M que salta +35 % el año 2, reparto 50 %, 30
   equipos, crecimiento del cap máx. 10 %: cap $166,7 M ->
   pool $225,0 M pero suavizado $183,3 M; escrow pico $2,71
   mil M el año 5 (37,1 % de la nómina), alcance el año 6. */
function analyzeCapSmoothing(baseRevenue=10,shock=0.35,
    growthAfter=0.03,share=0.5,teams=30,maxGrowth=0.1,years=8,
    escrowWithhold=0.1){
  if(baseRevenue<=0||teams<1||years<2)
    throw new Error("base_revenue/teams/years fuera de rango");
  if(!(share>0&&share<1))throw new Error("share debe estar en (0, 1)");
  if(maxGrowth<0||!(escrowWithhold>=0&&escrowWithhold<1))
    throw new Error("max_growth/escrow_withhold fuera de rango");
  if(shock<=-1||growthAfter<=-1)
    throw new Error("shock/growth_after deben ser > -1");
  const rows=[];
  let revenue=baseRevenue,smoothedCap=null,escrow=0;
  for(let year=1;year<=years;year++){
    if(year===2)revenue=revenue*(1+shock);
    else if(year>2)revenue=revenue*(1+growthAfter);
    const poolCap=share*revenue*1000/teams;
    if(smoothedCap===null)smoothedCap=poolCap;
    else if(poolCap>smoothedCap)
      smoothedCap=Math.min(poolCap,smoothedCap*(1+maxGrowth));
    else
      smoothedCap=Math.max(poolCap,smoothedCap*(1-maxGrowth));
    escrow+=(poolCap-smoothedCap)*teams/1000;
    let payout=0;
    if(escrow>0&&Math.abs(poolCap-smoothedCap)<0.5&&year>2){
      payout=escrow/3;escrow-=payout;}
    if(Math.abs(escrow)<1e-9)escrow=0;
    rows.push({year,revenue,poolCap,smoothedCap,
      escrowBalance:escrow,escrowPayout:payout,
      escrowPctPayroll:smoothedCap
        ?escrow*1000/(smoothedCap*teams):0});
  }
  const peak=rows.reduce((a,b)=>
    b.escrowBalance>a.escrowBalance?b:a);
  const catchRow=rows.slice(1).find((r)=>
    Math.abs(r.poolCap-r.smoothedCap)<0.5);
  return {baseRevenue,shock,growthAfter,share,teams,maxGrowth,
    escrowWithhold,rows,capYear1:rows[0].poolCap,
    poolCapYear2:rows[1].poolCap,
    smoothedCapYear2:rows[1].smoothedCap,
    escrowPeak:peak.escrowBalance,escrowPeakYear:peak.year,
    escrowPeakPctPayroll:peak.escrowPctPayroll,
    catchUpYear:catchRow?catchRow.year:null,
    escrowFinal:rows[rows.length-1].escrowBalance,
    withholdCoversPeak:escrowWithhold>=peak.escrowPctPayroll};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCapSmoothing};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const shock=Number($("cs-shock").value)/100;
    const maxGrowth=Number($("cs-growth").value)/100;
    const share=Number($("cs-share").value)/100;
    const withhold=Number($("cs-withhold").value)/100;
    $("val-cs-shock").textContent=(shock>=0?"+":"")
      +fmt(shock*100,0)+" % el año 2";
    $("val-cs-growth").textContent=fmt(maxGrowth*100,0)+" % anual";
    $("val-cs-share").textContent=fmt(share*100,0)+" % a jugadores";
    $("val-cs-withhold").textContent=fmt(withhold*100,0)
      +" % retenido";
    const a=analyzeCapSmoothing(10,shock,0.03,share,30,
                                maxGrowth,8,withhold);
    $("out-cs-cap").textContent="cap año 1 $"+fmt(a.capYear1,1)
      +" M → pool año 2 $"+fmt(a.poolCapYear2,1)
      +" M, suavizado $"+fmt(a.smoothedCapYear2,1)+" M";
    $("out-cs-escrow").textContent="escrow pico $"
      +fmt(a.escrowPeak,2)+" mil M (año "+a.escrowPeakYear+", "
      +fmt(a.escrowPeakPctPayroll*100,1)+" % de la nómina)";
    $("out-cs-catch").textContent=a.catchUpYear
      ?"el cap alcanza al pool el año "+a.catchUpYear
      :"el cap no alcanza al pool en 8 años";
    $("out-cs-withhold").textContent=a.withholdCoversPeak
      ?"la retención cubre el pico del escrow"
      :"la retención NO cubre el pico del escrow";
    $("out-cs-rows").textContent=a.rows.map((r)=>
      "año "+r.year+": pool $"+fmt(r.poolCap,0)
      +" / cap $"+fmt(r.smoothedCap,0)
      +" / escrow $"+fmt(r.escrowBalance,2)+" mil M").join(" · ");
  }
  ["cs-shock","cs-growth","cs-share","cs-withhold"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
