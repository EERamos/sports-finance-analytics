"use strict";
/* Kelly ningun equipo en blanco en exactamente una
   mitad / neither team blank in exactly one half
   (ola 85). SIMULADOR etiquetado: ningun equipo
   supuesto en blanco supuesto en exactamente una
   mitad supuesta, complemento supuesto de al menos
   uno supuesto. lambda supuesto de equipo supuesto
   1,55 supuesto, lambda supuesto rival supuesto 1,15
   supuesto, fraccion supuesta de primer tiempo
   supuesto 45 % supuesto; ningun equipo supuesto a
   cuota supuesta 4,12 supuesta, exactamente un
   equipo supuesto a 2,06 supuesta, al menos uno
   supuesto a 1,37 supuesta, ambos supuestos a 4,25
   supuesta. Identico a
   crossover/kelly_neither_team_blank_exactly_one_half.py. */
const KNTB_TEAM=1.55,KNTB_RIVAL=1.15,KNTB_SHARE=0.45;
const KNTB_LINES=[["ningun_equipo_en_blanco_exactamente_una",4.12],
  ["exactamente_un_equipo_en_blanco_exactamente_una",2.06],
  ["al_menos_uno_en_blanco_exactamente_una",1.37],
  ["ambos_en_blanco_exactamente_una_cada_uno",4.25]];
const KNTB_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kntbPoisson(lam,k){
  let f=1; for(let i=2;i<=k;i++) f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function kntbProbabilities(teamLambda,rivalLambda,share){
  if(!(teamLambda>0)||!(rivalLambda>=0)
     ||!(share>0&&share<1))
    throw new Error("supuestos positivos, fraccion en (0,1)");
  const out={al_menos_uno_en_blanco_exactamente_una:0,
    exactamente_un_equipo_en_blanco_exactamente_una:0,
    ambos_en_blanco_exactamente_una_cada_uno:0,
    ningun_equipo_en_blanco_exactamente_una:0};
  for(let a=0;a<15;a++)for(let b=0;b<15;b++){
    const p1=kntbPoisson(teamLambda*share,a)
      *kntbPoisson(rivalLambda*share,b);
    for(let c=0;c<15;c++)for(let d=0;d<15;d++){
      const p=p1*kntbPoisson(teamLambda*(1-share),c)
        *kntbPoisson(rivalLambda*(1-share),d);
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
function kntbLine(key,share){
  const row=KNTB_LINES.find((r)=>r[0]===key);
  if(!row) throw new Error("linea supuesta no soportada");
  const prob=kntbProbabilities(KNTB_TEAM,KNTB_RIVAL,share)[key];
  const odds=row[1],b=odds-1;
  const ev=prob*b-(1-prob);
  return {key,odds,prob,evPerUnit:ev,
    kelly:Math.max(0,ev/b),breakevenOdds:1/prob};}
function analyzeKellyNeitherTeamBlankExactlyOneHalf(share=KNTB_SHARE){
  if(!(share>0&&share<1))
    throw new Error("fraccion supuesta en (0,1)");
  const chosen={};
  KNTB_LINES.forEach((r)=>{chosen[r[0]]=kntbLine(r[0],share);});
  return {teamLambda:KNTB_TEAM,rivalLambda:KNTB_RIVAL,
    firstHalfShare:share,chosen,
    all:kntbProbabilities(KNTB_TEAM,KNTB_RIVAL,share),
    ladder:KNTB_LADDER.map((x)=>{
      const row={firstHalfShare:x};
      KNTB_LINES.forEach((r)=>{row[r[0]]=kntbLine(r[0],x);});
      return row;})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyNeitherTeamBlankExactlyOneHalf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const names={al_menos_uno_en_blanco_exactamente_una:"al menos un equipo supuesto en blanco supuesto en exactamente una mitad supuesta",
    exactamente_un_equipo_en_blanco_exactamente_una:"exactamente un equipo supuesto en blanco supuesto en exactamente una mitad supuesta",
    ambos_en_blanco_exactamente_una_cada_uno:"ambos supuestos en blanco supuesto en exactamente una mitad supuesta cada uno supuesto",
    ningun_equipo_en_blanco_exactamente_una:"ningun equipo supuesto en blanco supuesto en exactamente una mitad supuesta"};
  function render(){
    const share=Number($("kntb-share").value)/100;
    const a=analyzeKellyNeitherTeamBlankExactlyOneHalf(share),c=a.chosen;
    $("val-kntb-share").textContent="fraccion supuesta de "
      +"primer tiempo supuesto "+fmt(share*100,0)
      +" % supuesto";
    $("out-kntb-main").textContent=KNTB_LINES.map((r)=>{
      const t=c[r[0]];
      return names[r[0]]+" a cuota supuesta "
        +fmt(t.odds,3)+" supuesta: "
        +fmt(t.prob*100,2)
        +" % supuesto, Kelly supuesto "
        +fmt(t.kelly*100,2)+" % supuesto";
      }).join(" · ");
    $("out-kntb-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: "+KNTB_LINES.map((r)=>
      names[r[0]]+" "+fmt(c[r[0]].breakevenOdds,3)
      +" supuesta").join(" · ");
    $("out-kntb-share").textContent="ninguno supuesto "
      +"mas al menos uno supuesto suma supuesto uno "
      +"supuesto, y ninguno supuesto mas exactamente "
      +"uno supuesto mas ambos supuestos suma supuesto "
      +"uno supuesto, declarado";
    $("out-kntb-ladder").textContent=a.ladder.map((x)=>
      "fraccion supuesta "+fmt(x.firstHalfShare*100,0)
      +" % supuesto: Kelly supuesto ningun equipo "
      +"supuesto en blanco supuesto en exactamente "
      +"una mitad supuesta "
      +fmt(x.ningun_equipo_en_blanco_exactamente_una.kelly*100,2)
      +" % supuesto, exactamente uno supuesto "
      +fmt(x.exactamente_un_equipo_en_blanco_exactamente_una.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kntb-share").addEventListener("input",render);
  render();
}
