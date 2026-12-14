"use strict";
/* Valor de la siembra (ola 12): DP exacto con ratings HIPOTÉTICOS
   (2.100 bajando según el paso del lector; ningún jugador real).
   Siembra estándar 1-8/4-5/2-7/3-6 contra el sorteo aleatorio:
   el promedio exacto sobre las 8! asignaciones, calculado por DP
   sobre subconjuntos (distribución del ganador de cada mitad,
   promediando biparticiones), idéntico valor que enumerar las
   40.320 permutaciones, como hace crossover/seeding.py. */
const SEEDING_ORDER=[0,7,3,4,1,6,2,5];
function seedWinProb(a,b){return 1/(1+Math.pow(10,-(a-b)/400));}
function seedMerge(A,B,ratings){
  const d=new Array(8).fill(0);
  for(let i=0;i<8;i++)for(let j=0;j<8;j++){
    const w=A[i]*B[j]; if(!w)continue;
    const p=seedWinProb(ratings[i],ratings[j]);
    d[i]+=w*p; d[j]+=w*(1-p);
  }
  return d;
}
function seedRounds(order,ratings){
  let current=order.map((i)=>{const d=new Array(8).fill(0);d[i]=1;
    return d;});
  const rounds=[];
  while(current.length>1){
    const nxt=[];
    for(let k=0;k<current.length;k+=2)
      nxt.push(seedMerge(current[k],current[k+1],ratings));
    current=nxt; rounds.push(current);
  }
  return rounds;
}
function analyzeSeeding(step=50){
  const ratings=Array.from({length:8},(_,i)=>2100-step*i);
  const seededRounds=seedRounds(SEEDING_ORDER,ratings);
  const seeded=seededRounds[2][0].slice();
  const top2Seeded=seededRounds[1][0][0]*seededRounds[1][1][1];
  // Distribución del ganador de un subconjunto bajo sorteo interno:
  // promedio exacto sobre biparticiones en mitades (DP memoizado).
  const memo=new Map();
  function dist(mask){
    if(memo.has(mask))return memo.get(mask);
    const members=[];
    for(let i=0;i<8;i++)if(mask>>i&1)members.push(i);
    let d;
    if(members.length===1){
      d=new Array(8).fill(0); d[members[0]]=1;
    }else{
      const half=members.length/2, first=members[0],
        rest=members.slice(1), acc=new Array(8).fill(0);
      let count=0;
      (function choose(start,picked){
        if(picked.length===half-1){
          let lm=1<<first;
          picked.forEach((i)=>{lm|=1<<i;});
          const m=seedMerge(dist(lm),dist(mask^lm),ratings);
          for(let i=0;i<8;i++)acc[i]+=m[i];
          count++; return;
        }
        for(let s=start;s<rest.length;s++){
          picked.push(rest[s]); choose(s+1,picked); picked.pop();
        }
      })(0,[]);
      d=acc.map((x)=>x/count);
    }
    memo.set(mask,d); return d;
  }
  const random=dist(255).slice();
  // P(0 y 1 en mitades opuestas y ambos llegan a la final):
  // promedio sobre las 35 biparticiones con 0 en la mitad izquierda.
  let top2Random=0,splits=0;
  for(let a=1;a<8;a++)for(let b=a+1;b<8;b++)for(let c=b+1;c<8;c++){
    const lm=(1<<0)|(1<<a)|(1<<b)|(1<<c);
    if(!(lm>>1&1))top2Random+=dist(lm)[0]*dist(255^lm)[1];
    splits++;
  }
  top2Random/=splits;
  const eff=(ps)=>1/ps.reduce((s,p)=>s+p*p,0);
  return {ratings,seeded,random,
    seed1GainPp:100*(seeded[0]-random[0]),
    topHalfGainPp:100*[0,1,2,3].reduce(
      (s,i)=>s+seeded[i]-random[i],0),
    top2FinalSeeded:top2Seeded,top2FinalRandom:top2Random,
    effectiveSeeded:eff(seeded),effectiveRandom:eff(random),
    permutations:40320};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSeeding,SEED_ORDER:SEEDING_ORDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const step=Number($("sd-step").value);
    $("val-sd-step").textContent=fmt(step,0)+" pts entre sembrados";
    const a=analyzeSeeding(step);
    $("out-sd-seed1").textContent=fmt(a.seeded[0]*100)+" % vs "
      +fmt(a.random[0]*100)+" %";
    $("out-sd-gain").textContent="+"+fmt(a.seed1GainPp,2)+" pp";
    $("out-sd-top2").textContent=fmt(a.top2FinalSeeded*100)+" % vs "
      +fmt(a.top2FinalRandom*100)+" %";
    $("out-sd-eff").textContent=fmt(a.effectiveSeeded,2)+" vs "
      +fmt(a.effectiveRandom,2);
    $("out-sd-tophalf").textContent="+"+fmt(a.topHalfGainPp,2)+" pp";
    $("out-sd-last").textContent=fmt(a.seeded[7]*100,2)+" % vs "
      +fmt(a.random[7]*100,2)+" %";
  }
  $("sd-step").addEventListener("input",render); render();
}
