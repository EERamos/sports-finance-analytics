"use strict";
/* Kelly descanso/final, half-time/full-time (ola 62).
   SIMULADOR etiquetado: lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; 1/1 supuesto a cuota
   supuesta 3,70 supuesta, X/1 supuesto a 6,60
   supuesta, X/X supuesto a 6,90 supuesta, 2/2 supuesto
   a 6,50 supuesta. Identico a
   crossover/kelly_half_full.py. */
const KHF_TEAM=1.55,KHF_RIVAL=1.15,KHF_SHARE=0.45;
const KHF_LINES=[["uno_uno",3.70],
  ["equis_uno",6.60],["equis_equis",6.90],
  ["dos_dos",6.50]];
const KHF_LADDER=[0.35,0.40,0.45,0.50,0.55];
function khfPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function khfResult(gf,ga){return gf>ga?"1":gf===ga?"X":"2";}
function khfProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const ht=khfResult(a,b);
    const pHt=khfPoisson(teamLambda*share,a)
      *khfPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const key=ht+"/"+khfResult(a+c,b+d);
      out[key]=(out[key]||0)+pHt
        *khfPoisson(teamLambda*(1-share),c)
        *khfPoisson(rivalLambda*(1-share),d);}}
  return {uno_uno:out["1/1"]||0,equis_uno:out["X/1"]||0,
    equis_equis:out["X/X"]||0,dos_dos:out["2/2"]||0,all:out};}
function khfLine(key,share){
  const row=KHF_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=khfProbabilities(KHF_TEAM,KHF_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyHalfFull(share=KHF_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KHF_LINES.forEach((r)=>{chosen[r[0]]=khfLine(r[0],share);});
  return {teamLambda:KHF_TEAM,rivalLambda:KHF_RIVAL,
    firstHalfShare:share,chosen,
    all:khfProbabilities(KHF_TEAM,KHF_RIVAL,share).all,
    ladder:KHF_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KHF_LINES.forEach((r)=>{row[r[0]]=khfLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyHalfFull};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={uno_uno:"1/1 supuesto",
    equis_uno:"X/1 supuesto",
    equis_equis:"X/X supuesto",
    dos_dos:"2/2 supuesto"};
  function render(){
    const share=Number($("khf-share").value)/100;
    const a=analyzeKellyHalfFull(share),c=a.chosen;
    $("val-khf-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-khf-main").textContent=KHF_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-khf-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KHF_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-khf-share").textContent="el lambda supuesto "
      +"total supuesto no cambia supuesto: solo se reparte "
      +"supuesto entre mitades supuestas, y el par "
      +"supuesto descanso/final supuesto lo nota supuesto";
    $("out-khf-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto 1/1 supuesto "
      +fmt(x.uno_uno.kelly*100,2)
      +" % supuesto, X/1 supuesto "
      +fmt(x.equis_uno.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("khf-share").addEventListener("input",render);
  render();
}
