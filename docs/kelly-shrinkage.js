"use strict";
/* Kelly con error de estimación (ola 18). SIMULADOR
   ETIQUETADO, sin cuotas reales: prior Beta media p0 fuerza s,
   posterior p̃=(k+p0·s)/(n+s), stake plug-in f(p̂) vs
   shrinkage f(p̃) vs medio Kelly, crecimiento g evaluado en
   p̃. Idéntico a crossover/kelly_shrinkage.py. */
function ksKellyFraction(p,odds){
  if(odds<=1||p<=0||p>=1)throw new Error("cuota > 1 y p en (0,1)");
  const b=odds-1; return Math.max(0,(b*p-(1-p))/b);}
function ksKellyGrowth(f,p,odds){
  if(f<=0)return 0; if(f>=1)return -Infinity;
  return p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f);}
function analyzeKellyShrinkage(pHat=0.58,n=50,priorMean=0.5,
    priorStrength=100,odds=2){
  if(pHat<=0||pHat>=1||n<=0||priorStrength<0||priorMean<=0
     ||priorMean>=1||odds<=1)throw new Error("fuera de rango");
  const k=pHat*n, a=k+priorMean*priorStrength,
    b=(n-k)+(1-priorMean)*priorStrength;
  const pPost=a/(a+b);
  const sdPost=Math.sqrt(a*b/((a+b)*(a+b)*(a+b+1)));
  const fPlugin=ksKellyFraction(pHat,odds);
  const fShrink=ksKellyFraction(pPost,odds);
  const fHalf=fPlugin/2;
  return {pHat,n,priorMean,priorStrength,odds,pPost,sdPost,
    shrinkWeightData:n/(n+priorStrength),fPlugin,fShrink,
    fHalfPlugin:fHalf,
    gPluginAtPost:ksKellyGrowth(fPlugin,pPost,odds),
    gShrinkAtPost:ksKellyGrowth(fShrink,pPost,odds),
    gHalfAtPost:ksKellyGrowth(fHalf,pPost,odds),
    gPluginAtHat:ksKellyGrowth(fPlugin,pHat,odds),
    edgePost:pPost*odds-1};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyShrinkage,kellyFraction:ksKellyFraction,kellyGrowth:ksKellyGrowth};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const pHat=Number($("ks-phat").value)/100;
    const n=Number($("ks-n").value);
    const s=Number($("ks-prior").value);
    const odds=Number($("ks-odds").value)/100;
    $("val-ks-phat").textContent=fmt(pHat*100)+" %";
    $("val-ks-n").textContent=fmt(n,0)+" obs.";
    $("val-ks-prior").textContent="fuerza "+fmt(s,0);
    $("val-ks-odds").textContent=fmt(odds,2);
    const a=analyzeKellyShrinkage(pHat,n,0.5,s,odds);
    $("out-ks-post").textContent=fmt(a.pPost*100)
      +" % (SD "+fmt(a.sdPost*100)+" pp)";
    $("out-ks-stakes").textContent="plug-in "+fmt(a.fPlugin*100)
      +" % · shrinkage "+fmt(a.fShrink*100)
      +" % · ½ plug-in "+fmt(a.fHalfPlugin*100)+" %";
    $("out-ks-growth").textContent="g en p̃: plug-in "
      +fmt(a.gPluginAtPost*100,2)+" % · shrinkage "
      +fmt(a.gShrinkAtPost*100,2)+" % · ½ plug-in "
      +fmt(a.gHalfAtPost*100,2)+" % por apuesta";
    $("out-ks-weight").textContent="peso de tus datos "
      +fmt(a.shrinkWeightData*100,0)+" % · ventaja honesta "
      +fmt(a.edgePost*100)+" %";
  }
  ["ks-phat","ks-n","ks-prior","ks-odds"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
