const instruments=['flute','bell','tanpura','tabla'];
const subjects={0:'flute',1:'bell',2:'tanpura',3:'tabla',4:'flute',5:'bell',6:'tanpura',7:'tabla',8:'flute',9:'bell',10:'tanpura',11:'tabla',20:'book',21:'book',22:'book',23:'mala',24:'mala',25:'mala'};
const talks={'Bhajan Marg':'gathering','Aniruddhacharya ji':'lectern','Shri Devkinandan Thakur Ji':'discourse'};
function illustration(id,c=''){
 const path=(d,f='#ffd28b',s='none',w=1)=>'<path d="'+d+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+w+'"/>',dot=(x,y,r,f='#ffe3a0')=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+f+'"/>',many=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join(''),ink='#12223a',brass='#be6e38',cream='#ffedba';
 const book=path('M28 60Q61 50 100 74Q139 50 172 60V142Q125 129 100 153Q75 129 28 142Z',brass)+path('M33 49Q69 46 99 67V140Q63 121 33 131ZM167 49Q131 46 101 67V140Q137 121 167 131Z',cream)+many(5,i=>path('M43 '+(67+i*11)+'q20 -2 45 10M112 '+(77+i*11)+'q25 -12 45 -10','none','#a56a41',2));
 const audience=many(7,i=>{let x=10+i*30,y=149+(i%2)*10;return dot(x,y,11,i%2?brass:ink)+path('M'+(x-18)+' 200v-14q18 -45 36 0v14',i%2?'#9b5031':ink)});
 const speaker=dot(100,66,29,'#e3a150')+dot(100,65,14,'#8e452e')+path('M68 117Q68 79 98 78Q127 79 134 117Z','#f69a43')+path('M77 111L112 84','none',cream,4);
 const mic=path('M142 136V86L124 73','none',ink,4)+dot(124,73,5,ink);
 const feather=path('M80 141Q13 84 76 33Q134 62 80 141','#29877c')+dot(76,78,26,'#e4ac53')+dot(76,76,19,'#199aa5')+dot(76,73,12,'#15274a')+path('M76 96L96 173','none',cream,3);
 const shapes={
 flute:feather+'<g transform="rotate(-27 100 105)">'+path('M13 99H187V115H13Z','#f2ae4f')+path('M13 101H187','none',cream,3)+many(6,i=>dot(53+i*18,107,4,ink))+many(4,i=>path('M'+[20,28,171,179][i]+' 99v16','none','#9e3923',4))+'</g>',
 bell:path('M100 0V46','none',cream,4)+dot(100,50,12)+dot(100,50,6,ink)+dot(100,145,13,brass)+path('M42 142Q62 124 63 93Q64 60 100 58Q136 60 137 93Q138 124 158 142Z','#e9a34a')+path('M100 61Q76 70 76 120H65Q66 63 100 61',cream)+path('M40 143H160M60 123H140M66 99H134','none',cream,6)+path('M44 148H156','none',brass,4),
 tanpura:'<g transform="rotate(30 100 100)">'+dot(100,144,39,brass)+dot(100,144,33,'#8a3827')+path('M91 9H109V147H91Z','#ce8047')+many(4,i=>path('M'+(94+i*4)+' 18V158','none',cream,1))+many(4,i=>dot(i%2?114:86,21+9*i,5))+path('M81 157H119','none',cream,5)+'</g>',
 tabla:many(2,i=>'<g transform="translate('+(i?104:17)+' '+(i?46:67)+')">'+path('M0 15H79L69 95H11Z',brass)+many(6,j=>path('M'+(6+13*j)+' 14l'+(j%2?-7:6)+' 77','none',cream,3))+'<ellipse cx="40" cy="16" rx="40" ry="14" fill="#ffe1a8"/><ellipse cx="40" cy="16" rx="17" ry="8" fill="#172442"/></g>'),
 book,mala:many(26,i=>dot(100+54*Math.cos(i*.24166),91+63*Math.sin(i*.24166),6))+path('M100 149L85 185H115Z','#ed8542'),
 gathering:speaker+path('M35 119H165V134H35Z',cream)+audience,
 discourse:speaker+mic+'<g transform="translate(40 62) scale(.6)">'+book+'</g>'+audience,
 lectern:'<g transform="translate(5 5) scale(.95)">'+book+'</g>'+path('M48 169L151 117M152 169L49 117','none',brass,9)+mic,
 mix:many(13,i=>{let n=13+35*Math.abs(Math.cos(i*1.4));return path('M'+(26+i*12)+' '+(100-n)+'v'+(n*2),'none',cream,6)})};
 const wide=c==='wide'||c==='wall',x=wide?(c==='wall'?116:60):0;
 return '<span class="image semantic '+c+'" data-subject="'+id+'" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+(wide?320:200)+' 200" width="100%" height="100%" preserveAspectRatio="xMidYMid meet"><g transform="translate('+x+' 0)">'+dot(100,100,94,'#234458')+dot(100,100,80,'#26576a')+many(40,j=>dot(100+87*Math.sin(j*Math.PI/20),100+87*Math.cos(j*Math.PI/20),1.4,'#dfae65'))+shapes[id]+'</g></svg></span>'
}
const cover=(i,c='')=>illustration(subjects[i]||'mix',c)
