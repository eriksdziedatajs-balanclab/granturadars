/* Gaišā/tumšā tēma: pārslēgs stūrī, izvēle saglabājas */
(function(){
  var KEY='gr-theme', root=document.documentElement, saved=null;
  try{saved=localStorage.getItem(KEY)}catch(e){}
  if(saved==='light'||saved==='dark'){root.setAttribute('data-theme',saved)}
  function current(){
    var t=root.getAttribute('data-theme');
    if(t)return t;
    return (window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light';
  }
  function paint(btn){
    var dark=current()==='dark';
    btn.textContent=dark?'\u2600\uFE0F':'\uD83C\uDF19';
    btn.setAttribute('aria-label',dark?'Ieslēgt gaišo versiju':'Ieslēgt tumšo versiju');
    btn.title=btn.getAttribute('aria-label');
  }
  function mount(){
    var btn=document.createElement('button');
    btn.type='button';btn.className='theme-toggle';
    btn.style.cssText='position:fixed;right:16px;bottom:max(16px,env(safe-area-inset-bottom,0px));z-index:9999;width:48px;height:48px;border-radius:50%;border:1px solid rgba(147,168,194,.4);background:#0B1F38;color:#fff;font-size:22px;line-height:1;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.25)';
    btn.addEventListener('click',function(){
      var next=current()==='dark'?'light':'dark';
      root.setAttribute('data-theme',next);
      try{localStorage.setItem(KEY,next)}catch(e){}
      paint(btn);
    });
    paint(btn);
    document.body.appendChild(btn);
  }
  if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',mount)}else{mount()}
})();
