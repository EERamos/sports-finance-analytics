"use strict";
/* Pool de imagen / NIL (ola 30). ILUSTRATIVO etiquetado:
   pool, plantilla y alpha supuestos, sin cifras reales.
   Idéntico a crossover/nil_pool.py. */
const NP_POOL=10,NP_ROSTER=25,NP_LADDER=[0,0.5,1,1.5];
function npShares(alpha){
  if(alpha<0) throw new Error("supuestos");
  const w=Array.from({length:NP_ROSTER},
    (_,i)=>Math.pow(i+1,-alpha));
  const tot=w.reduce((a,b)=>a+b,0);
  return w.map((x)=>x/tot);}
function npGini(values){
  const n=values.length;
  const mean=values.reduce((a,b)=>a+b,0)/n;
  if(mean===0) return 0;
  let s=0;
  for(const a of values) for(const b of values) s+=Math.abs(a-b);
  return s/(2*n*n*mean);}
function analyzeNilPool(alpha=1){
  const sh=npShares(alpha),med=Math.floor(NP_ROSTER/2);
  return {alpha,pool:NP_POOL,roster:NP_ROSTER,
    top1Share:sh[0],top1Amount:sh[0]*NP_POOL,
    top5Share:sh.slice(0,5).reduce((a,b)=>a+b,0),
    medianShare:sh[med],medianAmount:sh[med]*NP_POOL,
    equalAmount:NP_POOL/NP_ROSTER,gini:npGini(sh),
    ladder:NP_LADDER.map((a)=>{const s=npShares(a);
      return {alpha:a,top1Share:s[0],
        top5Share:s.slice(0,5).reduce((x,y)=>x+y,0),
        medianAmount:s[med]*NP_POOL,gini:npGini(s)};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeNilPool,npShares,npGini,NP_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const alpha=Number($("np-alpha").value)/10;
    $("val-np-alpha").textContent="alpha supuesto "
      +fmt(alpha,1)+" (0 = igualitario, 1 = Zipf); pool supuesto "
      +"$10 M, plantilla supuesta 25";
    const a=analyzeNilPool(alpha);
    $("out-np-main").textContent="el primero se lleva "
      +fmt(a.top1Share*100,1)+" % ($"+fmt(a.top1Amount)
      +" M supuestos); top-5, "+fmt(a.top5Share*100,1)+" %";
    $("out-np-median").textContent="mediana (puesto 13): "
      +fmt(a.medianShare*100,1)+" % ($"+fmt(a.medianAmount)
      +" M supuestos) contra $"+fmt(a.equalAmount)
      +" M del reparto igual";
    $("out-np-gini").textContent="Gini supuesto "+fmt(a.gini)
      +" (0 en el reparto igual); el pool no cambia, cambia "
      +"quién carga la concentración";
    $("out-np-ladder").textContent=a.ladder.map((r)=>
      "α "+fmt(r.alpha,1)+": top-1 "+fmt(r.top1Share*100,1)
      +" %, mediana $"+fmt(r.medianAmount)+" M, Gini "
      +fmt(r.gini)).join(" · ");
  }
  $("np-alpha").addEventListener("input",render);
  render();
}
