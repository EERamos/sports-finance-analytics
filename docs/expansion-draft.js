"use strict";
/* Draft de expansión: valor de proteger (ola 22). ILUSTRATIVO
   etiquetado: plantilla, valores y necesidades supuestos;
   lista óptima exacta por enumeración de subconjuntos.
   Idéntico a crossover/expansion_draft.py. */
const ED_ROSTER=[[40,1],[36,0.9],[33,1.1],[30,0.8],[27,1.2],
  [24,0.7],[21,1.3],[18,0.6],[15,1.6],[12,0.5],[10,1.8],
  [8,0.4],[6,2],[5,0.3],[4,2.2]];
function edValues(needScale){
  const home=ED_ROSTER.map(([v])=>v);
  const rival=ED_ROSTER.map(([v,n])=>v*(1+needScale*(n-1)));
  return [home,rival];}
function edOutcome(protectedSet,home,rival){
  let taken=-1;
  for(let i=0;i<home.length;i++){
    if(protectedSet.has(i))continue;
    if(taken<0||rival[i]>rival[taken])taken=i;}
  return [taken,home[taken]];}
function edCombinations(n,k){
  const out=[],cur=[];
  (function rec(start){
    if(cur.length===k){out.push([...cur]);return;}
    for(let i=start;i<n;i++){cur.push(i);rec(i+1);cur.pop();}
  })(0);
  return out;}
function edOptimal(k,needScale){
  if(k<0||k>=ED_ROSTER.length||Math.floor(k)!==k
     ||needScale<0)throw new Error("K/dispersión");
  const [home,rival]=edValues(needScale);
  let best=null;
  for(const prot of edCombinations(home.length,k)){
    const [taken,loss]=edOutcome(new Set(prot),home,rival);
    const protSum=prot.reduce((s,i)=>s+home[i],0);
    const key=[loss,-protSum,...prot];
    if(!best||key.some((v,i)=>v!==best.key[i])
       &&key[key.findIndex((v,i)=>v!==best.key[i])]
        <best.key[key.findIndex((v,i)=>v!==best.key[i])])
      best={key,prot,taken,loss};}
  return {protected:best.prot,taken:best.taken,loss:best.loss};}
function analyzeExpansionDraft(k=7,needScale=1){
  const [home,rival]=edValues(needScale);
  const opt=edOptimal(k,needScale);
  const naiveProt=Array.from({length:k},(_,i)=>i);
  const [naiveTaken,naiveLoss]=edOutcome(new Set(naiveProt),
    home,rival);
  const ladder=[];
  for(let kk=3;kk<=12;kk++){
    const o=edOptimal(kk,needScale);
    ladder.push({k:kk,loss:o.loss,taken:o.taken+1,
      marginalNext:null});}
  ladder.forEach((row,i)=>{
    row.marginalNext=i+1<ladder.length
      ?row.loss-ladder[i+1].loss:null;});
  return {k,needScale,
    roster:home.map((v,i)=>({player:i+1,homeValue:v,
      rivalValue:rival[i]})),
    protected:opt.protected.map((i)=>i+1),taken:opt.taken+1,
    loss:opt.loss,naiveProtected:naiveProt.map((i)=>i+1),
    naiveTaken:naiveTaken+1,naiveLoss,
    saving:naiveLoss-opt.loss,
    exposedButKept:home.map((v,i)=>i).filter((i)=>
      !opt.protected.includes(i)&&i!==opt.taken
      &&home[i]>opt.loss).map((i)=>i+1),
    ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeExpansionDraft};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const k=Number($("ed-k").value);
    const scale=Number($("ed-scale").value)/10;
    $("val-ed-k").textContent="proteger "+k+" de 15 supuestos";
    $("val-ed-scale").textContent="dispersión ×"+fmt(scale,1);
    const a=analyzeExpansionDraft(k,scale);
    $("out-ed-loss").textContent="pérdida óptima $"
      +fmt(a.loss,0)+" M (se llevan al "+a.taken
      +") vs ingenua $"+fmt(a.naiveLoss,0)+" M (al "
      +a.naiveTaken+")";
    $("out-ed-list").textContent="protegidos óptimos: "
      +a.protected.join(", ")+" · expuestos que se quedan: "
      +(a.exposedButKept.join(", ")||"ninguno");
    $("out-ed-saving").textContent="ahorro vs ingenua $"
      +fmt(a.saving,0)+" M supuestos";
    $("out-ed-ladder").textContent=a.ladder.map((r)=>
      "K="+r.k+": $"+fmt(r.loss,0)+"M"
      +(r.marginalNext===null?"":" (cupo +$"
        +fmt(r.marginalNext,0)+"M)")).join(" · ");
  }
  ["ed-k","ed-scale"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
