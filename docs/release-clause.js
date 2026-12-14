"use strict";
/* Clausula de rescision / release clause (ola 39).
   ILUSTRATIVO etiquetado: menu y valores supuestos.
   Identico a crossover/release_clause.py. */
const RC_MENU=[[15,1],[25,3],[40,5],[60,7],[null,7.5]];
const RC_VALUES=[[8,0.40],[25,0.40],[60,0.20]];
function rcRow(clause,wage){
  let expectedLoss=0,trigger=0;
  if(clause!==null){
    expectedLoss=RC_VALUES.reduce(
      (s,[v,p])=>s+p*Math.max(v-clause,0),0);
    trigger=RC_VALUES.reduce(
      (s,[v,p])=>s+(v>clause?p:0),0);}
  let wagePv=0;
  for(let t=0;t<2;t++)wagePv+=wage/Math.pow(1.08,t);
  const lossPv=expectedLoss/Math.pow(1.08,2);
  return {clause,wage,triggerProb:trigger,
    expectedLoss,wagePv,lossPv,totalPv:wagePv+lossPv};}
function analyzeReleaseClause(index=1){
  if(!Number.isInteger(index)||index<0
      ||index>=RC_MENU.length)
    throw new Error("menu supuesto fuera de rango");
  const ladder=RC_MENU.map(([c,w])=>rcRow(c,w));
  const best=ladder.reduce((a,b)=>
    b.totalPv<a.totalPv?b:a);
  return {index,chosen:ladder[index],best,ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeReleaseClause};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const label=(r)=>r.clause===null
    ?"sin clausula supuesta"
    :"clausula supuesta $"+fmt(r.clause,0)+" M supuestos";
  function render(){
    const a=analyzeReleaseClause(
      Number($("rc-index").value));
    const c=a.chosen;
    $("val-rc-index").textContent=label(c)
      +", salario supuesto $"+fmt(c.wage,1)
      +" M supuestos/año supuesto";
    $("out-rc-main").textContent=label(c)+": total PV "
      +"supuesto $"+fmt(c.totalPv)+" M supuestos "
      +"(salario PV supuesto $"+fmt(c.wagePv)
      +" M supuestos + perdida esperada PV supuesta $"
      +fmt(c.lossPv)+" M supuestos)";
    $("out-rc-best").textContent="optimo supuesto "
      +"interior: "+label(a.best)+", total PV supuesto $"
      +fmt(a.best.totalPv)+" M supuestos; prob. "
      +"supuesta de activacion del elegido "
      +fmt(c.triggerProb*100,0)+"% supuesta";
    $("out-rc-tail").textContent="blindar supuesto "
      +"cuesta salario supuesto: clausula supuesta "
      +"$60 M supuestos total supuesto $"
      +fmt(a.ladder[3].totalPv)+" M supuestos; sin "
      +"clausula supuesta $"+fmt(a.ladder[4].totalPv)
      +" M supuestos";
    $("out-rc-ladder").textContent=a.ladder.map((r)=>
      label(r)+": $"+fmt(r.totalPv)+" M supuestos")
      .join(" · ");
  }
  $("rc-index").addEventListener("input",render);
  render();
}
