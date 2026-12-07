const assert=require('node:assert/strict'),{analyzePortfolio}=require('./portfolio'),{bundle,presets}=require('./pilot');
const all=presets.map(p=>analyzePortfolio(bundle,p));const get=(i,m)=>all[i].find(r=>r.mode===m);
assert.equal(all[0].filter(r=>r.status==='SHORTAGE').length,0);assert.equal(get(1,'MX').peak,1640);assert.equal(get(1,'MX').ending,-740);assert.equal(get(2,'US').ending,-820);assert.equal(get(2,'MX').upstream,'2027-01-05');assert.equal(get(3,'MX').peak,20);console.log('PASS: four pilot presets reproduce observed Windows scenarios');
