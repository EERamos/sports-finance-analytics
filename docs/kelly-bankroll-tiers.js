"use strict";
/* Kelly por tramos de bankroll (ola 27). SIMULADOR etiquetado:
   p, cuota y tramos supuestos; g(f) exacto.
   Idéntico a crossover/kelly_bankroll_tiers.py. */
const KT_TIERS=[[0,0.25],[1000,0.5],[5000,0.75]];
const KT_LADDER=[250,500,999,1000,2500,4999,5000,10000,50000];
function ktKellyFull(p,odds){
  if(odds<=1||!(p>0&&p<1))throw new Error("cuota > 1 y p en (0,1)");
  const b=odds-1;return Math.max(0,(b*p-(1-p))/b);}
function kbtGrowth(f,p,odds){
  if(f<=0)return 0;
  if(f>=1)return -Infinity;
  return p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f);}
function ktTierLambda(bankroll){
  if(bankroll<=0)throw new Error("bankroll positivo");
  let lam=KT_TIERS[0][1];
  for(const [floor,value] of KT_TIERS)
    if(bankroll>=floor)lam=value;
  return lam;}
function ktSmoothLambda(bankroll){
  if(bankroll<=0)throw new Error("bankroll positivo");
  const lo=Math.log10(1000),hi=Math.log10(50000);
  const t=Math.min(1,Math.max(0,
    (Math.log10(bankroll)-lo)/(hi-lo)));
  return 0.25+0.5*t;}
function ktRow(bankroll,lam,p,odds){
  const fFull=ktKellyFull(p,odds),f=lam*fFull;
  const g=kbtGrowth(f,p,odds),gMax=kbtGrowth(fFull,p,odds);
  const up=Math.log(1+(odds-1)*f),down=Math.log(1-f);
  const variance=p*(up-g)**2+(1-p)*(down-g)**2;
  return {bankroll,lam,f,fFull,stake:f*bankroll,g,gMax,
    retained:gMax>0?g/gMax:0,
    betsToDouble:g>0?Math.log(2)/g:Infinity,
    logSd:Math.sqrt(variance)};}
function analyzeKellyBankrollTiers(bankroll=2500,p=0.55,odds=2){
  if(bankroll<=0)throw new Error("bankroll positivo");
  const main=ktRow(bankroll,ktTierLambda(bankroll),p,odds);
  const smooth=ktRow(bankroll,ktSmoothLambda(bankroll),p,odds);
  const cliffs=KT_TIERS.slice(1).map(([floor])=>{
    const below=ktRow(floor-1,ktTierLambda(floor-1),p,odds);
    const at=ktRow(floor,ktTierLambda(floor),p,odds);
    return {floor,stakeBelow:below.stake,stakeAt:at.stake,
      jump:at.stake/below.stake-1};});
  return {bankroll,p,odds,main,smooth,cliffs,
    ladder:KT_LADDER.map((b)=>ktRow(b,ktTierLambda(b),p,odds)),
    tiers:KT_TIERS.map(([floor,lam])=>{
      const r=ktRow(Math.max(floor,1),lam,p,odds);
      return {floor,lam,retained:r.retained,
        betsToDouble:r.betsToDouble,logSd:r.logSd,g:r.g};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyBankrollTiers,KT_TIERS,KT_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const bankroll=Number($("kbt-bankroll").value);
    $("val-kbt-bankroll").textContent="$"+fmt(bankroll)
      +" supuesto";
    const a=analyzeKellyBankrollTiers(bankroll),m=a.main;
    $("out-kbt-main").textContent="tramo λ="+fmt(m.lam,2)
      +" supuestos: stake $"+fmt(m.stake,2)+" (f="
      +fmt(100*m.f,2)+" %), retiene el "
      +fmt(100*m.retained)+" % del crecimiento máximo";
    $("out-kbt-double").textContent="~"+fmt(m.betsToDouble)
      +" apuestas esperadas para duplicar (log) y σ log "
      +fmt(100*m.logSd,1)+" %/apuesta; λ suave daría $"
      +fmt(a.smooth.stake,2)+" sin acantilado";
    $("out-kbt-cliff").textContent=a.cliffs.map((c)=>
      "en $"+fmt(c.floor)+" el stake salta $"
      +fmt(c.stakeBelow,2)+" → $"+fmt(c.stakeAt,2)+" (+"
      +fmt(100*c.jump)+" %)").join(" · ");
    $("out-kbt-ladder").textContent=a.tiers.map((t)=>
      "λ="+fmt(t.lam,2)+": retiene "+fmt(100*t.retained)
      +" %, duplica en ~"+fmt(t.betsToDouble)).join(" · ")
      +" · escalera: "+a.ladder.map((r)=>"$"+fmt(r.bankroll)
      +"→$"+fmt(r.stake)).join(" · ");
  }
  $("kbt-bankroll").addEventListener("input",render);
  render();
}
