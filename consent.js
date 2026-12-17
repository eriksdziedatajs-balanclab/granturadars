/* Sīkdatņu piekrišana + Meta Pixel (ielādē TIKAI pēc piekrišanas) */
(function(){
  var KEY='gr-consent', PIXEL='1315279077344835', st=null;
  try{st=localStorage.getItem(KEY)}catch(e){}
  function loadPixel(){
    if(window.fbq)return;
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init',PIXEL);fbq('track','PageView');
  }
  window.grLead=function(){try{if(st==='all'&&window.fbq)fbq('track','Lead')}catch(e){}};
  function save(v){st=v;try{localStorage.setItem(KEY,v)}catch(e){} if(v==='all')loadPixel(); var b=document.getElementById('gr-cookie'); if(b)b.remove();}
  function show(){
    if(document.getElementById('gr-cookie'))return;
    var d=document.createElement('div');d.id='gr-cookie';d.setAttribute('role','dialog');d.setAttribute('aria-label','Sīkdatņu izvēle');
    d.style.cssText='position:fixed;left:12px;right:12px;bottom:12px;z-index:10000;max-width:720px;margin:0 auto;background:#0B1F38;color:#EAF1F8;border-radius:14px;padding:16px;box-shadow:0 8px 30px rgba(0,0,0,.35);font:15px/1.5 Inter,system-ui,sans-serif';
    d.innerHTML='<p style="margin:0 0 12px">Mēs izmantojam Meta Pixel, lai saprastu, vai mūsu reklāmas palīdz cilvēkiem atrast valsts atbalstu. Tas ieslēdzas tikai ar tavu piekrišanu. <a href="/privatuma-politika.html#sikdatnes" style="color:#5FD39B">Vairāk</a></p>'+
      '<div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" data-v="all" style="min-height:44px;padding:0 16px;border-radius:10px;border:0;background:#1D7A50;color:#fff;font-weight:600;cursor:pointer">Piekrītu</button>'+
      '<button type="button" data-v="necessary" style="min-height:44px;padding:0 16px;border-radius:10px;border:1px solid #5A6F8A;background:transparent;color:#EAF1F8;cursor:pointer">Tikai nepieciešamās</button></div>';
    d.addEventListener('click',function(e){var v=e.target.getAttribute&&e.target.getAttribute('data-v');if(v)save(v)});
    document.body.appendChild(d);
  }
  window.grCookieSettings=function(){try{localStorage.removeItem(KEY)}catch(e){} st=null; show();};
  if(st==='all')loadPixel();
  if(st!=='all'&&st!=='necessary'){ if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',show); else show(); }
})();
