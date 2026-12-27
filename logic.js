const a=data.find(r=>r.month===v.start), b=data.find(r=>r.month===v.end)
const startRent=+v.rent, startOther=+v.rest, other=startOther*b[v.school]/a[v.school]
const initial=startRent+startOther+(+v.bills1)
const fmt=n=>'AED '+f(n,0), delta=n=>(n>0?'+':'')+f(n,0)
const scenarios=configs.find(c=>c[0]==='lease')[2].map(([id,label])=>{
  const rent=id==='quote'?+v.quote:id==='fixed'?startRent:startRent*b[id]/a[id], total=rent+other+(+v.bills2)
  return {id,label,rent,total,rate:initial?pct((total/initial-1)*100):'—'}
})
const active=scenarios.find(c=>c.id===v.lease)
const explanation='From '+v.start+' to '+v.end+', the change in monthly spending splits into rent '+delta(active.rent-startRent)+', other costs '+delta(other-startOther)+' and separate housing bills '+delta(v.bills2-v.bills1)+' AED. Default amounts illustrate a starting AED 10,000 basket. All rows start at the same rent. Only “My rental offer” uses the end rent you enter. Enter both utility or fee amounts separately, without rent. Zero excludes them. '+(initial?'':'A zero starting total has no percentage change.')
view([['Monthly cost at end',fmt(active.total)],['Difference · AED/month',delta(active.total-initial)],['Change over selected period',active.rate]],explanation,
  ['Rent price series','End rent · AED','End total · AED','Change · AED','Change %'],
  scenarios.map(s=>[s.label,f(s.rent,0),f(s.total,0),delta(s.total-initial),s.rate]),active.label)
