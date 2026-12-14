"use strict";
/* Cobertura escalonada de un futuro de campeonato (ola 17).
   SIMULADOR ETIQUETADO: ninguna cuota real; trayectoria de
   probabilidad y margen son supuestos del lector, la aritmética
   es exacta e idéntica a crossover/futures_hedge.py. Por
   defecto: $100 a cuota 9,00, 4 rondas hasta p=68 %, margen
   5 %: la escalera bloquea +$222,6 apostando $577,4 en
   coberturas; cubrir todo en la ronda 1 bloquea solo +$18,2. */
function analyzeFuturesHedge(stake=100,odds0=9,rounds=4,
                             pFinal=0.68,margin=0.05){
  if(stake<=0)throw new Error("stake debe ser positivo");
  if(odds0<=1)throw new Error("odds0 debe ser > 1");
  if(rounds<1)throw new Error("rounds debe ser >= 1");
  const p0=1/odds0;
  if(!(p0<pFinal&&pFinal<1))
    throw new Error("p_final debe estar entre 1/odds0 y 1");
  if(!(margin>=0&&margin<1))
    throw new Error("margin debe estar en [0, 1)");
  const target=stake*odds0;
  const rows=[];
  let hedgeStaked=0,hedgeReturnIfOut=0;
  for(let r=1;r<=rounds;r++){
    const p=p0*Math.pow(pFinal/p0,r/rounds);
    const o=(1-margin)/(1-p);
    const h=target/(rounds*o);
    hedgeStaked+=h;
    hedgeReturnIfOut+=h*(o-1);
    rows.push({round:r,pTitle:p,hedgeOdds:o,hedgeStake:h,
      profitIfOutHere:-stake+hedgeReturnIfOut,
      lockedIfAllHere:stake*(odds0-1)-target/o,
      fullHedgeStakeHere:target/o});
  }
  const lockedLadder=stake*(odds0-1)-hedgeStaked;
  return {stake,odds0,rounds,p0,pFinal,margin,rows,
    totalHedgeStaked:hedgeStaked,lockedLadder,
    profitChampion:stake*(odds0-1)-hedgeStaked,
    profitNotChampion:-stake+hedgeReturnIfOut,
    lockedFirstRound:rows[0].lockedIfAllHere,
    lockedLastRound:rows[rows.length-1].lockedIfAllHere,
    unhedgedChampion:stake*(odds0-1),unhedgedOut:-stake};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeFuturesHedge};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const money=(x)=>(x<0?"−$":"+$")+fmt(Math.abs(x),1);
  function render(){
    const stake=Number($("fh-stake").value);
    const odds0=Number($("fh-odds").value)/10;
    const pFinal=Number($("fh-pfinal").value)/100;
    const margin=Number($("fh-margin").value)/100;
    $("val-fh-stake").textContent="$"+fmt(stake,0);
    $("val-fh-odds").textContent=fmt(odds0,1);
    $("val-fh-pfinal").textContent=fmt(pFinal*100,0)+" %";
    $("val-fh-margin").textContent=fmt(margin*100,0)+" %";
    let a;
    try{a=analyzeFuturesHedge(stake,odds0,4,pFinal,margin);}
    catch(e){$("out-fh-locked").textContent="supuestos fuera de rango";
      return;}
    $("out-fh-locked").textContent=money(a.lockedLadder)
      +" bloqueados si la escalera se completa";
    $("out-fh-staked").textContent="$"+fmt(a.totalHedgeStaked,1)
      +" en coberturas (capital inmovilizado)";
    $("out-fh-early").textContent=money(a.lockedFirstRound)
      +" todo en ronda 1 · "+money(a.lockedLastRound)
      +" si esperas a la última";
    $("out-fh-exit").textContent=a.rows.map((r)=>
      "cae tras R"+r.round+": "+money(r.profitIfOutHere)).join(" · ");
    $("out-fh-unhedged").textContent="sin cubrir: "
      +money(a.unhedgedChampion)+" campeón / "
      +money(a.unhedgedOut)+" si cae";
  }
  ["fh-stake","fh-odds","fh-pfinal","fh-margin"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
