"use strict";
/* Kelly con rebalanceo discreto y costos (ola 33).
   SIMULACION etiquetada: mu, sigma, kappa y tau supuestos,
   aproximacion declarada. Identico a
   crossover/kelly_rebalancing.py. */
const KR_MU=0.08,KR_SIGMA=0.20;
const KR_LADDER=[[1/52,"semanal supuesto"],
  [1/12,"mensual supuesto"],[0.25,"trimestral supuesto"]];
function krCheck(f,kappa,tau){
  if(f<0||kappa<0||tau<=0||tau>0.25)
    throw new Error("supuestos fuera de rango");}
function krCostDrag(f,kappa,tau){krCheck(f,kappa,tau);
  return kappa*Math.abs(f*(1-f))*KR_SIGMA
    *Math.sqrt(2/(Math.PI*tau));}
function krDrift(f,tau){krCheck(f,0,tau);
  return 0.5*KR_SIGMA*KR_SIGMA*Math.pow(f*(1-f),2)*tau;}
function krGrowth(f,kappa,tau){krCheck(f,kappa,tau);
  return f*KR_MU-0.5*f*f*KR_SIGMA*KR_SIGMA
    -krCostDrag(f,kappa,tau)-krDrift(f,tau);}
function krOptimalF(kappa,tau){krCheck(0,kappa,tau);
  let best=0,bestG=-Infinity;
  for(let i=0;i<=3000;i++){const f=i/1000;
    const g=krGrowth(f,kappa,tau);
    if(g>bestG){bestG=g;best=f;}}
  return best;}
function analyzeKellyRebalancing(kappa=0.005,tau=1/12){
  const fStar=krOptimalF(kappa,tau);
  const fNaive=KR_MU/(KR_SIGMA*KR_SIGMA);
  const turn=Math.abs(fStar*(1-fStar));
  const tauStar=(kappa===0||turn===0)?0:Math.pow(
    (kappa*turn*KR_SIGMA*Math.sqrt(2/Math.PI))
    /(2*0.5*KR_SIGMA*KR_SIGMA*turn*turn),2/3);
  return {kappa,tau,mu:KR_MU,sigma:KR_SIGMA,fStar,fNaive,
    growthStar:krGrowth(fStar,kappa,tau),
    growthNaive:krGrowth(fNaive,kappa,tau),
    costStar:krCostDrag(fStar,kappa,tau),
    driftStar:krDrift(fStar,tau),tauStar,
    ladder:KR_LADDER.map(([t,label])=>{const f=krOptimalF(kappa,t);
      return {tau:t,label,fStar:f,
        growthStar:krGrowth(f,kappa,t)};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyRebalancing,krGrowth,
    krOptimalF,KR_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const kappa=Number($("kr-kappa").value)/10000;
    const a=analyzeKellyRebalancing(kappa,1/12);
    $("val-kr-kappa").textContent="kappa supuesta "
      +fmt(kappa*100)+" % por nocional operado supuesto "
      +"(mu supuesto 8 %, sigma supuesta 20 %, tau "
      +"supuesto mensual)";
    $("out-kr-main").textContent="f* "+fmt(a.fStar)
      +"x contra ingenuo "+fmt(a.fNaive)+"x supuesto";
    $("out-kr-growth").textContent="crecimiento supuesto "
      +fmt(a.growthStar*100)+" % contra "
      +fmt(a.growthNaive*100)+" % del ingenuo y 8,00 % "
      +"sin friccion supuesta";
    $("out-kr-tail").textContent="costo supuesto "
      +fmt(a.costStar*100)+" % + deriva supuesta "
      +fmt(a.driftStar*100)+" % por periodo; tau optimo "
      +"supuesto "+fmt(a.tauStar,3)+" del periodo";
    $("out-kr-ladder").textContent=a.ladder.map((r)=>
      r.label+": f* "+fmt(r.fStar)+"x, g supuesto "
      +fmt(r.growthStar*100)+" %").join(" · ");
  }
  $("kr-kappa").addEventListener("input",render);
  render();
}
