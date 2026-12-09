// index.html의 R4 추출기로 같은 비율을 표본에서 잰다 (β마다 400,000개). 먼저 python3 extract_core.py 실행.
const fs=require('fs');eval(fs.readFileSync(__dirname+'/core.js','utf8')+`
for(const b of [2,1.25,1.1,1.046]){let M=400000,tot=0,big=0;
 for(let k=0;k<M;k++){const n=zipf(b);let r=n;for(const p of PR){while(r%p===0)r/=p;}tot+=Math.log(n);big+=Math.log(r);}
 console.log(b,(100*big/tot).toFixed(1)+'%');}`);
