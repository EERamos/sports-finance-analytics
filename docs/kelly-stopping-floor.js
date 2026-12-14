"use strict";
/* Kelly con bankroll minimo y regla de parada (ola 38).
   SIMULADOR etiquetado: p, f, piso y bankroll supuestos.
   DP exacto identico a crossover/kelly_stopping_floor.py. */
const KSF_P=0.55,KSF_FLOOR=500,KSF_N=200;
function ksfStopping(bankroll,f=0.05){
  if(!(bankroll>KSF_FLOOR)||!(f>0&&f<1))
    throw new Error("supuestos fuera de rango");
  let alive={0:1},stopped=0,stopTime=0;
  for(let t=0;t<KSF_N;t++){
    const nxt={};
    for(const k of Object.keys(alive)){
      const kk0=Number(k),prob=alive[k];
      for(const [dk,q] of [[1,KSF_P],[0,1-KSF_P]]){
        const kk=kk0+dk;
        const bank=bankroll*Math.pow(1+f,kk)
          *Math.pow(1-f,t+1-kk);
        if(bank<=KSF_FLOOR){stopped+=prob*q;
          stopTime+=(t+1)*prob*q;}
        else nxt[kk]=(nxt[kk]||0)+prob*q;
      }
    }
    alive=nxt;
  }
  let survive=0,above=0;
  for(const k of Object.keys(alive)){
    const kk=Number(k);survive+=alive[k];
    if(bankroll*Math.pow(1+f,kk)
        *Math.pow(1-f,KSF_N-kk)>bankroll)
      above+=alive[k];
  }
  return {bankroll,f,stopProb:stopped,
    meanStopBet:stopped?stopTime/stopped:null,
    surviveProb:survive,finishAboveProb:above};}
function ksfMinBankroll(target,f=0.05){
  let lo=1,hi=100;
  while(ksfStopping(KSF_FLOOR+hi*10,f).stopProb>target)
    hi*=2;
  while(lo<hi){const mid=(lo+hi)>>1;
    if(ksfStopping(KSF_FLOOR+mid*10,f).stopProb<=target)
      hi=mid;else lo=mid+1;}
  return KSF_FLOOR+lo*10;}
function analyzeKellyStoppingFloor(bankroll=1000,f=0.05){
  return {bankroll,f,floor:KSF_FLOOR,nBets:KSF_N,
    base:ksfStopping(bankroll,f),
    ladder:[600,750,1000,1500,2000].map((b)=>
      ksfStopping(b,f)),
    ladderF:[0.025,0.05,0.10].map((ff)=>
      ksfStopping(bankroll,ff)),
    minBankrolls:[0.05,0.01,0.001].map((t)=>({
      target:t,bankroll:ksfMinBankroll(t,f)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyStoppingFloor,ksfStopping};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const bankroll=Number($("ksf-bankroll").value);
    const a=analyzeKellyStoppingFloor(bankroll);
    $("val-ksf-bankroll").textContent="bankroll inicial "
      +"supuesto $"+fmt(bankroll,0)+" supuestos (piso "
      +"operativo supuesto $500, medio Kelly supuesto "
      +"f=5 %)";
    $("out-ksf-main").textContent="parada supuesta: "
      +fmt(a.base.stopProb*100)+" % supuesto en 200 "
      +"apuestas supuestas; cuando para, apuesta "
      +"supuesta ~"+fmt(a.base.meanStopBet,0)
      +" de media; termina vivo y arriba "
      +fmt(a.base.finishAboveProb*100,1)+" % supuesto";
    $("out-ksf-min").textContent="bankroll minimo "
      +"supuesto: "+a.minBankrolls.map((r)=>"parada "
      +"supuesta <="+fmt(r.target*100,1)+" % pide $"
      +fmt(r.bankroll,0)+" supuestos").join(" · ");
    $("out-ksf-f").textContent="por tamano supuesto "
      +"desde $"+fmt(bankroll,0)+" supuestos: "
      +a.ladderF.map((r)=>"f supuesto "
      +fmt(r.f*100,1)+" % para "+fmt(r.stopProb*100)
      +" % supuesto").join(" · ");
    $("out-ksf-ladder").textContent=a.ladder.map((r)=>
      "$"+fmt(r.bankroll,0)+" supuestos: parada "
      +"supuesta "+fmt(r.stopProb*100)+" %").join(" · ");
  }
  $("ksf-bankroll").addEventListener("input",render);
  render();
}
