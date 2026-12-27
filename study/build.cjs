const fs=require('fs'),assert=require('assert/strict');
let html=fs.readFileSync('index.html','utf8');
const swap=(a,b)=>{let changed=html.replace(a,()=>b);assert(changed!==html,String(a).slice(0,100));html=changed};
const bank=JSON.parse(fs.readFileSync('study-audio/passages.json','utf8'));
assert.equal(Object.keys(bank).length,31);
swap(/const artId=.*\r?\nconst cover=.*/,fs.readFileSync('study/art.js','utf8'));
swap("cover([0,1,2][i],'wide')","(talks[x[2]]?illustration(talks[x[2]],'wide'):'')");
swap(/<style>\.image::before\{background-image:url\("data:image\/jpeg;base64,[^"]+"\)[^<]*<\/style>/,'<style>.image.semantic:before{display:none}.image.semantic{background:#12223a}.image.semantic.wide{aspect-ratio:1.6}.semantic svg{display:block;width:100%;height:100%}.studybar{width:100%;padding:10px 0}.study-slot audio{width:100%;display:block;margin:12px 0}.studybar [hidden]{display:none!important}.study-status{display:block;margin-top:8px}</style>');
swap(/function scSpeakStop\(\).*\r?\nfunction scSpeak\(t\).*/,fs.readFileSync('study/reader.js','utf8').replace('/*STUDY_AUDIO*/{}',()=>JSON.stringify(bank)));
swap("btn('scread:'+index,L('पाठ सुनें','Read aloud'),'primary','play')+btn('scstop',L('रोकें','Stop'),'outline')","studyBar(index)");
swap("btn('screadonline',L('पाठ सुनें','Read aloud')","btn('screadonline',L('डिवाइस की आवाज़ से सुनें (वैकल्पिक)','Device voice (optional)')");
swap("case 'scread':if(scriptureReadings[i])scSpeak(scriptureReadings[i][2]);break;","case 'scread':studyStart(i);break;case 'screpeat':if(studyAudio){studyAudio.loop=!studyAudio.loop;const el=document.querySelector('[data-act=screpeat]');el.classList.toggle('selected',studyAudio.loop);el.setAttribute('aria-pressed',String(studyAudio.loop))}break;");
swap("const scOriginalGo=go;","const studyRender=render;render=function(...args){if(studyAudio||studyUtterance)scSpeakStop();return studyRender(...args)};const scOriginalGo=go;");
swap("case 'scplan':scPlanOpen=true","case 'scplan':scSpeakStop();scPlanOpen=true");
new(require('vm').Script)(html.split('<script>')[1].split('</script>')[0]);
fs.writeFileSync('study-preview.html',html);
console.log('Offline edition bytes',Buffer.byteLength(html))
