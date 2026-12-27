const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const s=fs.readFileSync('android/app/src/main/assets/web/index.html','utf8').split('<script>')[1];
const src=s.slice(0,s.indexOf('\n}\n')+3);
const calls=[], w={KunjPort:{postMessage:x=>calls.push(JSON.parse(x))}};
w.top=w;
vm.runInNewContext(src,{window:w});
w.KunjDevice.openTools();w.KunjDevice.exportFile('a','b','audio/wav');
w.KunjDevice.shareTone('a','b');w.KunjDevice.writeTone('a','b',1,6,30);w.KunjDevice.syncReminders('[]');
assert.deepEqual(calls,[['openTools'],['exportFile','a','b','audio/wav'],['shareTone','a','b'],['writeTone','a','b',1,6,30],['syncReminders','[]']]);
for(const frame of [{top:{},KunjPort:w.KunjPort},{}]){vm.runInNewContext(src,{window:frame});assert.equal(frame.KunjDevice,undefined)}
console.log('PASS scoped portal message adapter and subframe exclusion');
