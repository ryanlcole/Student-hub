// Runs against the actual checked-out laboratory source; does not validate physical equipment.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'../lab.js'),'utf8');
const hook='return {render,click,submit};';
assert.equal(src.split(hook).length,2);
const lab=new Function(src.replace(hook,'return {render,click,submit,add8,cpuStep,rat,dec,add,display};')+'\nreturn StudentLab;')();
let count=0,cpu=0;
for(let a=0;a<256;a++)for(let b=0;b<256;b++){
  for(let c=0;c<2;c++){const e=a+b+c;assert.deepEqual(lab.add8(BigInt(a),BigInt(b),BigInt(c)),[BigInt(e&255),BigInt(e>>8)]);count++;}
  for(const op of ['ADD','SUB','AND','OR','XOR','SHL']){
    const s={a,b,op,power:true,clock:0,result:0,carry:0};lab.cpuStep(s);
    const e=op==='ADD'?(a+b)&255:op==='SUB'?(a-b)&255:op==='AND'?a&b:op==='OR'?a|b:op==='XOR'?a^b:(a<<1)&255;
    const c=op==='ADD'?Number(a+b>255):op==='SUB'?Number(a<b):op==='SHL'?a>>7:0;
    assert.equal(s.result,e);assert.equal(s.carry,c);cpu++;
  }
}
assert.deepEqual(lab.dec(.1),[1n,10n]);assert.deepEqual(lab.add(lab.dec(.1),lab.dec(.2)),[3n,10n]);
assert.equal(lab.display(lab.rat(1n,3n),3),'0.333');assert.equal(lab.display(lab.rat(-1n,2n),1),'-0.5');
console.log(JSON.stringify({adder:count,cpu,rational:4,result:'PASS'}));
