"use strict";
/* Diseño de lotería del draft (ola 21). ILUSTRATIVO
   etiquetado: ninguna liga real; pesos (11-i)^alpha
   supuestos, DP exacto sobre subconjuntos. Idéntico a
   crossover/draft_lottery.py. */
function dlWeights(alpha,nTeams=10){
  if(alpha<0)throw new Error("alpha");
  return Array.from({length:nTeams},(_,i)=>
    Math.pow(nTeams-i,alpha));}
function dlPickProbs(alpha,nTeams=10,nDrawn=4){
  const w=dlWeights(alpha,nTeams);
  const total=w.reduce((s,x)=>s+x,0);
  const probs=Array.from({length:nTeams},
    ()=>Array(nTeams).fill(0));
  let dp=new Map([[0,1.0]]);
  for(let pick=0;pick<nDrawn;pick++){
    const nxt=new Map();
    for(const [mask,pMask] of dp){
      let drawnW=0;
      for(let i=0;i<nTeams;i++)if(mask>>i&1)drawnW+=w[i];
      for(let i=0;i<nTeams;i++){
        if(mask>>i&1)continue;
        const p=pMask*w[i]/(total-drawnW);
        probs[i][pick]+=p;
        const key=mask|(1<<i);
        nxt.set(key,(nxt.get(key)||0)+p);}}
    dp=nxt;}
  for(const [mask,pMask] of dp){
    const rest=[];
    for(let i=0;i<nTeams;i++)if(!(mask>>i&1))rest.push(i);
    rest.forEach((i,j)=>{probs[i][nDrawn+j]+=pMask;});}
  return probs;}
function analyzeDraftLottery(alpha=1.0){
  const probs=dlPickProbs(alpha);
  const rows=probs.map((pr,i)=>({
    teamRank:i+1,weight:dlWeights(alpha)[i],pFirst:pr[0],
    pTopDrawn:pr.slice(0,4).reduce((s,x)=>s+x,0),
    expectedPick:pr.reduce((s,x,j)=>s+(j+1)*x,0),probs:pr}));
  const flat=dlPickProbs(0.0);
  const ladder=[0,0.5,1,1.5,2].map((a)=>{
    const pr=dlPickProbs(a);
    const exp=pr.map((row)=>row.reduce((s,x,j)=>s+(j+1)*x,0));
    return {alpha:a,pFirstWorst:pr[0][0],expectedWorst:exp[0],
      tankingPremium:exp[4]-exp[0]};});
  return {alpha,rows,probs,pFirstWorst:rows[0].pFirst,
    expectedWorst:rows[0].expectedPick,
    expectedFifth:rows[4].expectedPick,
    tankingPremium:rows[4].expectedPick-rows[0].expectedPick,
    flatExpected:flat[0].reduce((s,x,j)=>s+(j+1)*x,0),ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDraftLottery};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const alpha=Number($("dl-alpha").value)/10;
    $("val-dl-alpha").textContent="α="+fmt(alpha,1)+" supuesto";
    const a=analyzeDraftLottery(alpha);
    $("out-dl-worst").textContent="peor récord: P(pick 1) "
      +fmt(a.pFirstWorst*100)+" % · P(salir en el sorteo) "
      +fmt(a.rows[0].pTopDrawn*100)+" %";
    $("out-dl-expected").textContent="pick esperado del peor "
      +fmt(a.expectedWorst,2)+" vs "+fmt(a.flatExpected,2)
      +" con sorteo plano";
    $("out-dl-tanking").textContent="prima de tanking 5→1: "
      +fmt(a.tankingPremium,2)+" picks esperados ("
      +fmt(a.expectedFifth,2)+" → "+fmt(a.expectedWorst,2)+")";
    $("out-dl-ladder").textContent=a.ladder.map((r)=>
      "α="+fmt(r.alpha,1)+": P(1) "+fmt(r.pFirstWorst*100,0)
      +"% prima "+fmt(r.tankingPremium,2)).join(" · ");
  }
  $("dl-alpha").addEventListener("input",render); render();
}
