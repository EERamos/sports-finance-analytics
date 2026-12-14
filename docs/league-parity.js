"use strict";
/* Paridad de liga (ola 10), datos REALES derivados: nflverse open
   data (play-by-play nflfastR, CC-BY 4.0 salvo FTN no usado) vía repo
   hermano, temporada regular 2021-2025. Tabla derivada en
   docs/data/nfl_parity.json (python3 -m crossover --export-parity).
   Noll-Scully = SD(win%) / (0,5/sqrt(G)). */
const NFL_PARITY=[
 {season:2021,games:272,ties:1,sd:0.1669,ideal:0.1213,ns:1.376,gini:0.189,best:0.7647,worst:0.1765},
 {season:2022,games:271,ties:2,sd:0.1809,ideal:0.1215,ns:1.489,gini:0.200,best:0.8235,worst:0.1765},
 {season:2023,games:272,ties:0,sd:0.1591,ideal:0.1213,ns:1.312,gini:0.178,best:0.7647,worst:0.1176},
 {season:2024,games:272,ties:0,sd:0.2146,ideal:0.1213,ns:1.770,gini:0.245,best:0.8824,worst:0.1765},
 {season:2025,games:272,ties:1,sd:0.2004,ideal:0.1213,ns:1.653,gini:0.230,best:0.8235,worst:0.1765}
];
function parityAt(season,gamesPerTeam){
  const row=NFL_PARITY.find((r)=>r.season===season)||NFL_PARITY[4];
  const ideal=0.5/Math.sqrt(gamesPerTeam);
  return {...row,idealHypothetical:ideal,nsHypothetical:row.sd/ideal};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={NFL_PARITY,parityAt};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["lp-season","lp-games"];
  function render(){
    const season=Number($("lp-season").value);
    const games=Number($("lp-games").value);
    $("val-lp-season").textContent=season;
    $("val-lp-games").textContent=games+" partidos/equipo";
    const a=parityAt(season,games);
    $("out-lp-ns").textContent=fmt(a.ns,2);
    $("out-lp-sd").textContent=fmt(a.sd,3);
    $("out-lp-ideal").textContent=fmt(a.ideal,3);
    $("out-lp-gini").textContent=fmt(a.gini,3);
    $("out-lp-range").textContent=fmt(a.worst*100,0)+"–"+fmt(a.best*100,0)+" %";
    $("out-lp-hypo").textContent=fmt(a.nsHypothetical,2)+
      " (ideal "+fmt(a.idealHypothetical,3)+")";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
