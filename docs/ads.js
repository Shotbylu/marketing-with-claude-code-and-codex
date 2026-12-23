// Shared by the story page and the ads library. Data comes from ads-data.js.
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const usd=n=>'$'+n.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
const pct=n=>n==null?'n/a':n.toFixed(1)+'%';

// The ad's own video or image, or null for the ads that ran as copy only.
function adMedia(a){
  if(!a.media)return null;
  const m=document.createElement(a.format==='Video'?'video':'img');
  if(a.format==='Video'){
    m.controls=true;m.playsInline=true;m.preload='metadata';
    m.setAttribute('aria-label',a.brand+' campaign video '+a.id);
    m.src='../data/'+a.media+'#t=0.1';
  }else{
    m.loading='lazy';m.alt=a.alt;m.src='../data/'+a.media;
  }
  return m;
}

// A small ad viewer placed beside the claim it supports.
function inlineAd(host,brand,first){
  const ads=ADS.filter(a=>a.brand===brand);
  const box=document.createElement('aside');
  box.className='inline-ad';
  box.setAttribute('aria-label',brand+' campaign ad');
  box.innerHTML='<label>'+esc(brand)+' ad <select aria-label="Compare '+esc(brand)+' ads"></select></label><div aria-live="polite"></div>';
  const pick=box.querySelector('select'),panel=box.querySelector('div');
  ads.forEach(a=>pick.add(new Option(a.id.replace('ad_','#')+' · '+a.format,a.id)));
  pick.value='ad_'+first;
  pick.onchange=()=>{
    const a=ads[pick.selectedIndex],m=adMedia(a);
    panel.querySelector('video')?.pause();
    panel.innerHTML='<blockquote>'+esc(a.copy)+'</blockquote><span>CTA · '+esc(a.cta)+'</span><p>'+esc(a.read[0])+'</p>';
    if(a.id==='ad_13'){
      const cue=document.createElement('button');
      cue.type='button';cue.textContent='▶  Play the order-ahead shot at 0:03';
      cue.onclick=()=>{m.currentTime=3;m.play().catch(()=>{})};
      panel.prepend(cue);
    }
    if(m)panel.prepend(m);
  };
  pick.onchange();
  host.insertBefore(box,host.querySelector(':scope > .links'));
}

const menu=document.querySelector('#menu');
document.addEventListener('click',e=>{if(!e.target.closest('summary'))menu.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.open){menu.open=false;menu.querySelector('summary').focus()}});
document.addEventListener('play',e=>{if(e.target.matches('video'))document.querySelectorAll('video').forEach(v=>{if(v!==e.target)v.pause()})},true);
