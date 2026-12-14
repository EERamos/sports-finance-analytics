"use strict";
/* Error del ensamble por brecha de altura x entrada del
   rival (ola 79). DATOS REALES: muestra comun ATP con
   altura plausible n=19.695, pesos congelados, brecha
   de altura firmada del favorito y entrada del rival
   (no favorito) reales, sin proxy. Ninguna celda vacia;
   celda mas chica favorito 7+ cm mas bajo rival LL
   validacion n=43. Identico a
   crossover/ensemble_height_gap_opponent_entry.py. */
const EHGEO_SIGNED=[{"label": "favorito 7+ cm más alto rival directo", "height_cat": "alto7", "entry": "directo", "period": "validación 2018-2021", "n": 1889, "brier": 0.201106, "fav_win_rate": 0.6924, "mean_p_fav": 0.6491, "gap": 0.0433}, {"label": "favorito 7+ cm más alto rival Q", "height_cat": "alto7", "entry": "Q", "period": "validación 2018-2021", "n": 358, "brier": 0.213689, "fav_win_rate": 0.662, "mean_p_fav": 0.6727, "gap": -0.0107}, {"label": "favorito 7+ cm más alto rival WC", "height_cat": "alto7", "entry": "WC", "period": "validación 2018-2021", "n": 145, "brier": 0.19958, "fav_win_rate": 0.6897, "mean_p_fav": 0.6772, "gap": 0.0125}, {"label": "favorito 7+ cm más alto rival LL", "height_cat": "alto7", "entry": "LL", "period": "validación 2018-2021", "n": 89, "brier": 0.17478, "fav_win_rate": 0.7753, "mean_p_fav": 0.6828, "gap": 0.0925}, {"label": "brecha menor de 7 cm rival directo", "height_cat": "media", "entry": "directo", "period": "validación 2018-2021", "n": 3093, "brier": 0.217271, "fav_win_rate": 0.6469, "mean_p_fav": 0.6295, "gap": 0.0174}, {"label": "brecha menor de 7 cm rival Q", "height_cat": "media", "entry": "Q", "period": "validación 2018-2021", "n": 596, "brier": 0.214305, "fav_win_rate": 0.6426, "mean_p_fav": 0.6529, "gap": -0.0103}, {"label": "brecha menor de 7 cm rival WC", "height_cat": "media", "entry": "WC", "period": "validación 2018-2021", "n": 257, "brier": 0.206146, "fav_win_rate": 0.6732, "mean_p_fav": 0.6576, "gap": 0.0156}, {"label": "brecha menor de 7 cm rival LL", "height_cat": "media", "entry": "LL", "period": "validación 2018-2021", "n": 141, "brier": 0.221297, "fav_win_rate": 0.6738, "mean_p_fav": 0.6549, "gap": 0.0189}, {"label": "favorito 7+ cm más bajo rival directo", "height_cat": "bajo7", "entry": "directo", "period": "validación 2018-2021", "n": 1341, "brier": 0.223413, "fav_win_rate": 0.6152, "mean_p_fav": 0.6235, "gap": -0.0083}, {"label": "favorito 7+ cm más bajo rival Q", "height_cat": "bajo7", "entry": "Q", "period": "validación 2018-2021", "n": 220, "brier": 0.230668, "fav_win_rate": 0.5909, "mean_p_fav": 0.644, "gap": -0.0531}, {"label": "favorito 7+ cm más bajo rival WC", "height_cat": "bajo7", "entry": "WC", "period": "validación 2018-2021", "n": 95, "brier": 0.246438, "fav_win_rate": 0.5789, "mean_p_fav": 0.6245, "gap": -0.0456}, {"label": "favorito 7+ cm más bajo rival LL", "height_cat": "bajo7", "entry": "LL", "period": "validación 2018-2021", "n": 43, "brier": 0.219483, "fav_win_rate": 0.6744, "mean_p_fav": 0.6276, "gap": 0.0468}, {"label": "favorito 7+ cm más alto rival directo", "height_cat": "alto7", "entry": "directo", "period": "test 2022-2026", "n": 2576, "brier": 0.203339, "fav_win_rate": 0.6844, "mean_p_fav": 0.6538, "gap": 0.0306}, {"label": "favorito 7+ cm más alto rival Q", "height_cat": "alto7", "entry": "Q", "period": "test 2022-2026", "n": 505, "brier": 0.207401, "fav_win_rate": 0.6812, "mean_p_fav": 0.6827, "gap": -0.0015}, {"label": "favorito 7+ cm más alto rival WC", "height_cat": "alto7", "entry": "WC", "period": "test 2022-2026", "n": 221, "brier": 0.210555, "fav_win_rate": 0.6516, "mean_p_fav": 0.6889, "gap": -0.0373}, {"label": "favorito 7+ cm más alto rival LL", "height_cat": "alto7", "entry": "LL", "period": "test 2022-2026", "n": 118, "brier": 0.222276, "fav_win_rate": 0.661, "mean_p_fav": 0.6839, "gap": -0.0229}, {"label": "brecha menor de 7 cm rival directo", "height_cat": "media", "entry": "directo", "period": "test 2022-2026", "n": 4361, "brier": 0.215778, "fav_win_rate": 0.6391, "mean_p_fav": 0.6353, "gap": 0.0038}, {"label": "brecha menor de 7 cm rival Q", "height_cat": "media", "entry": "Q", "period": "test 2022-2026", "n": 757, "brier": 0.224511, "fav_win_rate": 0.6248, "mean_p_fav": 0.6636, "gap": -0.0388}, {"label": "brecha menor de 7 cm rival WC", "height_cat": "media", "entry": "WC", "period": "test 2022-2026", "n": 396, "brier": 0.209744, "fav_win_rate": 0.6818, "mean_p_fav": 0.6431, "gap": 0.0387}, {"label": "brecha menor de 7 cm rival LL", "height_cat": "media", "entry": "LL", "period": "test 2022-2026", "n": 208, "brier": 0.211233, "fav_win_rate": 0.6875, "mean_p_fav": 0.6592, "gap": 0.0283}, {"label": "favorito 7+ cm más bajo rival directo", "height_cat": "bajo7", "entry": "directo", "period": "test 2022-2026", "n": 1473, "brier": 0.220689, "fav_win_rate": 0.6382, "mean_p_fav": 0.6187, "gap": 0.0195}, {"label": "favorito 7+ cm más bajo rival Q", "height_cat": "bajo7", "entry": "Q", "period": "test 2022-2026", "n": 263, "brier": 0.231158, "fav_win_rate": 0.5779, "mean_p_fav": 0.64, "gap": -0.0621}, {"label": "favorito 7+ cm más bajo rival WC", "height_cat": "bajo7", "entry": "WC", "period": "test 2022-2026", "n": 104, "brier": 0.228616, "fav_win_rate": 0.6058, "mean_p_fav": 0.6045, "gap": 0.0013}, {"label": "favorito 7+ cm más bajo rival LL", "height_cat": "bajo7", "entry": "LL", "period": "test 2022-2026", "n": 66, "brier": 0.221646, "fav_win_rate": 0.6061, "mean_p_fav": 0.6329, "gap": -0.0268}];
const EHGEO_BINS=[{"label": "favorito 7+ cm más alto rival directo", "height_cat": "alto7", "entry": "directo", "period": "validación 2018-2021", "n": 1889, "brier": 0.201106, "fav_win_rate": 0.6924, "mean_p_fav": 0.6491, "gap": 0.0433}, {"label": "favorito 7+ cm más alto rival Q", "height_cat": "alto7", "entry": "Q", "period": "validación 2018-2021", "n": 358, "brier": 0.213689, "fav_win_rate": 0.662, "mean_p_fav": 0.6727, "gap": -0.0107}, {"label": "favorito 7+ cm más alto rival WC", "height_cat": "alto7", "entry": "WC", "period": "validación 2018-2021", "n": 145, "brier": 0.19958, "fav_win_rate": 0.6897, "mean_p_fav": 0.6772, "gap": 0.0125}, {"label": "favorito 7+ cm más alto rival LL", "height_cat": "alto7", "entry": "LL", "period": "validación 2018-2021", "n": 89, "brier": 0.17478, "fav_win_rate": 0.7753, "mean_p_fav": 0.6828, "gap": 0.0925}, {"label": "favorito 7+ cm más alto rival directo", "height_cat": "alto7", "entry": "directo", "period": "test 2022-2026", "n": 2576, "brier": 0.203339, "fav_win_rate": 0.6844, "mean_p_fav": 0.6538, "gap": 0.0306}, {"label": "favorito 7+ cm más alto rival Q", "height_cat": "alto7", "entry": "Q", "period": "test 2022-2026", "n": 505, "brier": 0.207401, "fav_win_rate": 0.6812, "mean_p_fav": 0.6827, "gap": -0.0015}, {"label": "favorito 7+ cm más alto rival WC", "height_cat": "alto7", "entry": "WC", "period": "test 2022-2026", "n": 221, "brier": 0.210555, "fav_win_rate": 0.6516, "mean_p_fav": 0.6889, "gap": -0.0373}, {"label": "favorito 7+ cm más alto rival LL", "height_cat": "alto7", "entry": "LL", "period": "test 2022-2026", "n": 118, "brier": 0.222276, "fav_win_rate": 0.661, "mean_p_fav": 0.6839, "gap": -0.0229}];
const EHGEO_HEADLINE=[{"label": "favorito 7+ cm más alto rival directo", "height_cat": "alto7", "entry": "directo", "period": "test 2022-2026", "n": 2576, "brier": 0.203339, "fav_win_rate": 0.6844, "mean_p_fav": 0.6538, "gap": 0.0306}, {"label": "favorito 7+ cm más alto rival Q", "height_cat": "alto7", "entry": "Q", "period": "test 2022-2026", "n": 505, "brier": 0.207401, "fav_win_rate": 0.6812, "mean_p_fav": 0.6827, "gap": -0.0015}, {"label": "favorito 7+ cm más alto rival WC", "height_cat": "alto7", "entry": "WC", "period": "test 2022-2026", "n": 221, "brier": 0.210555, "fav_win_rate": 0.6516, "mean_p_fav": 0.6889, "gap": -0.0373}, {"label": "favorito 7+ cm más alto rival LL", "height_cat": "alto7", "entry": "LL", "period": "test 2022-2026", "n": 118, "brier": 0.222276, "fav_win_rate": 0.661, "mean_p_fav": 0.6839, "gap": -0.0229}, {"label": "brecha menor de 7 cm rival directo", "height_cat": "media", "entry": "directo", "period": "test 2022-2026", "n": 4361, "brier": 0.215778, "fav_win_rate": 0.6391, "mean_p_fav": 0.6353, "gap": 0.0038}, {"label": "brecha menor de 7 cm rival Q", "height_cat": "media", "entry": "Q", "period": "test 2022-2026", "n": 757, "brier": 0.224511, "fav_win_rate": 0.6248, "mean_p_fav": 0.6636, "gap": -0.0388}, {"label": "brecha menor de 7 cm rival WC", "height_cat": "media", "entry": "WC", "period": "test 2022-2026", "n": 396, "brier": 0.209744, "fav_win_rate": 0.6818, "mean_p_fav": 0.6431, "gap": 0.0387}, {"label": "brecha menor de 7 cm rival LL", "height_cat": "media", "entry": "LL", "period": "test 2022-2026", "n": 208, "brier": 0.211233, "fav_win_rate": 0.6875, "mean_p_fav": 0.6592, "gap": 0.0283}, {"label": "favorito 7+ cm más bajo rival directo", "height_cat": "bajo7", "entry": "directo", "period": "test 2022-2026", "n": 1473, "brier": 0.220689, "fav_win_rate": 0.6382, "mean_p_fav": 0.6187, "gap": 0.0195}, {"label": "favorito 7+ cm más bajo rival Q", "height_cat": "bajo7", "entry": "Q", "period": "test 2022-2026", "n": 263, "brier": 0.231158, "fav_win_rate": 0.5779, "mean_p_fav": 0.64, "gap": -0.0621}, {"label": "favorito 7+ cm más bajo rival WC", "height_cat": "bajo7", "entry": "WC", "period": "test 2022-2026", "n": 104, "brier": 0.228616, "fav_win_rate": 0.6058, "mean_p_fav": 0.6045, "gap": 0.0013}, {"label": "favorito 7+ cm más bajo rival LL", "height_cat": "bajo7", "entry": "LL", "period": "test 2022-2026", "n": 66, "brier": 0.221646, "fav_win_rate": 0.6061, "mean_p_fav": 0.6329, "gap": -0.0268}];
const EHGEO_LABELS=["favorito 7+ cm más alto rival directo", "favorito 7+ cm más alto rival Q", "favorito 7+ cm más alto rival WC", "favorito 7+ cm más alto rival LL", "brecha menor de 7 cm rival directo", "brecha menor de 7 cm rival Q", "brecha menor de 7 cm rival WC", "brecha menor de 7 cm rival LL", "favorito 7+ cm más bajo rival directo", "favorito 7+ cm más bajo rival Q", "favorito 7+ cm más bajo rival WC", "favorito 7+ cm más bajo rival LL"];
function analyzeEnsembleHeightGapOpponentEntry(index=0){
  if(!Number.isInteger(index)||index<0||index>=12)
    throw new Error("celda fuera de la tabla");
  const label=EHGEO_LABELS[index];
  return {index,label,
    rows:EHGEO_SIGNED.filter((r)=>r.label===label),
    headline:EHGEO_HEADLINE,bins:EHGEO_BINS,
    signed:EHGEO_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleHeightGapOpponentEntry,
    EHGEO_SIGNED,EHGEO_BINS,EHGEO_HEADLINE,EHGEO_LABELS};}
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
      EHGEO_SIGNED.find((r)=>r.height_cat==="alto7"
        &&r.entry===en
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-ehgeo"); if(!cv) return;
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
    ctx.fillText("brecha favorito 7+ cm más alto por entrada del rival, "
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
      ctx.fillText("alto rival "+ENTRIES[i],0,0);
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
    const a=analyzeEnsembleHeightGapOpponentEntry(
      Number($("ehgeo-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-ehgeo-bin").textContent=a.label;
    $("out-ehgeo-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-ehgeo-headline").textContent="favorito 7+ cm más alto "
      +"en test solo positivo contra rival directo: "+EHGEO_HEADLINE
      .filter((r)=>r.height_cat==="alto7")
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; contra Q/WC/LL queda negativo en test";
    $("out-ehgeo-bins").textContent="alto rival directo replica positivo; bajo rival Q replica negativo: "
      +EHGEO_SIGNED
      .filter((r)=>(r.height_cat==="alto7"
        &&r.entry==="directo")
        ||(r.height_cat==="bajo7"&&r.entry==="Q"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-ehgeo-ladder").textContent=EHGEO_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("ehgeo-bin").addEventListener("input",render);
  document.querySelectorAll("[data-ehgeo-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.ehgeoPeriod;
      document.querySelectorAll("[data-ehgeo-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-ehgeo"), tip=$("tip-ehgeo");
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
          :(hover>=0?EHGEO_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("ehgeo-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("ehgeo-csv"), pngBtn=$("ehgeo-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,height_cat,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EHGEO_SIGNED.map((r)=>[r.label,r.height_cat,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_height_gap_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_height_gap_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
