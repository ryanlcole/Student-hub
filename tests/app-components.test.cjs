// Extract and execute pure policy/export and storage guard code from the checked-out application.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const s=fs.readFileSync(path.join(__dirname,'../app.js'),'utf8');
function slice(a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i);return s.slice(i,j);}
const policy=slice('const policyDefaults=','const acknowledged=');
const p=new Function('store',policy+'return allPolicies();')({policyCatalog:[{id:'custom',url:'https://catalog.forsythtech.edu/2627/page/student-code-of-conduct',version:'fake'},{id:'conduct',url:'https://example.org',version:'fake'},{id:'other',url:'https://example.org',version:'demo'}]});
assert.equal(p.find(x=>x.id==='conduct').version,'2026–2027 catalog');assert.equal(p.length,4);
const ex=slice('const canExport=','const downloadSources=');
const base={id:'example',title:'Practice',category:'Example',provider:'Original',locator:'Page 1',permissionRef:'Original',text:'Ohm law',url:'https://example.org',rights:'permitted',basis:'Original work I own',enabled:true,confirmed:true,demoApproved:true,course:'private'};
const data=new Function('store','canRead','sensitivity','publicSourceUrl',ex+'return exportSources();')({sources:[base,{...base,id:'bad',title:'sample@example.org'}],ksas:[{name:'private'}],shareKsa:true},x=>x.enabled===true,x=>x.includes('@')?['email']:[],x=>x);
assert.equal(data.schema,'student-hub-sources/2');assert.equal(data.sources.length,1);assert(!('course' in data.sources[0]));assert(!('ksas' in data));
const start=slice("'use strict';const $=", 'const esc=');
let writes=0;const storage={getItem:()=>'{invalid',setItem:()=>writes++};const result=new Function('localStorage','document',start+'return {saved:save(),storageReadFailed};')(storage,{querySelector:()=>null});assert.equal(result.saved,false);assert.equal(result.storageReadFailed,true);assert.equal(writes,0);
console.log('PASS: mandatory policy defaults, minimized export, corrupt storage preservation');
