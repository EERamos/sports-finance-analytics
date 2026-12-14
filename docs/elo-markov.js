"use strict";
/* Elo como cadena de Markov (ola 14). Simulador etiquetado: 13
   estados de desviación, núcleo gaussiano con reversión theta e
   innovación sigma; estacionaria por iteración de potencias y
   tiempo de mezcla TV<0,01, idéntico a crossover/elo_markov.py. */
const MARKOV_BINS=[-300,-250,-200,-150,-100,-50,0,50,100,150,200,250,300];
function markovTransition(theta,sigma){
  return MARKOV_BINS.map((x)=>{
    const row=MARKOV_BINS.map((y)=>Math.exp(
      -Math.pow(y-(1-theta)*x,2)/(2*sigma*sigma)));
    const t=row.reduce((s,v)=>s+v,0);
    return row.map((v)=>v/t);
  });
}
function markovStationary(theta,sigma){
  const P=markovTransition(theta,sigma);
  let pi=MARKOV_BINS.map(()=>1/MARKOV_BINS.length);
  for(let it=0;it<2000;it++){
    pi=MARKOV_BINS.map((_,j)=>pi.reduce((s,p,i)=>s+p*P[i][j],0));
  }
  return pi;
}
function analyzeEloMarkov(theta=0.2,sigma=60){
  const P=markovTransition(theta,sigma);
  const pi=markovStationary(theta,sigma);
  const mean=pi.reduce((s,p,i)=>s+p*MARKOV_BINS[i],0);
  const sd=Math.sqrt(pi.reduce(
    (s,p,i)=>s+p*Math.pow(MARKOV_BINS[i]-mean,2),0));
  let mixing=0;
  for(let start=0;start<MARKOV_BINS.length;start++){
    let dist=MARKOV_BINS.map((_,i)=>i===start?1:0), steps=0;
    const tv=()=>0.5*dist.reduce((s,d,i)=>s+Math.abs(d-pi[i]),0);
    while(tv()>0.01&&steps<500){
      dist=MARKOV_BINS.map((_,j)=>dist.reduce((s,d,i)=>s+d*P[i][j],0));
      steps++;
    }
    mixing=Math.max(mixing,steps);
  }
  return {theta,sigma,stationary:pi,mean,sd,
    pTop200:pi.reduce((s,p,i)=>s+(MARKOV_BINS[i]>=200?p:0),0),
    pCenter:pi[6],halfLife:Math.log(0.5)/Math.log(1-theta),mixing,
    sdFormula:sigma/Math.sqrt(2*theta-theta*theta)};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEloMarkov};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["mk-theta","mk-sigma"];
  function render(){
    const theta=Number($("mk-theta").value)/100,
      sigma=Number($("mk-sigma").value);
    $("val-mk-theta").textContent=fmt(theta,2)+" por periodo";
    $("val-mk-sigma").textContent=fmt(sigma,0)+" pts";
    const a=analyzeEloMarkov(theta,sigma);
    $("out-mk-sd").textContent=fmt(a.sd,0)+" pts";
    $("out-mk-mixing").textContent=a.mixing+" periodos";
    $("out-mk-top").textContent=fmt(a.pTop200*100)+" %";
    $("out-mk-half").textContent=fmt(a.halfLife)+" periodos";
    $("out-mk-center").textContent=fmt(a.pCenter*100)+" % en ±25";
    $("out-mk-formula").textContent=fmt(a.sdFormula,0)+" pts";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
