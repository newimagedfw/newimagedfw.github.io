(function(){
var d=document,$=function(s,r){return(r||d).querySelector(s)},$$=function(s,r){return[].slice.call((r||d).querySelectorAll(s))};
d.documentElement.classList.add('js');
var top=$('.top'),mb=$('.menu');
mb.addEventListener('click',function(){var o=top.classList.toggle('open');mb.setAttribute('aria-expanded',o);mb.textContent=o?'Close':'Menu'});
if(d.body.classList.contains('over')){var s=function(){top.classList.toggle('solid',scrollY>40)};addEventListener('scroll',s,{passive:true});s()}
var drop=$('.drop');d.addEventListener('click',function(e){if(drop.open&&!drop.contains(e.target))drop.open=false});d.addEventListener('keydown',function(e){if(e.key==='Escape')drop.open=false});
var hv=$('.hero video'),c=navigator.connection||{};
if(hv&&innerWidth>760&&!matchMedia('(prefers-reduced-motion:reduce)').matches&&!c.saveData)addEventListener('load',function(){setTimeout(function(){hv.src=hv.dataset.src;hv.addEventListener('playing',function(){hv.classList.add('on')},{once:true});var p=hv.play();if(p)p.catch(function(){})},1200)});
$$('.filter button').forEach(function(b){b.addEventListener('click',function(){$$('.filter button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});$$('.mosaic figure').forEach(function(f){f.hidden=!!b.dataset.g&&f.dataset.g!==b.dataset.g})})});

var f=$('#book');if(!f)return;
var fs=$$('fieldset',f),cal=f.dataset.cal,err=$('.err',f),i=0,day='';
if(cal){fs[4].remove();fs.splice(4,1);$('.send',f).textContent='Continue to the calendar'}
var q=new URLSearchParams(location.search),pre=(q.get('p')||location.hash.slice(1)).split(',');
pre.forEach(function(k){var x=k&&/^[\w-]+$/.test(k)&&$('[name=Project][data-k="'+k+'"]',f);if(x)x.checked=true});
if(q.get('n'))$('#b-name').value=q.get('n').slice(0,60);
var days=$('.days',f);if(days){var t=new Date(),n=0;while(n<10){t.setDate(t.getDate()+1);var w=t.getDay(),hol=(t.getMonth()===0&&t.getDate()===1)||(t.getMonth()===11&&t.getDate()===25)||(t.getMonth()===6&&t.getDate()===4);if(w===0||w===6||hol)continue;n++;
var b=d.createElement('button');b.type='button';b.setAttribute('aria-pressed','false');b.dataset.v=t.toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric'});
b.innerHTML='<span><small></small><b></b></span>';$('small',b).textContent=t.toLocaleDateString('en-US',{weekday:'short'});$('b',b).textContent=t.toLocaleDateString('en-US',{month:'short',day:'numeric'});b.setAttribute('aria-label',b.dataset.v);
b.addEventListener('click',function(){day=this.dataset.v;$$('button',days).forEach(function(x){x.setAttribute('aria-pressed',x.dataset.v===day)});err.textContent=''});days.appendChild(b)}}
function show(k,focus){i=k;fs.forEach(function(x,j){x.classList.toggle('on',j===i)});f.classList.toggle('last',i===fs.length-1);$('.back',f).hidden=!i;err.textContent='';var p=$('.prog',f);p.setAttribute('aria-valuemax',fs.length);p.setAttribute('aria-valuenow',i+1);$('i',p).style.width=(i+1)/fs.length*100+'%';if(focus){var l=$('legend',fs[i]);l.tabIndex=-1;l.focus({preventScroll:true});var y=f.getBoundingClientRect().top;if(y<0)scrollBy(0,y-90)}}
function ok(){var x=fs[i],m='';if($('[name=Project]',x)&&!$('[name=Project]:checked',x))m='Pick at least one, or choose "Not sure yet".';
else if($('#b-city',x)&&!$('#b-city').value.trim())m='Add your city or ZIP code.';
else if(x.classList.contains('when')&&(!day||!$('[name="Time window"]:checked',x)))m='Pick a day and a time window.';
else if($('#b-name',x)){if(!$('#b-name').value.trim())m='Add your name.';else if($('#b-tel').value.replace(/\D/g,'').length<10)m='Add a 10-digit phone number so we can confirm.';else if(!$('#b-email').checkValidity())m='Check the email address, or leave it blank.'}
err.textContent=m;return!m}
$('.next',f).addEventListener('click',function(){if(ok())show(i+1,1)});$('.back',f).addEventListener('click',function(){show(i-1,1)});
$$('[type=radio]',f).forEach(function(r){r.addEventListener('click',function(e){var x=fs[i];if(e.detail&&!x.classList.contains('when')&&!$('#b-city',x)&&i<fs.length-1)setTimeout(function(){show(i+1,1)},180)})});
function data(){var o={};new FormData(f).forEach(function(v,k){if(!v)return;o[k]=o[k]?o[k]+', '+v:v});if(day)o['Preferred day']=day;return o}
function sms(o){var t='Hi, this is '+o.Name+'. I would like a design visit.\nProject: '+o.Project+'\nCity: '+o.City+(o.Timeline?'\nTimeline: '+o.Timeline:'')+(o.Budget?'\nBudget: '+o.Budget:'')+(day?'\nTime: '+day+', '+o['Time window']:'')+(o.Notes?'\nNotes: '+o.Notes:'');return'sms:'+f.dataset.tel+(/iP(hone|ad|od)|Mac/.test(navigator.userAgent)?'&':'?')+'body='+encodeURIComponent(t)}
function done(sent,o){var x=$('#done');x.innerHTML='<h2></h2><p></p><div class="acts"></div>';$('h2',x).textContent=sent?'Request sent.':'One more tap.';
$('p',x).textContent=sent?'You asked for '+day+', '+o['Time window']+'. We will call or text '+o.Phone+' to confirm.':'We could not send the form just now. Your answers are ready to go as a text message instead.';
var a=d.createElement('a');a.className='btn'+(sent?' line':'');a.href=sms(o);a.textContent=sent?'Text us your answers too':'Text us my answers';$('.acts',x).appendChild(a);
f.hidden=true;x.hidden=false;x.focus()}
f.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.tagName==='INPUT'&&i<fs.length-1){e.preventDefault();if(ok())show(i+1,1)}});
f.addEventListener('submit',function(e){e.preventDefault();if(i<fs.length-1||!ok())return;var o=data(),b=$('.send',f);b.disabled=true;b.textContent='Sending';
var fin=function(s){if(s&&cal){location.href=cal;return}done(s,o)};
var ac=window.AbortController?new AbortController():0;if(ac)setTimeout(function(){ac.abort()},12000);
fetch(f.dataset.ajax,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(o),signal:ac?ac.signal:undefined}).then(function(r){return r.json()}).then(function(r){fin(String(r.success)==='true')}).catch(function(){fin(false)})});
f.addEventListener('input',function(){err.textContent=''});
show(0);
})();
