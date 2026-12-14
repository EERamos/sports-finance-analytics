"use strict";
/* Kelly con anulacion / push (ola 50). SIMULADOR
   etiquetado: probabilidad supuesta de ganar 50 %
   supuesta, push supuesto devuelve supuesto el stake
   supuesto, cuota supuesta 2,0 supuesta. Identico a
   crossover/kelly_void_push.py. */
const KVP_PROB_WIN=0.50,KVP_ODDS=2,KVP_TARGET=0.15;
const KVP_LADDER=[0,0.05,0.10,0.15,0.20];
function kvpTerms(push){
  if(!(push>=0)||KVP_PROB_WIN+push>=1)
    throw new Error("supuestos fuera de rango");
  const probLose=1-KVP_PROB_WIN-push,b=KVP_ODDS-1;
  const ev=KVP_PROB_WIN*b-probLose;
  return {push,probWin:KVP_PROB_WIN,probLose,
    evPerUnit:ev,
    kelly:Math.max(0,ev/(b*(1-push))),
    breakevenProbWin:(1-push)/(b+1)};}
function analyzeKellyVoidPush(push=0.10){
  const chosen=kvpTerms(push),b=KVP_ODDS-1;
  const baseEv=KVP_PROB_WIN*b-(1-KVP_PROB_WIN);
  const pushNeeded=(KVP_TARGET*b-baseEv)
    /(1+KVP_TARGET*b);
  return {chosen,plain:kvpTerms(0),
    breakevenPushForTarget:pushNeeded,
    ladder:KVP_LADDER.map(kvpTerms)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyVoidPush};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const q=Number($("kvp-push").value)/1000;
    const a=analyzeKellyVoidPush(q);
    $("val-kvp-push").textContent="push supuesto "
      +fmt(q*100,1)+" % supuesto";
    $("out-kvp-main").textContent="ganar supuesto "
      +"50,0 % supuesto, push supuesto "
      +fmt(a.chosen.push*100,1)+" % supuesto, perder "
      +"supuesto "+fmt(a.chosen.probLose*100,1)
      +" % supuesto; Kelly supuesto "
      +fmt(a.chosen.kelly*100,2)+" % supuesto contra "
      +fmt(a.plain.kelly*100,2)+" % supuesto sin push "
      +"supuesto; valor supuesto esperado supuesto "
      +fmt(a.chosen.evPerUnit,3)+" supuesto por unidad "
      +"supuesta";
    $("out-kvp-breakeven").textContent="probabilidad "
      +"supuesta de ganar de equilibrio supuesto "
      +fmt(a.chosen.breakevenProbWin*100,2)+" % supuesta "
      +"contra "+fmt(a.plain.breakevenProbWin*100,2)
      +" % supuesta sin push supuesto";
    $("out-kvp-share").textContent="push supuesto de "
      +"equilibrio para Kelly supuesto 15 % supuesto: "
      +fmt(a.breakevenPushForTarget*100,1)
      +" pp supuestos";
    $("out-kvp-ladder").textContent=a.ladder.map((x)=>
      fmt(x.push*100,1)+" % supuesto: Kelly supuesto "
      +fmt(x.kelly*100,2)+" % supuesto").join(" · ");
  }
  $("kvp-push").addEventListener("input",render);
  render();
}
