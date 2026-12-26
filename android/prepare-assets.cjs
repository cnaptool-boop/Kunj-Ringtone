const fs=require('fs'),vm=require('vm'),path=require('path')
const root=process.argv[2]||path.resolve(__dirname,'../')
const where=path.join(__dirname,'app/src/main/assets')
fs.mkdirSync(path.join(where,'sounds'),{recursive:true})
const html=fs.readFileSync(process.argv[3]||path.join(root,'index.html'),'utf8')
let code=html.split('<script>')[1].split('</script>')[0]
code=code.slice(0,code.indexOf("$('app').addEventListener"))
const ctx={setInterval:()=>0,window:{},atob,console,document:{getElementById(){}},localStorage:{getItem(){}}}
vm.createContext(ctx)
vm.runInContext(code+"\n;globalThis.catalog=[...builtin,...sacred].map(i=>({id:i,hindi:i<20?songs[i][0]:verses[i-20][1],english:i<20?songs[i][1]:enNames[i-20],category:i<20?['Flute','Temple bells','Tanpura','Tabla'][i%4]:'Sacred text',path:i+'.wav',verse:i<20?'':verses[i-20][0],meaning:i<20?'':verses[i-20][2]}));globalThis.mantras=deities;globalThis.readingSources=readings;globalThis.renderTone=i=>wav(pcm(i));",ctx)
for(const i of ctx.catalog){
 let buffer
 if(i.id<20)buffer=Buffer.from(ctx.renderTone(i.id))
 else{
  const ref=ctx.readingSources[i.id-20]
  buffer=ref.startsWith('data:')?Buffer.from(ref.split(',')[1],'base64'):fs.readFileSync(path.join(root,ref))
 }
 fs.writeFileSync(path.join(where,'sounds',i.path),buffer)
}
fs.writeFileSync(path.join(where,'catalog.json'),JSON.stringify(ctx.catalog,null,2))
fs.writeFileSync(path.join(where,'mantras.json'),JSON.stringify(ctx.mantras,null,2))
console.log('Prepared',ctx.catalog.length,'original audio assets and',ctx.mantras.length,'mantras.')
