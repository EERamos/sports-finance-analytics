"use strict";
/* Kelly al menos un equipo en blanco en exactamente
   una mitad / at least one team blank in exactly one
   half (ola 83). SIMULADOR etiquetado: al menos un
   equipo supuesto en blanco supuesto en exactamente
   una mitad supuesta. lambda supuesto de equipo
   supuesto 1,55 supuesto, lambda supuesto rival
   supuesto 1,15 supuesto, fraccion supuesta de primer
   tiempo supuesto 45 % supuesto; al menos uno
   supuesto a cuota supuesta 1,36 supuesta,
   exactamente un equipo supuesto a 2,04 supuesta,
   ambos supuestos a 4,20 supuesta, ningun equipo
   supuesto a 4,05 supuesta. Identico a
   crossover/kelly_at_least_one_team_blank_exactly_one_half.py. */
const KATB_TEAM=1.55,KATB_RIVAL=1.15,KATB_SHARE=0.45;
const KATB_LINES=[["al_menos_uno_en_blanco_exactamente_una",1.36],
  ["exactamente_un_equipo_en_blanco_exactamente_una",2.04],
  ["ambos_en_blanco_exactamente_una_cada_uno",4.20],
  ["ningun_equipo_en_blanco_exactamente_una",4.05]];
const KATB_LADDER=[0.35,0.40,0.45,0.50,0.55];
function katbPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function katbProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={al_menos_uno_en_blanco_exactamente_una:0,
    exactamente_un_equipo_en_blanco_exactamente_una:0,
    ambos_en_blanco_exactamente_una_cada_uno:0,
    ningun_equipo_en_blanco_exactamente_una:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=katbPoisson(teamLambda*share,a)
      *katbPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*katbPoisson(teamLambda*(1-share),c)
        *katbPoisson(rivalLambda*(1-share),d);
      const tp=(a===0)!==(c===0),rp=(b===0)!==(d===0);
      const count=(tp?1:0)+(rp?1:0);
      if(count>=1)
        out.al_menos_uno_en_blanco_exactamente_una+=p;
      if(count===1)
        out.exactamente_un_equipo_en_blanco_exactamente_una+=p;
      else if(count===2)
        out.ambos_en_blanco_exactamente_una_cada_uno+=p;
      else
        out.ningun_equipo_en_blanco_exactamente_una+=p;}}
  return out;}
function katbLine(key,share){
  const row=KATB_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=katbProbabilities(KATB_TEAM,KATB_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyAtLeastOneTeamBlankExactlyOneHalf(share=KATB_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KATB_LINES.forEach((r)=>{chosen[r[0]]=katbLine(r[0],share);});
  return {teamLambda:KATB_TEAM,rivalLambda:KATB_RIVAL,
    firstHalfShare:share,chosen,
    all:katbProbabilities(KATB_TEAM,KATB_RIVAL,share),
    ladder:KATB_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KATB_LINES.forEach((r)=>{row[r[0]]=katbLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyAtLeastOneTeamBlankExactlyOneHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={al_menos_uno_en_blanco_exactamente_una:"al menos un equipo supuesto en blanco supuesto en exactamente una mitad supuesta",
    exactamente_un_equipo_en_blanco_exactamente_una:"exactamente un equipo supuesto en blanco supuesto en exactamente una mitad supuesta",
    ambos_en_blanco_exactamente_una_cada_uno:"ambos supuestos en blanco supuesto en exactamente una mitad supuesta cada uno supuesto",
    ningun_equipo_en_blanco_exactamente_una:"ningun equipo supuesto en blanco supuesto en exactamente una mitad supuesta"};
  function render(){
    const share=Number($("katb-share").value)/100;
    const a=analyzeKellyAtLeastOneTeamBlankExactlyOneHalf(share),c=a.chosen;
    $("val-katb-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-katb-main").textContent=KATB_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-katb-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KATB_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-katb-share").textContent="exactamente un "
      +"equipo supuesto mas ambos supuestos suma "
      +"supuesto al menos uno supuesto, y al menos uno "
      +"supuesto mas ninguno supuesto suma supuesto "
      +"uno supuesto, declarado";
    $("out-katb-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto al menos uno supuesto "
      +"en blanco supuesto en exactamente una mitad "
      +"supuesta "
      +fmt(x.al_menos_uno_en_blanco_exactamente_una.kelly*100,2)
      +" % supuesto, ninguno supuesto "
      +fmt(x.ningun_equipo_en_blanco_exactamente_una.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("katb-share").addEventListener("input",render);
  render();
}
