"use strict";
/* Error del ensamble por transicion x entrada del rival
   (ola 71). DATOS REALES: muestra comun ATP n=19.732,
   pesos congelados, transicion = proxy declarado de mes
   de inicio abr/jun/jul (ola 48), entrada del rival (no
   favorito) real. Ninguna celda vacia; la mas chica
   transicion rival LL validacion n=79, declarada.
   Identico a crossover/ensemble_transition_opponent_entry.py. */
const ETOE_SIGNED=[{"label": "transición rival directo", "transition": true, "entry": "directo", "period": "validación 2018-2021", "n": 1594, "brier": 0.222273, "fav_win_rate": 0.6267, "mean_p_fav": 0.6234, "gap": 0.0033}, {"label": "transición rival Q", "transition": true, "entry": "Q", "period": "validación 2018-2021", "n": 300, "brier": 0.228826, "fav_win_rate": 0.63, "mean_p_fav": 0.6491, "gap": -0.0191}, {"label": "transición rival WC", "transition": true, "entry": "WC", "period": "validación 2018-2021", "n": 144, "brier": 0.209917, "fav_win_rate": 0.6875, "mean_p_fav": 0.6364, "gap": 0.0511}, {"label": "transición rival LL", "transition": true, "entry": "LL", "period": "validación 2018-2021", "n": 79, "brier": 0.233929, "fav_win_rate": 0.6582, "mean_p_fav": 0.6481, "gap": 0.0101}, {"label": "estable rival directo", "transition": false, "entry": "directo", "period": "validación 2018-2021", "n": 4732, "brier": 0.210818, "fav_win_rate": 0.6631, "mean_p_fav": 0.6377, "gap": 0.0254}, {"label": "estable rival Q", "transition": false, "entry": "Q", "period": "validación 2018-2021", "n": 874, "brier": 0.213187, "fav_win_rate": 0.6419, "mean_p_fav": 0.6601, "gap": -0.0182}, {"label": "estable rival WC", "transition": false, "entry": "WC", "period": "validación 2018-2021", "n": 353, "brier": 0.212754, "fav_win_rate": 0.6487, "mean_p_fav": 0.6654, "gap": -0.0167}, {"label": "estable rival LL", "transition": false, "entry": "LL", "period": "validación 2018-2021", "n": 194, "brier": 0.194411, "fav_win_rate": 0.7268, "mean_p_fav": 0.6644, "gap": 0.0624}, {"label": "transición rival directo", "transition": true, "entry": "directo", "period": "test 2022-2026", "n": 2297, "brier": 0.217584, "fav_win_rate": 0.6395, "mean_p_fav": 0.6287, "gap": 0.0108}, {"label": "transición rival Q", "transition": true, "entry": "Q", "period": "test 2022-2026", "n": 441, "brier": 0.217436, "fav_win_rate": 0.6553, "mean_p_fav": 0.6571, "gap": -0.0018}, {"label": "transición rival WC", "transition": true, "entry": "WC", "period": "test 2022-2026", "n": 178, "brier": 0.195498, "fav_win_rate": 0.7191, "mean_p_fav": 0.6395, "gap": 0.0796}, {"label": "transición rival LL", "transition": true, "entry": "LL", "period": "test 2022-2026", "n": 122, "brier": 0.213642, "fav_win_rate": 0.6557, "mean_p_fav": 0.6412, "gap": 0.0145}, {"label": "estable rival directo", "transition": false, "entry": "directo", "period": "test 2022-2026", "n": 6132, "brier": 0.210859, "fav_win_rate": 0.6583, "mean_p_fav": 0.6416, "gap": 0.0167}, {"label": "estable rival Q", "transition": false, "entry": "Q", "period": "test 2022-2026", "n": 1088, "brier": 0.221075, "fav_win_rate": 0.6278, "mean_p_fav": 0.6693, "gap": -0.0415}, {"label": "estable rival WC", "transition": false, "entry": "WC", "period": "test 2022-2026", "n": 553, "brier": 0.217706, "fav_win_rate": 0.642, "mean_p_fav": 0.6551, "gap": -0.0131}, {"label": "estable rival LL", "transition": false, "entry": "LL", "period": "test 2022-2026", "n": 271, "brier": 0.217361, "fav_win_rate": 0.6716, "mean_p_fav": 0.6714, "gap": 0.0002}];
const ETOE_BINS=[{"label": "transición rival Q", "transition": true, "entry": "Q", "period": "validación 2018-2021", "n": 300, "brier": 0.228826, "fav_win_rate": 0.63, "mean_p_fav": 0.6491, "gap": -0.0191}, {"label": "estable rival Q", "transition": false, "entry": "Q", "period": "validación 2018-2021", "n": 874, "brier": 0.213187, "fav_win_rate": 0.6419, "mean_p_fav": 0.6601, "gap": -0.0182}, {"label": "transición rival Q", "transition": true, "entry": "Q", "period": "test 2022-2026", "n": 441, "brier": 0.217436, "fav_win_rate": 0.6553, "mean_p_fav": 0.6571, "gap": -0.0018}, {"label": "estable rival Q", "transition": false, "entry": "Q", "period": "test 2022-2026", "n": 1088, "brier": 0.221075, "fav_win_rate": 0.6278, "mean_p_fav": 0.6693, "gap": -0.0415}];
const ETOE_HEADLINE=[{"label": "transición rival directo", "transition": true, "entry": "directo", "period": "test 2022-2026", "n": 2297, "brier": 0.217584, "fav_win_rate": 0.6395, "mean_p_fav": 0.6287, "gap": 0.0108}, {"label": "transición rival Q", "transition": true, "entry": "Q", "period": "test 2022-2026", "n": 441, "brier": 0.217436, "fav_win_rate": 0.6553, "mean_p_fav": 0.6571, "gap": -0.0018}, {"label": "transición rival WC", "transition": true, "entry": "WC", "period": "test 2022-2026", "n": 178, "brier": 0.195498, "fav_win_rate": 0.7191, "mean_p_fav": 0.6395, "gap": 0.0796}, {"label": "transición rival LL", "transition": true, "entry": "LL", "period": "test 2022-2026", "n": 122, "brier": 0.213642, "fav_win_rate": 0.6557, "mean_p_fav": 0.6412, "gap": 0.0145}, {"label": "estable rival directo", "transition": false, "entry": "directo", "period": "test 2022-2026", "n": 6132, "brier": 0.210859, "fav_win_rate": 0.6583, "mean_p_fav": 0.6416, "gap": 0.0167}, {"label": "estable rival Q", "transition": false, "entry": "Q", "period": "test 2022-2026", "n": 1088, "brier": 0.221075, "fav_win_rate": 0.6278, "mean_p_fav": 0.6693, "gap": -0.0415}, {"label": "estable rival WC", "transition": false, "entry": "WC", "period": "test 2022-2026", "n": 553, "brier": 0.217706, "fav_win_rate": 0.642, "mean_p_fav": 0.6551, "gap": -0.0131}, {"label": "estable rival LL", "transition": false, "entry": "LL", "period": "test 2022-2026", "n": 271, "brier": 0.217361, "fav_win_rate": 0.6716, "mean_p_fav": 0.6714, "gap": 0.0002}];
const ETOE_LABELS=["transición rival directo", "transición rival Q", "transición rival WC", "transición rival LL", "estable rival directo", "estable rival Q", "estable rival WC", "estable rival LL"];
function analyzeEnsembleTransitionOpponentEntry(index=5){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=ETOE_LABELS[index];
  return {index,label,
    rows:ETOE_SIGNED.filter((r)=>r.label===label),
    headline:ETOE_HEADLINE,bins:ETOE_BINS,
    signed:ETOE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleTransitionOpponentEntry,
    ETOE_SIGNED,ETOE_BINS,ETOE_HEADLINE};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  function render(){
    const a=analyzeEnsembleTransitionOpponentEntry(
      Number($("etoe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-etoe-bin").textContent=a.label;
    $("out-etoe-main").textContent=a.label+": brecha "
      +(val?"validacion "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validacion sin partidos (n=0, celda vacia)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacia)");
    $("out-etoe-headline").textContent="rival Q negativo "
      +"en las cuatro celdas, vive en estable: "
      +ETOE_BINS.map((r)=>
      r.label+" "+r.period.split(" ")[0]+" "
      +signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ")
      +"; rival WC parte el signo por transicion";
    $("out-etoe-bins").textContent="test rival directo: "
      +ETOE_HEADLINE.filter((r)=>r.entry==="directo")
      .map((r)=>r.label+" "+signed(r.gap)
      +" (n="+r.n+")").join(" \u00b7 ");
    $("out-etoe-ladder").textContent=ETOE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
  }
  $("etoe-bin").addEventListener("input",render);
  render();
}
