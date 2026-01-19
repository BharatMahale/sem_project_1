function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
          const cookie = cookies[i].trim();
          if (cookie.substring(0, name.length + 1) === (name + '=')) {
              cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
              break;
          }
      }
  }
  return cookieValue;
}
const csrftoken = getCookie('csrftoken');
function collectForSuggestions(){
  const title = document.querySelector('[name="title"]')?.value || '';
  const objective = document.querySelector('[name="objective"]')?.value || '';
  const skills = Array.from(document.querySelectorAll('input[name$="-name"]'))
    .map(i => i.value).filter(Boolean).join(', ');
  const bullets = Array.from(document.querySelectorAll('input[name^="exp-"][name$="-bullet"]'))
    .map(i => i.value).filter(Boolean).join('\n');
  return {title, objective, skills, experience: bullets};
}
async function getSuggestions(){
  const btn = document.getElementById('btn-get-suggestions');
  const spinner = document.getElementById('ai-suggest-spinner');
  if(spinner) spinner.classList.remove('hidden');
  if(btn) btn.disabled = true;
  try{
    const payload = collectForSuggestions();
    const res = await fetch('/ai/suggest/', {
      method: 'POST',
      headers: {'X-CSRFToken': csrftoken, 'Content-Type':'application/x-www-form-urlencoded'},
      body: new URLSearchParams(payload)
    });
    const data = await res.json();
    const list = document.getElementById('ai-suggest-list');
    const keys = document.getElementById('ai-keywords');
    if(list) list.innerHTML = '';
    if(keys) keys.innerHTML = '';
    if(data.ok){
      (data.suggestions || []).forEach(s => {
        const li = document.createElement('li'); li.textContent = s; list.appendChild(li);
      });
      (data.keywords || []).forEach(k => {
        const chip = document.createElement('span'); chip.className='chip'; chip.textContent=k; keys.appendChild(chip);
      });
    } else {
      if(list){ const li = document.createElement('li'); li.textContent = 'Error: ' + (data.error || 'unknown'); list.appendChild(li); }
    }
  } catch(err){
    const list = document.getElementById('ai-suggest-list');
    if(list) list.innerHTML = '<li>Network or server error.</li>';
  } finally{
    if(spinner) spinner.classList.add('hidden');
    if(btn) btn.disabled = false;
  }
}
async function rewrite(text){
  const res = await fetch('/ai/rewrite/', {
    method:'POST',
    headers:{'X-CSRFToken': csrftoken, 'Content-Type':'application/x-www-form-urlencoded'},
    body:new URLSearchParams({text})
  });
  return res.json();
}
document.addEventListener('DOMContentLoaded', () => {
  const btnSug = document.getElementById('btn-get-suggestions');
  if(btnSug){ btnSug.addEventListener('click', getSuggestions); }
  const btnRewrite = document.getElementById('btn-rewrite');
  if(btnRewrite){
    btnRewrite.addEventListener('click', async () => {
      const input = document.getElementById('ai-rewrite-input');
      const out = document.getElementById('ai-rewrite-output');
      out.value = 'Polishing…';
      const data = await rewrite(input.value || '');
      out.value = data.ok ? data.text : ('Error: ' + (data.error || 'unknown'));
    });
  }
  const btnPolishObjective = document.getElementById('btn-polish-objective');
  if(btnPolishObjective){
    btnPolishObjective.addEventListener('click', async () => {
      const tgt = document.getElementById(btnPolishObjective.dataset.target);
      const data = await rewrite(tgt.textContent.trim());
      if(data.ok){ tgt.textContent = data.text; }
      else { alert('AI error: ' + (data.error || 'unknown')); }
    });
  }
  const btnPolishBullets = document.getElementById('btn-polish-bullets');
  if(btnPolishBullets){
    btnPolishBullets.addEventListener('click', async () => {
      const bullets = document.querySelectorAll('li.rewritable');
      for (const li of bullets){
        const data = await rewrite(li.textContent.trim());
        if(data.ok){ li.textContent = data.text; }
      }
    });
  }
});
