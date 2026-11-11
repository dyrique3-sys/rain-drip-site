/* Rain Drip LLC — site interactions */
(function(){
  "use strict";

  /* ---- Mobile nav ---- */
  var toggle = document.querySelector('.nav-toggle');
  var links  = document.querySelector('.nav-links');
  if(toggle && links){
    toggle.addEventListener('click', function(){
      toggle.classList.toggle('open');
      links.classList.toggle('open');
    });
    links.querySelectorAll('a').forEach(function(a){
      a.addEventListener('click', function(){ toggle.classList.remove('open'); links.classList.remove('open'); });
    });
  }

  /* ---- Launch countdown → May 1, 2027 (00:00 ET) ---- */
  var LAUNCH = new Date('2027-05-01T00:00:00-04:00').getTime();
  var cds = document.querySelectorAll('[data-countdown]');
  function tick(){
    var now = new Date().getTime();
    var diff = Math.max(0, LAUNCH - now);
    var d = Math.floor(diff/86400000);
    var h = Math.floor(diff%86400000/3600000);
    var m = Math.floor(diff%3600000/60000);
    var s = Math.floor(diff%60000/1000);
    cds.forEach(function(cd){
      var set = function(k,v){ var el = cd.querySelector('[data-'+k+']'); if(el) el.textContent = String(v).padStart(2,'0'); };
      set('d', d); set('h', h); set('m', m); set('s', s);
    });
  }
  if(cds.length){ tick(); setInterval(tick, 1000); }

  /* ---- Forms: waitlist / contact / preorder ----
     No backend wired yet (pre-launch). On submit we show a success state and
     stash the lead in localStorage so nothing is lost. Swap the TODO block for
     a real endpoint (Klaviyo list subscribe / Square / Formspree) at launch. */
  document.querySelectorAll('form[data-capture]').forEach(function(form){
    form.addEventListener('submit', function(e){
      e.preventDefault();
      var data = {};
      new FormData(form).forEach(function(v,k){ data[k]=v; });
      data._type = form.getAttribute('data-capture');
      data._ts = new Date().toISOString();
      try{
        var key='raindrip.leads';
        var arr=JSON.parse(localStorage.getItem(key)||'[]');
        arr.push(data); localStorage.setItem(key, JSON.stringify(arr));
      }catch(err){}

      /* TODO @launch — send `data` to the real list/endpoint, e.g.:
         fetch('https://a.klaviyo.com/client/subscriptions/?company_id=XXXXXX', {...})
      */

      var ok = form.querySelector('.form-ok');
      if(ok){ ok.style.display='block'; }
      form.querySelectorAll('input,textarea,select,button').forEach(function(el){
        if(el.type!=='button'){ el.disabled = true; }
      });
      var btn = form.querySelector('button[type=submit]');
      if(btn){ btn.textContent = "You're on the list ✓"; }
    });
  });

  /* ---- Scroll reveal (fails OPEN — content never stays hidden) ---- */
  var revealEls = document.querySelectorAll('[data-reveal]');
  function showAll(){ revealEls.forEach(function(el){ el.style.opacity=1; el.style.transform='none'; }); }
  if('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){ if(en.isIntersecting){ en.target.style.opacity=1; en.target.style.transform='none'; io.unobserve(en.target); } });
    }, {threshold:.1, rootMargin:'0px 0px -40px 0px'});
    revealEls.forEach(function(el){
      el.style.opacity=0; el.style.transform='translateY(22px)';
      el.style.transition='opacity .6s ease, transform .6s ease';
      io.observe(el);
    });
    /* safety net: reveal everything after 2.5s no matter what */
    setTimeout(showAll, 2500);
  } else { showAll(); }
})();
