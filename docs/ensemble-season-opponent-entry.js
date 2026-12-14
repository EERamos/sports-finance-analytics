"use strict";
/* Error del ensamble por temporada x entrada del rival
   (ola 77). DATOS REALES: muestra comun ATP
   n=19.732, pesos congelados, temporada = trimestre del
   mes de inicio del torneo (declarado), entrada del
   rival (no favorito) real. Ninguna celda vacia; celda
   mas chica oct-dic rival LL test n=45. Identico a
   crossover/ensemble_season_opponent_entry.py. */
const ESEO_SIGNED=[{"label": "ene-mar rival directo", "season": "ene-mar", "entry": "directo", "period": "validación 2018-2021", "n": 1935, "brier": 0.216904, "fav_win_rate": 0.6403, "mean_p_fav": 0.6387, "gap": 0.0016}, {"label": "ene-mar rival Q", "season": "ene-mar", "entry": "Q", "period": "validación 2018-2021", "n": 332, "brier": 0.22052, "fav_win_rate": 0.6386, "mean_p_fav": 0.6572, "gap": -0.0186}, {"label": "ene-mar rival WC", "season": "ene-mar", "entry": "WC", "period": "validación 2018-2021", "n": 144, "brier": 0.230535, "fav_win_rate": 0.625, "mean_p_fav": 0.659, "gap": -0.034}, {"label": "ene-mar rival LL", "season": "ene-mar", "entry": "LL", "period": "validación 2018-2021", "n": 66, "brier": 0.171466, "fav_win_rate": 0.8182, "mean_p_fav": 0.6567, "gap": 0.1615}, {"label": "abr-jun rival directo", "season": "abr-jun", "entry": "directo", "period": "validación 2018-2021", "n": 1545, "brier": 0.212291, "fav_win_rate": 0.6537, "mean_p_fav": 0.6295, "gap": 0.0242}, {"label": "abr-jun rival Q", "season": "abr-jun", "entry": "Q", "period": "validación 2018-2021", "n": 299, "brier": 0.210309, "fav_win_rate": 0.6756, "mean_p_fav": 0.6597, "gap": 0.0159}, {"label": "abr-jun rival WC", "season": "abr-jun", "entry": "WC", "period": "validación 2018-2021", "n": 133, "brier": 0.210103, "fav_win_rate": 0.6692, "mean_p_fav": 0.6468, "gap": 0.0224}, {"label": "abr-jun rival LL", "season": "abr-jun", "entry": "LL", "period": "validación 2018-2021", "n": 75, "brier": 0.211819, "fav_win_rate": 0.7067, "mean_p_fav": 0.6466, "gap": 0.0601}, {"label": "jul-sep rival directo", "season": "jul-sep", "entry": "directo", "period": "validación 2018-2021", "n": 1899, "brier": 0.214031, "fav_win_rate": 0.6551, "mean_p_fav": 0.6323, "gap": 0.0228}, {"label": "jul-sep rival Q", "season": "jul-sep", "entry": "Q", "period": "validación 2018-2021", "n": 361, "brier": 0.223268, "fav_win_rate": 0.6011, "mean_p_fav": 0.6581, "gap": -0.057}, {"label": "jul-sep rival WC", "season": "jul-sep", "entry": "WC", "period": "validación 2018-2021", "n": 148, "brier": 0.205405, "fav_win_rate": 0.6622, "mean_p_fav": 0.6563, "gap": 0.0059}, {"label": "jul-sep rival LL", "season": "jul-sep", "entry": "LL", "period": "validación 2018-2021", "n": 79, "brier": 0.232415, "fav_win_rate": 0.6203, "mean_p_fav": 0.6557, "gap": -0.0354}, {"label": "oct-dic rival directo", "season": "oct-dic", "entry": "directo", "period": "validación 2018-2021", "n": 947, "brier": 0.208818, "fav_win_rate": 0.68, "mean_p_fav": 0.6357, "gap": 0.0443}, {"label": "oct-dic rival Q", "season": "oct-dic", "entry": "Q", "period": "validación 2018-2021", "n": 182, "brier": 0.210326, "fav_win_rate": 0.6538, "mean_p_fav": 0.6518, "gap": 0.002}, {"label": "oct-dic rival WC", "season": "oct-dic", "entry": "WC", "period": "validación 2018-2021", "n": 72, "brier": 0.191522, "fav_win_rate": 0.7083, "mean_p_fav": 0.6731, "gap": 0.0352}, {"label": "oct-dic rival LL", "season": "oct-dic", "entry": "LL", "period": "validación 2018-2021", "n": 53, "brier": 0.200608, "fav_win_rate": 0.6981, "mean_p_fav": 0.6878, "gap": 0.0103}, {"label": "ene-mar rival directo", "season": "ene-mar", "entry": "directo", "period": "test 2022-2026", "n": 2774, "brier": 0.210258, "fav_win_rate": 0.6608, "mean_p_fav": 0.6415, "gap": 0.0193}, {"label": "ene-mar rival Q", "season": "ene-mar", "entry": "Q", "period": "test 2022-2026", "n": 531, "brier": 0.223834, "fav_win_rate": 0.6328, "mean_p_fav": 0.671, "gap": -0.0382}, {"label": "ene-mar rival WC", "season": "ene-mar", "entry": "WC", "period": "test 2022-2026", "n": 253, "brier": 0.20629, "fav_win_rate": 0.6877, "mean_p_fav": 0.6459, "gap": 0.0418}, {"label": "ene-mar rival LL", "season": "ene-mar", "entry": "LL", "period": "test 2022-2026", "n": 145, "brier": 0.22065, "fav_win_rate": 0.669, "mean_p_fav": 0.6761, "gap": -0.0071}, {"label": "abr-jun rival directo", "season": "abr-jun", "entry": "directo", "period": "test 2022-2026", "n": 2441, "brier": 0.211972, "fav_win_rate": 0.6559, "mean_p_fav": 0.6356, "gap": 0.0203}, {"label": "abr-jun rival Q", "season": "abr-jun", "entry": "Q", "period": "test 2022-2026", "n": 459, "brier": 0.215025, "fav_win_rate": 0.6514, "mean_p_fav": 0.6651, "gap": -0.0137}, {"label": "abr-jun rival WC", "season": "abr-jun", "entry": "WC", "period": "test 2022-2026", "n": 194, "brier": 0.209858, "fav_win_rate": 0.6804, "mean_p_fav": 0.6524, "gap": 0.028}, {"label": "abr-jun rival LL", "season": "abr-jun", "entry": "LL", "period": "test 2022-2026", "n": 137, "brier": 0.216202, "fav_win_rate": 0.6496, "mean_p_fav": 0.6482, "gap": 0.0014}, {"label": "jul-sep rival directo", "season": "jul-sep", "entry": "directo", "period": "test 2022-2026", "n": 2136, "brier": 0.215184, "fav_win_rate": 0.6414, "mean_p_fav": 0.6352, "gap": 0.0062}, {"label": "jul-sep rival Q", "season": "jul-sep", "entry": "Q", "period": "test 2022-2026", "n": 355, "brier": 0.223807, "fav_win_rate": 0.6141, "mean_p_fav": 0.6639, "gap": -0.0498}, {"label": "jul-sep rival WC", "season": "jul-sep", "entry": "WC", "period": "test 2022-2026", "n": 155, "brier": 0.21394, "fav_win_rate": 0.6387, "mean_p_fav": 0.6418, "gap": -0.0031}, {"label": "jul-sep rival LL", "season": "jul-sep", "entry": "LL", "period": "test 2022-2026", "n": 66, "brier": 0.208641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6643, "gap": 0.0024}, {"label": "oct-dic rival directo", "season": "oct-dic", "entry": "directo", "period": "test 2022-2026", "n": 1078, "brier": 0.215643, "fav_win_rate": 0.6512, "mean_p_fav": 0.6405, "gap": 0.0107}, {"label": "oct-dic rival Q", "season": "oct-dic", "entry": "Q", "period": "test 2022-2026", "n": 184, "brier": 0.214216, "fav_win_rate": 0.6467, "mean_p_fav": 0.656, "gap": -0.0093}, {"label": "oct-dic rival WC", "season": "oct-dic", "entry": "WC", "period": "test 2022-2026", "n": 129, "brier": 0.225778, "fav_win_rate": 0.6047, "mean_p_fav": 0.6716, "gap": -0.0669}, {"label": "oct-dic rival LL", "season": "oct-dic", "entry": "LL", "period": "test 2022-2026", "n": 45, "brier": 0.212998, "fav_win_rate": 0.7111, "mean_p_fav": 0.6554, "gap": 0.0557}];
const ESEO_BINS=[{"label": "ene-mar rival Q", "season": "ene-mar", "entry": "Q", "period": "validación 2018-2021", "n": 332, "brier": 0.22052, "fav_win_rate": 0.6386, "mean_p_fav": 0.6572, "gap": -0.0186}, {"label": "abr-jun rival Q", "season": "abr-jun", "entry": "Q", "period": "validación 2018-2021", "n": 299, "brier": 0.210309, "fav_win_rate": 0.6756, "mean_p_fav": 0.6597, "gap": 0.0159}, {"label": "jul-sep rival Q", "season": "jul-sep", "entry": "Q", "period": "validación 2018-2021", "n": 361, "brier": 0.223268, "fav_win_rate": 0.6011, "mean_p_fav": 0.6581, "gap": -0.057}, {"label": "oct-dic rival Q", "season": "oct-dic", "entry": "Q", "period": "validación 2018-2021", "n": 182, "brier": 0.210326, "fav_win_rate": 0.6538, "mean_p_fav": 0.6518, "gap": 0.002}, {"label": "ene-mar rival Q", "season": "ene-mar", "entry": "Q", "period": "test 2022-2026", "n": 531, "brier": 0.223834, "fav_win_rate": 0.6328, "mean_p_fav": 0.671, "gap": -0.0382}, {"label": "abr-jun rival Q", "season": "abr-jun", "entry": "Q", "period": "test 2022-2026", "n": 459, "brier": 0.215025, "fav_win_rate": 0.6514, "mean_p_fav": 0.6651, "gap": -0.0137}, {"label": "jul-sep rival Q", "season": "jul-sep", "entry": "Q", "period": "test 2022-2026", "n": 355, "brier": 0.223807, "fav_win_rate": 0.6141, "mean_p_fav": 0.6639, "gap": -0.0498}, {"label": "oct-dic rival Q", "season": "oct-dic", "entry": "Q", "period": "test 2022-2026", "n": 184, "brier": 0.214216, "fav_win_rate": 0.6467, "mean_p_fav": 0.656, "gap": -0.0093}];
const ESEO_HEADLINE=[{"label": "ene-mar rival directo", "season": "ene-mar", "entry": "directo", "period": "test 2022-2026", "n": 2774, "brier": 0.210258, "fav_win_rate": 0.6608, "mean_p_fav": 0.6415, "gap": 0.0193}, {"label": "ene-mar rival Q", "season": "ene-mar", "entry": "Q", "period": "test 2022-2026", "n": 531, "brier": 0.223834, "fav_win_rate": 0.6328, "mean_p_fav": 0.671, "gap": -0.0382}, {"label": "ene-mar rival WC", "season": "ene-mar", "entry": "WC", "period": "test 2022-2026", "n": 253, "brier": 0.20629, "fav_win_rate": 0.6877, "mean_p_fav": 0.6459, "gap": 0.0418}, {"label": "ene-mar rival LL", "season": "ene-mar", "entry": "LL", "period": "test 2022-2026", "n": 145, "brier": 0.22065, "fav_win_rate": 0.669, "mean_p_fav": 0.6761, "gap": -0.0071}, {"label": "abr-jun rival directo", "season": "abr-jun", "entry": "directo", "period": "test 2022-2026", "n": 2441, "brier": 0.211972, "fav_win_rate": 0.6559, "mean_p_fav": 0.6356, "gap": 0.0203}, {"label": "abr-jun rival Q", "season": "abr-jun", "entry": "Q", "period": "test 2022-2026", "n": 459, "brier": 0.215025, "fav_win_rate": 0.6514, "mean_p_fav": 0.6651, "gap": -0.0137}, {"label": "abr-jun rival WC", "season": "abr-jun", "entry": "WC", "period": "test 2022-2026", "n": 194, "brier": 0.209858, "fav_win_rate": 0.6804, "mean_p_fav": 0.6524, "gap": 0.028}, {"label": "abr-jun rival LL", "season": "abr-jun", "entry": "LL", "period": "test 2022-2026", "n": 137, "brier": 0.216202, "fav_win_rate": 0.6496, "mean_p_fav": 0.6482, "gap": 0.0014}, {"label": "jul-sep rival directo", "season": "jul-sep", "entry": "directo", "period": "test 2022-2026", "n": 2136, "brier": 0.215184, "fav_win_rate": 0.6414, "mean_p_fav": 0.6352, "gap": 0.0062}, {"label": "jul-sep rival Q", "season": "jul-sep", "entry": "Q", "period": "test 2022-2026", "n": 355, "brier": 0.223807, "fav_win_rate": 0.6141, "mean_p_fav": 0.6639, "gap": -0.0498}, {"label": "jul-sep rival WC", "season": "jul-sep", "entry": "WC", "period": "test 2022-2026", "n": 155, "brier": 0.21394, "fav_win_rate": 0.6387, "mean_p_fav": 0.6418, "gap": -0.0031}, {"label": "jul-sep rival LL", "season": "jul-sep", "entry": "LL", "period": "test 2022-2026", "n": 66, "brier": 0.208641, "fav_win_rate": 0.6667, "mean_p_fav": 0.6643, "gap": 0.0024}, {"label": "oct-dic rival directo", "season": "oct-dic", "entry": "directo", "period": "test 2022-2026", "n": 1078, "brier": 0.215643, "fav_win_rate": 0.6512, "mean_p_fav": 0.6405, "gap": 0.0107}, {"label": "oct-dic rival Q", "season": "oct-dic", "entry": "Q", "period": "test 2022-2026", "n": 184, "brier": 0.214216, "fav_win_rate": 0.6467, "mean_p_fav": 0.656, "gap": -0.0093}, {"label": "oct-dic rival WC", "season": "oct-dic", "entry": "WC", "period": "test 2022-2026", "n": 129, "brier": 0.225778, "fav_win_rate": 0.6047, "mean_p_fav": 0.6716, "gap": -0.0669}, {"label": "oct-dic rival LL", "season": "oct-dic", "entry": "LL", "period": "test 2022-2026", "n": 45, "brier": 0.212998, "fav_win_rate": 0.7111, "mean_p_fav": 0.6554, "gap": 0.0557}];
const ESEO_LABELS=["ene-mar rival directo", "ene-mar rival Q", "ene-mar rival WC", "ene-mar rival LL", "abr-jun rival directo", "abr-jun rival Q", "abr-jun rival WC", "abr-jun rival LL", "jul-sep rival directo", "jul-sep rival Q", "jul-sep rival WC", "jul-sep rival LL", "oct-dic rival directo", "oct-dic rival Q", "oct-dic rival WC", "oct-dic rival LL"];
function analyzeEnsembleSeasonOpponentEntry(index=9){
  if(!Number.isInteger(index)||index<0||index>=16)
    throw new Error("celda fuera de la tabla");
  const label=ESEO_LABELS[index];
  return {index,label,
    rows:ESEO_SIGNED.filter((r)=>r.label===label),
    headline:ESEO_HEADLINE,bins:ESEO_BINS,
    signed:ESEO_SIGNED};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleSeasonOpponentEntry,
    ESEO_SIGNED,ESEO_BINS,ESEO_HEADLINE,ESEO_LABELS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,dec=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:dec,maximumFractionDigits:dec});
  const signed=(x)=>((x>=0?"+":"")+fmt(x*100)+" pp");
  let period="test", hover=-1, anim=1, raf=null;
  const reduced=window.matchMedia(
    "(prefers-reduced-motion: reduce)").matches;
  const SEASONS=["ene-mar","abr-jun","jul-sep","oct-dic"];
  function chartRows(){
    return SEASONS.map((se)=>
      ESEO_SIGNED.find((r)=>r.season===se
        &&r.entry==="Q"
        &&r.period.startsWith(period))||null);}
  function draw(){
    const cv=$("chart-eseo"); if(!cv) return;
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
    ctx.fillText("brecha favorito rival Q por temporada, "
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
      ctx.fillText(SEASONS[i]+" rival Q",0,0);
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
    const a=analyzeEnsembleSeasonOpponentEntry(
      Number($("eseo-bin").value));
    const val=a.rows.find((r)=>r.period.startsWith("val"));
    const test=a.rows.find((r)=>r.period.startsWith("test"));
    $("val-eseo-bin").textContent=a.label;
    $("out-eseo-main").textContent=a.label+": brecha "
      +(val?"validación "+signed(val.gap)+" (n="
        +val.n.toLocaleString("es-MX")+")"
        :"validación sin partidos (n=0, celda vacía)")
      +(test?", test "+signed(test.gap)+" (n="
        +test.n.toLocaleString("es-MX")+", Brier "
        +fmt(test.brier,6)+")"
        :", test sin partidos (n=0, celda vacía)");
    $("out-eseo-headline").textContent="rival Q en test "
      +"negativo en las 4 temporadas: "+ESEO_BINS
      .filter((r)=>r.period.startsWith("test"))
      .map((r)=>r.label+" "+signed(r.gap)
        +" (n="+r.n+")").join(" \u00b7 ")
      +"; abr-jun y oct-dic voltean desde validación";
    $("out-eseo-bins").textContent="jul-sep y ene-mar rival Q "
      +"replican negativos: "+ESEO_SIGNED
      .filter((r)=>r.entry==="Q"
        &&(r.season==="jul-sep"||r.season==="ene-mar"))
      .map((r)=>r.period.split(" ")[0]+" "+r.label
        +" "+signed(r.gap)+" (n="+r.n+")").join(" \u00b7 ");
    $("out-eseo-ladder").textContent=ESEO_SIGNED.map((r)=>
      r.period.split(" ")[0]+" "+r.label+": "
      +signed(r.gap)).join(" \u00b7 ");
    draw();
  }
  $("eseo-bin").addEventListener("input",render);
  document.querySelectorAll("[data-eseo-period]")
    .forEach((b)=>b.addEventListener("click",()=>{
      period=b.dataset.eseoPeriod;
      document.querySelectorAll("[data-eseo-period]")
        .forEach((x)=>x.setAttribute("aria-pressed",
          String(x===b)));
      animate();}));
  const cv=$("chart-eseo"), tip=$("tip-eseo");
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
          :(hover>=0?ESEO_LABELS[hover*4+1]
            +": celda vacía en este periodo, declarado"
            :"Pasa el cursor o toca una barra.");
      }};
    cv.addEventListener("pointermove",pick);
    cv.addEventListener("pointerleave",()=>{
      hover=-1; draw();});
    cv.addEventListener("click",(ev)=>{ pick(ev);
      if(hover>=0){ $("eseo-bin").value=hover*4+1; render(); }});
  }
  const dl=(name,href)=>{ const a=document.createElement("a");
    a.href=href; a.download=name; a.click(); };
  const csvBtn=$("eseo-csv"), pngBtn=$("eseo-png");
  if(csvBtn) csvBtn.addEventListener("click",()=>{
    const head="label,season,entry,period,n,brier,"
      +"fav_win_rate,mean_p_fav,gap\n";
    const body=ESEO_SIGNED.map((r)=>[r.label,r.season,
      r.entry,r.period,r.n,r.brier,r.fav_win_rate,
      r.mean_p_fav,r.gap].join(",")).join("\n");
    dl("ensemble_season_opponent_entry.csv",
      URL.createObjectURL(new Blob([head+body],
        {type:"text/csv"})));});
  if(pngBtn) pngBtn.addEventListener("click",()=>{
    draw(); dl("ensemble_season_opponent_entry.png",
      cv.toDataURL("image/png"));});
  document.addEventListener("hub:theme",draw);
  render(); animate();
}
