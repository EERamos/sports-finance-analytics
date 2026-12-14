"use strict";
/* Formato de serie 2-3-2 exacto (ola 19). HIPOTÉTICO: equipos
   inventados, localía supuesta en puntos Elo, sin momentum ni
   viaje en la probabilidad. DP exacto idéntico a
   crossover/series_format.py. */
const SF_FORMATS={
  "2-3-2":[1,1,-1,-1,-1,1,1],
  "2-2-1-1-1":[1,1,-1,-1,1,-1,1],
  "empieza fuera":[-1,1,-1,1,-1,1,1],
  "neutral":[0,0,0,0,0,0,0]};
function sfSeries(diff,home,seq){
  const ps=seq.map((v)=>1/(1+Math.pow(10,-(diff+v*home)/400)));
  const memo={};
  function dp(a,b){
    if(a===4)return [1,0];
    if(b===4)return [0,0];
    const key=a+","+b;
    if(memo[key])return memo[key];
    const p=ps[a+b],x=dp(a+1,b),y=dp(a,b+1);
    return memo[key]=[p*x[0]+(1-p)*y[0],
      1+p*x[1]+(1-p)*y[1]];}
  const memo7={};
  function reach7(a,b){
    if(a===3&&b===3)return 1;
    if(a===4||b===4||a+b>=6)return 0;
    const key=a+","+b;
    if(key in memo7)return memo7[key];
    const p=ps[a+b];
    return memo7[key]=p*reach7(a+1,b)+(1-p)*reach7(a,b+1);}
  const [pWin,expGames]=dp(0,0);
  let switches=0;
  for(let i=1;i<seq.length;i++)if(seq[i]!==seq[i-1])switches++;
  return {pWin,expectedGames:expGames,pGame7:reach7(0,0),
    venueSwitches:switches,gameProbs:ps};}
function analyzeSeriesFormat(diff=50,home=50){
  if(diff<0||home<0)throw new Error("rango");
  const rows={};
  for(const name in SF_FORMATS)
    rows[name]=sfSeries(diff,home,SF_FORMATS[name]);
  return {diff,home,rows,
    allocationValuePp:100*(rows["2-3-2"].pWin-rows["neutral"].pWin),
    orderValuePp:100*(rows["2-3-2"].pWin-rows["2-2-1-1-1"].pWin),
    durationGap:rows["2-3-2"].expectedGames
      -rows["2-2-1-1-1"].expectedGames};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSeriesFormat,SF_FORMATS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const diff=Number($("sf-diff").value);
    const home=Number($("sf-home").value);
    $("val-sf-diff").textContent=fmt(diff,0)+" pts";
    $("val-sf-home").textContent=fmt(home,0)+" pts (supuesta)";
    const a=analyzeSeriesFormat(diff,home);
    $("out-sf-win").textContent="2-3-2 "+fmt(a.rows["2-3-2"].pWin*100)
      +" % · 2-2-1-1-1 "+fmt(a.rows["2-2-1-1-1"].pWin*100)
      +" % · neutral "+fmt(a.rows["neutral"].pWin*100)+" %";
    $("out-sf-value").textContent="asignación +"
      +fmt(a.allocationValuePp,2)+" pp · orden "
      +fmt(a.orderValuePp,2)+" pp";
    $("out-sf-games").textContent="duración 2-3-2 "
      +fmt(a.rows["2-3-2"].expectedGames,2)+" vs 2-2-1-1-1 "
      +fmt(a.rows["2-2-1-1-1"].expectedGames,2)
      +" partidos · P(juego 7) "
      +fmt(a.rows["2-3-2"].pGame7*100)+" %";
    $("out-sf-switches").textContent="cambios de sede: 2-3-2 "
      +a.rows["2-3-2"].venueSwitches+" vs 2-2-1-1-1 "
      +a.rows["2-2-1-1-1"].venueSwitches
      +" (viaje no modelado en la probabilidad)";
  }
  ["sf-diff","sf-home"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
