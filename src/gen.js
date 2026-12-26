const fs=require("fs");eval(fs.readFileSync("questions.js","utf8")+fs.readFileSync("series.js","utf8")+";globalThis.G=G;globalThis.f=fabrique;globalThis.S=SERIES;globalThis.R=RESERVE");
const use=new Set();for(const w in S)for(const n in S[w])(S[w][n]||[]).forEach(i=>use.add(i+"/"+n));for(const n in R)R[n].forEach(i=>use.add(i+"/"+n));
const out=[];for(const u of use){const[i,n]=u.split("/");for(let k=0;k<1500;k++){const x=f(i,n,"t"+k);out.push({id:i,n,q:x.q,a:x.a,m:x.m,f:x.f||""})}}
fs.writeFileSync("/tmp/tir.json",JSON.stringify(out));console.log(out.length)
