"use strict";
/* Reparto colectivo de ingresos, CBA (ola 25). ILUSTRATIVO
   etiquetado: ingresos, equipos y plantilla supuestos; sin
   convenio real. Idéntico a crossover/cba_revenue_split.py. */
const CBA_LADDER=[0.45,0.48,0.50,0.52,0.55];
function cbaSplit(revenue,share,teams,roster){
  const pool=revenue*share,cap=pool/teams;
  return {revenue,share,pool,owners:revenue-pool,
    capPerTeam:cap,avgPerPlayer:cap/roster};}
function analyzeCbaRevenueSplit(revenue=10000,share=0.50,
    shock=0,teams=30,roster=15,growth=0.05,years=10){
  if(revenue<=0||!(share>0&&share<1))throw new Error("supuestos");
  if(teams<1||roster<1||years<1||shock<=-1)
    throw new Error("supuestos");
  const main=cbaSplit(revenue,share,teams,roster);
  const shockedRevenue=revenue*(1+shock);
  const shocked=cbaSplit(shockedRevenue,share,teams,roster);
  let cumulativePool=0;
  for(let t=0;t<years;t++)
    cumulativePool+=revenue*(1+growth)**t*share;
  return {revenue,share,shock,teams,roster,growth,years,
    main,shocked,fixedCapShare:main.pool/shockedRevenue,
    onePpValue:revenue*0.01,onePpCap:revenue*0.01/teams,
    poolYearN:revenue*(1+growth)**years*share,
    cumulativePool,
    ladder:CBA_LADDER.map((s)=>cbaSplit(revenue,s,teams,roster))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCbaRevenueSplit,CBA_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const share=Number($("cba-share").value)/100;
    const shock=Number($("cba-shock").value)/100;
    $("val-cba-share").textContent=fmt(100*share)
      +" % supuesto para jugadores";
    $("val-cba-shock").textContent=(shock>=0?"+":"")
      +fmt(100*shock)+" % supuesto de ingresos";
    const a=analyzeCbaRevenueSplit(10000,share,shock);
    $("out-cba-main").textContent="fondo $"+fmt(a.main.pool)
      +" M, cap $"+fmt(a.main.capPerTeam,1)+" M/equipo, media $"
      +fmt(a.main.avgPerPlayer,1)+" M/jugador (ingresos "
      +"supuestos $10.000 M, 30 equipos, 15 por plantilla)";
    $("out-cba-pp").textContent="1 pp de reparto = $"
      +fmt(a.onePpValue)+" M = $"+fmt(a.onePpCap,2)
      +" M de cap por equipo; fondo acumulado 10 años (g=5 % "
      +"supuesto) $"+fmt(a.cumulativePool)+" M";
    $("out-cba-shock").textContent="con shock: cap $"
      +fmt(a.shocked.capPerTeam,1)+" M si la parte es fija; si "
      +"el cap quedara fijo, la parte subiría a "
      +fmt(100*a.fixedCapShare,1)+" %";
    $("out-cba-ladder").textContent=a.ladder.map((r)=>
      fmt(100*r.share)+" %: cap $"+fmt(r.capPerTeam,1)+" M")
      .join(" · ");
  }
  ["cba-share","cba-shock"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
