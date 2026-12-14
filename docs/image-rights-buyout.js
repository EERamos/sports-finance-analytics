"use strict";
/* Buyout de derechos de imagen (ola 41).
   ILUSTRATIVO etiquetado: regalia supuesta $0,60 M
   supuestos creciendo 4 % supuesto, descuento supuesto
   8 % supuesto, hazard supuesto 2 % supuesto, plazo
   supuesto 15 anos supuestos. Identico a
   crossover/image_rights_buyout.py. */
const IRB_ROYALTY=0.60,IRB_GROWTH=0.04,IRB_DISCOUNT=0.08;
const IRB_YEARS=15,IRB_HAZARD=0.02;
const IRB_LADDER=[5,10,15,20,30];
function irbPv(royalty,years,hazard=IRB_HAZARD){
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=royalty*Math.pow(1+IRB_GROWTH,t-1)
      *Math.pow(1-hazard,t-1)
      /Math.pow(1+IRB_DISCOUNT,t);
  return pv;}
function analyzeImageBuyout(buyout=5){
  if(!(buyout>0)) throw new Error("supuestos positivos");
  const pv=irbPv(IRB_ROYALTY,IRB_YEARS);
  let breakevenYears=null;
  for(let y=1;y<=60;y++)
    if(irbPv(IRB_ROYALTY,y)>=buyout){
      breakevenYears=y;break;}
  return {buyout,royalty:IRB_ROYALTY,years:IRB_YEARS,
    pvRoyalty:pv,pvNoHazard:irbPv(IRB_ROYALTY,IRB_YEARS,0),
    gap:pv-buyout,breakevenRoyalty:buyout/irbPv(1,IRB_YEARS),
    breakevenYears,
    ladder:IRB_LADDER.map((y)=>({years:y,
      pvRoyalty:irbPv(IRB_ROYALTY,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeImageBuyout};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const buyout=Number($("irb-buyout").value);
    const a=analyzeImageBuyout(buyout);
    $("val-irb-buyout").textContent="buyout supuesto $"
      +fmt(buyout,1)+" M supuestos";
    $("out-irb-main").textContent="PV supuesto de la "
      +"regalia supuesta $"+fmt(a.pvRoyalty)
      +" M supuestos contra buyout supuesto $"
      +fmt(a.buyout,1)+" M supuestos (diferencia "
      +"supuesta $"+fmt(a.gap)+" M supuestos)";
    $("out-irb-breakeven").textContent="regalia "
      +"supuesta de equilibrio $"
      +fmt(a.breakevenRoyalty)
      +" M supuestos/año supuesto; la regalia supuesta "
      +(a.breakevenYears===null
        ?"no alcanza el buyout supuesto ni en 60 años supuestos"
        :"alcanza el buyout supuesto a los "
          +a.breakevenYears+" años supuestos");
    $("out-irb-hazard").textContent="sin hazard "
      +"supuesto la regalia supuesta vale $"
      +fmt(a.pvNoHazard)+" M supuestos";
    $("out-irb-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: PV supuesto $"
      +fmt(r.pvRoyalty)+" M supuestos").join(" · ");
  }
  $("irb-buyout").addEventListener("input",render);
  render();
}
