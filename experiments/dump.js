const fs=require('fs');eval(fs.readFileSync('core.js','utf8')+`
function snap(par,T){Object.assign(P,{beta:2,R:9,g:1,a:0.6,pubg:false,auto:true},par);reset();for(let t=0;t<T;t++)tick();
 return {st:Array.from(st),E:Array.from(E),bh:Array.from(bh),ox:O.x,oy:O.y,R:P.R,t:S.t};}
fs.writeFileSync('snaps.json',JSON.stringify({g0:snap({g:0},2000),g1:snap({g:1},2000),pubg:snap({pubg:true},2000)}));`);
