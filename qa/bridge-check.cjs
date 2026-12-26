// Regression for KR-001. Execute the actual generated portal functions, not a rewrite.
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2]||'android/app/src/main/assets/web/index.html','utf8');
const script=html.split('<script>')[1].split('</script>')[0];
const start=script.indexOf('function dl(data,name)'), end=script.indexOf('function heart(',start);
assert(start>=0&&end>start);
assert(script.includes("btn('ring:'+sel"));
assert(script.includes("btn('ring:'+i"));
assert(script.includes("btn('ring:-1'"));
assert(script.includes("btn('export:-1'"));
assert(script.includes("case 'ring':case 'share':case 'export':await send(i,a);"));
const fixture=Uint8Array.from([82,73,70,70,1,2,3,4,87,65,86,69]);
let calls=[], reads=[], messages=[];
class FixtureFileReader {
  readAsDataURL(blob){reads.push(blob.arrayBuffer().then(b=>{
    this.result='data:'+blob.type+';base64,'+Buffer.from(b).toString('base64');
    this.onload();
  }));}
}
const bridge={
  exportFile:(...args)=>calls.push(['exportFile',...args]),
  writeTone:(...args)=>{calls.push(['writeTone',...args]);return 'pending'},
  shareTone:(...args)=>calls.push(['shareTone',...args])
};
const ctx=vm.createContext({native:true,window:{KunjDevice:bridge},Blob,FileReader:FixtureFileReader,
  prepare:async()=>{},title:()=> 'Fixture',wav:()=>fixture,pcm:()=>[],btoa,
  clock:'06:30',L:(_,e)=>e,toast:t=>messages.push(t)});
vm.runInContext(script.slice(start,end)+'\n;globalThis.sendUnderTest=send;',ctx);
(async()=>{
  const expected=Buffer.from(fixture).toString('base64'), name='Kunj-Fixture.wav';
  async function run(mode){calls=[];reads=[];messages=[];await ctx.sendUnderTest(0,mode);await Promise.all(reads);}
  await run('export');assert.deepEqual(calls,[['exportFile',expected,name,'audio/wav']]);
  await run('ring');assert.deepEqual(calls,[['writeTone',expected,name,0,0,0]]);
  await run('alarm');assert.deepEqual(calls,[['writeTone',expected,name,1,6,30]]);
  await run('share');assert.deepEqual(calls,[['shareTone',expected,name]]);
  await run('unknown');assert.deepEqual(calls,[]);assert.equal(messages.length,1);
  console.log('PASS KR-001: generated portal export only SAF; explicit ringtone/Clock/share, unknown rejected');
})().catch(e=>{console.error(e);process.exitCode=1});
