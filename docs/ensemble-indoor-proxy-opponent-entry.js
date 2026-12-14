"use strict";
/* Error del ensamble por indoor proxy x entrada del
   rival (ola 75). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, indoor proxy por nombre
   del torneo (lista declarada INDOOR_NAMES, proxy
   declarado) contra resto (proxy outdoor/no
   clasificado), entrada del rival (no favorito) real.
   Ninguna celda vacia; celda mas chica indoor proxy
   rival LL test n=56. Identico a
   crossover/ensemble_indoor_proxy_opponent_entry.py. */
const EIPOE_SIGNED=[{"brier": 0.215275, "entry": "directo", "fav_win_rate": 0.6664, "gap": 0.0411, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival directo", "mean_p_fav": 0.6253, "n": 1055, "period": "validación 2018-2021"}, {"brier": 0.215738, "entry": "Q", "fav_win_rate": 0.6318, "gap": -0.0222, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival Q", "mean_p_fav": 0.654, "n": 239, "period": "validación 2018-2021"}, {"brier": 0.206816, "entry": "WC", "fav_win_rate": 0.6854, "gap": 0.0234, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival WC", "mean_p_fav": 0.662, "n": 89, "period": "validación 2018-2021"}, {"brier": 0.206465, "entry": "LL", "fav_win_rate": 0.6818, "gap": -0.0027, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival LL", "mean_p_fav": 0.6845, "n": 66, "period": "validación 2018-2021"}, {"brier": 0.21339, "entry": "directo", "fav_win_rate": 0.6515, "gap": 0.0157, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival directo", "mean_p_fav": 0.6358, "n": 5271, "period": "validación 2018-2021"}, {"brier": 0.217553, "entry": "Q", "fav_win_rate": 0.6406, "gap": -0.0175, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival Q", "mean_p_fav": 0.6581, "n": 935, "period": "validación 2018-2021"}, {"brier": 0.213048, "entry": "WC", "fav_win_rate": 0.6544, "gap": -0.0015, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival WC", "mean_p_fav": 0.6559, "n": 408, "period": "validación 2018-2021"}, {"brier": 0.20565, "entry": "LL", "fav_win_rate": 0.715, "gap": 0.0632, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival LL", "mean_p_fav": 0.6518, "n": 207, "period": "validación 2018-2021"}, {"brier": 0.215024, "entry": "directo", "fav_win_rate": 0.6592, "gap": 0.0227, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival directo", "mean_p_fav": 0.6365, "n": 1109, "period": "test 2022-2026"}, {"brier": 0.204942, "entry": "Q", "fav_win_rate": 0.6869, "gap": 0.0129, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival Q", "mean_p_fav": 0.674, "n": 198, "period": "test 2022-2026"}, {"brier": 0.208279, "entry": "WC", "fav_win_rate": 0.6423, "gap": -0.0229, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival WC", "mean_p_fav": 0.6652, "n": 137, "period": "test 2022-2026"}, {"brier": 0.211004, "entry": "LL", "fav_win_rate": 0.6786, "gap": 0.0093, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival LL", "mean_p_fav": 0.6693, "n": 56, "period": "test 2022-2026"}, {"brier": 0.212338, "entry": "directo", "fav_win_rate": 0.6523, "gap": 0.014, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival directo", "mean_p_fav": 0.6383, "n": 7320, "period": "test 2022-2026"}, {"brier": 0.22227, "entry": "Q", "fav_win_rate": 0.6281, "gap": -0.0365, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival Q", "mean_p_fav": 0.6646, "n": 1331, "period": "test 2022-2026"}, {"brier": 0.213225, "entry": "WC", "fav_win_rate": 0.665, "gap": 0.0169, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival WC", "mean_p_fav": 0.6481, "n": 594, "period": "test 2022-2026"}, {"brier": 0.217071, "entry": "LL", "fav_win_rate": 0.6647, "gap": 0.0039, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival LL", "mean_p_fav": 0.6608, "n": 337, "period": "test 2022-2026"}];
const EIPOE_BINS=[{"brier": 0.215738, "entry": "Q", "fav_win_rate": 0.6318, "gap": -0.0222, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival Q", "mean_p_fav": 0.654, "n": 239, "period": "validación 2018-2021"}, {"brier": 0.217553, "entry": "Q", "fav_win_rate": 0.6406, "gap": -0.0175, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival Q", "mean_p_fav": 0.6581, "n": 935, "period": "validación 2018-2021"}, {"brier": 0.204942, "entry": "Q", "fav_win_rate": 0.6869, "gap": 0.0129, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival Q", "mean_p_fav": 0.674, "n": 198, "period": "test 2022-2026"}, {"brier": 0.22227, "entry": "Q", "fav_win_rate": 0.6281, "gap": -0.0365, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival Q", "mean_p_fav": 0.6646, "n": 1331, "period": "test 2022-2026"}];
const EIPOE_HEADLINE=[{"brier": 0.215024, "entry": "directo", "fav_win_rate": 0.6592, "gap": 0.0227, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival directo", "mean_p_fav": 0.6365, "n": 1109, "period": "test 2022-2026"}, {"brier": 0.204942, "entry": "Q", "fav_win_rate": 0.6869, "gap": 0.0129, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival Q", "mean_p_fav": 0.674, "n": 198, "period": "test 2022-2026"}, {"brier": 0.208279, "entry": "WC", "fav_win_rate": 0.6423, "gap": -0.0229, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival WC", "mean_p_fav": 0.6652, "n": 137, "period": "test 2022-2026"}, {"brier": 0.211004, "entry": "LL", "fav_win_rate": 0.6786, "gap": 0.0093, "indoor_bin": "indoor proxy (nombre)", "label": "indoor proxy (nombre) rival LL", "mean_p_fav": 0.6693, "n": 56, "period": "test 2022-2026"}, {"brier": 0.212338, "entry": "directo", "fav_win_rate": 0.6523, "gap": 0.014, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival directo", "mean_p_fav": 0.6383, "n": 7320, "period": "test 2022-2026"}, {"brier": 0.22227, "entry": "Q", "fav_win_rate": 0.6281, "gap": -0.0365, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival Q", "mean_p_fav": 0.6646, "n": 1331, "period": "test 2022-2026"}, {"brier": 0.213225, "entry": "WC", "fav_win_rate": 0.665, "gap": 0.0169, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival WC", "mean_p_fav": 0.6481, "n": 594, "period": "test 2022-2026"}, {"brier": 0.217071, "entry": "LL", "fav_win_rate": 0.6647, "gap": 0.0039, "indoor_bin": "resto (proxy outdoor/no clasificado)", "label": "resto (proxy outdoor/no clasificado) rival LL", "mean_p_fav": 0.6608, "n": 337, "period": "test 2022-2026"}];
const EIPOE_LABELS=["indoor proxy (nombre) rival directo", "indoor proxy (nombre) rival Q", "indoor proxy (nombre) rival WC", "indoor proxy (nombre) rival LL", "resto (proxy outdoor/no clasificado) rival directo", "resto (proxy outdoor/no clasificado) rival Q", "resto (proxy outdoor/no clasificado) rival WC", "resto (proxy outdoor/no clasificado) rival LL"];
function analyzeEnsembleIndoorProxyOpponentEntry(index=1){
  if(!Number.isInteger(index)||index<0||index>=8)
    throw new Error("celda fuera de la tabla");
  const label=EIPOE_LABELS[index];
  return {index,label,
    rows:EIPOE_SIGNED.filter((r)=>r.label===label),
    headline:EIPOE_HEADLINE,bins:EIPOE_BINS,
    signed:EIPOE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleIndoorProxyOpponentEntry,
    EIPOE_SIGNED,EIPOE_BINS,EIPOE_HEADLINE,EIPOE_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  function chartRows(){
    return EIPOE_LABELS.map((label)=>
      EIPOE_SIGNED.find((r)=>r.label===label
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-eipoe"); if(!cv) return;
    const ctx=cv.getContext("2d"), W=cv.width, H=cv.height;
    const dark=document.documentElement.dataset.theme==="dark";
    const ink=dark?"#f0e8d8":"#171510",
      muted=dark?"#b8ad94":"#6d6655",
      cobalt=dark?"#8fa8ff":"#1d3fae",
      red=dark?"#ff9a8a":"#a33327",
      paper=dark?"#1c1a16":"#fbf8ef";
    ctx.fillStyle=paper; ctx.fillRect(0,0,W,H);
    const rows=chartRows(), padL=54, padR=16, padT=34, padB=64;
    const maxAbs=0.08, zeroY=padT+(H-padT-padB)/2;
    const scale=(H-padT-padB)/2/maxAbs;
    ctx.strokeStyle=muted; ctx.lineWidth=1;
    [-0.06,-0.03,0,0.03,0.06].forEach((g)=>{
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
    ctx.fillText("brecha favorito indoor proxy × rival, "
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
      ctx.fillText(EIPOE_LABELS[i]
        .replace("indoor proxy (nombre)","indoor proxy")
        .replace("resto (proxy outdoor/no clasificado)","resto")
        .replace(" rival "," · "),0,0); ctx.restore();
      if(!r){ ctx.fillStyle=muted; ctx.textAlign="center";
        ctx.font="11px 'IBM Plex Mono',monospace";
        ctx.fillText("vacía",x+w/2,zeroY-8); return; }
      const h=r.gap*scale*anim;
      ctx.fillStyle=r.gap>=0?cobalt:red;
      if(i===hover){ ctx.strokeStyle=ink; ctx.lineWidth=2; }
      ctx.fillRect(x,zeroY-Math.max(h,0),w,Math.abs(h));
      if(i===hover) ctx.strokeRect(x,zeroY-Math.max(h,0),
        w,Math.abs(h));});
    if(hover>=0&&rows[hover]){
      const r=rows[hover], x=padL+hover*bw+bw/2;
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
    const a=analyzeEnsembleIndoorProxyOpponentEntry(
      Number($("eipoe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-eipoe-bin").textContent=a.label;
    $("out-eipoe-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-eipoe-headline").textContent="rival Q en test "
      +"vive en el resto, no bajo techo proxy: "+EIPOE_BINS
      .filter((r)=>r.period.startsWith("test"))
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; indoor proxy rival Q voltea desde validación";
    $("out-eipoe-bins").textContent="rival directo "
      +"replica positivo en ambos lados: "+EIPOE_SIGNED
      .filter((r)=>r.entry==="directo")
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-eipoe-ladder").textContent=EIPOE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("eipoe-bin").addEventListener("input",render);
  document.querySelectorAll("[data-eipoe-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.eipoePeriod;
      document.querySelectorAll("[data-eipoe-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-eipoe"), tip=$("tip-eipoe");
  if(cv){
    const pick=(ev)=>{
      const rect=cv.getBoundingClientRect();
      const x=(ev.clientX-rect.left)*cv.width/rect.width;
      const padL=54,padR=16;
      const i=Math.floor((x-padL)
        /((cv.width-padL-padR)/8));
      hover=(i>=0&&i<8)?i:-1; draw();
      if(tip){
        const r=hover>=0?chartRows()[hover]:null;
        tip.textContent=r?r.label+" · "+r.period
          +": brecha "+signed(r.gap)+", n="
          +r.n.toLocaleString("es-MX")+", Brier "
          +fmt(r.brier,6)
          :(hover>=0?EIPOE_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("eipoe-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("eipoe-csv"), pngBtn=$("eipoe-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,indoor_bin,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EIPOE_SIGNED.map((r)=>[r.label,r.indoor_bin,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_indoor_proxy_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_indoor_proxy_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
