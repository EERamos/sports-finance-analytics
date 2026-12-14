"use strict";
/* Kelly con retiros fijos (ola 23). SIMULACIÓN etiquetada:
   p, cuota, bankroll y retiros supuestos; mulberry32 idéntico
   a crossover/kelly_withdrawals.py. */
function kwMulberry32(seed){
  let state=seed>>>0;
  return function(){
    state=(state+0x6d2b79f5)>>>0;
    let t=state;
    t=Math.imul(t^(t>>>15),t|1);
    t^=t+Math.imul(t^(t>>>7),t|61);
    return ((t^(t>>>14))>>>0)/4294967296;};}
function simulateKellyWithdrawals(f=0.05,withdrawal=500,p=0.55,
    odds=2,bankroll=10000,nBets=250,every=25,paths=2000,
    seed=42){
  if(!(f>=0&&f<1)||withdrawal<0||bankroll<=0||nBets<1
     ||every<1||paths<1||!(p>0&&p<1)||odds<=1)
    throw new Error("supuestos");
  const rng=kwMulberry32(seed);
  const finals=[],totals=[];
  let ruined=0,shortfall=0,withdrawnSum=0;
  const ruinLevel=0.1*bankroll;
  for(let i=0;i<paths;i++){
    let bal=bankroll,withdrawn=0,hitRuin=false,missed=false;
    for(let t=1;t<=nBets;t++){
      bal*=rng()<p?(1+f*(odds-1)):(1-f);
      if(bal<=ruinLevel)hitRuin=true;
      if(withdrawal>0&&t%every===0&&t<nBets){
        const take=Math.min(withdrawal,bal);
        if(take<withdrawal)missed=true;
        bal-=take;withdrawn+=take;
        if(bal<=ruinLevel)hitRuin=true;}}
    finals.push(bal);totals.push(bal+withdrawn);
    withdrawnSum+=withdrawn;
    if(hitRuin)ruined++;
    if(missed)shortfall++;}
  const fs=[...finals].sort((a,b)=>a-b);
  const ts=[...totals].sort((a,b)=>a-b);
  return {f,withdrawal,p,odds,bankroll,nBets,every,paths,
    nWithdrawals:Math.floor((nBets-1)/every),
    ruinProb:ruined/paths,shortfallProb:shortfall/paths,
    medianFinal:fs[Math.floor(paths/2)],
    meanFinal:finals.reduce((a,b)=>a+b,0)/paths,
    p10Final:fs[Math.floor(0.1*paths)],
    medianTotal:ts[Math.floor(paths/2)],
    avgWithdrawn:withdrawnSum/paths};}
function analyzeKellyWithdrawals(f=0.05,withdrawal=500,p=0.55,
    odds=2,bankroll=10000,nBets=250,every=25,paths=2000,
    seed=42){
  const ladder=[0,250,500,1000].map((w)=>
    simulateKellyWithdrawals(f,w,p,odds,bankroll,nBets,every,
      paths,seed));
  let main=ladder.find((r)=>r.withdrawal===withdrawal);
  if(!main)main=simulateKellyWithdrawals(f,withdrawal,p,odds,
    bankroll,nBets,every,paths,seed);
  const base=ladder[0];
  return {main,base,ladder,
    ruinDelta:main.ruinProb-base.ruinProb,
    medianRatio:base.medianFinal
      ?main.medianFinal/base.medianFinal:0,
    kellyFull:(p*odds-1)/(odds-1)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyWithdrawals,
    simulateKellyWithdrawals};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const f=Number($("kw-f").value)/100;
    const w=Number($("kw-w").value);
    $("val-kw-f").textContent=fmt(100*f,0)+" % supuesto";
    $("val-kw-w").textContent="$"+fmt(w)+" supuesto";
    const a=analyzeKellyWithdrawals(f,w);
    $("out-kw-ruin").textContent="ruina práctica "
      +fmt(100*a.main.ruinProb,1)+" % con retiros vs "
      +fmt(100*a.base.ruinProb,1)+" % sin retiros";
    $("out-kw-median").textContent="mediana final $"
      +fmt(a.main.medianFinal)+" vs $"+fmt(a.base.medianFinal)
      +" sin retiros";
    $("out-kw-total").textContent="retirado medio $"
      +fmt(a.main.avgWithdrawn)+" · mediana final+retirado $"
      +fmt(a.main.medianTotal);
    $("out-kw-ladder").textContent=a.ladder.map((r)=>
      "$"+fmt(r.withdrawal)+": ruina "
      +fmt(100*r.ruinProb,1)+" %, mediana $"
      +fmt(r.medianFinal)).join(" · ");
  }
  ["kw-f","kw-w"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
