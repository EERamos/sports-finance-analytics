"use strict";
/* Error del ensamble por ronda x entrada del rival
   (ola 73). DATOS REALES: muestra comun ATP n=19.732,
   pesos congelados, ronda real agrupada temprana/media/
   tardia/resto, entrada del rival (no favorito) real.
   Resto rival Q/WC/LL vacias en ambos periodos,
   declarado; celda no vacia mas chica tardia rival LL
   validacion n=32. Identico a
   crossover/ensemble_round_opponent_entry.py. */
const EROE_SIGNED=[{"label": "temprana (R128+R64) rival directo", "round_bin": "temprana (R128+R64)", "entry": "directo", "period": "validación 2018-2021", "n": 1686, "brier": 0.202834, "fav_win_rate": 0.6785, "mean_p_fav": 0.6403, "gap": 0.0382}, {"label": "temprana (R128+R64) rival Q", "round_bin": "temprana (R128+R64)", "entry": "Q", "period": "validación 2018-2021", "n": 389, "brier": 0.215593, "fav_win_rate": 0.6504, "mean_p_fav": 0.6553, "gap": -0.0049}, {"label": "temprana (R128+R64) rival WC", "round_bin": "temprana (R128+R64)", "entry": "WC", "period": "validación 2018-2021", "n": 122, "brier": 0.218598, "fav_win_rate": 0.6148, "mean_p_fav": 0.6548, "gap": -0.04}, {"label": "temprana (R128+R64) rival LL", "round_bin": "temprana (R128+R64)", "entry": "LL", "period": "validación 2018-2021", "n": 72, "brier": 0.205779, "fav_win_rate": 0.7083, "mean_p_fav": 0.659, "gap": 0.0493}, {"label": "media (R32+R16) rival directo", "round_bin": "media (R32+R16)", "entry": "directo", "period": "validación 2018-2021", "n": 2967, "brier": 0.22014, "fav_win_rate": 0.6343, "mean_p_fav": 0.6293, "gap": 0.005}, {"label": "media (R32+R16) rival Q", "round_bin": "media (R32+R16)", "entry": "Q", "period": "validación 2018-2021", "n": 637, "brier": 0.215799, "fav_win_rate": 0.6421, "mean_p_fav": 0.6594, "gap": -0.0173}, {"label": "media (R32+R16) rival WC", "round_bin": "media (R32+R16)", "entry": "WC", "period": "validación 2018-2021", "n": 324, "brier": 0.206374, "fav_win_rate": 0.6821, "mean_p_fav": 0.6606, "gap": 0.0215}, {"label": "media (R32+R16) rival LL", "round_bin": "media (R32+R16)", "entry": "LL", "period": "validación 2018-2021", "n": 169, "brier": 0.204194, "fav_win_rate": 0.7219, "mean_p_fav": 0.6557, "gap": 0.0662}, {"label": "tardía (QF+SF+F) rival directo", "round_bin": "tardía (QF+SF+F)", "entry": "directo", "period": "validación 2018-2021", "n": 1240, "brier": 0.21749, "fav_win_rate": 0.654, "mean_p_fav": 0.6321, "gap": 0.0219}, {"label": "tardía (QF+SF+F) rival Q", "round_bin": "tardía (QF+SF+F)", "entry": "Q", "period": "validación 2018-2021", "n": 148, "brier": 0.227324, "fav_win_rate": 0.5946, "mean_p_fav": 0.6532, "gap": -0.0586}, {"label": "tardía (QF+SF+F) rival WC", "round_bin": "tardía (QF+SF+F)", "entry": "WC", "period": "validación 2018-2021", "n": 51, "brier": 0.2313, "fav_win_rate": 0.6275, "mean_p_fav": 0.6396, "gap": -0.0121}, {"label": "tardía (QF+SF+F) rival LL", "round_bin": "tardía (QF+SF+F)", "entry": "LL", "period": "validación 2018-2021", "n": 32, "brier": 0.214728, "fav_win_rate": 0.625, "mean_p_fav": 0.6825, "gap": -0.0575}, {"label": "resto (RR o BR) rival directo", "round_bin": "resto (RR o BR)", "entry": "directo", "period": "validación 2018-2021", "n": 433, "brier": 0.201091, "fav_win_rate": 0.6928, "mean_p_fav": 0.6481, "gap": 0.0447}, {"label": "temprana (R128+R64) rival directo", "round_bin": "temprana (R128+R64)", "entry": "directo", "period": "test 2022-2026", "n": 2433, "brier": 0.20675, "fav_win_rate": 0.6687, "mean_p_fav": 0.6417, "gap": 0.027}, {"label": "temprana (R128+R64) rival Q", "round_bin": "temprana (R128+R64)", "entry": "Q", "period": "test 2022-2026", "n": 537, "brier": 0.223474, "fav_win_rate": 0.6089, "mean_p_fav": 0.6662, "gap": -0.0573}, {"label": "temprana (R128+R64) rival WC", "round_bin": "temprana (R128+R64)", "entry": "WC", "period": "test 2022-2026", "n": 209, "brier": 0.228659, "fav_win_rate": 0.6316, "mean_p_fav": 0.6558, "gap": -0.0242}, {"label": "temprana (R128+R64) rival LL", "round_bin": "temprana (R128+R64)", "entry": "LL", "period": "test 2022-2026", "n": 117, "brier": 0.219246, "fav_win_rate": 0.7094, "mean_p_fav": 0.6542, "gap": 0.0552}, {"label": "media (R32+R16) rival directo", "round_bin": "media (R32+R16)", "entry": "directo", "period": "test 2022-2026", "n": 3768, "brier": 0.21415, "fav_win_rate": 0.6505, "mean_p_fav": 0.6356, "gap": 0.0149}, {"label": "media (R32+R16) rival Q", "round_bin": "media (R32+R16)", "entry": "Q", "period": "test 2022-2026", "n": 854, "brier": 0.2195, "fav_win_rate": 0.644, "mean_p_fav": 0.6627, "gap": -0.0187}, {"label": "media (R32+R16) rival WC", "round_bin": "media (R32+R16)", "entry": "WC", "period": "test 2022-2026", "n": 444, "brier": 0.204239, "fav_win_rate": 0.6802, "mean_p_fav": 0.6479, "gap": 0.0323}, {"label": "media (R32+R16) rival LL", "round_bin": "media (R32+R16)", "entry": "LL", "period": "test 2022-2026", "n": 231, "brier": 0.223257, "fav_win_rate": 0.6234, "mean_p_fav": 0.6643, "gap": -0.0409}, {"label": "tardía (QF+SF+F) rival directo", "round_bin": "tardía (QF+SF+F)", "entry": "directo", "period": "test 2022-2026", "n": 1615, "brier": 0.21603, "fav_win_rate": 0.6421, "mean_p_fav": 0.6357, "gap": 0.0064}, {"label": "tardía (QF+SF+F) rival Q", "round_bin": "tardía (QF+SF+F)", "entry": "Q", "period": "test 2022-2026", "n": 138, "brier": 0.209863, "fav_win_rate": 0.6884, "mean_p_fav": 0.6834, "gap": 0.005}, {"label": "tardía (QF+SF+F) rival WC", "round_bin": "tardía (QF+SF+F)", "entry": "WC", "period": "test 2022-2026", "n": 78, "brier": 0.214336, "fav_win_rate": 0.6282, "mean_p_fav": 0.6584, "gap": -0.0302}, {"label": "tardía (QF+SF+F) rival LL", "round_bin": "tardía (QF+SF+F)", "entry": "LL", "period": "test 2022-2026", "n": 45, "brier": 0.17211, "fav_win_rate": 0.7778, "mean_p_fav": 0.6708, "gap": 0.107}, {"label": "resto (RR o BR) rival directo", "round_bin": "resto (RR o BR)", "entry": "directo", "period": "test 2022-2026", "n": 613, "brier": 0.218512, "fav_win_rate": 0.6378, "mean_p_fav": 0.645, "gap": -0.0072}];
const EROE_BINS=[{"label": "temprana (R128+R64) rival Q", "round_bin": "temprana (R128+R64)", "entry": "Q", "period": "validación 2018-2021", "n": 389, "brier": 0.215593, "fav_win_rate": 0.6504, "mean_p_fav": 0.6553, "gap": -0.0049}, {"label": "media (R32+R16) rival Q", "round_bin": "media (R32+R16)", "entry": "Q", "period": "validación 2018-2021", "n": 637, "brier": 0.215799, "fav_win_rate": 0.6421, "mean_p_fav": 0.6594, "gap": -0.0173}, {"label": "tardía (QF+SF+F) rival Q", "round_bin": "tardía (QF+SF+F)", "entry": "Q", "period": "validación 2018-2021", "n": 148, "brier": 0.227324, "fav_win_rate": 0.5946, "mean_p_fav": 0.6532, "gap": -0.0586}, {"label": "temprana (R128+R64) rival Q", "round_bin": "temprana (R128+R64)", "entry": "Q", "period": "test 2022-2026", "n": 537, "brier": 0.223474, "fav_win_rate": 0.6089, "mean_p_fav": 0.6662, "gap": -0.0573}, {"label": "media (R32+R16) rival Q", "round_bin": "media (R32+R16)", "entry": "Q", "period": "test 2022-2026", "n": 854, "brier": 0.2195, "fav_win_rate": 0.644, "mean_p_fav": 0.6627, "gap": -0.0187}, {"label": "tardía (QF+SF+F) rival Q", "round_bin": "tardía (QF+SF+F)", "entry": "Q", "period": "test 2022-2026", "n": 138, "brier": 0.209863, "fav_win_rate": 0.6884, "mean_p_fav": 0.6834, "gap": 0.005}];
const EROE_HEADLINE=[{"label": "temprana (R128+R64) rival directo", "round_bin": "temprana (R128+R64)", "entry": "directo", "period": "test 2022-2026", "n": 2433, "brier": 0.20675, "fav_win_rate": 0.6687, "mean_p_fav": 0.6417, "gap": 0.027}, {"label": "temprana (R128+R64) rival Q", "round_bin": "temprana (R128+R64)", "entry": "Q", "period": "test 2022-2026", "n": 537, "brier": 0.223474, "fav_win_rate": 0.6089, "mean_p_fav": 0.6662, "gap": -0.0573}, {"label": "temprana (R128+R64) rival WC", "round_bin": "temprana (R128+R64)", "entry": "WC", "period": "test 2022-2026", "n": 209, "brier": 0.228659, "fav_win_rate": 0.6316, "mean_p_fav": 0.6558, "gap": -0.0242}, {"label": "temprana (R128+R64) rival LL", "round_bin": "temprana (R128+R64)", "entry": "LL", "period": "test 2022-2026", "n": 117, "brier": 0.219246, "fav_win_rate": 0.7094, "mean_p_fav": 0.6542, "gap": 0.0552}, {"label": "media (R32+R16) rival directo", "round_bin": "media (R32+R16)", "entry": "directo", "period": "test 2022-2026", "n": 3768, "brier": 0.21415, "fav_win_rate": 0.6505, "mean_p_fav": 0.6356, "gap": 0.0149}, {"label": "media (R32+R16) rival Q", "round_bin": "media (R32+R16)", "entry": "Q", "period": "test 2022-2026", "n": 854, "brier": 0.2195, "fav_win_rate": 0.644, "mean_p_fav": 0.6627, "gap": -0.0187}, {"label": "media (R32+R16) rival WC", "round_bin": "media (R32+R16)", "entry": "WC", "period": "test 2022-2026", "n": 444, "brier": 0.204239, "fav_win_rate": 0.6802, "mean_p_fav": 0.6479, "gap": 0.0323}, {"label": "media (R32+R16) rival LL", "round_bin": "media (R32+R16)", "entry": "LL", "period": "test 2022-2026", "n": 231, "brier": 0.223257, "fav_win_rate": 0.6234, "mean_p_fav": 0.6643, "gap": -0.0409}, {"label": "tardía (QF+SF+F) rival directo", "round_bin": "tardía (QF+SF+F)", "entry": "directo", "period": "test 2022-2026", "n": 1615, "brier": 0.21603, "fav_win_rate": 0.6421, "mean_p_fav": 0.6357, "gap": 0.0064}, {"label": "tardía (QF+SF+F) rival Q", "round_bin": "tardía (QF+SF+F)", "entry": "Q", "period": "test 2022-2026", "n": 138, "brier": 0.209863, "fav_win_rate": 0.6884, "mean_p_fav": 0.6834, "gap": 0.005}, {"label": "tardía (QF+SF+F) rival WC", "round_bin": "tardía (QF+SF+F)", "entry": "WC", "period": "test 2022-2026", "n": 78, "brier": 0.214336, "fav_win_rate": 0.6282, "mean_p_fav": 0.6584, "gap": -0.0302}, {"label": "tardía (QF+SF+F) rival LL", "round_bin": "tardía (QF+SF+F)", "entry": "LL", "period": "test 2022-2026", "n": 45, "brier": 0.17211, "fav_win_rate": 0.7778, "mean_p_fav": 0.6708, "gap": 0.107}, {"label": "resto (RR o BR) rival directo", "round_bin": "resto (RR o BR)", "entry": "directo", "period": "test 2022-2026", "n": 613, "brier": 0.218512, "fav_win_rate": 0.6378, "mean_p_fav": 0.645, "gap": -0.0072}];
const EROE_LABELS=["temprana (R128+R64) rival directo", "temprana (R128+R64) rival Q", "temprana (R128+R64) rival WC", "temprana (R128+R64) rival LL", "media (R32+R16) rival directo", "media (R32+R16) rival Q", "media (R32+R16) rival WC", "media (R32+R16) rival LL", "tardía (QF+SF+F) rival directo", "tardía (QF+SF+F) rival Q", "tardía (QF+SF+F) rival WC", "tardía (QF+SF+F) rival LL", "resto (RR o BR) rival directo", "resto (RR o BR) rival Q", "resto (RR o BR) rival WC", "resto (RR o BR) rival LL"];
function analyzeEnsembleRoundOpponentEntry(index=1){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=EROE_LABELS[index];
  return {index,label,
    rows:EROE_SIGNED.filter((r)=>r.label===label),
    headline:EROE_HEADLINE,bins:EROE_BINS,
    signed:EROE_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleRoundOpponentEntry,
    EROE_SIGNED,EROE_BINS,EROE_HEADLINE,EROE_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  function chartRows(){
    return EROE_LABELS.map((label)=>
      EROE_SIGNED.find((r)=>r.label===label
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-eroe"); if(!cv) return;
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
      ctx.fillText(EROE_LABELS[i]
        .replace("temprana (R128+R64)","temprana")
        .replace("media (R32+R16)","media")
        .replace("tardía (QF+SF+F)","tardía")
        .replace("resto (RR o BR)","resto")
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
    const a=analyzeEnsembleRoundOpponentEntry(
      Number($("eroe-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-eroe-bin").textContent=a.label;
    $("out-eroe-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-eroe-headline").textContent="rival Q en test "
      +"negativo temprano y en el tramo medio, vive "
      +"temprano: "+EROE_BINS
      .filter((r)=>r.period.startsWith("test"))
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; resto rival Q vacía en ambos periodos";
    $("out-eroe-bins").textContent="rival directo "
      +"temprano replica positivo: "+EROE_SIGNED
      .filter((r)=>r.label==="temprana (R128+R64) rival directo")
      .map((r)=>r.period.split(" ")[0]+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ");
    $("out-eroe-ladder").textContent=EROE_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("eroe-bin").addEventListener("input",render);
  document.querySelectorAll("[data-eroe-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.eroePeriod;
      document.querySelectorAll("[data-eroe-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-eroe"), tip=$("tip-eroe");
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
          :(hover>=0?EROE_LABELS[hover]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("eroe-bin").value=hover; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("eroe-csv"), pngBtn=$("eroe-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,round_bin,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=EROE_SIGNED.map((r)=>[r.label,r.round_bin,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_round_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_round_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
