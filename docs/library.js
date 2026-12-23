const $=id=>document.getElementById(id);
const DECISIONS={clears:'Passed',fails:'Failed the limit',pending:'Awaiting review',ineligible:'Audience not approved',closed:'No budget room','zero outcomes':'Zero results'};
const sum=(a,k)=>a.rows.reduce((t,r)=>t+r[k],0);
const ctr=a=>100*sum(a,'clicks')/sum(a,'impressions');
const picked=a=>a.rows.some(r=>r.planned_budget_usd>0);
const RESULTS={picked,failed:a=>a.rows.some(r=>r.decision==='fails'),
  trap:a=>a.read.some(t=>t.includes('the cheapest')),pending:a=>a.rows.some(r=>r.decision==='pending')};
const SORTS={ctr:(a,b)=>ctr(b)-ctr(a),spend:(a,b)=>sum(b,'spend_usd')-sum(a,'spend_usd')};
const brands=[...new Set(ADS.map(a=>a.brand))];
const fields=['q','brand','format','result','sort'];
brands.forEach(b=>{$('brand').add(new Option(b));$('f-brand').add(new Option(b))});

function card(a){
  const el=document.createElement('article');
  el.className='card ad-card';el.id=a.id;
  el.innerHTML='<div class="ad-media"></div><div class="body"><span class="tag">'+a.study.slice(0,2)+' &middot; '+esc(a.rows[0].platform)+' &middot; '+a.format+'</span>'+
    '<h3>'+esc(a.brand)+' <small>'+a.id.replace('ad_','#')+'</small></h3>'+
    '<blockquote>'+esc(a.copy)+'</blockquote><p class="cta">Button: '+esc(a.cta)+'</p>'+
    '<dl><div><dt>Spend</dt><dd>'+usd(sum(a,'spend_usd'))+'</dd></div><div><dt>Clicks</dt><dd>'+sum(a,'clicks').toLocaleString('en-US')+'</dd></div><div><dt>CTR</dt><dd>'+ctr(a).toFixed(2)+'%</dd></div></dl>'+
    '<div class="read'+(picked(a)?' picked':'')+'"><strong>'+(picked(a)?'Picked for budget':'Not picked')+'</strong>'+a.read.map(t=>'<p>'+esc(t)+'</p>').join('')+'</div>'+
    '<details><summary>Results by audience ('+a.rows.length+')</summary><div class="tablewrap" tabindex="0" role="region" aria-label="Results for '+a.id+'"><table><thead><tr><th>Market</th><th>Cost per '+esc(a.outcome)+'</th><th>'+esc(a.check)+'</th><th>Decision</th></tr></thead><tbody>'+
    a.rows.map(r=>'<tr><td>'+esc(r.region)+'<small>'+esc(r.platform)+' &middot; '+esc(r.audience)+'</small></td><td>'+(r.cost_per_outcome_usd==null?'n/a':usd(r.cost_per_outcome_usd))+'</td><td>'+pct(r.quality_pct)+'<small>limit '+r.quality_limit_pct+'%</small></td><td>'+DECISIONS[r.decision]+'</td></tr>').join('')+
    '</tbody></table></div></details>'+
    '<p class="links"><a href="https://github.com/Shotbylu/marketing-with-claude-code-and-codex/blob/main/'+a.study+'/CASE_STUDY.md">Read the case study</a></p></div>';
  el.firstChild.append(adMedia(a)||Object.assign(document.createElement('p'),{textContent:a.copy}));
  return el;
}
// Build each card once, so filtering never reloads a video.
const cards=new Map(ADS.map(a=>[a,card(a)]));

function render(){
  const v=Object.fromEntries(fields.map(k=>[k,$(k).value]));
  const words=v.q.toLowerCase().split(/\s+/).filter(Boolean);
  const list=ADS.filter(a=>{
    const text=[a.id,a.brand,a.copy,a.cta,a.alt,...a.rows.map(r=>r.region+' '+r.platform+' '+r.audience)].join(' ').toLowerCase();
    return words.every(w=>text.includes(w))&&(!v.brand||a.brand===v.brand)&&(!v.format||a.format===v.format)&&(!v.result||RESULTS[v.result](a));
  });
  if(v.sort)list.sort(SORTS[v.sort]);
  $('grid').querySelectorAll('video').forEach(m=>m.pause());
  $('grid').replaceChildren(...list.map(a=>cards.get(a)));
  $('count').textContent=list.length?list.length+' of '+ADS.length+' ads':'No ads match. Try fewer words or reset the filters.';
  const url=new URLSearchParams(fields.filter(k=>v[k]).map(k=>[k,v[k]]));
  try{history.replaceState(null,'',location.pathname+(url.size?'?'+url:'')+location.hash)}catch{} // file:// pages cannot rewrite their address
}
const start=new URLSearchParams(location.search);
fields.forEach(k=>{
  if(start.has(k)){$(k).value=start.get(k);if($(k).selectedIndex===-1)$(k).value=''}
  $(k).addEventListener('input',render);
});
$('reset').onclick=()=>{fields.forEach(k=>$(k).value='');render()};
render();

// Every delivery behind the ads
const rows=ADS.flatMap(a=>a.rows.map(r=>({...r,study:+a.study.slice(0,2),brand:a.brand,ad:a.id}))).sort((a,b)=>a.study-b.study);
const int=n=>n==null?'none':n.toLocaleString('en-US'),money=n=>n==null?'n/a':usd(n);
const COLS=[['study','Study',String],['brand','Brand'],['region','Region'],['ad','Ad'],['spend_usd','Spend (USD)',money],['clicks','Clicks',int],['reported_outcomes','Results',int],['cost_per_outcome_usd','Cost per result (USD)',money],['quality_pct','Quality check',pct],['quality_limit_pct','Limit',n=>n+'%'],['decision','Decision']];
let sortKey=null,sortDir=1;
[...new Set(rows.map(r=>r.decision))].forEach(d=>$('f-dec').add(new Option(DECISIONS[d],d)));
$('thead').innerHTML=COLS.map(([k,h,f])=>'<th scope="col" class="'+(f?'num':'')+'" data-k="'+k+'"><button type="button">'+h+'</button></th>').join('');
$('thead').onclick=e=>{
  const k=e.target.closest('th')?.dataset.k;if(!k)return;
  sortDir=sortKey===k?-sortDir:1;sortKey=k;table();
};
function table(){
  const b=$('f-brand').value,d=$('f-dec').value;
  const view=rows.filter(r=>(!b||r.brand===b)&&(!d||r.decision===d));
  if(sortKey)view.sort((x,y)=>{
    const p=x[sortKey],q=y[sortKey];
    if(p==null||q==null)return (p==null)-(q==null); // blanks stay last in both directions
    return (typeof p==='number'?p-q:String(p).localeCompare(q))*sortDir;
  });
  $('thead').querySelectorAll('th').forEach(th=>th.setAttribute('aria-sort',th.dataset.k!==sortKey?'none':sortDir===1?'ascending':'descending'));
  $('tbody').innerHTML=view.map(r=>'<tr>'+COLS.map(([k,,f])=>'<td class="'+(f?'num':'')+'">'+(k==='decision'?'<span class="dec '+(r[k]==='clears'||r[k]==='fails'?r[k]:'other')+'">'+DECISIONS[r[k]]+'</span>':esc(f?f(r[k]):r[k]))+'</td>').join('')+'</tr>').join('');
  const total=k=>view.reduce((t,r)=>t+r[k],0);
  $('summary').innerHTML=view.length?'<b>'+view.length+'</b> deliveries &middot; <b>'+usd(total('spend_usd'))+'</b> spend (about R'+Math.round(total('spend_zar')).toLocaleString('en-US')+') &middot; <b>'+total('clicks').toLocaleString('en-US')+'</b> clicks':'No deliveries match these filters.';
}
$('f-brand').value=$('brand').value;
$('f-brand').onchange=$('f-dec').onchange=table;
$('f-reset').onclick=()=>{$('f-brand').value=$('f-dec').value='';sortKey=null;table()};
table();
// The cards change the page height, so jump to the linked section after they exist.
if(location.hash)document.getElementById(location.hash.slice(1))?.scrollIntoView();
