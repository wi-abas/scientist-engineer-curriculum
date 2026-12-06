const katex=require('katex');const fs=require('fs');
let bad=0;
for(const f of fs.readdirSync('/home/claude/site/lessons')){if(f==='index.json')continue;
 const j=JSON.parse(fs.readFileSync('/home/claude/site/lessons/'+f));
 for(const [id,l] of Object.entries(j)){
  let h=l.html.replace(/<pre>[\s\S]*?<\/pre>/g,' ').replace(/<code>[\s\S]*?<\/code>/g,' ').replace(/<[^>]+>/g,' ').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&');
  const re=/\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g;let m;
  while((m=re.exec(h))){const tex=m[1]||m[2];try{katex.renderToString(tex,{displayMode:!!m[1],throwOnError:true,strict:(c,msg)=>{console.log("WARN",id,tex.slice(0,90));return "ignore"}})}catch(e){bad++;console.log(id,'|',tex.slice(0,80),'|',e.message.slice(0,100))}}
 }}
console.log('bad',bad);
