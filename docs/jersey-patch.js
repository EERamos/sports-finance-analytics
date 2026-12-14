"use strict";
/* Parche de patrocinio en la camiseta (ola 22). ILUSTRATIVO
   etiquetado: audiencia, CPM, visibilidad y fee supuestos;
   anualidad con hazard como naming rights (ola 21).
   Idéntico a crossover/jersey_patch.py. */
function jpExpectedPv(first,growth,discount,years,hazard){
  let s=0;
  for(let t=0;t<years;t++)
    s+=first*Math.pow(1+growth,t)*Math.pow(1-hazard,t)
      /Math.pow(1+discount,t);
  return s;}
function jpMediaValue(games,audienceMillions,cpm,visibility,
    social){
  return games*audienceMillions*1e6/1000*cpm*visibility
    *social/1e6;}
function analyzeJerseyPatch(games=60,audienceMillions=1,cpm=25,
    visibility=0.4,social=1.5,fee=1,growth=0.03,discount=0.08,
    years=5,hazard=0.01){
  if(games<=0||audienceMillions<=0||cpm<=0||fee<=0||years<1
     ||Math.floor(years)!==years||!(visibility>0&&visibility<=1)
     ||social<=0||!(hazard>=0&&hazard<1))
    throw new Error("supuestos");
  const annualMedia=jpMediaValue(games,audienceMillions,cpm,
    visibility,social);
  const pvMedia=jpExpectedPv(annualMedia,growth,discount,years,
    hazard);
  const pvFee=jpExpectedPv(fee,growth,discount,years,hazard);
  let nominalFee=0;
  for(let t=0;t<years;t++)nominalFee+=fee*Math.pow(1+growth,t);
  const ladder=[0.5,1,2,4].map((aud)=>{
    const m=jpMediaValue(games,aud,cpm,visibility,social);
    return {audienceMillions:aud,annualMedia:m,
      pvMedia:jpExpectedPv(m,growth,discount,years,hazard),
      feeOverMedia:fee/m};});
  return {games,audienceMillions,cpm,visibility,social,fee,
    growth,discount,years,hazard,
    impressionsMillions:games*audienceMillions,annualMedia,
    pvMedia,pvFee,nominalFee,feeOverMedia:fee/annualMedia,
    premiumPct:100*(fee/annualMedia-1),
    breakevenCpm:cpm*fee/annualMedia,
    breakevenAudience:audienceMillions*fee/annualMedia,ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeJerseyPatch};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const aud=Number($("jp-audience").value)/10;
    const cpm=Number($("jp-cpm").value);
    $("val-jp-audience").textContent=fmt(aud,1)
      +" M/partido supuesta";
    $("val-jp-cpm").textContent="$"+fmt(cpm,0)+" supuesto";
    const a=analyzeJerseyPatch(60,aud,cpm);
    $("out-jp-media").textContent="valor de medios $"
      +fmt(a.annualMedia,2)+" M/año (PV $"+fmt(a.pvMedia,2)
      +" M) vs fee $"+fmt(a.fee,2)+" M/año (PV $"
      +fmt(a.pvFee,2)+" M)";
    $("out-jp-premium").textContent="prima sobre CPM "
      +fmt(a.premiumPct)+" % · CPM de equilibrio $"
      +fmt(a.breakevenCpm,2);
    $("out-jp-breakeven").textContent="audiencia de equilibrio "
      +fmt(a.breakevenAudience,2)+" M/partido · impresiones "
      +fmt(a.impressionsMillions,0)+" M/año supuestas";
    $("out-jp-ladder").textContent=a.ladder.map((r)=>
      fmt(r.audienceMillions,1)+" M: $"+fmt(r.annualMedia,2)
      +"M/año").join(" · ");
  }
  ["jp-audience","jp-cpm"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
