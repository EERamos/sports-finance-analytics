"use strict";
/* Equipo como portafolio de contratos (ola 9), ILUSTRATIVO.
   Mismas fórmulas que crossover/contract_portfolio.py. */
function analyzeContracts(stars=2,starSalary=40,rotation=6,rotationSalary=12,
  young=7,youngSalary=3,guaranteedShare=0.80,starYears=4,rotationYears=3,youngYears=2){
  const buckets=[[stars,starSalary,starYears],[rotation,rotationSalary,rotationYears],[young,youngSalary,youngYears]];
  const payroll=buckets.reduce((s,[n,sal])=>s+n*sal,0);
  const shares=[]; buckets.forEach(([n,sal])=>{for(let i=0;i<n;i++)shares.push(sal/payroll);});
  const hhi=shares.reduce((s,x)=>s+x*x,0);
  const committed=buckets.reduce((s,[n,sal,y])=>s+n*sal*y,0);
  const duration=buckets.reduce((s,[n,sal,y])=>s+n*sal*y,0)/payroll;
  const expiring=buckets.filter(([,y])=>y<=1).reduce((s,[n,sal])=>s+n*sal,0)/payroll;
  return {payroll,nContracts:stars+rotation+young,committedTotal:committed,
    guaranteedAnnual:payroll*guaranteedShare,guaranteedTotal:committed*guaranteedShare,
    hhi,effectiveContracts:1/hhi,
    top2Share:shares.slice().sort((a,b)=>b-a).slice(0,2).reduce((s,x)=>s+x,0),
    starShare:stars*starSalary/payroll,durationYears:duration,
    flexibilityShare:1-guaranteedShare*(1-expiring),expiring1yShare:expiring};
}
if(typeof module!=="undefined"&&module.exports){module.exports={analyzeContracts};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",{minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["cp-stars","cp-star-salary","cp-rotation-salary","cp-young-salary","cp-guaranteed"];
  function render(){
    const stars=Number($("cp-stars").value), ss=Number($("cp-star-salary").value);
    const rs=Number($("cp-rotation-salary").value), ys=Number($("cp-young-salary").value);
    const g=Number($("cp-guaranteed").value);
    $("val-cp-stars").textContent=stars;
    $("val-cp-star-salary").textContent="$"+fmt(ss,0)+" M";
    $("val-cp-rotation-salary").textContent="$"+fmt(rs,0)+" M";
    $("val-cp-young-salary").textContent="$"+fmt(ys,0)+" M";
    $("val-cp-guaranteed").textContent=fmt(g,0)+" %";
    const a=analyzeContracts(stars,ss,6,rs,7,ys,g/100);
    $("out-cp-payroll").textContent="$"+fmt(a.payroll,0)+" M";
    $("out-cp-committed").textContent="$"+fmt(a.committedTotal,0)+" M";
    $("out-cp-guaranteed").textContent="$"+fmt(a.guaranteedTotal,0)+" M";
    $("out-cp-effective").textContent=fmt(a.effectiveContracts,1)+" de "+a.nContracts;
    $("out-cp-top2").textContent=fmt(a.top2Share*100,0)+" %";
    $("out-cp-duration").textContent=fmt(a.durationYears,1)+" años";
    $("out-cp-flex").textContent=fmt(a.flexibilityShare*100,0)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
