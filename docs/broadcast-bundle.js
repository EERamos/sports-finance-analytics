"use strict";
/* Derechos de TV: paquete contra lotes (ola 31).
   ILUSTRATIVO etiquetado: n y valores supuestos, sin
   cifras reales. Identico a crossover/broadcast_bundle.py. */
const BB_V=100,BB_LADDER=[2,3,4,5,6];
function bbCdfSum(s){
  if(s<=0) return 0;
  if(s>=2) return 1;
  return s<1?s*s/2:1-(2-s)*(2-s)/2;}
function bbExpectedBundle(n){
  if(n<2) throw new Error("supuestos");
  const steps=2000;let total=0;
  for(let i=0;i<=steps;i++){
    const s=2*i/steps,cdf=bbCdfSum(s);
    const g=1-Math.pow(cdf,n)
      -n*Math.pow(cdf,n-1)*(1-cdf);
    const w=(i===0||i===steps)?1:(i%2?4:2);
    total+=w*g;}
  return BB_V*total*(2/steps)/3;}
function bbExpectedUnbundled(n){
  if(n<2) throw new Error("supuestos");
  return 2*BB_V*(n-1)/(n+1);}
function analyzeBroadcastBundle(n=2){
  const bundle=bbExpectedBundle(n);
  const unbundled=bbExpectedUnbundled(n);
  return {nBidders:n,vLot:BB_V,bundle,unbundled,
    bundleGain:bundle-unbundled,
    bundleGainPct:bundle/unbundled-1,
    ladder:BB_LADDER.map((m)=>({nBidders:m,
      bundle:bbExpectedBundle(m),
      unbundled:bbExpectedUnbundled(m)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeBroadcastBundle,bbExpectedBundle,
    bbExpectedUnbundled,BB_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=1)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const n=Number($("bb-n").value);
    $("val-bb-n").textContent=n
      +" postores supuestos (valor supuesto U[0, $100 M] "
      +"por lote, dos lotes supuestos)";
    const a=analyzeBroadcastBundle(n);
    $("out-bb-main").textContent="paquete $"+fmt(a.bundle)
      +" M supuestos contra lotes $"+fmt(a.unbundled)
      +" M supuestos";
    $("out-bb-gain").textContent="ventaja del paquete "
      +signed(a.bundleGain)+" M supuestos ("
      +signed(a.bundleGainPct*100)+" %)";
    $("out-bb-flip").textContent="con 3 postores supuestos "
      +"empate exacto ($100,0 M supuestos); con 5 supuestos "
      +"desagregar gana $133,3 M contra $121,2 M supuestos";
    $("out-bb-ladder").textContent=a.ladder.map((r)=>
      "n "+r.nBidders+": paquete $"+fmt(r.bundle)
      +" M, lotes $"+fmt(r.unbundled)+" M").join(" · ");
  }
  $("bb-n").addEventListener("input",render);
  render();
}
