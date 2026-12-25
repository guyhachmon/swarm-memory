// Swarm memory demonstration · ChatGPT implementation · 24 December 2026
// Run "node model.js" to regenerate the published benchmark (no packages).
// Each run consumes a different block of 400 consecutive Mulberry32 draws.
// Using a single stream avoids restarting a generator at adjacent seeds.
function drawsForRun(run) {
  let state=(20261224+Math.imul(400*(run-1),0x6d2b79f5))>>>0;
  return ()=>{
    state=(state+0x6d2b79f5)>>>0;
    let a=state;
    a=Math.imul(a^(a>>>15),a|1);
    a^=a+Math.imul(a^(a>>>7),a|61);
    return ((a^(a>>>14))>>>0)/4294967296;
  };
}
function simulate(run=1, flip=40, accuracy=.7, windowSize=8) {
  const random=drawsForRun(run);
  let total=0, fade=0, recent=0, batch=[], previous=[1,1,1];
  return Array.from({length:80},(_,t)=>{
    const truth=t<flip?1:-1;
    const votes=Array.from({length:5},()=>random()<accuracy?truth:-truth);
    const score=votes.reduce((a,b)=>a+b,0);
    total+=score;
    batch.push(score);
    recent+=score;
    if(batch.length>windowSize) recent-=batch.shift();
    fade=score+.8*fade;
    const scores=[total,recent,fade];
    previous=scores.map((s,i)=>Math.sign(s)||previous[i]);
    return {round:t+1,truth,votes,scores,choices:previous};
  });
}
function benchmark(windowSize=8){
  const methods=['Permanent','Last '+windowSize+' rounds','Fading'];
  const rules=methods.map(method=>({method,wrongBefore:0,wrongAfter:0}));
  let firstCorrect=0;
  for(let run=1;run<=1000;run++){
    for(const r of simulate(run,40,.7,windowSize)){
      if(r.round===1 && r.votes[0]===r.truth) firstCorrect++;
      r.choices.forEach((c,k)=>{if(c!==r.truth)rules[k][r.round<=40?'wrongBefore':'wrongAfter']++});
    }
  }
  return {version:2,generator:"Mulberry32",seed:20261224,runIds:[1,1000],firstCorrect,switchAfterRound:40,reportsPerRound:5,accuracy:0.7,roundsPerPhase:40000,rules};
}
if(typeof module!=='undefined'){
  module.exports={simulate,benchmark};
  if(require.main===module)console.log(JSON.stringify(benchmark(),null,2));
}
