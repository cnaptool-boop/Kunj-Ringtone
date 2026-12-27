const fs=require('fs'),s=fs.readFileSync('index.html','utf8');
const chunk=s.split('const scriptureReadings=')[1].split('];')[0]+']';
const rows=require('vm').runInNewContext(chunk,{},{timeout:2000});
fs.writeFileSync('passages.json',JSON.stringify(rows));