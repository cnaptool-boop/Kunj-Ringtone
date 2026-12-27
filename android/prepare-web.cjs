const fs=require('fs'),path=require('path'),assert=require('assert/strict');
const source=fs.readFileSync(process.argv[2]||'index.html','utf8');
let app=source;
const replace=(old,next)=>{assert(app.includes(old),'Missing hook: '+old.slice(0,80));app=app.replace(old,()=>next)};
replace("function dl(data,name){let href=", "function dl(data,name){if(native){const f=new FileReader();f.onload=()=>{window.KunjDevice.exportFile(String(f.result).split(',')[1]||'',name,data.type||'application/octet-stream')};f.onerror=()=>toast(L('फ़ाइल नहीं पढ़ी गई।','Could not read file.'));f.readAsDataURL(data);return}let href=");
// Native export must never call the privileged system-tone operation.
replace("if(native&&mode!=='share'){let s='';","if(native){if(mode==='export'){dl(blob,file);return}if(!['ring','alarm','share'].includes(mode)){toast(L('अमान्य ऑडियो क्रिया।','Unsupported audio action.'));return}let s='';");
replace("let [h,m]=clock.split(':').map(Number);","let [h,m]=mode==='alarm'?clock.split(':').map(Number):[0,0];");
// Explicit native-only ringtone routes: retain the web's download behavior.
replace("btn('export:'+sel,L('रिंगटोन','Ringtone'),'glass','download')","btn('ring:'+sel,L('रिंगटोन सेट करें','Set ringtone'),'glass','download')");
replace("btn('export:'+i,L('रिंगटोन डाउनलोड','Download ringtone'),'primary full','download')","btn('ring:'+i,L('रिंगटोन सेट करें','Set ringtone'),'primary full','download')+btn('export:'+i,L('WAV डाउनलोड','Export WAV'),'outline full','download')");
replace("btn('export:-1',L('रिंगटोन सेव करें','Export ringtone'),'soft','download')","btn('export:-1',L('WAV एक्सपोर्ट','Export WAV'),'soft','download')+btn('ring:-1',L('रिंगटोन सेट करें','Set ringtone'),'outline','download')");
replace("case 'share':case 'export':await send(i,a);","case 'ring':case 'share':case 'export':await send(i,a);");
replace("let result=window.KunjDevice.writeTone(btoa(s),file,mode==='alarm'?1:0,h,m);toast(result==='clock'?'Confirm in Clock':result==='ring'?'Saved in Ringtones':'Could not save');return", "if(mode==='share'){window.KunjDevice.shareTone(btoa(s),file);return}let result=window.KunjDevice.writeTone(btoa(s),file,mode==='alarm'?1:0,h,m);if(result!=='pending')toast(L('ऑडियो सेव नहीं हो सका।','Could not save audio.'));return");
replace("if(native||!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder)","if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder)");
replace("const gOldProfile=profilePage;profilePage=function(){return gHomeCard()+gOldProfile()};","const gOldProfile=profilePage;profilePage=function(){return gHomeCard()+(native?'<section class=\"card\"><h3>'+L('फ़ोन ऑडियो टूल','Phone audio tools')+'</h3><p>'+L('बैकग्राउंड प्लेबैक और सिस्टम ऑडियो का अलग नियंत्रण। दोनों भागों का निजी डेटा मिटाने के लिए फ़ोन ऑडियो टूल में प्रोफ़ाइल खोलें और सभी ऐप डेटा रीसेट चुनें।','Open the dedicated background player and system audio controls. The native tools keep their own local listening and Jap state. To erase private data in both areas, open Phone audio tools, then Profile > Reset all app data.')+'</p><button class=\"primary\" data-act=\"nativetools\">'+L('ऑडियो टूल खोलें','Open audio tools')+'</button></section>':'')+gOldProfile()};");
replace("case 'gopen':", "case 'nativetools':if(native){stop();window.KunjDevice.openTools()}break;\ncase 'gopen':");
replace("function japReminderPage(){","function japReminderPage(){");
replace("In-app alerts work only while this page runs. For alerts outside the app, import the calendar file and enable notifications in your calendar.","In-app alerts work while the page runs. On Android, saving or toggling reminders also requests phone notifications. Android may delay them. Calendar export remains available.");
const putReminders="put('jap.reminders',reminders);render()";
assert(app.split(putReminders).length>=4);
app=app.replaceAll(putReminders,"put('jap.reminders',reminders);if(native)window.KunjDevice.syncReminders(JSON.stringify(reminders.map(r=>({id:r.id,time:r.time,on:r.on,title:(allDeities().find(d=>d[0]===r.deity)||[])[hi?1:2]||r.deity}))));render()");
replace("All saved mixes, preferences and jap history will be removed. Downloaded files remain.","Portal mixes, preferences and Jap history will be removed. Separate Phone audio tools data and exported/downloaded files remain.");
replace("सभी स्थानीय मिक्स, पसंद और जप इतिहास हट जाएंगे। डाउनलोड की गई फ़ाइलें बनी रहेंगी।","पोर्टल के मिक्स, पसंद और जप इतिहास हट जाएंगे। अलग फ़ोन ऑडियो टूल का डेटा तथा डाउनलोड की गई फ़ाइलें बनी रहेंगी।");
replace("case 'resetLocalOk':{stop();","case 'resetLocalOk':{stop();if(native)window.KunjDevice.syncReminders('[]');");
replace("यह HTML ऐप खुला होने पर याद दिलाता है। फ़ोन बंद होने या ऐप बंद होने पर अलर्ट के लिए कैलेंडर फ़ाइल आयात करें और अपने कैलेंडर में सूचना चालू करें।","Android पर रिमाइंडर चालू करने पर फ़ोन की सूचना अनुमति माँगी जाएगी। Android अलर्ट में देरी कर सकता है। कैलेंडर एक्सपोर्ट भी उपलब्ध है।");
replace('<meta charset="utf-8">','<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src &apos;self&apos; data: blob:; script-src &apos;unsafe-inline&apos;; style-src &apos;unsafe-inline&apos;; connect-src &apos;self&apos; data: blob: https://vedicscriptures.github.io; media-src &apos;self&apos; data: blob:; img-src &apos;self&apos; data: blob:; frame-src &apos;none&apos;; object-src &apos;none&apos;; base-uri &apos;none&apos;; form-action &apos;none&apos;">');
// Prevent scripture fetch redirects from widening the network allowlist.
replace("credentials:'omit',referrerPolicy:'no-referrer'","credentials:'omit',redirect:'error',referrerPolicy:'no-referrer'");
// Expose only the five supported methods to the top-level portal.
replace('<script>',`<script>
if(window===window.top && window.KunjPort){
 const sendDevice=(...args)=>window.KunjPort.postMessage(JSON.stringify(args));
 window.KunjDevice=Object.freeze({
  openTools:()=>sendDevice('openTools'),
  exportFile:(...args)=>sendDevice('exportFile',...args),
  shareTone:(...args)=>sendDevice('shareTone',...args),
  writeTone:(...args)=>{sendDevice('writeTone',...args);return 'pending'},
  syncReminders:(json)=>sendDevice('syncReminders',json)
 });
}
`);
const out=path.join(__dirname,'app/src/main/assets/web/index.html');
fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,app);
assert(app.includes("window.KunjDevice.exportFile")&&app.includes("syncReminders"));
console.log('Prepared Android offline web edition:',Buffer.byteLength(app),'bytes');
