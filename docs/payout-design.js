"use strict";
/* Diseño de premios (ola 13). Ratings HIPOTÉTICOS (2.100 bajando por
   el paso del lector), cuadro sembrado de 8, DP exacto de etapas;
   bolsa 100 y convexidad r entre rondas. r=2 reproduce 40/20/10/5
   (ola 6): EV semilla 1 = 23,9 vs semilla 8 = 6,0. Mismas fórmulas
   que crossover/payout_design.py. */
const PAYOUT_SEED_ORDER=[0,7,3,4,1,6,2,5];
function payoutWinProb(a,b){return 1/(1+Math.pow(10,-(a-b)/400));}
function payoutStageProbs(step){
  const ratings=Array.from({length:8},(_,i)=>2100-step*i);
  let current=PAYOUT_SEED_ORDER.map((i)=>({[i]:1}));
  const rounds=[];
  while(current.length>1){
    const next=[];
    for(let k=0;k<current.length;k+=2){
      const dist={};
      for(const i in current[k]) for(const j in current[k+1]){
        const w=current[k][i]*current[k+1][j];
        const p=payoutWinProb(ratings[i],ratings[j]);
        dist[i]=(dist[i]||0)+w*p;
        dist[j]=(dist[j]||0)+w*(1-p);
      }
      next.push(dist);
    }
    current=next; rounds.push(current);
  }
  const reach=(r)=>{
    const out=new Array(8).fill(0);
    rounds[r].forEach((node)=>{
      for(const i in node) out[i]+=node[i];});
    return out;
  };
  return [reach(0),reach(1),reach(2)];
}
function analyzePayoutDesign(ratio=2,step=50,entryFee=10,pool=100){
  const [sf,fin,title]=payoutStageProbs(step);
  const base=pool/(4+2*ratio+ratio*ratio+ratio*ratio*ratio);
  const prizes={quarterfinalist:base,semifinalist:base*ratio,
    finalist:base*ratio*ratio,champion:base*ratio*ratio*ratio};
  const evs=title.map((t,i)=>t*prizes.champion
    +(fin[i]-t)*prizes.finalist+(sf[i]-fin[i])*prizes.semifinalist
    +(1-sf[i])*prizes.quarterfinalist);
  return {ratio,step,entryFee,pool,prizes,evs,evTop:evs[0],
    evBottom:evs[7],evRatio:evs[0]/evs[7],netTop:evs[0]-entryFee,
    netBottom:evs[7]-entryFee,championShare:prizes.champion/pool,
    titleTop:title[0],titleBottom:title[7]};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePayoutDesign};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=1)=>(x>0?"+":"")+fmt(x,d);
  const ids=["pd-ratio","pd-step","pd-fee"];
  function render(){
    const r=Number($("pd-ratio").value),
      step=Number($("pd-step").value), fee=Number($("pd-fee").value);
    $("val-pd-ratio").textContent="×"+fmt(r,1)+" por ronda";
    $("val-pd-step").textContent=fmt(step,0)+" pts Elo";
    $("val-pd-fee").textContent=fmt(fee,0)+" unidades";
    const a=analyzePayoutDesign(r,step,fee);
    $("out-pd-champ").textContent=fmt(a.prizes.champion)+" de 100";
    $("out-pd-ev").textContent=fmt(a.evTop)+" vs "+fmt(a.evBottom);
    $("out-pd-ratio").textContent=fmt(a.evRatio,1)+"×";
    $("out-pd-net-bottom").textContent=signed(a.netBottom)
      +" unidades";
    $("out-pd-net-top").textContent=signed(a.netTop)+" unidades";
    $("out-pd-split").textContent=fmt(a.prizes.champion,0)+"/"
      +fmt(a.prizes.finalist,0)+"/"+fmt(a.prizes.semifinalist,0)
      +"/"+fmt(a.prizes.quarterfinalist,0);
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
