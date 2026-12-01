(() => {
  'use strict';
  const key='peridotan-security-suite-theme-v1';
  function read(){try{return localStorage.getItem(key)==='dark'?'dark':'light'}catch{return 'light'}}
  function apply(value,persist=false){
    const dark=value==='dark', scheme=dark?'slate':'default';
    // Use native palette radio when available, then ensure the CSS attribute and shared class agree.
    const radio=document.querySelector('input[type=radio][data-md-color-scheme="'+scheme+'"]');
    if(radio&&!radio.checked)radio.click();
    document.body.setAttribute('data-md-color-scheme',scheme);
    document.body.classList.toggle('dark',dark);
    const b=document.getElementById('suite-theme');
    if(b){b.textContent=dark?'ライト':'ダーク';b.setAttribute('aria-pressed',String(dark))}
    if(persist){try{localStorage.setItem(key,dark?'dark':'light')}catch{}}
  }
  function init(){
    const tools=document.querySelector('#security-intelligence-suite-nav .suite-topbar-utilities');
    if(!tools)return;
    let b=tools.querySelector('#suite-theme');
    if(!b){
      b=document.createElement('button');b.id='suite-theme';b.type='button';
      b.setAttribute('aria-pressed','false');
      b.addEventListener('click',()=>apply(document.body.classList.contains('dark')?'light':'dark',true));
      tools.appendChild(b);
    }
    document.body.classList.add('suite-theme-ready');
    apply(read());
  }
  window.addEventListener('storage',e=>{if(e.key===key||e.key===null)apply(read())});
  if(typeof document$!=='undefined'&&document$?.subscribe)document$.subscribe(init);
  else if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});
  else init();
})();
