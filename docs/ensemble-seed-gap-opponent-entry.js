"use strict";
/* Error del ensamble por brecha de siembra x entrada
   del rival (ola 81). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, categoria firmada de
   siembra del favorito y entrada del rival (no
   favorito) reales, sin proxy. Rival sembrado siempre
   directo: 9 celdas Q/WC/LL vacias por construccion,
   11 celdas con partidos. Identico a
   crossover/ensemble_seed_gap_opponent_entry.py. */
const ESGEO_SIGNED=[{"label": "favorito sembrado, rival sin semilla rival directo", "seed_cat": "sembrado_sin", "entry": "directo", "period": "validación 2018-2021", "n": 2728, "brier": 0.19672, "fav_win_rate": 0.691, "mean_p_fav": 0.6755, "gap": 0.0155}, {"label": "favorito sembrado, rival sin semilla rival Q", "seed_cat": "sembrado_sin", "entry": "Q", "period": "validación 2018-2021", "n": 581, "brier": 0.205544, "fav_win_rate": 0.6747, "mean_p_fav": 0.7063, "gap": -0.0316}, {"label": "favorito sembrado, rival sin semilla rival WC", "seed_cat": "sembrado_sin", "entry": "WC", "period": "validación 2018-2021", "n": 251, "brier": 0.189345, "fav_win_rate": 0.7211, "mean_p_fav": 0.6993, "gap": 0.0218}, {"label": "favorito sembrado, rival sin semilla rival LL", "seed_cat": "sembrado_sin", "entry": "LL", "period": "validación 2018-2021", "n": 108, "brier": 0.162317, "fav_win_rate": 0.8056, "mean_p_fav": 0.7268, "gap": 0.0788}, {"label": "ambos sembrados, favorito mejor semilla rival directo", "seed_cat": "ambos_mejor", "entry": "directo", "period": "validación 2018-2021", "n": 725, "brier": 0.204684, "fav_win_rate": 0.6993, "mean_p_fav": 0.6664, "gap": 0.0329}, {"label": "ninguno sembrado rival directo", "seed_cat": "ninguno", "entry": "directo", "period": "validación 2018-2021", "n": 2227, "brier": 0.228951, "fav_win_rate": 0.6188, "mean_p_fav": 0.595, "gap": 0.0238}, {"label": "ninguno sembrado rival Q", "seed_cat": "ninguno", "entry": "Q", "period": "validación 2018-2021", "n": 593, "brier": 0.228588, "fav_win_rate": 0.6037, "mean_p_fav": 0.6092, "gap": -0.0055}, {"label": "ninguno sembrado rival WC", "seed_cat": "ninguno", "entry": "WC", "period": "validación 2018-2021", "n": 246, "brier": 0.234978, "fav_win_rate": 0.5976, "mean_p_fav": 0.6138, "gap": -0.0162}, {"label": "ninguno sembrado rival LL", "seed_cat": "ninguno", "entry": "LL", "period": "validación 2018-2021", "n": 165, "brier": 0.234339, "fav_win_rate": 0.6424, "mean_p_fav": 0.6158, "gap": 0.0266}, {"label": "favorito sin semilla, rival sembrado rival directo", "seed_cat": "sin_sembrado", "entry": "directo", "period": "validación 2018-2021", "n": 493, "brier": 0.244469, "fav_win_rate": 0.5659, "mean_p_fav": 0.5571, "gap": 0.0088}, {"label": "ambos sembrados, favorito peor semilla rival directo", "seed_cat": "ambos_peor", "entry": "directo", "period": "validación 2018-2021", "n": 153, "brier": 0.238237, "fav_win_rate": 0.5752, "mean_p_fav": 0.5593, "gap": 0.0159}, {"label": "favorito sembrado, rival sin semilla rival directo", "seed_cat": "sembrado_sin", "entry": "directo", "period": "test 2022-2026", "n": 3622, "brier": 0.19369, "fav_win_rate": 0.704, "mean_p_fav": 0.6811, "gap": 0.0229}, {"label": "favorito sembrado, rival sin semilla rival Q", "seed_cat": "sembrado_sin", "entry": "Q", "period": "test 2022-2026", "n": 758, "brier": 0.201621, "fav_win_rate": 0.6966, "mean_p_fav": 0.7217, "gap": -0.0251}, {"label": "favorito sembrado, rival sin semilla rival WC", "seed_cat": "sembrado_sin", "entry": "WC", "period": "test 2022-2026", "n": 363, "brier": 0.193646, "fav_win_rate": 0.7218, "mean_p_fav": 0.6983, "gap": 0.0235}, {"label": "favorito sembrado, rival sin semilla rival LL", "seed_cat": "sembrado_sin", "entry": "LL", "period": "test 2022-2026", "n": 166, "brier": 0.176506, "fav_win_rate": 0.7771, "mean_p_fav": 0.7382, "gap": 0.0389}, {"label": "ambos sembrados, favorito mejor semilla rival directo", "seed_cat": "ambos_mejor", "entry": "directo", "period": "test 2022-2026", "n": 1142, "brier": 0.203003, "fav_win_rate": 0.6813, "mean_p_fav": 0.6606, "gap": 0.0207}, {"label": "ninguno sembrado rival directo", "seed_cat": "ninguno", "entry": "directo", "period": "test 2022-2026", "n": 2840, "brier": 0.232019, "fav_win_rate": 0.6134, "mean_p_fav": 0.5954, "gap": 0.018}, {"label": "ninguno sembrado rival Q", "seed_cat": "ninguno", "entry": "Q", "period": "test 2022-2026", "n": 771, "brier": 0.23812, "fav_win_rate": 0.5759, "mean_p_fav": 0.6108, "gap": -0.0349}, {"label": "ninguno sembrado rival WC", "seed_cat": "ninguno", "entry": "WC", "period": "test 2022-2026", "n": 368, "brier": 0.230697, "fav_win_rate": 0.6005, "mean_p_fav": 0.6049, "gap": -0.0044}, {"label": "ninguno sembrado rival LL", "seed_cat": "ninguno", "entry": "LL", "period": "test 2022-2026", "n": 227, "brier": 0.245239, "fav_win_rate": 0.5859, "mean_p_fav": 0.6063, "gap": -0.0204}, {"label": "favorito sin semilla, rival sembrado rival directo", "seed_cat": "sin_sembrado", "entry": "directo", "period": "test 2022-2026", "n": 581, "brier": 0.245832, "fav_win_rate": 0.525, "mean_p_fav": 0.5627, "gap": -0.0377}, {"label": "ambos sembrados, favorito peor semilla rival directo", "seed_cat": "ambos_peor", "entry": "directo", "period": "test 2022-2026", "n": 244, "brier": 0.236221, "fav_win_rate": 0.5369, "mean_p_fav": 0.5705, "gap": -0.0336}];
const ESGEO_BINS=[{"label": "favorito sembrado, rival sin semilla rival directo", "seed_cat": "sembrado_sin", "entry": "directo", "period": "validación 2018-2021", "n": 2728, "brier": 0.19672, "fav_win_rate": 0.691, "mean_p_fav": 0.6755, "gap": 0.0155}, {"label": "favorito sembrado, rival sin semilla rival Q", "seed_cat": "sembrado_sin", "entry": "Q", "period": "validación 2018-2021", "n": 581, "brier": 0.205544, "fav_win_rate": 0.6747, "mean_p_fav": 0.7063, "gap": -0.0316}, {"label": "favorito sembrado, rival sin semilla rival WC", "seed_cat": "sembrado_sin", "entry": "WC", "period": "validación 2018-2021", "n": 251, "brier": 0.189345, "fav_win_rate": 0.7211, "mean_p_fav": 0.6993, "gap": 0.0218}, {"label": "favorito sembrado, rival sin semilla rival LL", "seed_cat": "sembrado_sin", "entry": "LL", "period": "validación 2018-2021", "n": 108, "brier": 0.162317, "fav_win_rate": 0.8056, "mean_p_fav": 0.7268, "gap": 0.0788}, {"label": "favorito sembrado, rival sin semilla rival directo", "seed_cat": "sembrado_sin", "entry": "directo", "period": "test 2022-2026", "n": 3622, "brier": 0.19369, "fav_win_rate": 0.704, "mean_p_fav": 0.6811, "gap": 0.0229}, {"label": "favorito sembrado, rival sin semilla rival Q", "seed_cat": "sembrado_sin", "entry": "Q", "period": "test 2022-2026", "n": 758, "brier": 0.201621, "fav_win_rate": 0.6966, "mean_p_fav": 0.7217, "gap": -0.0251}, {"label": "favorito sembrado, rival sin semilla rival WC", "seed_cat": "sembrado_sin", "entry": "WC", "period": "test 2022-2026", "n": 363, "brier": 0.193646, "fav_win_rate": 0.7218, "mean_p_fav": 0.6983, "gap": 0.0235}, {"label": "favorito sembrado, rival sin semilla rival LL", "seed_cat": "sembrado_sin", "entry": "LL", "period": "test 2022-2026", "n": 166, "brier": 0.176506, "fav_win_rate": 0.7771, "mean_p_fav": 0.7382, "gap": 0.0389}];
const ESGEO_HEADLINE=[{"label": "favorito sembrado, rival sin semilla rival directo", "seed_cat": "sembrado_sin", "entry": "directo", "period": "test 2022-2026", "n": 3622, "brier": 0.19369, "fav_win_rate": 0.704, "mean_p_fav": 0.6811, "gap": 0.0229}, {"label": "favorito sembrado, rival sin semilla rival Q", "seed_cat": "sembrado_sin", "entry": "Q", "period": "test 2022-2026", "n": 758, "brier": 0.201621, "fav_win_rate": 0.6966, "mean_p_fav": 0.7217, "gap": -0.0251}, {"label": "favorito sembrado, rival sin semilla rival WC", "seed_cat": "sembrado_sin", "entry": "WC", "period": "test 2022-2026", "n": 363, "brier": 0.193646, "fav_win_rate": 0.7218, "mean_p_fav": 0.6983, "gap": 0.0235}, {"label": "favorito sembrado, rival sin semilla rival LL", "seed_cat": "sembrado_sin", "entry": "LL", "period": "test 2022-2026", "n": 166, "brier": 0.176506, "fav_win_rate": 0.7771, "mean_p_fav": 0.7382, "gap": 0.0389}, {"label": "ambos sembrados, favorito mejor semilla rival directo", "seed_cat": "ambos_mejor", "entry": "directo", "period": "test 2022-2026", "n": 1142, "brier": 0.203003, "fav_win_rate": 0.6813, "mean_p_fav": 0.6606, "gap": 0.0207}, {"label": "ninguno sembrado rival directo", "seed_cat": "ninguno", "entry": "directo", "period": "test 2022-2026", "n": 2840, "brier": 0.232019, "fav_win_rate": 0.6134, "mean_p_fav": 0.5954, "gap": 0.018}, {"label": "ninguno sembrado rival Q", "seed_cat": "ninguno", "entry": "Q", "period": "test 2022-2026", "n": 771, "brier": 0.23812, "fav_win_rate": 0.5759, "mean_p_fav": 0.6108, "gap": -0.0349}, {"label": "ninguno sembrado rival WC", "seed_cat": "ninguno", "entry": "WC", "period": "test 2022-2026", "n": 368, "brier": 0.230697, "fav_win_rate": 0.6005, "mean_p_fav": 0.6049, "gap": -0.0044}, {"label": "ninguno sembrado rival LL", "seed_cat": "ninguno", "entry": "LL", "period": "test 2022-2026", "n": 227, "brier": 0.245239, "fav_win_rate": 0.5859, "mean_p_fav": 0.6063, "gap": -0.0204}, {"label": "favorito sin semilla, rival sembrado rival directo", "seed_cat": "sin_sembrado", "entry": "directo", "period": "test 2022-2026", "n": 581, "brier": 0.245832, "fav_win_rate": 0.525, "mean_p_fav": 0.5627, "gap": -0.0377}, {"label": "ambos sembrados, favorito peor semilla rival directo", "seed_cat": "ambos_peor", "entry": "directo", "period": "test 2022-2026", "n": 244, "brier": 0.236221, "fav_win_rate": 0.5369, "mean_p_fav": 0.5705, "gap": -0.0336}];
const ESGEO_LABELS=["favorito sembrado, rival sin semilla rival directo", "favorito sembrado, rival sin semilla rival Q", "favorito sembrado, rival sin semilla rival WC", "favorito sembrado, rival sin semilla rival LL", "ambos sembrados, favorito mejor semilla rival directo", "ninguno sembrado rival directo", "ninguno sembrado rival Q", "ninguno sembrado rival WC", "ninguno sembrado rival LL", "favorito sin semilla, rival sembrado rival directo", "ambos sembrados, favorito peor semilla rival directo"];
function analyzeEnsembleSeedGapOpponentEntry(index=0){
  if(!Number.isInteger(index)||index<0||index>=11)
    throw new Error("celda fuera de la tabla");
  const label=ESGEO_LABELS[index];
  return {index,label,
    rows:ESGEO_SIGNED.filter((r)=>r.label===label),
    headline:ESGEO_HEADLINE,bins:ESGEO_BINS,
    signed:ESGEO_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSeedGapOpponentEntry,
    ESGEO_SIGNED,ESGEO_BINS,ESGEO_HEADLINE,ESGEO_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  const ENTRIES=["directo","Q","WC","LL"];
  function chartRows(){
    return ENTRIES.map((en)=>
      ESGEO_SIGNED.find((r)=>r.seed_cat==="sembrado_sin"
        &&r.entry===en
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-esgeo"); if(!cv) return;
    const ctx=cv.getContext("2d"), W=cv.width, H=cv.height;
    const dark=document.documentElement.dataset.theme==="dark";
    const ink=dark?"#f0e8d8":"#171510",
      muted=dark?"#b8ad94":"#6d6655",
      cobalt=dark?"#8fa8ff":"#1d3fae",
      red=dark?"#ff9a8a":"#a33327",
      paper=dark?"#1c1a16":"#fbf8ef";
    ctx.fillStyle=paper; ctx.fillRect(0,0,W,H);
    const rows=chartRows(), padL=54, padR=16, padT=34, padB=64;
    const maxAbs=0.10, zeroY=padT+(H-padT-padB)/2;
    const scale=(H-padT-padB)/2/maxAbs;
    ctx.strokeStyle=muted; ctx.lineWidth=1;
    [-0.09,-0.06,-0.03,0,0.03,0.06].forEach((g)=>{
      const y=zeroY-g*scale;
      ctx.globalAlpha=g===0?0.9:0.35;
      ctx.beginPath(); ctx.moveTo(padL,y);
      ctx.lineTo(W-padR,y); ctx.stroke();
      ctx.globalAlpha=1; ctx.fillStyle=muted;
      ctx.font="12px 'IBM Plex Mono',monospace";
      ctx.textAlign="right";
      ctx.fillText((g>0?"+":"")+fmt(g*100,0),padL-6,y+4);});
    ctx.fillStyle=ink; ctx.textAlign="left";
    ctx.font="bold 15px 'IBM Plex Mono',monospace";
    ctx.fillText("brecha favorito sembrado rival sin semilla por entrada del rival, "
      +(period==="test"?"test 2022-2026":"validación 2018-2021")
      +" (pp)",padL,20);
    const bw=(W-padL-padR)/rows.length;
    rows.forEach((r,i)=>{
      const x=padL+i*bw+bw*0.18, w=bw*0.64;
      ctx.save(); ctx.translate(x+w/2,H-8);
      ctx.rotate(-Math.PI/4); ctx.textAlign="right";
      ctx.fillStyle=i===hover?ink:muted;
      ctx.font=(i===hover?"bold ":"")
        +"11px 'IBM Plex Mono',monospace";
      ctx.fillText("sembrado rival "+ENTRIES[i],0,0);
      ctx.restore();
      if(!r){ ctx.fillStyle=muted; ctx.textAlign="center";
        ctx.font="11px 'IBM Plex Mono',monospace";
        ctx.fillText("vacía",x+w/2,zeroY-8); return; }
      const h=r.gap*scale*anim;
      ctx.fillStyle=r.gap>=0?cobalt:red;
      if(i===hover){ ctx.strokeStyle=ink; ctx.lineWidth=2; }
      ctx.fillRect(x,zeroY-Math.max(h,0),w,Math.abs(h));
      if(i===hover) ctx.strokeRect(x,zeroY-Math.max(h,0),
        w,Math.abs(h));
      if(anim>0.95){
        ctx.fillStyle=ink; ctx.textAlign="center";
        ctx.font="bold 12px 'IBM Plex Mono',monospace";
        ctx.fillText(signed(r.gap),x+w/2,
          r.gap>=0?zeroY-h-6:zeroY-h+16);}});
    if(hover>=0&&rows[hover]){
      const x=padL+hover*bw+bw/2;
      ctx.strokeStyle=ink; ctx.setLineDash([4,4]);
      ctx.beginPath(); ctx.moveTo(x,padT);
      ctx.lineTo(x,H-padB); ctx.stroke(); ctx.setLineDash([]);}
  }
  function animate(){
    if(reduced){ anim=1; draw(); return; }
    const t0=performance.now(); anim=0;
    const step=(t)=>{ anim=Math.min(1,(t-t0)/650);
      anim=1-Math.pow(1-anim,3); draw();
      if(anim<1) raf=requestAnimationFrame(step); };
    if(raf) cancelAnimationFrame(raf);
    raf=requestAnimationFrame(step);}
  function render(){
    const a=analyzeEnsembleSeedGapOpponentEntry(
      Number($("esgeo-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-esgeo-bin").textContent=a.label;
    $("out-esgeo-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-esgeo-headline").textContent="favorito sembrado, rival sin semilla "
      +"en test positivo contra directo/WC/LL y negativo contra Q: "+ESGEO_HEADLINE
      .filter((r)=>r.seed_cat==="sembrado_sin")
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; contra rival Q replica negativo en ambos periodos";
    $("out-esgeo-bins").textContent="sembrado rival directo replica positivo; sembrado rival Q replica negativo: "
      +ESGEO_SIGNED
      .filter((r)=>(r.seed_cat==="sembrado_sin"
        &&r.entry==="directo")
        ||(r.seed_cat==="sembrado_sin"&&r.entry==="Q"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-esgeo-ladder").textContent=ESGEO_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("esgeo-bin").addEventListener("input",render);
  document.querySelectorAll("[data-esgeo-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.esgeoPeriod;
      document.querySelectorAll("[data-esgeo-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-esgeo"), tip=$("tip-esgeo");
  if(cv){
    const pick=(ev)=>{
      const rect=cv.getBoundingClientRect();
      const x=(ev.clientX-rect.left)*cv.width/rect.width;
      const padL=54,padR=16;
      const i=Math.floor((x-padL)
        /((cv.width-padL-padR)/4));
      hover=(i>=0&&i<4)?i:-1; draw();
      if(tip){
        const r=hover>=0?chartRows()[hover]:null;
        tip.textContent=r?r.label+" · "+r.period
          +": brecha "+signed(r.gap)+", n="
          +r.n.toLocaleString("es-MX")+", Brier "
          +fmt(r.brier,6)
          :(hover>=0?ESGEO_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("esgeo-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("esgeo-csv"), pngBtn=$("esgeo-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,seed_cat,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=ESGEO_SIGNED.map((r)=>[r.label,r.seed_cat,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_seed_gap_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_seed_gap_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
