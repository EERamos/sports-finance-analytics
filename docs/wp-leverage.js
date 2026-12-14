"use strict";
/* Leverage de win probability (ola 16). REAL: nflverse/nflfastR
   CC-BY 4.0, caché repo hermano, 2021-2025, corte 2026-02-08,
   243.657 jugadas con wp/wpa; tabla idéntica a
   crossover/wp_leverage.py y docs/data/wp_leverage.json.
   Media |WPA| 0,0220; Q4 cerrado LI 2,00; Q4 paliza LI 0,08;
   tiempo extra LI 3,20. El deslizador es el modelo martingala
   etiquetado: sigma = sqrt(wp(1-wp)/N), E|dWP| = sqrt(2/pi)*sigma. */
const WP_REAL={plays:243657,meanAbsWpa:0.02203,medianAbsWpa:0.01277,
  p90AbsWpa:0.05313,p99AbsWpa:0.15255,top1Share:0.101,top5Share:0.2874,
  q4CloseLi:2.0,q4BlowoutLi:0.08,otLi:3.2};
function erfApprox(x){ /* Abramowitz-Stegun 7.1.26 */
  const s=x<0?-1:1,ax=Math.abs(x);
  const t=1/(1+0.3275911*ax);
  const poly=(((((1.061405429*t-1.453152027)*t)+1.421413741)*t
    -0.284496736)*t+0.254829592)*t;
  return s*(1-poly*Math.exp(-ax*ax));}
function analyzeWpLeverage(wp=0.5,playsLeft=60){
  if(!(wp>0&&wp<1))throw new Error("wp en (0,1)");
  if(playsLeft<1)throw new Error("jugadas >= 1");
  const sigma=Math.sqrt(wp*(1-wp)/playsLeft);
  const eAbs=Math.sqrt(2/Math.PI)*sigma;
  return {wp,playsLeft,sigma,eAbsDelta:eAbs,
    liModel:eAbs/WP_REAL.meanAbsWpa,
    pAbsOver10pp:1-erfApprox(0.10/(sigma*Math.SQRT2))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeWpLeverage,WP_REAL};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const wp=Number($("wl-wp").value)/100;
    const plays=Number($("wl-plays").value);
    $("val-wl-wp").textContent=fmt(wp*100,0)+" %";
    $("val-wl-plays").textContent=plays+" jugadas";
    const a=analyzeWpLeverage(wp,plays);
    $("out-wl-eabs").textContent=fmt(a.eAbsDelta*100,2)+" pp";
    $("out-wl-li").textContent=fmt(a.liModel,2)+"× la jugada típica";
    $("out-wl-big").textContent=fmt(a.pAbsOver10pp*100)+" %";
    $("out-wl-real").textContent="Q4 cerrado LI "+fmt(WP_REAL.q4CloseLi,2)
      +" · Q4 paliza LI "+fmt(WP_REAL.q4BlowoutLi,2)
      +" · tiempo extra LI "+fmt(WP_REAL.otLi,2);
    $("out-wl-conc").textContent="top 1 % de jugadas = "
      +fmt(WP_REAL.top1Share*100)+" % del |WPA| total; top 5 % = "
      +fmt(WP_REAL.top5Share*100)+" %";
  }
  ["wl-wp","wl-plays"].forEach((id)=>$(id).addEventListener("input",render));
  render();
}
