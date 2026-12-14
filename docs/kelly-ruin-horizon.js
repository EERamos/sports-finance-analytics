"use strict";
/* Kelly ruina horizonte finito (ola 35). SIMULACION
   etiquetada: p, cuota, piso y horizonte supuestos;
   DP exacta. Identico a crossover/kelly_ruin_horizon.py. */
const KRH_P=0.55,KRH_FK=0.10,KRH_FLOOR=0.10;
function krhGrowth(f){
  if(f<0||f>=1) throw new Error("f supuesto en [0,1)");
  return f===0?0:KRH_P*Math.log(1+f)+(1-KRH_P)*Math.log(1-f);}
function krhRuin(f,horizon){
  if(f<0||f>=1||horizon<0) throw new Error("f/horizonte supuestos");
  if(f===0||horizon===0) return 0;
  let dist=new Map([[0,1]]),ruin=0;
  const up=Math.log(1+f),down=Math.log(1-f),lf=Math.log(KRH_FLOOR);
  for(let t=0;t<horizon;t++){
    const nxt=new Map();
    for(const [k,prob] of dist){
      for(const [dk,q] of [[1,KRH_P],[0,1-KRH_P]]){
        const kk=k+dk;
        if(kk*up+(t+1-kk)*down<=lf) ruin+=prob*q;
        else nxt.set(kk,(nxt.get(kk)||0)+prob*q);}}
    dist=nxt; if(!dist.size) break;}
  return ruin;}
function analyzeKellyRuinHorizon(mult=1.0,horizon=200){
  if(mult<0||horizon<0) throw new Error("supuestos >= 0");
  const f=mult*KRH_FK;
  return {mult,f,horizon,p:KRH_P,floor:KRH_FLOOR,
    ruin:krhRuin(f,horizon),
    ruinHalf:krhRuin(0.5*KRH_FK,horizon),
    ruinFull:krhRuin(KRH_FK,horizon),
    ruinDouble:krhRuin(2*KRH_FK,horizon),
    growth:krhGrowth(f),growthFull:krhGrowth(KRH_FK),
    growthHalf:krhGrowth(0.5*KRH_FK),
    ladder:[0.25,0.5,1.0,1.5,2.0].map((m)=>({mult:m,
      f:m*KRH_FK,ruin:krhRuin(m*KRH_FK,horizon),
      growth:krhGrowth(m*KRH_FK)})),
    horizonLadder:[50,100,200,500].map((n)=>({horizon:n,
      ruinFull:krhRuin(KRH_FK,n),
      ruinHalf:krhRuin(0.5*KRH_FK,n)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyRuinHorizon};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const mult=Number($("krh-mult").value)/100;
    const a=analyzeKellyRuinHorizon(mult,200);
    $("val-krh-mult").textContent=fmt(mult)+"x Kelly supuesto"
      +" (f supuesto "+fmt(a.f*100,1)+" %, p supuesta 55 %,"
      +" 200 apuestas supuestas)";
    $("out-krh-main").textContent="P(ruina supuesta) "
      +fmt(a.ruin*100,3)+" % en 200 apuestas supuestas";
    $("out-krh-contrast").textContent="medio Kelly supuesto "
      +fmt(a.ruinHalf*100,4)+" %; pleno supuesto "
      +fmt(a.ruinFull*100,2)+" %; doble supuesto "
      +fmt(a.ruinDouble*100,1)+" %";
    $("out-krh-growth").textContent="crecimiento log supuesto "
      +fmt(a.growth*100,3)+" %/apuesta contra "
      +fmt(a.growthFull*100,3)+" % pleno y "
      +fmt(a.growthHalf*100,3)+" % medio";
    $("out-krh-ladder").textContent=a.horizonLadder.map((r)=>
      "N supuesto "+r.horizon+": pleno "
      +fmt(r.ruinFull*100,3)+" %, medio "
      +fmt(r.ruinHalf*100,4)+" %").join(" · ");
  }
  $("krh-mult").addEventListener("input",render);
  render();
}
