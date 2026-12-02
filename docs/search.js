const q=document.getElementById('q');if(q)q.addEventListener('input',()=>{const v=q.value.toLowerCase();
document.querySelectorAll('ul.l li').forEach(li=>li.hidden=!li.textContent.toLowerCase().includes(v));
document.querySelectorAll('section[data-s]').forEach(s=>s.hidden=![...s.querySelectorAll('li')].some(li=>!li.hidden));});