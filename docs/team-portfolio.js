"use strict";
/* Portafolio de equipos entre ligas (ola 16). ILUSTRATIVO:
   correlaciones inventadas y etiquetadas, ninguna liga real.
   Bloques equicorrelacionados, pesos iguales, fórmula exacta
   idéntica a crossover/team_portfolio.py. N=20, L=4,
   rho dentro 0,30 / entre 0,05 supuestos: sigma 0,38x y 6,8
   apuestas efectivas vs 0,58x en una sola liga. */
function tpVarFactor(n,leagues,rhoSame,rhoCross){
  const m=n/leagues;
  return (1+(m-1)*rhoSame+(n-m)*rhoCross)/n;}
function analyzeTeamPortfolio(nTeams=20,leagues=4,rhoSame=0.30,rhoCross=0.05){
  if(leagues<1||leagues>nTeams)throw new Error("1 <= ligas <= equipos");
  if(!(rhoCross>=0&&rhoCross<=rhoSame&&rhoSame<1))
    throw new Error("0 <= rho entre <= rho dentro < 1");
  const vf=tpVarFactor(nTeams,leagues,rhoSame,rhoCross);
  const one=tpVarFactor(nTeams,1,rhoSame,rhoCross);
  return {nTeams,leagues,rhoSame,rhoCross,
    sigmaRatio:Math.sqrt(vf),effectiveBets:1/vf,
    oneLeagueSigmaRatio:Math.sqrt(one),oneLeagueEffective:1/one,
    independentSigmaRatio:1/Math.sqrt(nTeams),
    floorSigmaRatio:Math.sqrt(rhoCross)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTeamPortfolio};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const n=Number($("tp-n").value);
    let leagues=Number($("tp-leagues").value);
    if(leagues>n)leagues=n;
    const rhoSame=Number($("tp-same").value)/100;
    let rhoCross=Number($("tp-cross").value)/100;
    if(rhoCross>rhoSame)rhoCross=rhoSame;
    $("val-tp-n").textContent=n+" equipos";
    $("val-tp-leagues").textContent=leagues+" ligas";
    $("val-tp-same").textContent="ρ = "+fmt(rhoSame,2)+" supuesta";
    $("val-tp-cross").textContent="ρ = "+fmt(rhoCross,2)+" supuesta";
    const a=analyzeTeamPortfolio(n,leagues,rhoSame,rhoCross);
    $("out-tp-sigma").textContent=fmt(a.sigmaRatio,2)+"× σ de un equipo";
    $("out-tp-eff").textContent=fmt(a.effectiveBets)+" apuestas efectivas";
    $("out-tp-one").textContent=fmt(a.oneLeagueSigmaRatio,2)+"× σ ("
      +fmt(a.oneLeagueEffective)+" efectivas)";
    $("out-tp-ind").textContent=fmt(a.independentSigmaRatio,2)
      +"× σ si fueran independientes";
    $("out-tp-floor").textContent=fmt(a.floorSigmaRatio,2)
      +"× σ (suelo con infinitos equipos: √ρ entre ligas)";
  }
  ["tp-n","tp-leagues","tp-same","tp-cross"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
