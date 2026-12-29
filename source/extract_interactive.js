
// Extract embedded data from interactive/*.html. Usage: node source/extract_interactive.js
const fs=require('fs'), path=require('path'), vm=require('vm');
const root=path.resolve(__dirname,'..');
function extractLiteral(s,start){
 let stack=[], quote=null;
 for(let i=start;i<s.length;i++){
  const c=s[i], n=s[i+1];
  if(quote){
   if(c==='\\'){i++;continue;}
   if(c===quote) quote=null;
   continue;
  }
  if(c==='"'||c==="'"||c.charCodeAt(0)===96){quote=c;continue;}
  if(c==='/'&&n==='/'){let e=s.indexOf('\n',i); if(e<0)return null;i=e;continue;}
  if(c==='/'&&n==='*'){let e=s.indexOf('*/',i+2);if(e<0)return null;i=e+1;continue;}
  if(c==='['||c==='{') stack.push(c);
  if(c===']'||c==='}'){stack.pop();if(!stack.length)return s.slice(start,i+1);}
 }
 return null;
}
const wanted={
 '02':['kpiCards','topGpuLoans','gpuRates'],
 '03':['electricityData','lngData'],
 '04':['series','substrateData','checkpoints'],
 '05':['DATA'],
 '06':['factoryScenarios']
};
const out={};
for(const [id,names] of Object.entries(wanted)){
 const html=fs.readFileSync(path.join(root,'interactive',id+'.html'),'utf8');
 out[id]={};
 for(const name of names){
  const re=new RegExp('(?:const|let|var)\\s+'+name+'\\s*=\\s*([\\[{])');
  const m=re.exec(html);
  if(!m) throw new Error('Missing '+id+' '+name);
  const lit=extractLiteral(html,m.index+m[0].length-1);
  out[id][name]=vm.runInNewContext('('+lit+')',{}, {timeout:200});
 }
}
process.stdout.write(JSON.stringify(out));
