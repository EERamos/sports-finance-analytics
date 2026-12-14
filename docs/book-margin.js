"use strict";
/* Margen por mercado (ola 9), EDUCACIÓN sin cuotas reales.
   Mismas fórmulas que crossover/book_margin.py. */
function analyzeBookMargin(nOutcomes=2, shavePp=0.025, favoriteFair=0.50){
  const overround=nOutcomes*shavePp;
  const margin=overround/(1+overround);
  const qFav=favoriteFair+shavePp;
  return {overround,margin,expectedLossPer100:100*margin,
    favoriteImplied:qFav,favoriteOdds:qFav<1?1/qFav:Infinity,
    favoriteFairOdds:1/favoriteFair,
    favoriteExpectedReturn:favoriteFair/qFav-1,breakeven:qFav};
}
if(typeof module!=="undefined"&&module.exports){module.exports={analyzeBookMargin};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",{minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["bm-n","bm-shave","bm-fav"];
  function render(){
    const n=Number($("bm-n").value), shave=Number($("bm-shave").value)/10;
    const fav=Number($("bm-fav").value);
    $("val-bm-n").textContent=n+" resultados";
    $("val-bm-shave").textContent=fmt(shave,1)+" pp";
    $("val-bm-fav").textContent=fmt(fav,0)+" %";
    const a=analyzeBookMargin(n,shave/100,fav/100);
    $("out-bm-overround").textContent=fmt(a.overround*100,1)+" %";
    $("out-bm-margin").textContent=fmt(a.margin*100,1)+" %";
    $("out-bm-loss").textContent="$"+fmt(a.expectedLossPer100,2);
    $("out-bm-odds").textContent=fmt(a.favoriteOdds,2)+" (justa "+fmt(a.favoriteFairOdds,2)+")";
    $("out-bm-favret").textContent=fmt(a.favoriteExpectedReturn*100,1)+" %";
    $("out-bm-breakeven").textContent=fmt(a.breakeven*100,1)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
