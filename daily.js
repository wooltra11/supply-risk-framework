/* Daily inventory engine v0.2; signed adjustments and separate plant/warehouse balances. */
(function(root){
'use strict';
function simulateDaily(input,options={}){
 const {demandPct=0,productionPct=0,delayDays=0,safety=0}=options;
 if(![demandPct,productionPct,safety].every(Number.isFinite)||demandPct< -100||productionPct< -100||safety<0||!Number.isInteger(delayDays)||delayDays<0||delayDays>365)throw Error('Invalid scenario');
 if(!['US','MX','IMPORT'].includes(input.mode)||!Array.isArray(input.rows)||!input.rows.length)throw Error('Invalid input');
 const mx=input.mode==='MX',us=input.mode==='US';let plant=input.openingPlant,warehouse=input.openingWarehouse;
 if((us||mx)&&!Number.isFinite(plant)||(!us&&!Number.isFinite(warehouse)))throw Error('Missing opening balance');
 const rows=input.rows, receipts=rows.map(r=>r.receipt);let previous=null;
 return rows.map((r,i)=>{
  if(!/^\d{4}-\d{2}-\d{2}$/.test(r.date)||!Number.isFinite(Date.parse(r.date))||new Date(r.date+"T00:00:00Z").toISOString().slice(0,10)!==r.date||(previous!==null&&Date.parse(r.date)-previous!==86400000))throw Error('Dates must be consecutive');previous=Date.parse(r.date);
  for(const k of ['plantDemand','production','shipment','plantAdj','demand','receipt','warehouseAdj'])if(!Number.isFinite(r[k])||(['plantDemand','production','shipment','demand','receipt'].includes(k)&&r[k]<0))throw Error('Invalid '+k+' on '+r.date);
  const plantDemand=demandPct===0?r.plantDemand:Math.round(r.plantDemand*(1+demandPct/100)), demand=demandPct===0?r.demand:Math.round(r.demand*(1+demandPct/100)), production=productionPct===0?r.production:Math.round(r.production*(1+productionPct/100)),receipt=i>=delayDays?receipts[i-delayDays]:0;
  if(us||mx)plant+=production-plantDemand-(mx?r.shipment:0)+r.plantAdj;
  if(!us)warehouse+=receipt-demand+r.warehouseAdj;
  const net=us?plant:warehouse, backlog=Math.max(0,-net),risk=net<0?'SHORTAGE':net<safety?'LOW':'OK';
  return {date:r.date,plant:us||mx?plant:null,warehouse:us?null:warehouse,net,backlog,risk,plantRisk:mx?(plant<0?'SHORTAGE':'OK'):null,plantDemand,demand,production,shipment:mx?r.shipment:0,receipt:us?0:receipt,plantAdj:r.plantAdj,warehouseAdj:r.warehouseAdj};
 });
}
root.simulateDaily=simulateDaily;if(typeof module!=='undefined')module.exports={simulateDaily};
})(typeof globalThis!=='undefined'?globalThis:this);
