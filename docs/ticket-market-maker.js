"use strict";
/* Creador de mercado en reventa de boletos (ola 25).
   ILUSTRATIVO etiquetado: valores, informados y comisión
   supuestos; bid/ask Glosten-Milgrom. Idéntico a
   crossover/ticket_market_maker.py. */
const TM_LADDER=[0,0.10,0.30,0.50];
function tmQuotes(alpha,q=0.50,vHigh=160,vLow=60){
  if(!(alpha>=0&&alpha<=1)||!(q>0&&q<1))
    throw new Error("supuestos");
  if(vHigh<vLow||vLow<0)throw new Error("valores");
  const uninformed=(1-alpha)/2;
  const pBuyHigh=alpha+uninformed;
  const pBuy=q*pBuyHigh+(1-q)*uninformed;
  const ask=(q*pBuyHigh*vHigh+(1-q)*uninformed*vLow)/pBuy;
  const pSellLow=alpha+uninformed;
  const pSell=1-pBuy;
  const bid=(q*uninformed*vHigh
    +(1-q)*pSellLow*vLow)/pSell;
  const fair=q*vHigh+(1-q)*vLow;
  return {alpha,ask,bid,mid:0.5*(ask+bid),fair,
    spread:ask-bid,spreadPctFair:fair>0?(ask-bid)/fair:0,
    pBuy};}
function analyzeTicketMarketMaker(alpha=0.30,q=0.50,
    vHigh=160,vLow=60,fee=0.10){
  if(!(fee>=0&&fee<1))throw new Error("comisión en [0,1)");
  const main=tmQuotes(alpha,q,vHigh,vLow);
  const buyerAllIn=main.ask*(1+fee);
  const sellerNet=main.bid*(1-fee);
  return {alpha,q,vHigh,vLow,fee,main,buyerAllIn,sellerNet,
    roundTripCost:buyerAllIn-sellerNet,
    ladder:TM_LADDER.map((a)=>tmQuotes(a,q,vHigh,vLow))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTicketMarketMaker,tmQuotes,TM_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const alpha=Number($("tm-alpha").value)/100;
    const fee=Number($("tm-fee").value)/100;
    $("val-tm-alpha").textContent=fmt(100*alpha)
      +" % informados supuestos";
    $("val-tm-fee").textContent=fmt(100*fee)
      +" % por lado supuesta";
    const a=analyzeTicketMarketMaker(alpha,0.50,160,60,fee);
    const m=a.main;
    $("out-tm-quotes").textContent="ask $"+fmt(m.ask,2)
      +" / bid $"+fmt(m.bid,2)+" (valor medio supuesto $"
      +fmt(m.fair)+": $160 o $60 al 50 %)";
    $("out-tm-spread").textContent="spread $"+fmt(m.spread,2)
      +" ("+fmt(100*m.spreadPctFair)+" % del valor medio) sin "
      +"que el creador gane en esperanza";
    $("out-tm-round").textContent="comprador paga $"
      +fmt(a.buyerAllIn,2)+", vendedor recibe $"
      +fmt(a.sellerNet,2)+": viaje redondo $"
      +fmt(a.roundTripCost,2);
    $("out-tm-ladder").textContent=a.ladder.map((r)=>
      "α="+fmt(100*r.alpha)+" %: spread $"+fmt(r.spread))
      .join(" · ");
  }
  ["tm-alpha","tm-fee"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
