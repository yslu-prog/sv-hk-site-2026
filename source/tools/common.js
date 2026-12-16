(function(){
  function top(el){var h=document.querySelector('.sv-header');var o=h?Math.max(0,h.getBoundingClientRect().bottom):0;window.scrollTo({top:el.getBoundingClientRect().top+pageYOffset-o-16,behavior:'smooth'})}
  document.addEventListener('DOMContentLoaded',init);if(document.readyState!=='loading')init();var done=0;
  function init(){if(done)return;done=1;
    var b=document.querySelector('.sv3-burger'),m=document.querySelector('.sv3-mobile');
    if(b&&m)b.addEventListener('click',function(){m.classList.toggle('sv3-open');b.classList.toggle('sv3-on')});
    document.querySelectorAll('form[data-demo]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();e.stopImmediatePropagation();alert('這是預覽版，表單尚未啟用。請電郵 service@securevectors.com。')},true)});
    var bs=document.querySelectorAll('button[data-topic]'),cs=document.querySelectorAll('.sv-news-card'),q=document.querySelector('main input[type=search],main input[type=text]'),t='';
    function run(){var k=(q&&q.value||'').trim().toLowerCase();cs.forEach(function(c){var ok=(!t||c.dataset.topic===t)&&(!k||c.textContent.toLowerCase().indexOf(k)>-1);(c.closest('.w-dyn-item')||c).style.display=ok?'':'none'})}
    if(cs.length&&bs.length){bs.forEach(function(x){x.addEventListener('click',function(){t=x.dataset.topic;bs.forEach(function(y){y.setAttribute('aria-pressed',y===x)});run()})});if(q)q.addEventListener('input',run)}
  }
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="#"]');if(!a||(a.getAttribute('href')||'').charAt(0)!=='#')return;
    var id=decodeURIComponent(a.getAttribute('href').slice(1));if(!id){e.preventDefault();return}
    var el=document.getElementById(id);if(!el&&/^(contact|signup|quote)$/.test(id))el=document.querySelector('.sv-ftf-wrap');if(!el)return;
    e.preventDefault();top(el);if(history.replaceState)history.replaceState(null,'','#'+id)});
})();
