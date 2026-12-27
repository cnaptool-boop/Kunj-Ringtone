let studyAudio=null,studyIndex=-1,studyUtterance=null;
const studyBank=/*STUDY_AUDIO*/{};
function studyMatch(r){const clip=studyBank[r[0]+':'+r[1]];return clip&&clip[0]===r[2]?clip[1]:null}
function studyBar(index){
 const r=scriptureReadings[index],active=index===studyIndex&&studyAudio;
 return '<div class="studybar" id="study-'+index+'"><small>'+L('चयनित अंश · कृत्रिम स्वर · उच्चारण की समीक्षा शेष','Selected passage · Synthetic voice · Pronunciation review pending')+'</small><div class="actions">'+
 (studyMatch(r)?btn('scread:'+index,L('पाठ सुनें','Listen to passage'),'primary','play'):'<span>'+L('इस अंश का ऑडियो उपलब्ध नहीं है।','No recording for this passage.')+'</span>')+
 '</div><div class="study-slot"></div><small role="status" class="study-status"></small></div>'
}
function scSpeakStop(){
 if(studyUtterance){studyUtterance=null;try{speechSynthesis.cancel()}catch{}}
 if(studyAudio){const p=studyAudio;studyAudio=null;const bar=$('study-'+studyIndex);studyIndex=-1;p.pause();p.removeAttribute('src');p.load();if(bar){bar.querySelector('.study-slot').replaceChildren();bar.querySelector('.study-status').textContent='';bar.querySelector('.actions').hidden=false}}
 scTalking=false
}
function studyStart(i){
 if(recorder||requesting){toast(L('पहले रिकॉर्डिंग रोकें।','Finish recording first.'));return}
 scSpeakStop();stop();
 const row=scriptureReadings[i],data=row&&studyMatch(row),bar=$('study-'+i);
 if(!data||!bar){toast(L('इस अंश का ऑडियो उपलब्ध नहीं है।','No recording for this passage.'));return}
 const p=studyAudio=new Audio();studyIndex=i;p.controls=true;p.preload='auto';p.setAttribute('aria-label',row[0]+' '+row[1]);
 const status=bar.querySelector('.study-status'),slot=bar.querySelector('.study-slot');
 bar.querySelector('.actions').hidden=true;
 slot.innerHTML='<div class="actions">'+btn('screpeat',L('दोहराएँ','Repeat'),'outline','repeat')+btn('scstop',L('रोकें','Stop'),'outline')+'</div>';
 slot.prepend(p);
 const say=(h,e)=>{if(p===studyAudio)status.textContent=L(h,e)};
 function fail(){if(p!==studyAudio)return;scSpeakStop();status.textContent=L('ऑडियो नहीं चला। फिर प्रयास करें या पाठ पढ़ें।','Audio unavailable. Retry or continue reading.')}
 p.onpause=()=>say('विराम','Paused');p.onwaiting=()=>say('लोड हो रहा है…','Loading…');
 p.onplaying=()=>say('पाठ चल रहा है','Playing passage');p.onended=()=>say('पाठ समाप्त','Passage finished');
 p.onerror=fail;say('लोड हो रहा है…','Loading…');
 p.src='data:audio/mpeg;base64,'+data;
 p.play().catch(fail)
}
function scSpeak(t){
 const fail=()=>toast(L('इस पाठ की स्थानीय आवाज़ उपलब्ध नहीं है। आप इसे पढ़ सकते हैं।','No local voice for this text. Reading is still available.'));
 try{
 const v=speechSynthesis.getVoices().find(x=>x.localService&&/^(sa|hi)([-_]|$)/i.test(x.lang));
 if(!v)return fail();scSpeakStop();stop();
 const u=studyUtterance=new SpeechSynthesisUtterance(t);u.voice=v;u.lang=v.lang;u.rate=.78;
 u.onstart=()=>{if(studyUtterance===u)scTalking=true};u.onerror=()=>{if(studyUtterance===u){studyUtterance=null;scTalking=false;fail()}};
 u.onend=()=>{if(studyUtterance===u){studyUtterance=null;scTalking=false}};speechSynthesis.speak(u)
 }catch{fail()}
}
