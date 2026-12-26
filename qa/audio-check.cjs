const fs=require('fs'),assert=require('node:assert/strict');
const base='android/app/src/main/assets/';
const rows=JSON.parse(fs.readFileSync(base+'catalog.json'));
assert.equal(rows.length,18);
assert.equal(new Set(rows.map(x=>x.path)).size,18);
for(const row of rows){
const b=fs.readFileSync(base+'sounds/'+row.path);
assert.equal(b.toString('ascii',0,4),'RIFF');
assert.equal(b.toString('ascii',8,12),'WAVE');
assert.equal(b.readUInt16LE(34),16);
let peak=0;for(let i=b.indexOf('data')+8;i+1<b.length;i+=2)peak=Math.max(peak,Math.abs(b.readInt16LE(i)));
assert(peak>160,row.path);
console.log(row.path,peak)}
