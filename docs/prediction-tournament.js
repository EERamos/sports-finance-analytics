"use strict";
/* Torneo de predicción (ola 10), SIMULACIÓN etiquetada, campo de 12:
   1 hábil honesto, 10 débiles honestos, 1 débil extremo. Premio al
   ganador premia varianza en torneos cortos. mulberry32 semilla 42,
   mismas fórmulas que crossover/prediction_tournament.py. */
function mulberry32PT(seed){let s=seed>>>0;return function(){
  s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^(t>>>15),t|1);
  t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
function simulatePredictionTournament(nQuestions=30,sigmaSkilled=0.05,
    sigmaWeak=0.12,extremity=1.8,rule="brier",tournaments=1000,seed=42){
  const FIELD=12, rng=mulberry32PT(seed);
  const clip=(p)=>Math.min(0.99,Math.max(0.01,p));
  const z=()=>(rng()+rng()+rng()+rng()-2)*Math.sqrt(3);
  const score=(p,y)=>rule==="brier"?(p-y)*(p-y):(y?-Math.log(p):-Math.log(1-p));
  const wins=[0,0,0], means=[0,0,0];
  for(let t=0;t<tournaments;t++){
    const scores=new Array(FIELD).fill(0);
    for(let q=0;q<nQuestions;q++){
      const pTrue=0.15+0.70*rng(), y=rng()<pTrue?1:0;
      for(let i=0;i<FIELD;i++){
        const sigma=i===0?sigmaSkilled:sigmaWeak;
        let belief=clip(pTrue+sigma*z());
        if(i===FIELD-1)belief=clip(0.5+extremity*(belief-0.5));
        scores[i]+=score(belief,y);
      }
    }
    let best=0; for(let i=1;i<FIELD;i++)if(scores[i]<scores[best])best=i;
    wins[best===0?0:best===FIELD-1?2:1]++;
    means[0]+=scores[0]/nQuestions; means[1]+=scores[1]/nQuestions;
    means[2]+=scores[FIELD-1]/nQuestions;
  }
  return {rule,nQuestions,field:FIELD,tournaments,
    meanScoreSkilled:means[0]/tournaments,meanScoreWeak:means[1]/tournaments,
    meanScoreExtreme:means[2]/tournaments,pWinSkilled:wins[0]/tournaments,
    pWinWeakEach:wins[1]/tournaments/(FIELD-2),pWinExtreme:wins[2]/tournaments};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={simulatePredictionTournament};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["pt-questions","pt-extremity","pt-rule"];
  function render(){
    const n=Number($("pt-questions").value);
    const k=Number($("pt-extremity").value)/10;
    const rule=$("pt-rule").value;
    $("val-pt-questions").textContent=n+" preguntas";
    $("val-pt-extremity").textContent="×"+fmt(k,1);
    const a=simulatePredictionTournament(n,0.05,0.12,k,rule);
    $("out-pt-skilled").textContent=fmt(a.pWinSkilled*100,1)+" %";
    $("out-pt-weak").textContent=fmt(a.pWinWeakEach*100,1)+" %";
    $("out-pt-extreme").textContent=fmt(a.pWinExtreme*100,1)+" %";
    $("out-pt-scores").textContent=fmt(a.meanScoreSkilled,3)+" / "+
      fmt(a.meanScoreWeak,3)+" / "+fmt(a.meanScoreExtreme,3);
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
