const {simulate} = require('./model.js');
const route=v=>v===1?'A':'B';
console.log('run,round,open,scout1,scout2,scout3,scout4,scout5,permanent,last8,fading');
for(let run=1;run<=1000;run++) for(let r of simulate(run))
  console.log([run,r.round,...[r.truth,...r.votes,...r.choices].map(route)].join(','));
