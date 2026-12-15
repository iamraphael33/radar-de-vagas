const {nodes}=require('./Radar.json'),assert=require('node:assert/strict')
function run(extra=[]){
 let itens=[]
 for(const node of nodes.slice(1)){
 const prev=itens
 itens=new Function('$input',node.parameters.jsCode)({first:()=>prev[0],all:()=>prev})
 if(node===nodes[1])itens[0].json.perfil.push(...extra)
 }
 return itens.map(i=>i.json)
}
assert.deepEqual(run().map(v=>v.cobertura),[75,67,33])
assert.equal(run([' docker '])[0].cobertura,100)
console.log(JSON.stringify(run(process.argv.slice(2)),null,2))
