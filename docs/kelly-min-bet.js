"use strict";
/* Kelly con apuesta mínima (ola 25). SIMULADOR etiquetado:
   p, cuota, bankroll y mínimo supuestos; g(f) exacto.
   Idéntico a crossover/kelly_min_bet.py. */
const KM_LADDER=[250,500,1000,2000,5000];
function kmKellyFull(p,odds){
  if(odds<=1||!(p>0&&p<1))throw new Error("cuota > 1 y p en (0,1)");
  const b=odds-1;return Math.max(0,(b*p-(1-p))/b);}
function kmGrowth(f,p,odds){
  if(f<=0)return 0;
  if(f>=1)return -Infinity;
  return p*Math.log(1+(odds-1)*f)+(1-p)*Math.log(1-f);}
function kmPolicy(bankroll,minBet,p,odds){
  const fKelly=kmKellyFull(p,odds);
  const stakeKelly=fKelly*bankroll;
  const stakeForced=Math.max(stakeKelly,minBet);
  const fForced=stakeForced/bankroll;
  const binds=stakeKelly<minBet;
  return {bankroll,minBet,fKelly,stakeKelly,stakeForced,
    fForced,minBinds:binds,gKelly:kmGrowth(fKelly,p,odds),
    gForced:kmGrowth(fForced,p,odds),
    gSkip:binds?0:kmGrowth(fKelly,p,odds),
    multipleOfKelly:fKelly>0?fForced/fKelly:0};}
function analyzeKellyMinBet(bankroll=500,minBet=100,p=0.55,
    odds=2,nBets=250){
  if(bankroll<=0||minBet<0||nBets<1)throw new Error("supuestos");
  const main=kmPolicy(bankroll,minBet,p,odds);
  return {bankroll,minBet,p,odds,nBets,main,
    fKelly:main.fKelly,
    breakevenBankroll:main.fKelly>0?minBet/main.fKelly:Infinity,
    medianMultiplierKelly:Math.exp(nBets*main.gKelly),
    medianMultiplierForced:Math.exp(nBets*main.gForced),
    skipBeatsForced:main.gSkip>main.gForced,
    ladder:KM_LADDER.map((b)=>kmPolicy(b,minBet,p,odds))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyMinBet,KM_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const bankroll=Number($("kmin-bankroll").value);
    const minBet=Number($("kmin-min").value);
    $("val-kmin-bankroll").textContent="$"+fmt(bankroll)
      +" supuesto";
    $("val-kmin-min").textContent="$"+fmt(minBet)+" supuesto";
    const a=analyzeKellyMinBet(bankroll,minBet);
    const m=a.main;
    $("out-kmin-kelly").textContent="Kelly f="
      +fmt(100*m.fKelly,1)+" %: stake $"+fmt(m.stakeKelly)
      +", g="+fmt(100*m.gKelly,3)+" %/apuesta (p supuesta 55 %, "
      +"cuota 2,00)";
    $("out-kmin-forced").textContent=m.minBinds
      ?"mínimo manda: f="+fmt(100*m.fForced,1)+" % ("
        +fmt(m.multipleOfKelly,1)+"× Kelly), g="
        +fmt(100*m.gForced,3)+" %/apuesta"
      :"mínimo no muerde: stake Kelly $"+fmt(m.stakeKelly)
        +" ≥ mínimo $"+fmt(minBet);
    $("out-kmin-skip").textContent="saltar: g=0"
      +(a.skipBeatsForced?", gana a forzar el mínimo":"")
      +"; el mínimo deja de morder con bankroll $"
      +fmt(a.breakevenBankroll);
    $("out-kmin-ladder").textContent=a.ladder.map((r)=>
      "bankroll $"+fmt(r.bankroll)+": f forzada "
      +fmt(100*r.fForced,1)+" %, g "+fmt(100*r.gForced,3)+" %")
      .join(" · ");
  }
  ["kmin-bankroll","kmin-min"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
