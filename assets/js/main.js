(function(){
var d=document;
var burger=d.querySelector('.burger'),nav=d.getElementById('nav');
if(burger&&nav){burger.addEventListener('click',function(){var o=nav.classList.toggle('open');burger.setAttribute('aria-expanded',o)})}
d.querySelectorAll('.dd>button').forEach(function(b){b.addEventListener('click',function(e){var p=b.parentNode;var o=p.classList.toggle('open');b.setAttribute('aria-expanded',o);e.stopPropagation()})});
d.addEventListener('click',function(e){d.querySelectorAll('.dd.open').forEach(function(x){if(!x.contains(e.target)){x.classList.remove('open');x.firstElementChild.setAttribute('aria-expanded','false')}})});
d.addEventListener('keydown',function(e){if(e.key==='Escape')d.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open')})});
/* slider */
var hero=d.querySelector('.hero');
if(hero){
 var slides=[].slice.call(hero.querySelectorAll('.slide')),dots=d.querySelector('.dots'),i=0,timer=null;
 slides.forEach(function(s,k){var b=d.createElement('button');b.type='button';b.setAttribute('aria-label','Show slide '+(k+1));b.addEventListener('click',function(){go(k,true)});dots.appendChild(b)});
 var db=dots.children;
 function go(n,user){i=(n+slides.length)%slides.length;slides.forEach(function(s,k){s.classList.toggle('on',k===i);s.setAttribute('aria-hidden',k!==i);var l=s.querySelectorAll('a');l.forEach(function(a){a.tabIndex=k===i?0:-1})});for(var k=0;k<db.length;k++)db[k].classList.toggle('on',k===i);if(user)restart()}
 function start(){if(window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;timer=setInterval(function(){go(i+1)},5500)}
 function stop(){clearInterval(timer)}function restart(){stop();start()}
 hero.querySelector('.arr.p').addEventListener('click',function(){go(i-1,true)});
 hero.querySelector('.arr.n').addEventListener('click',function(){go(i+1,true)});
 hero.addEventListener('mouseenter',stop);hero.addEventListener('mouseleave',start);
 var x0=null;hero.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
 hero.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>45)go(i+(dx<0?1:-1),true);x0=null});
 go(0);start();
}
/* contact form -> WhatsApp / email (no server needed) */
var f=d.getElementById('enq');
if(f){
 var q=new URLSearchParams(location.search).get('product');
 var sel=f.querySelector('select[name=product]');
 if(q&&sel){for(var o=0;o<sel.options.length;o++){if(sel.options[o].value===q){sel.selectedIndex=o;break}}}
 function msg(){
  var v=function(n){var e=f.elements[n];return e&&e.value?e.value.trim():''};
  var pt=sel&&sel.selectedIndex>0?sel.options[sel.selectedIndex].text:'';
  var L=['Hello Mayur Products,','I would like a quote / more information.',''];
  if(pt)L.push('Product: '+pt);
  if(v('qty'))L.push('Quantity / requirement: '+v('qty'));
  if(v('message'))L.push('Details: '+v('message'));
  L.push('','Name: '+v('name'));
  if(v('company'))L.push('Company: '+v('company'));
  if(v('country'))L.push('Country / city: '+v('country'));
  if(v('phone'))L.push('Phone / WhatsApp: '+v('phone'));
  if(v('email'))L.push('Email: '+v('email'));
  return L.join('\n');
 }
 f.querySelectorAll('[data-send]').forEach(function(b){b.addEventListener('click',function(){
  if(!f.reportValidity())return;
  var m=msg();
  if(b.dataset.send==='wa'){window.open('https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(m),'_blank','noopener')}
  else{location.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent('Enquiry from mayurbrass.com')+'&body='+encodeURIComponent(m)}
  if(window.gtag)gtag('event','generate_lead',{method:b.dataset.send});
 })});
 f.addEventListener('submit',function(e){e.preventDefault()});
}
/* track contact clicks */
d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="tel:"],a[href^="https://wa.me"],a[href^="mailto:"]');if(a&&window.gtag){gtag('event','contact_click',{link_url:a.getAttribute('href')})}});
})();
