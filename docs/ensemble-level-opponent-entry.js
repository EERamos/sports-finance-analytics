"use strict";
/* Error del ensamble por nivel x entrada del rival
   (ola 72). DATOS REALES: muestra comun ATP n=19.732,
   pesos congelados, nivel real tourney_level (G/M/A,
   Otros D/F/O), entrada del rival (no favorito) real.
   Otros rival Q/WC/LL vacias en ambos periodos,
   declarado; celda no vacia mas chica Grand Slam rival
   LL validacion n=42. Identico a
   crossover/ensemble_level_opponent_entry.py. */
const ELOE_SIGNED=[{"label": "Grand Slam (G) rival directo", "level": "G", "entry": "directo", "period": "validación 2018-2021", "n": 1410, "brier": 0.183252, "fav_win_rate": 0.727, "mean_p_fav": 0.6662, "gap": 0.0608}, {"label": "Grand Slam (G) rival Q", "level": "G", "entry": "Q", "period": "validación 2018-2021", "n": 190, "brier": 0.190574, "fav_win_rate": 0.7211, "mean_p_fav": 0.6871, "gap": 0.034}, {"label": "Grand Slam (G) rival WC", "level": "G", "entry": "WC", "period": "validación 2018-2021", "n": 55, "brier": 0.19091, "fav_win_rate": 0.6727, "mean_p_fav": 0.6867, "gap": -0.014}, {"label": "Grand Slam (G) rival LL", "level": "G", "entry": "LL", "period": "validación 2018-2021", "n": 42, "brier": 0.162201, "fav_win_rate": 0.8095, "mean_p_fav": 0.6759, "gap": 0.1336}, {"label": "Masters 1000 (M) rival directo", "level": "M", "entry": "directo", "period": "validación 2018-2021", "n": 1248, "brier": 0.219479, "fav_win_rate": 0.6378, "mean_p_fav": 0.6471, "gap": -0.0093}, {"label": "Masters 1000 (M) rival Q", "level": "M", "entry": "Q", "period": "validación 2018-2021", "n": 299, "brier": 0.217064, "fav_win_rate": 0.6388, "mean_p_fav": 0.6698, "gap": -0.031}, {"label": "Masters 1000 (M) rival WC", "level": "M", "entry": "WC", "period": "validación 2018-2021", "n": 101, "brier": 0.192724, "fav_win_rate": 0.6832, "mean_p_fav": 0.6755, "gap": 0.0077}, {"label": "Masters 1000 (M) rival LL", "level": "M", "entry": "LL", "period": "validación 2018-2021", "n": 52, "brier": 0.205591, "fav_win_rate": 0.75, "mean_p_fav": 0.6692, "gap": 0.0808}, {"label": "ATP 250/500 (A) rival directo", "level": "A", "entry": "directo", "period": "validación 2018-2021", "n": 3327, "brier": 0.225106, "fav_win_rate": 0.6267, "mean_p_fav": 0.6149, "gap": 0.0118}, {"label": "ATP 250/500 (A) rival Q", "level": "A", "entry": "Q", "period": "validación 2018-2021", "n": 685, "brier": 0.224617, "fav_win_rate": 0.6161, "mean_p_fav": 0.6435, "gap": -0.0274}, {"label": "ATP 250/500 (A) rival WC", "level": "A", "entry": "WC", "period": "validación 2018-2021", "n": 341, "brier": 0.221012, "fav_win_rate": 0.651, "mean_p_fav": 0.6467, "gap": 0.0043}, {"label": "ATP 250/500 (A) rival LL", "level": "A", "entry": "LL", "period": "validación 2018-2021", "n": 179, "brier": 0.216162, "fav_win_rate": 0.6704, "mean_p_fav": 0.6532, "gap": 0.0172}, {"label": "Otros (D/F/O) rival directo", "level": "X", "entry": "directo", "period": "validación 2018-2021", "n": 341, "brier": 0.207252, "fav_win_rate": 0.6774, "mean_p_fav": 0.6411, "gap": 0.0363}, {"label": "Grand Slam (G) rival directo", "level": "G", "entry": "directo", "period": "test 2022-2026", "n": 1670, "brier": 0.181064, "fav_win_rate": 0.7299, "mean_p_fav": 0.6641, "gap": 0.0658}, {"label": "Grand Slam (G) rival Q", "level": "G", "entry": "Q", "period": "test 2022-2026", "n": 192, "brier": 0.184866, "fav_win_rate": 0.6771, "mean_p_fav": 0.6923, "gap": -0.0152}, {"label": "Grand Slam (G) rival WC", "level": "G", "entry": "WC", "period": "test 2022-2026", "n": 92, "brier": 0.210586, "fav_win_rate": 0.6739, "mean_p_fav": 0.6799, "gap": -0.006}, {"label": "Grand Slam (G) rival LL", "level": "G", "entry": "LL", "period": "test 2022-2026", "n": 48, "brier": 0.21156, "fav_win_rate": 0.75, "mean_p_fav": 0.6801, "gap": 0.0699}, {"label": "Masters 1000 (M) rival directo", "level": "M", "entry": "directo", "period": "test 2022-2026", "n": 2127, "brier": 0.215781, "fav_win_rate": 0.6521, "mean_p_fav": 0.6446, "gap": 0.0075}, {"label": "Masters 1000 (M) rival Q", "level": "M", "entry": "Q", "period": "test 2022-2026", "n": 474, "brier": 0.22966, "fav_win_rate": 0.616, "mean_p_fav": 0.6789, "gap": -0.0629}, {"label": "Masters 1000 (M) rival WC", "level": "M", "entry": "WC", "period": "test 2022-2026", "n": 152, "brier": 0.221684, "fav_win_rate": 0.6579, "mean_p_fav": 0.6562, "gap": 0.0017}, {"label": "Masters 1000 (M) rival LL", "level": "M", "entry": "LL", "period": "test 2022-2026", "n": 108, "brier": 0.224599, "fav_win_rate": 0.6481, "mean_p_fav": 0.6655, "gap": -0.0174}, {"label": "ATP 250/500 (A) rival directo", "level": "A", "entry": "directo", "period": "test 2022-2026", "n": 4124, "brier": 0.223786, "fav_win_rate": 0.6232, "mean_p_fav": 0.6236, "gap": -0.0004}, {"label": "ATP 250/500 (A) rival Q", "level": "A", "entry": "Q", "period": "test 2022-2026", "n": 863, "brier": 0.222556, "fav_win_rate": 0.6373, "mean_p_fav": 0.6527, "gap": -0.0154}, {"label": "ATP 250/500 (A) rival WC", "level": "A", "entry": "WC", "period": "test 2022-2026", "n": 487, "brier": 0.209692, "fav_win_rate": 0.6591, "mean_p_fav": 0.6444, "gap": 0.0147}, {"label": "ATP 250/500 (A) rival LL", "level": "A", "entry": "LL", "period": "test 2022-2026", "n": 237, "brier": 0.213324, "fav_win_rate": 0.6582, "mean_p_fav": 0.6568, "gap": 0.0014}, {"label": "Otros (D/F/O) rival directo", "level": "X", "entry": "directo", "period": "test 2022-2026", "n": 508, "brier": 0.213662, "fav_win_rate": 0.6496, "mean_p_fav": 0.6429, "gap": 0.0067}];
const ELOE_BINS=[{"label": "Grand Slam (G) rival Q", "level": "G", "entry": "Q", "period": "validación 2018-2021", "n": 190, "brier": 0.190574, "fav_win_rate": 0.7211, "mean_p_fav": 0.6871, "gap": 0.034}, {"label": "Masters 1000 (M) rival Q", "level": "M", "entry": "Q", "period": "validación 2018-2021", "n": 299, "brier": 0.217064, "fav_win_rate": 0.6388, "mean_p_fav": 0.6698, "gap": -0.031}, {"label": "ATP 250/500 (A) rival Q", "level": "A", "entry": "Q", "period": "validación 2018-2021", "n": 685, "brier": 0.224617, "fav_win_rate": 0.6161, "mean_p_fav": 0.6435, "gap": -0.0274}, {"label": "Grand Slam (G) rival Q", "level": "G", "entry": "Q", "period": "test 2022-2026", "n": 192, "brier": 0.184866, "fav_win_rate": 0.6771, "mean_p_fav": 0.6923, "gap": -0.0152}, {"label": "Masters 1000 (M) rival Q", "level": "M", "entry": "Q", "period": "test 2022-2026", "n": 474, "brier": 0.22966, "fav_win_rate": 0.616, "mean_p_fav": 0.6789, "gap": -0.0629}, {"label": "ATP 250/500 (A) rival Q", "level": "A", "entry": "Q", "period": "test 2022-2026", "n": 863, "brier": 0.222556, "fav_win_rate": 0.6373, "mean_p_fav": 0.6527, "gap": -0.0154}];
const ELOE_HEADLINE=[{"label": "Grand Slam (G) rival directo", "level": "G", "entry": "directo", "period": "test 2022-2026", "n": 1670, "brier": 0.181064, "fav_win_rate": 0.7299, "mean_p_fav": 0.6641, "gap": 0.0658}, {"label": "Grand Slam (G) rival Q", "level": "G", "entry": "Q", "period": "test 2022-2026", "n": 192, "brier": 0.184866, "fav_win_rate": 0.6771, "mean_p_fav": 0.6923, "gap": -0.0152}, {"label": "Grand Slam (G) rival WC", "level": "G", "entry": "WC", "period": "test 2022-2026", "n": 92, "brier": 0.210586, "fav_win_rate": 0.6739, "mean_p_fav": 0.6799, "gap": -0.006}, {"label": "Grand Slam (G) rival LL", "level": "G", "entry": "LL", "period": "test 2022-2026", "n": 48, "brier": 0.21156, "fav_win_rate": 0.75, "mean_p_fav": 0.6801, "gap": 0.0699}, {"label": "Masters 1000 (M) rival directo", "level": "M", "entry": "directo", "period": "test 2022-2026", "n": 2127, "brier": 0.215781, "fav_win_rate": 0.6521, "mean_p_fav": 0.6446, "gap": 0.0075}, {"label": "Masters 1000 (M) rival Q", "level": "M", "entry": "Q", "period": "test 2022-2026", "n": 474, "brier": 0.22966, "fav_win_rate": 0.616, "mean_p_fav": 0.6789, "gap": -0.0629}, {"label": "Masters 1000 (M) rival WC", "level": "M", "entry": "WC", "period": "test 2022-2026", "n": 152, "brier": 0.221684, "fav_win_rate": 0.6579, "mean_p_fav": 0.6562, "gap": 0.0017}, {"label": "Masters 1000 (M) rival LL", "level": "M", "entry": "LL", "period": "test 2022-2026", "n": 108, "brier": 0.224599, "fav_win_rate": 0.6481, "mean_p_fav": 0.6655, "gap": -0.0174}, {"label": "ATP 250/500 (A) rival directo", "level": "A", "entry": "directo", "period": "test 2022-2026", "n": 4124, "brier": 0.223786, "fav_win_rate": 0.6232, "mean_p_fav": 0.6236, "gap": -0.0004}, {"label": "ATP 250/500 (A) rival Q", "level": "A", "entry": "Q", "period": "test 2022-2026", "n": 863, "brier": 0.222556, "fav_win_rate": 0.6373, "mean_p_fav": 0.6527, "gap": -0.0154}, {"label": "ATP 250/500 (A) rival WC", "level": "A", "entry": "WC", "period": "test 2022-2026", "n": 487, "brier": 0.209692, "fav_win_rate": 0.6591, "mean_p_fav": 0.6444, "gap": 0.0147}, {"label": "ATP 250/500 (A) rival LL", "level": "A", "entry": "LL", "period": "test 2022-2026", "n": 237, "brier": 0.213324, "fav_win_rate": 0.6582, "mean_p_fav": 0.6568, "gap": 0.0014}, {"label": "Otros (D/F/O) rival directo", "level": "X", "entry": "directo", "period": "test 2022-2026", "n": 508, "brier": 0.213662, "fav_win_rate": 0.6496, "mean_p_fav": 0.6429, "gap": 0.0067}];
const ELOE_LABELS=["Grand Slam (G) rival directo", "Grand Slam (G) rival Q", "Grand Slam (G) rival WC", "Grand Slam (G) rival LL", "Masters 1000 (M) rival directo", "Masters 1000 (M) rival Q", "Masters 1000 (M) rival WC", "Masters 1000 (M) rival LL", "ATP 250/500 (A) rival directo", "ATP 250/500 (A) rival Q", "ATP 250/500 (A) rival WC", "ATP 250/500 (A) rival LL", "Otros (D/F/O) rival directo", "Otros (D/F/O) rival Q", "Otros (D/F/O) rival WC", "Otros (D/F/O) rival LL"];
function analyzeEnsembleLevelOpponentEntry(index=5){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=ELOE_LABELS[index];
  return {index,label,
    rows:ELOE_SIGNED.filter((r)=>r.label===label),
    headline:ELOE_HEADLINE,bins:ELOE_BINS,
    signed:ELOE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleLevelOpponentEntry,
    ELOE_SIGNED,ELOE_BINS,ELOE_HEADLINE,ELOE_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  function chartRows(){
    return ELOE_LABELS.map((label)=>
      ELOE_SIGNED.find((r)=>r.label===label
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-eloe"); if(!cv) return;
    const ctx=cv.getContext("2d"), W=cv.width, H=cv.height;
    const dark=document.documentElement.dataset.theme==="dark";
    const ink=dark?"#f0e8d8":"#171510",
      muted=dark?"#b8ad94":"#6d6655",
      cobalt=dark?"#8fa8ff":"#1d3fae",
      red=dark?"#ff9a8a":"#a33327",
      paper=dark?"#1c1a16":"#fbf8ef";
    ctx.fillStyle=paper; ctx.fillRect(0,0,W,H);
    const rows=chartRows(), padL=54, padR=16, padT=34, padB=64;
    const maxAbs=0.14, zeroY=padT+(H-padT-padB)/2;
    const scale=(H-padT-padB)/2/maxAbs;
    ctx.strokeStyle=muted; ctx.lineWidth=1;
    [-0.10,-0.05,0,0.05,0.10].forEach((g)=>{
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
    ctx.fillText("brecha favorito por celda, "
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
      ctx.fillText(ELOE_LABELS[i]
        .replace("Grand Slam (G)","G")
        .replace("Masters 1000 (M)","M")
        .replace("ATP 250/500 (A)","A")
        .replace("Otros (D/F/O)","Otros")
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
    const a=analyzeEnsembleLevelOpponentEntry(
      Number($("eloe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-eloe-bin").textContent=a.label;
    $("out-eloe-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-eloe-headline").textContent="rival Q en test "
      +"negativo en los tres niveles grandes, vive en "
      +"Masters: "+ELOE_BINS
      .filter((r)=>r.period.startsWith("test"))
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; Otros rival Q vacía en ambos periodos";
    $("out-eloe-bins").textContent="rival directo en "
      +"Grand Slam replica: "+ELOE_SIGNED
      .filter((r)=>r.label==="Grand Slam (G) rival directo")
      .map((r)=>r.period.split(" ")[0]+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ");
    $("out-eloe-ladder").textContent=ELOE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("eloe-bin").addEventListener("input",render);
  document.querySelectorAll("[data-eloe-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.eloePeriod;
      document.querySelectorAll("[data-eloe-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-eloe"), tip=$("tip-eloe");
  if(cv){
    const pick=(ev)=>{
      const rect=cv.getBoundingClientRect();
      const x=(ev.clientX-rect.left)*cv.width/rect.width;
      const padL=54,padR=16;
      const i=Math.floor((x-padL)
        /((cv.width-padL-padR)/16));
      hover=(i>=0&&i<16)?i:-1; draw();
      if(tip){
        const r=hover>=0?chartRows()[hover]:null;
        tip.textContent=r?r.label+" · "+r.period
          +": brecha "+signed(r.gap)+", n="
          +r.n.toLocaleString("es-MX")+", Brier "
          +fmt(r.brier,6)
          :(hover>=0?ELOE_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("eloe-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("eloe-csv"), pngBtn=$("eloe-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,level,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=ELOE_SIGNED.map((r)=>[r.label,r.level,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_level_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_level_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
