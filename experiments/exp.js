const fs=require('fs');eval(fs.readFileSync('core.js','utf8')+`
function stat(){let r=0,vac=0,e=0,eb=0,nb=0,np=0;for(let i=0;i<NN;i++){if(!st[i])continue;r++;e+=E[i];if(bh[i]){nb++;eb+=E[i];}else if(E[i]>0)np++;else vac++;}
 return {r,vac,e,eb,nb,np,rate:S.tau/S.t,erased:S.erased,heat:S.heat};}
function run(par,T){Object.assign(P,{beta:2,R:9,g:1,a:0.6,pubg:false,auto:true},par);reset();for(let t=0;t<T;t++)tick();return stat();}
globalThis.run=run;globalThis.zipf=zipf;globalThis.zeta=zeta;globalThis.factor=factor;globalThis.at=at;globalThis.K=K;globalThis.PR=PR;`);
const ms=a=>{const m=a.reduce((x,y)=>x+y,0)/a.length;const sd=Math.sqrt(a.reduce((x,y)=>x+(y-m)**2,0)/(a.length-1));return [m,sd];};
const f=(a,d=1)=>{const [m,s]=ms(a);return m.toFixed(d)+' ± '+s.toFixed(d);};
function trials(par,T,n=10){const o=[];for(let k=0;k<n;k++)o.push(run(par,T));return o;}
const out={};
// sampler validation
for(const be of [1.25,2,3.2]){let M=400000,one=0,sl=0,c2=0,c3=0,c5=0;for(let k=0;k<M;k++){const n=zipf(be);if(n===1)one++;sl+=Math.log(n);let r=n;while(r%2===0){c2++;r/=2;}while(r%3===0){c3++;r/=3;}while(r%5===0){c5++;r/=5;}}
 out['samp'+be]={p1:one/M,p1th:1/zeta(be),meanE:sl/M,o2:c2/M,o2th:1/(2**be-1),o3:c3/M,o3th:1/(3**be-1),o5:c5/M,o5th:1/(5**be-1)};}
const T=2000;
for(const g of [0,1,2]){const o=trials({g},T);out['g'+g]={bh:f(o.map(x=>x.nb)),bhfrac:f(o.map(x=>100*x.eb/x.e)),np:f(o.map(x=>x.np)),rate:f(o.map(x=>x.rate),3),r:f(o.map(x=>x.r),0),e:f(o.map(x=>x.e),0)};}
for(const beta of [1.25,3.2]){const o=trials({beta},T);out['b'+beta]={bh:f(o.map(x=>x.nb)),bhfrac:f(o.map(x=>100*x.eb/x.e)),np:f(o.map(x=>x.np)),rate:f(o.map(x=>x.rate),3),r:f(o.map(x=>x.r),0),e:f(o.map(x=>x.e),0),vacfrac:f(o.map(x=>100*x.vac/x.r))};}
{const o=trials({},T);out['b2']={vacfrac:f(o.map(x=>100*x.vac/x.r))};}
for(const a of [0,1.5]){const o=trials({a},T);out['a'+a]={rate:f(o.map(x=>x.rate),3),bh:f(o.map(x=>x.nb))};}
{const o=trials({pubg:true},T);out['pubg']={r:f(o.map(x=>x.r),0),bh:f(o.map(x=>x.nb)),erased:f(o.map(x=>x.erased),0),heat:f(o.map(x=>x.heat),0),e:f(o.map(x=>x.e),0),bhfrac:f(o.map(x=>100*x.eb/x.e))};}
console.log(JSON.stringify(out,null,1));
