"use strict";
/* Kelly con redondeo a fichas (ola 26). SIMULADOR etiquetado:
   p, cuota, bankroll y ficha supuestos; g(f) exacto.
   Idéntico a crossover/kelly_chip_rounding.py. */
const KC_LADDER=[1,5,10,25,50,100];
function kcKellyFull(p,odds){
  if(odds<=1||!(p>0&&p<1))throw new Error("cuota > 1 y p en (0,1)");
  const b=odds-1;return Math.max(0,(b*p-(1-p))/b);}
function kcGrowth(f,p,odds){
  if(f<=0)return 0;
  if(f>=1)return -Infinity;
  return p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f);}
function kcRoundChip(stake,chip,mode){
  if(chip<=0)throw new Error("ficha positiva");
  const units=stake/chip;
  if(mode==="nearest")return Math.floor(units+0.5)*chip;
  if(mode==="down")return Math.floor(units)*chip;
  if(mode==="up")return Math.ceil(units)*chip;
  throw new Error("modo nearest/down/up");}
function kcPolicy(bankroll,chip,p,odds,mode){
  const fKelly=kcKellyFull(p,odds);
  const stakeExact=fKelly*bankroll;
  const stake=kcRoundChip(stakeExact,chip,mode);
  const f=stake/bankroll;
  const g=kcGrowth(f,p,odds),gMax=kcGrowth(fKelly,p,odds);
  return {mode,chip,stakeExact,stake,f,fKelly,g,gMax,
    retained:gMax>0?g/gMax:0,
    sizeError:stakeExact>0?stake/stakeExact-1:0};}
function analyzeKellyChipRounding(bankroll=850,chip=25,p=0.55,
    odds=2){
  if(bankroll<=0||chip<=0)throw new Error("supuestos");
  const policies={};
  ["nearest","down","up"].forEach((mode)=>{
    policies[mode]=kcPolicy(bankroll,chip,p,odds,mode);});
  const main=policies.nearest;
  return {bankroll,chip,p,odds,fKelly:main.fKelly,
    stakeExact:main.stakeExact,gMax:main.gMax,policies,main,
    ladder:KC_LADDER.map((c)=>
      kcPolicy(bankroll,c,p,odds,"nearest")),
    maxRelError:main.stakeExact>0
      ?chip/(2*main.stakeExact):Infinity,
    downBeatsUp:policies.down.g>policies.up.g};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyChipRounding,KC_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const bankroll=Number($("kc-bankroll").value);
    const chip=Number($("kc-chip").value);
    $("val-kc-bankroll").textContent="$"+fmt(bankroll)
      +" supuesto";
    $("val-kc-chip").textContent="$"+fmt(chip)+" supuesta";
    const a=analyzeKellyChipRounding(bankroll,chip);
    const n=a.policies.nearest,d=a.policies.down,
      u=a.policies.up;
    $("out-kc-main").textContent="stake Kelly $"
      +fmt(a.stakeExact)+" no existe en fichas de $"+fmt(chip)
      +": al más cercano $"+fmt(n.stake)+" (f="
      +fmt(100*n.f,2)+" %), retiene el "
      +fmt(100*n.retained,1)+" % de g máximo";
    $("out-kc-downup").textContent="hacia abajo $"+fmt(d.stake)
      +" retiene "+fmt(100*d.retained,1)+" %; hacia arriba $"
      +fmt(u.stake)+" retiene "+fmt(100*u.retained,1)
      +" %, pasarse duele más";
    $("out-kc-error").textContent="error relativo máximo al "
      +"redondear: "+fmt(100*a.maxRelError,1)
      +" % del stake (ficha/(2·stake)); g máximo "
      +fmt(100*a.gMax,3)+" %/apuesta (p supuesta 55 %)";
    $("out-kc-ladder").textContent=a.ladder.map((r)=>
      "ficha $"+fmt(r.chip)+": stake $"+fmt(r.stake)
      +", retiene "+fmt(100*r.retained,1)+" %").join(" · ");
  }
  ["kc-bankroll","kc-chip"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
