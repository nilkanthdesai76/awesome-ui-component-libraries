(()=>{const q=document.getElementById('q'),chips=[...document.querySelectorAll('.chip')],idx=document.querySelector('.index'),
cnt=document.getElementById('count'),empty=document.getElementById('empty'),rows=[...document.querySelectorAll('.rows li')],secs=[...document.querySelectorAll('.sec')];
if(!q)return;let only=null;
function run(){const v=q.value.trim().toLowerCase(),need=chips.filter(c=>c.getAttribute('aria-pressed')==='true').map(c=>c.dataset.f);let n=0;
rows.forEach(li=>{const t=li.dataset.t.split(' ');const ok=(!only||li.closest('.sec').id===only)&&(!v||li.textContent.toLowerCase().includes(v))&&need.every(f=>t.includes(f)||(f==='free'&&t.includes('freemium')));li.hidden=!ok;if(ok)n++;});
secs.forEach(s=>s.hidden=!s.querySelector('.rows li:not([hidden])'));cnt.textContent=n+(n===1?' library':' libraries');empty.hidden=n>0;}
q.addEventListener('input',run);chips.forEach(c=>c.addEventListener('click',()=>{c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')==='true'?'false':'true');run();}));
if(idx&&idx.dataset.home){idx.querySelectorAll('a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const id=a.dataset.s;only=only===id?null:id;
idx.querySelectorAll('a').forEach(x=>x.setAttribute('aria-current',String(x.dataset.s===only)));idx.classList.toggle('dim',!!only);run();
document.querySelector('.bar').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});}));}
document.getElementById('reset')?.addEventListener('click',()=>{q.value='';only=null;chips.forEach(c=>c.setAttribute('aria-pressed','false'));
idx?.querySelectorAll('a').forEach(x=>x.setAttribute('aria-current','false'));idx?.classList.remove('dim');run();q.focus();});run();})();