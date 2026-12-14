"use strict";
/* Error del ensamble por tipo de entrada x entrada
   del rival (ola 82). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, entrada de favorito y
   rival reales, sin proxy, cruce completo 4x4 sin
   agrupar resto; 16 celdas con partidos, varias
   chicas (minimo n=4), ruido declarado. Identico a
   crossover/ensemble_entry_opponent_entry.py. */
const EEOE_SIGNED=[{"label": "favorito directo, rival directo", "fav_entry": "directo", "entry": "directo", "period": "validación 2018-2021", "n": 5944, "brier": 0.212174, "fav_win_rate": 0.6578, "mean_p_fav": 0.6384, "gap": 0.0194}, {"label": "favorito directo, rival Q", "fav_entry": "directo", "entry": "Q", "period": "validación 2018-2021", "n": 1052, "brier": 0.215266, "fav_win_rate": 0.6445, "mean_p_fav": 0.6655, "gap": -0.021}, {"label": "favorito directo, rival WC", "fav_entry": "directo", "entry": "WC", "period": "validación 2018-2021", "n": 446, "brier": 0.211157, "fav_win_rate": 0.6682, "mean_p_fav": 0.6631, "gap": 0.0051}, {"label": "favorito directo, rival LL", "fav_entry": "directo", "entry": "LL", "period": "validación 2018-2021", "n": 233, "brier": 0.203543, "fav_win_rate": 0.7082, "mean_p_fav": 0.6706, "gap": 0.0376}, {"label": "favorito Q, rival directo", "fav_entry": "Q", "entry": "directo", "period": "validación 2018-2021", "n": 167, "brier": 0.231247, "fav_win_rate": 0.6228, "mean_p_fav": 0.5593, "gap": 0.0635}, {"label": "favorito Q, rival Q", "fav_entry": "Q", "entry": "Q", "period": "validación 2018-2021", "n": 58, "brier": 0.23752, "fav_win_rate": 0.5862, "mean_p_fav": 0.5662, "gap": 0.02}, {"label": "favorito Q, rival WC", "fav_entry": "Q", "entry": "WC", "period": "validación 2018-2021", "n": 26, "brier": 0.228287, "fav_win_rate": 0.5769, "mean_p_fav": 0.5887, "gap": -0.0118}, {"label": "favorito Q, rival LL", "fav_entry": "Q", "entry": "LL", "period": "validación 2018-2021", "n": 16, "brier": 0.207663, "fav_win_rate": 0.8125, "mean_p_fav": 0.5658, "gap": 0.2467}, {"label": "favorito WC, rival directo", "fav_entry": "WC", "entry": "directo", "period": "validación 2018-2021", "n": 134, "brier": 0.239434, "fav_win_rate": 0.5597, "mean_p_fav": 0.576, "gap": -0.0163}, {"label": "favorito WC, rival Q", "fav_entry": "WC", "entry": "Q", "period": "validación 2018-2021", "n": 35, "brier": 0.232579, "fav_win_rate": 0.6, "mean_p_fav": 0.615, "gap": -0.015}, {"label": "favorito WC, rival WC", "fav_entry": "WC", "entry": "WC", "period": "validación 2018-2021", "n": 13, "brier": 0.251266, "fav_win_rate": 0.4615, "mean_p_fav": 0.5981, "gap": -0.1366}, {"label": "favorito WC, rival LL", "fav_entry": "WC", "entry": "LL", "period": "validación 2018-2021", "n": 11, "brier": 0.213078, "fav_win_rate": 0.6364, "mean_p_fav": 0.625, "gap": 0.0114}, {"label": "favorito LL, rival directo", "fav_entry": "LL", "entry": "directo", "period": "validación 2018-2021", "n": 36, "brier": 0.24515, "fav_win_rate": 0.5556, "mean_p_fav": 0.555, "gap": 0.0006}, {"label": "favorito LL, rival Q", "fav_entry": "LL", "entry": "Q", "period": "validación 2018-2021", "n": 16, "brier": 0.242982, "fav_win_rate": 0.5625, "mean_p_fav": 0.5492, "gap": 0.0133}, {"label": "favorito LL, rival WC", "fav_entry": "LL", "entry": "WC", "period": "validación 2018-2021", "n": 6, "brier": 0.240381, "fav_win_rate": 0.5, "mean_p_fav": 0.5626, "gap": -0.0626}, {"label": "favorito LL, rival LL", "fav_entry": "LL", "entry": "LL", "period": "validación 2018-2021", "n": 4, "brier": 0.22753, "fav_win_rate": 0.75, "mean_p_fav": 0.5451, "gap": 0.2049}, {"label": "favorito directo, rival directo", "fav_entry": "directo", "entry": "directo", "period": "test 2022-2026", "n": 7839, "brier": 0.210528, "fav_win_rate": 0.6576, "mean_p_fav": 0.6428, "gap": 0.0148}, {"label": "favorito directo, rival Q", "fav_entry": "directo", "entry": "Q", "period": "test 2022-2026", "n": 1365, "brier": 0.21785, "fav_win_rate": 0.6425, "mean_p_fav": 0.6727, "gap": -0.0302}, {"label": "favorito directo, rival WC", "fav_entry": "directo", "entry": "WC", "period": "test 2022-2026", "n": 642, "brier": 0.209903, "fav_win_rate": 0.6682, "mean_p_fav": 0.6614, "gap": 0.0068}, {"label": "favorito directo, rival LL", "fav_entry": "directo", "entry": "LL", "period": "test 2022-2026", "n": 326, "brier": 0.210938, "fav_win_rate": 0.6748, "mean_p_fav": 0.6788, "gap": -0.004}, {"label": "favorito Q, rival directo", "fav_entry": "Q", "entry": "directo", "period": "test 2022-2026", "n": 226, "brier": 0.238915, "fav_win_rate": 0.6504, "mean_p_fav": 0.5526, "gap": 0.0978}, {"label": "favorito Q, rival Q", "fav_entry": "Q", "entry": "Q", "period": "test 2022-2026", "n": 58, "brier": 0.245458, "fav_win_rate": 0.569, "mean_p_fav": 0.5799, "gap": -0.0109}, {"label": "favorito Q, rival WC", "fav_entry": "Q", "entry": "WC", "period": "test 2022-2026", "n": 34, "brier": 0.2113, "fav_win_rate": 0.7353, "mean_p_fav": 0.5634, "gap": 0.1719}, {"label": "favorito Q, rival LL", "fav_entry": "Q", "entry": "LL", "period": "test 2022-2026", "n": 38, "brier": 0.252504, "fav_win_rate": 0.6316, "mean_p_fav": 0.5663, "gap": 0.0653}, {"label": "favorito WC, rival directo", "fav_entry": "WC", "entry": "directo", "period": "test 2022-2026", "n": 193, "brier": 0.244722, "fav_win_rate": 0.5492, "mean_p_fav": 0.5875, "gap": -0.0383}, {"label": "favorito WC, rival Q", "fav_entry": "WC", "entry": "Q", "period": "test 2022-2026", "n": 66, "brier": 0.253907, "fav_win_rate": 0.4848, "mean_p_fav": 0.6279, "gap": -0.1431}, {"label": "favorito WC, rival WC", "fav_entry": "WC", "entry": "WC", "period": "test 2022-2026", "n": 25, "brier": 0.225353, "fav_win_rate": 0.68, "mean_p_fav": 0.5822, "gap": 0.0978}, {"label": "favorito WC, rival LL", "fav_entry": "WC", "entry": "LL", "period": "test 2022-2026", "n": 17, "brier": 0.24142, "fav_win_rate": 0.5882, "mean_p_fav": 0.5912, "gap": -0.003}, {"label": "favorito LL, rival directo", "fav_entry": "LL", "entry": "directo", "period": "test 2022-2026", "n": 57, "brier": 0.244472, "fav_win_rate": 0.5614, "mean_p_fav": 0.5689, "gap": -0.0075}, {"label": "favorito LL, rival Q", "fav_entry": "LL", "entry": "Q", "period": "test 2022-2026", "n": 18, "brier": 0.248202, "fav_win_rate": 0.5556, "mean_p_fav": 0.5948, "gap": -0.0392}, {"label": "favorito LL, rival WC", "fav_entry": "LL", "entry": "WC", "period": "test 2022-2026", "n": 13, "brier": 0.236202, "fav_win_rate": 0.3846, "mean_p_fav": 0.5717, "gap": -0.1871}, {"label": "favorito LL, rival LL", "fav_entry": "LL", "entry": "LL", "period": "test 2022-2026", "n": 4, "brier": 0.201109, "fav_win_rate": 0.75, "mean_p_fav": 0.5734, "gap": 0.1766}];
const EEOE_BINS=[{"label": "favorito Q, rival directo", "fav_entry": "Q", "entry": "directo", "period": "validación 2018-2021", "n": 167, "brier": 0.231247, "fav_win_rate": 0.6228, "mean_p_fav": 0.5593, "gap": 0.0635}, {"label": "favorito Q, rival Q", "fav_entry": "Q", "entry": "Q", "period": "validación 2018-2021", "n": 58, "brier": 0.23752, "fav_win_rate": 0.5862, "mean_p_fav": 0.5662, "gap": 0.02}, {"label": "favorito Q, rival WC", "fav_entry": "Q", "entry": "WC", "period": "validación 2018-2021", "n": 26, "brier": 0.228287, "fav_win_rate": 0.5769, "mean_p_fav": 0.5887, "gap": -0.0118}, {"label": "favorito Q, rival LL", "fav_entry": "Q", "entry": "LL", "period": "validación 2018-2021", "n": 16, "brier": 0.207663, "fav_win_rate": 0.8125, "mean_p_fav": 0.5658, "gap": 0.2467}, {"label": "favorito Q, rival directo", "fav_entry": "Q", "entry": "directo", "period": "test 2022-2026", "n": 226, "brier": 0.238915, "fav_win_rate": 0.6504, "mean_p_fav": 0.5526, "gap": 0.0978}, {"label": "favorito Q, rival Q", "fav_entry": "Q", "entry": "Q", "period": "test 2022-2026", "n": 58, "brier": 0.245458, "fav_win_rate": 0.569, "mean_p_fav": 0.5799, "gap": -0.0109}, {"label": "favorito Q, rival WC", "fav_entry": "Q", "entry": "WC", "period": "test 2022-2026", "n": 34, "brier": 0.2113, "fav_win_rate": 0.7353, "mean_p_fav": 0.5634, "gap": 0.1719}, {"label": "favorito Q, rival LL", "fav_entry": "Q", "entry": "LL", "period": "test 2022-2026", "n": 38, "brier": 0.252504, "fav_win_rate": 0.6316, "mean_p_fav": 0.5663, "gap": 0.0653}];
const EEOE_HEADLINE=[{"label": "favorito directo, rival directo", "fav_entry": "directo", "entry": "directo", "period": "test 2022-2026", "n": 7839, "brier": 0.210528, "fav_win_rate": 0.6576, "mean_p_fav": 0.6428, "gap": 0.0148}, {"label": "favorito directo, rival Q", "fav_entry": "directo", "entry": "Q", "period": "test 2022-2026", "n": 1365, "brier": 0.21785, "fav_win_rate": 0.6425, "mean_p_fav": 0.6727, "gap": -0.0302}, {"label": "favorito directo, rival WC", "fav_entry": "directo", "entry": "WC", "period": "test 2022-2026", "n": 642, "brier": 0.209903, "fav_win_rate": 0.6682, "mean_p_fav": 0.6614, "gap": 0.0068}, {"label": "favorito directo, rival LL", "fav_entry": "directo", "entry": "LL", "period": "test 2022-2026", "n": 326, "brier": 0.210938, "fav_win_rate": 0.6748, "mean_p_fav": 0.6788, "gap": -0.004}, {"label": "favorito Q, rival directo", "fav_entry": "Q", "entry": "directo", "period": "test 2022-2026", "n": 226, "brier": 0.238915, "fav_win_rate": 0.6504, "mean_p_fav": 0.5526, "gap": 0.0978}, {"label": "favorito Q, rival Q", "fav_entry": "Q", "entry": "Q", "period": "test 2022-2026", "n": 58, "brier": 0.245458, "fav_win_rate": 0.569, "mean_p_fav": 0.5799, "gap": -0.0109}, {"label": "favorito Q, rival WC", "fav_entry": "Q", "entry": "WC", "period": "test 2022-2026", "n": 34, "brier": 0.2113, "fav_win_rate": 0.7353, "mean_p_fav": 0.5634, "gap": 0.1719}, {"label": "favorito Q, rival LL", "fav_entry": "Q", "entry": "LL", "period": "test 2022-2026", "n": 38, "brier": 0.252504, "fav_win_rate": 0.6316, "mean_p_fav": 0.5663, "gap": 0.0653}, {"label": "favorito WC, rival directo", "fav_entry": "WC", "entry": "directo", "period": "test 2022-2026", "n": 193, "brier": 0.244722, "fav_win_rate": 0.5492, "mean_p_fav": 0.5875, "gap": -0.0383}, {"label": "favorito WC, rival Q", "fav_entry": "WC", "entry": "Q", "period": "test 2022-2026", "n": 66, "brier": 0.253907, "fav_win_rate": 0.4848, "mean_p_fav": 0.6279, "gap": -0.1431}, {"label": "favorito WC, rival WC", "fav_entry": "WC", "entry": "WC", "period": "test 2022-2026", "n": 25, "brier": 0.225353, "fav_win_rate": 0.68, "mean_p_fav": 0.5822, "gap": 0.0978}, {"label": "favorito WC, rival LL", "fav_entry": "WC", "entry": "LL", "period": "test 2022-2026", "n": 17, "brier": 0.24142, "fav_win_rate": 0.5882, "mean_p_fav": 0.5912, "gap": -0.003}, {"label": "favorito LL, rival directo", "fav_entry": "LL", "entry": "directo", "period": "test 2022-2026", "n": 57, "brier": 0.244472, "fav_win_rate": 0.5614, "mean_p_fav": 0.5689, "gap": -0.0075}, {"label": "favorito LL, rival Q", "fav_entry": "LL", "entry": "Q", "period": "test 2022-2026", "n": 18, "brier": 0.248202, "fav_win_rate": 0.5556, "mean_p_fav": 0.5948, "gap": -0.0392}, {"label": "favorito LL, rival WC", "fav_entry": "LL", "entry": "WC", "period": "test 2022-2026", "n": 13, "brier": 0.236202, "fav_win_rate": 0.3846, "mean_p_fav": 0.5717, "gap": -0.1871}, {"label": "favorito LL, rival LL", "fav_entry": "LL", "entry": "LL", "period": "test 2022-2026", "n": 4, "brier": 0.201109, "fav_win_rate": 0.75, "mean_p_fav": 0.5734, "gap": 0.1766}];
const EEOE_LABELS=["favorito directo, rival directo", "favorito directo, rival Q", "favorito directo, rival WC", "favorito directo, rival LL", "favorito Q, rival directo", "favorito Q, rival Q", "favorito Q, rival WC", "favorito Q, rival LL", "favorito WC, rival directo", "favorito WC, rival Q", "favorito WC, rival WC", "favorito WC, rival LL", "favorito LL, rival directo", "favorito LL, rival Q", "favorito LL, rival WC", "favorito LL, rival LL"];
function analyzeEnsembleEntryOpponentEntry(index=4){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=EEOE_LABELS[index];
  return {index,label,
    rows:EEOE_SIGNED.filter((r)=>r.label===label),
    headline:EEOE_HEADLINE,bins:EEOE_BINS,
    signed:EEOE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleEntryOpponentEntry,
    EEOE_SIGNED,EEOE_BINS,EEOE_HEADLINE,EEOE_LABELS};}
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
      EEOE_SIGNED.find((r)=>r.fav_entry==="Q"
        &&r.entry===en
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-eeoe"); if(!cv) return;
    const ctx=cv.getContext("2d"), W=cv.width, H=cv.height;
    const dark=document.documentElement.dataset.theme==="dark";
    const ink=dark?"#f0e8d8":"#171510",
      muted=dark?"#b8ad94":"#6d6655",
      cobalt=dark?"#8fa8ff":"#1d3fae",
      red=dark?"#ff9a8a":"#a33327",
      paper=dark?"#1c1a16":"#fbf8ef";
    ctx.fillStyle=paper; ctx.fillRect(0,0,W,H);
    const rows=chartRows(), padL=54, padR=16, padT=34, padB=64;
    const maxAbs=0.20, zeroY=padT+(H-padT-padB)/2;
    const scale=(H-padT-padB)/2/maxAbs;
    ctx.strokeStyle=muted; ctx.lineWidth=1;
    [-0.18,-0.12,-0.06,0,0.06,0.12].forEach((g)=>{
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
    ctx.fillText("brecha favorito Q por entrada del rival, "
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
      ctx.fillText("fav Q rival "+ENTRIES[i],0,0);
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
    const a=analyzeEnsembleEntryOpponentEntry(
      Number($("eeoe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-eeoe-bin").textContent=a.label;
    $("out-eeoe-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-eeoe-headline").textContent="favorito Q en test positivo contra directo/WC/LL y negativo contra Q: "+EEOE_HEADLINE
      .filter((r)=>r.fav_entry==="Q")
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; favorito Q rival directo replica positivo en ambos periodos";
    $("out-eeoe-bins").textContent="favorito Q rival directo replica positivo; favorito directo rival Q replica negativo: "
      +EEOE_SIGNED
      .filter((r)=>(r.fav_entry==="Q"
        &&r.entry==="directo")
        ||(r.fav_entry==="directo"&&r.entry==="Q"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-eeoe-ladder").textContent=EEOE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("eeoe-bin").addEventListener("input",render);
  document.querySelectorAll("[data-eeoe-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.eeoePeriod;
      document.querySelectorAll("[data-eeoe-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-eeoe"), tip=$("tip-eeoe");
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
          :(hover>=0?EEOE_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $( "eeoe-bin").value=hover+4; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("eeoe-csv"), pngBtn=$("eeoe-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,fav_entry,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EEOE_SIGNED.map((r)=>[r.label,r.fav_entry,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_entry_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_entry_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
