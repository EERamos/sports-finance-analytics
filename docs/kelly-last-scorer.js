"use strict";
/* Kelly ultimo goleador (ola 58). SIMULADOR etiquetado:
   lambda supuesto de equipo supuesto 1,55 supuesto,
   lambda supuesto rival supuesto 1,15 supuesto, fase
   supuesta tardia supuesta 25 % supuesto; delantero
   supuesto 28 %/36 % supuestos a cuota supuesta 6,00
   supuesta, extremo supuesto 18 %/22 % supuestos a
   9,50 supuesta, mediocampista supuesto 12 %/10 %
   supuestos a 15,00 supuesta, defensa supuesto
   4 %/6 % supuestos a 30,00 supuesta. Identico a
   crossover/kelly_last_scorer.py. */
const KLS_TEAM=1.55,KLS_RIVAL=1.15,KLS_LATE=0.25;
const KLS_LINES=[["delantero",0.28,0.36,6.00],
  ["extremo",0.18,0.22,9.50],
  ["mediocampista",0.12,0.10,15.00],
  ["defensa",0.04,0.06,30.00]];
const KLS_LADDER=[0.75,0.95,1.15,1.35,1.55];
function klsPhaseLast(teamLambda,rivalLambda,share){
  const total=teamLambda+rivalLambda;
  if(total<=0) return 0;
  return teamLambda*share/total*(1-Math.exp(-total));}
function klsProbabilities(teamLambda,rivalLambda){
  if(!(teamLambda>0)||!(rivalLambda>=0))
    throw new Error("lambdas supuestos positivos");
  const early=1-KLS_LATE;
  const noLate=Math.exp(-(teamLambda+rivalLambda)*KLS_LATE);
  const out={};
  KLS_LINES.forEach((r)=>{
    out[r[0]]=noLate*klsPhaseLast(teamLambda*early,
      rivalLambda*early,r[1])
      +klsPhaseLast(teamLambda*KLS_LATE,
        rivalLambda*KLS_LATE,r[2]);});
  return out;}
function klsLine(key,teamLambda,rivalLambda){
  const row=KLS_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("jugador supuesto no soportado");
  const prob=klsProbabilities(teamLambda,rivalLambda)[key];
  const odds=row[3],b=odds-1;
  const ev=prob*b-(1-prob);
  const meanShare=(1-KLS_LATE)*row[1]+KLS_LATE*row[2];
  return {key,shareEarly:row[1],shareLate:row[2],odds,
    meanShare,playerLambda:teamLambda*meanShare,prob,
    evPerUnit:ev,kelly:Math.max(0,ev/b),
    breakevenOdds:1/prob,
    anytimeProb:1-Math.exp(-teamLambda*meanShare)};}
function analyzeKellyLastScorer(rivalLambda=KLS_RIVAL){
  if(!(rivalLambda>=0))
    throw new Error("lambda supuesto rival supuesto >= 0");
  const chosen={};
  KLS_LINES.forEach((r)=>{
    chosen[r[0]]=klsLine(r[0],KLS_TEAM,rivalLambda);});
  return {teamLambda:KLS_TEAM,rivalLambda,
    lateFraction:KLS_LATE,chosen,
    noGoalProb:Math.exp(-(KLS_TEAM+rivalLambda)),
    ladder:KLS_LADDER.map((x)=>{
      const row={rivalLambda:x};
      KLS_LINES.forEach((r)=>{
        row[r[0]]=klsLine(r[0],KLS_TEAM,x);});
      return row;})};}

if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyLastScorer};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const rival=Number($("kls-rival").value)/100;
    const a=analyzeKellyLastScorer(rival),c=a.chosen;
    $("val-kls-rival").textContent="lambda supuesto de "
      +"rival supuesto "+fmt(rival,2)+" supuesto";
    $("out-kls-main").textContent=KLS_LINES.map((r)=>{
      const t=c[r[0]];
      return r[0]+" supuesto a cuota supuesta "
        +fmt(t.odds,2)+" supuesta: cierra supuesto "
        +fmt(t.prob*100,2)+" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ")
      +"; sin gol supuesto "+fmt(a.noGoalProb*100,2)
      +" % supuesto";
    $("out-kls-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KLS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kls-share").textContent="contra marcar supuesto "
      +"en cualquier momento supuesto: "+KLS_LINES.map((r)=>
      r[0]+" supuesto "+fmt(c[r[0]].anytimeProb*100,2)
      +" % supuesto").join(" · ");
    $("out-kls-ladder").textContent=a.ladder.map((x)=>
      "lambda supuesto rival supuesto "
      +fmt(x.rivalLambda,2)+" supuesto: Kelly supuesto "
      +"delantero supuesto "+fmt(x.delantero.kelly*100,2)
      +" % supuesto, extremo supuesto "
      +fmt(x.extremo.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kls-rival").addEventListener("input",render);
  render();
}
