"use strict";
/* xG como precio Poisson (ola 15). Equipos hipotéticos: rejilla
   exacta Dixon-Coles idéntica a crossover/xg_poisson.py.
   lambda 1,6/1,1, rho=-0,10: 1 47,8 % (2,09), X 27,3 % (3,67),
   2 25,0 % (4,01), over 2,5 50,6 %; rho=0 el empate cae a 24,9 %.
   Sin cuotas reales; lambda supuesta, no estimada. */
function xgPois(lam,k){let f=1;for(let i=2;i<=k;i++)f*=i;
  return Math.exp(-lam)*Math.pow(lam,k)/f;}
function xgTau(i,j,lh,la,rho){
  if(i===0&&j===0)return 1-lh*la*rho;
  if(i===0&&j===1)return 1+lh*rho;
  if(i===1&&j===0)return 1+la*rho;
  if(i===1&&j===1)return 1-rho;
  return 1;}
function xgGrid(lh,la,rho){
  const g=[];let total=0;
  for(let i=0;i<=10;i++){g.push([]);
    for(let j=0;j<=10;j++){
      const v=xgPois(lh,i)*xgPois(la,j)*xgTau(i,j,lh,la,rho);
      g[i].push(v);total+=v;}}
  for(let i=0;i<=10;i++)for(let j=0;j<=10;j++)g[i][j]/=total;
  return g;}
function analyzeXgPoisson(lh=1.6,la=1.1,rho=-0.10){
  const g=xgGrid(lh,la,rho);
  let home=0,draw=0,away=0,over=0,btts=0,best=[0,0],bestP=0;
  for(let i=0;i<=10;i++)for(let j=0;j<=10;j++){
    const v=g[i][j];
    if(i>j)home+=v;else if(i===j)draw+=v;else away+=v;
    if(i+j>=3)over+=v;
    if(i>0&&j>0)btts+=v;
    if(v>bestP){bestP=v;best=[i,j];}}
  const plain=xgGrid(lh,la,0);let drawPlain=0;
  for(let i=0;i<=10;i++)drawPlain+=plain[i][i];
  return {lh,la,rho,home,draw,away,oddsHome:1/home,oddsDraw:1/draw,
    oddsAway:1/away,over25:over,oddsOver25:1/over,under25:1-over,
    btts,bestScore:best,bestProb:bestP,p00:g[0][0],p11:g[1][1],
    drawRho0:drawPlain,drawUpliftPp:100*(draw-drawPlain)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeXgPoisson,xgGrid};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["xp-lh","xp-la","xp-rho"];
  function render(){
    const lh=Number($("xp-lh").value)/10,
      la=Number($("xp-la").value)/10,
      rho=Number($("xp-rho").value)/100;
    $("val-xp-lh").textContent=fmt(lh,2)+" goles esperados";
    $("val-xp-la").textContent=fmt(la,2)+" goles esperados";
    $("val-xp-rho").textContent=fmt(rho,2);
    const a=analyzeXgPoisson(lh,la,rho);
    $("out-xp-1x2").textContent=fmt(a.home*100)+" % / "
      +fmt(a.draw*100)+" % / "+fmt(a.away*100)+" %";
    $("out-xp-odds").textContent=fmt(a.oddsHome,2)+" / "
      +fmt(a.oddsDraw,2)+" / "+fmt(a.oddsAway,2);
    $("out-xp-over").textContent=fmt(a.over25*100)+" % (cuota "
      +fmt(a.oddsOver25,2)+")";
    $("out-xp-btts").textContent=fmt(a.btts*100)+" %";
    $("out-xp-best").textContent=a.bestScore[0]+"-"+a.bestScore[1]
      +" ("+fmt(a.bestProb*100)+" %)";
    $("out-xp-uplift").textContent=fmt(a.drawRho0*100)+" % → "
      +fmt(a.draw*100)+" % (+"+fmt(a.drawUpliftPp,2)+" pp)";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
