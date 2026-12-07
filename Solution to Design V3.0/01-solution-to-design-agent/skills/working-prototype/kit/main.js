/* Working-prototype kit · layout, events, start. Desktop: every channel's phone side by side, panels left (and right on wide screens).
   Tablet: one phone with channel tabs, panels below. Phone (under 700 px): full screen, panels behind a bottom bar. */
const chan=Object.fromEntries(CHANNELS.map(c=>[c,true]));
let tab1=CHANNELS[0],ptab=(M.switches&&DECISIONS.length)?'choices':'play',sheetTab=null;
function mode(){const w=window.innerWidth;return w<700?'phone':w<1280?'tablet':'desk'}
const wideDesk=()=>window.innerWidth>=1720;
const phonesOn=()=>CHANNELS.filter(k=>chan[k]);
const multi=()=>mode()==='desk';
const BOXES=['playBox','pickBox','choicesBox','questionsBox','othersBox','logBox'];
const showChoices=()=>M.switches&&DECISIONS.length>0;
const showQuestions=()=>M.questions&&(PAGE.questions||[]).length>0;

function buildDevices(){
  $('devices').innerHTML=CHANNELS.map((c,i)=>`<div class="devcol" id="col${i}"><div class="devhead" id="head${i}"></div><div class="devwrap" id="wrap${i}"><div class="device" id="dev${i}"><div class="cam"></div><div class="scr" id="scr${i}"></div></div></div></div>`).join('');
  $('layers').innerHTML=CHANNELS.map(c=>`<div class="${{app:'app',wa:'wa',push:'lock',sms:'smsapp'}[c]}" id="L-${c}"></div>`).join('');
}
function counts(){return {app:S.chat.filter(m=>!m.user).length,wa:S.wa.filter(m=>!m.user).length,push:S.push.length,sms:S.sms.length}}
function vChanbar(){if(!multi())return '';const c=counts();
  return `<span class="cb-l">Phones</span>`+CHANNELS.map(k=>`<button class="chtog ${chan[k]?'on':''}" data-chan-tog="${k}" aria-pressed="${chan[k]}">${ms(chan[k]?'toggle_on':'toggle_off','fill')}${CH_LABEL[k]}${k!=='app'&&c[k]?`<span class="cnt">${c[k]}</span>`:''}</button>`).join('')+(CHANNELS.length>1?`<span class="cb-r">Switch a phone off to make the others bigger</span>`:'')}
function vTabs(){if(mode()!=='tablet'||CHANNELS.length<2)return '';const c=counts();return CHANNELS.map(k=>`<button class="${tab1===k?'on':''}" data-tab="${k}">${ms(CH_ICON[k])}${CH_SHORT[k]}${k!=='app'&&c[k]?`<span class="cnt">${c[k]}</span>`:''}</button>`).join('')}
function placeLayers(){
  const want=multi()?phonesOn():[tab1];
  CHANNELS.forEach(k=>{const el=$('L-'+k),i=want.indexOf(k),t=i>=0?$('scr'+i):$('layers');if(el.parentNode!==t)t.appendChild(el)});
  CHANNELS.forEach((c,i)=>{$('col'+i).hidden=i>=want.length;$('head'+i).innerHTML=multi()&&want[i]?`${ms(CH_ICON[want[i]])}<b>${CH_LABEL[want[i]]}</b>${CHANNELS.length>1?`<button class="xoff" data-chan-tog="${want[i]}" title="Switch this phone off">${ms('close')}</button>`:''}`:''});
  $('devices').dataset.n=want.length;
}
function fit(){
  const ids=CHANNELS.map((c,i)=>i);
  if(mode()==='phone'){ids.forEach(i=>{$('dev'+i).style.transform='';$('wrap'+i).style.height='';$('wrap'+i).style.width=''});return}
  const n=multi()?Math.max(1,phonesOn().length):1;let s;
  if(multi()){const lw=$('leftPanel').offsetWidth||330,rw=wideDesk()?($('rightPanel').offsetWidth||330):0;
    const aw=window.innerWidth-lw-rw-28-(n-1)*14,ah=window.innerHeight-48-(38+28+92+16);s=Math.min(1,ah/808,aw/n/384)}
  else s=Math.min(1,(window.innerWidth-24)/384,(window.innerHeight-48-60)/808);
  s=Math.max(.4,s);ids.forEach(i=>{$('dev'+i).style.transform=s<1?`scale(${s})`:'';$('wrap'+i).style.height=(808*s)+'px';$('wrap'+i).style.width=(384*s)+'px'});
}
function vPtabs(){const t=(id,l)=>`<button class="${ptab===id?'on':''}" data-ptab="${id}">${l}</button>`;
  return (showChoices()?t('choices',`Choices <span class="cnt">${DECISIONS.length}</span>`):'')+t('play','Now playing')+t('pick','All situations')+(showQuestions()?t('questions','Questions'):'')+(wideDesk()?'':t('others','Play the others')+t('log','Log'))}
function vSheetbar(){const c=CASES[P.fi];
  const ch=k=>`<button class="${tab1===k?'on':''}" data-tab="${k}">${ms(CH_ICON[k])}${CH_SHORT[k]}</button>`;
  const pn=(id,l,ic)=>`<button class="${sheetTab===id?'on':''}" data-sheet="${id}">${ms(ic)}${l}</button>`;
  return `<button data-stepby="-1" ${P.si?'':'disabled'} aria-label="previous step">${ms('arrow_back')}</button><button data-stepby="1" class="on" ${P.si<c.steps.length-1?'':'disabled'}>Next ${P.si+1}/${c.steps.length}</button>`+CHANNELS.map(ch).join('')+
    (showChoices()?pn('choices','Choices','tune'):'')+pn('play','Step','play_arrow')+pn('pick','Situations','search')+(showQuestions()?pn('questions','Questions','help'):'')+pn('others','Others','bolt')+pn('log','Log','receipt_long')+`<button data-chart-open="1">${ms('description')}Chart</button><button data-notes-open="1">${ms('description')}Notes</button>`}
function placePanels(){
  const body=$('sheetBody'),avail=BOXES.filter(id=>(id!=='choicesBox'||showChoices())&&(id!=='questionsBox'||showQuestions()));
  BOXES.forEach(id=>{if(!avail.includes(id))$(id).hidden=true});
  if(mode()==='phone'){
    const want=sheetTab?[sheetTab+'Box']:[];$('sheet').classList.toggle('open',!!sheetTab);
    for(const id of avail){const el=$(id);if(want.includes(id))body.appendChild(el);else if(el.parentNode===body)$('leftPanel').appendChild(el);el.hidden=!want.includes(id)}
    return;
  }
  $('sheet').classList.remove('open');for(const id of avail)if($(id).parentNode===body)$('leftPanel').appendChild($(id));
  if(mode()==='tablet'){$('ptabs').hidden=true;$('rightPanel').hidden=false;avail.forEach(id=>{$(['othersBox','logBox','questionsBox'].includes(id)?'rightPanel':'leftPanel').appendChild($(id));$(id).hidden=false});return}
  $('ptabs').hidden=false;
  if(wideDesk()){$('rightPanel').hidden=false;if(ptab==='others'||ptab==='log')ptab='play';
    avail.forEach(id=>{const right=id==='othersBox'||id==='logBox';$(right?'rightPanel':'leftPanel').appendChild($(id));$(id).hidden=right?false:id!==ptab+'Box'})}
  else{$('rightPanel').hidden=true;avail.forEach(id=>{$('leftPanel').appendChild($(id));$(id).hidden=id!==ptab+'Box'})}
}

/* ---------- player controls ---------- */
function startCase(fi,si=0){stopReplay();playTo(fi,si);if(!multi()){const s=CASES[fi].steps[P.si];const f=CHANNELS.find(k=>k==='app'?s.app:s[k]&&pick(s[k]).length);if(f)tab1=f}render()}
function stepBy(d){const c=CASES[P.fi],n=P.si+d;if(n<0||n>=c.steps.length)return;startCase(P.fi,n)}
function stopReplay(){if(P.replay){clearInterval(P.replay);P.replay=null}}
function replay(){stopReplay();playTo(P.fi,0);P.replay=setInterval(()=>{const c=CASES[P.fi];if(P.si>=c.steps.length-1){stopReplay();render();return}playTo(P.fi,P.si+1);render()},1800);render()}

/* ---------- render ---------- */
function render(){
  const ae=document.activeElement,keep=ae&&ae.id;
  CHANNELS.forEach(k=>{$('L-'+k).innerHTML=VIEW[k]()});
  $('chanbar').innerHTML=vChanbar();$('tabs1').innerHTML=vTabs();$('tabs1').hidden=!$('tabs1').innerHTML;$('ptabs').innerHTML=vPtabs();
  $('playBox').innerHTML=vPlay();if(keep!=='pickSearch')$('pickBox').innerHTML=vPicker();
  $('choicesBox').innerHTML=showChoices()?vChoices():'';$('questionsBox').innerHTML=showQuestions()?'<h2>Open questions</h2>'+vQuestions():'';
  $('othersBox').innerHTML=vOthers();$('logBox').innerHTML=vLog();
  $('nextbar').innerHTML=vStepbar();$('sheetbar').innerHTML=vSheetbar();
  if(M.qa){$('btnQA').classList.toggle('on',QA);$('btnQA').textContent=QA?'Test mode: on':'Test mode'}
  placeLayers();placePanels();fit();
  for(const id of ['chatScroll','waScroll','smsScroll']){const el=$(id);if(!el)continue;const nw=el.querySelector('.isnew');el.scrollTop=nw?Math.max(0,nw.offsetTop-40):el.scrollHeight}
  if(keep&&['qaNote','qaTested'].includes(keep)){const el=$(keep);if(el){el.focus();const v=el.value;try{el.setSelectionRange(v.length,v.length)}catch(e){}}}
}
let REALIMG=null;
function realImgs(){if(!REALIMG){try{REALIMG=JSON.parse($('realData').textContent)}catch(e){REALIMG={}}}return REALIMG}
function openReal(){
  const s=CASES[P.fi].steps[P.si],RI=realImgs();
  $('realBody').innerHTML=(s.shots||[]).map(id=>`<figure><img alt="${esc(s.title)}" src="${RI[id]||''}"><figcaption><b>${esc(s.title)}</b><br><small>Recorded on APK ${esc((BUILD.shotApk||{})[id]||BUILD.apk||'')}.</small></figcaption></figure>`).join('')||'<p>No recorded screen for this step.</p>';
  $('real').hidden=false;
}
function openNotes(){buildNotes();$('notes').hidden=false;document.body.classList.add('noscroll')}
function closeNotes(){$('notes').hidden=true;document.body.classList.remove('noscroll')}
function toastUi(t){let el=document.querySelector('.toast-ui');if(!el){el=document.createElement('div');el.className='toast-ui';document.body.appendChild(el)}el.textContent=t;el.hidden=false;clearTimeout(el._t);el._t=setTimeout(()=>{el.hidden=true},2200)}

/* ---------- events ---------- */
function onClick(ev){
  const el=ev.target.closest('[data-act],[data-tap],[data-tab],[data-sheet],[data-chan-tog],[data-ptab],[data-notes-open],[data-notes-go],[data-notes-dec],[data-pick],[data-step],[data-stepby],[data-replay],[data-real],[data-qa],[data-chart-open],[data-chart-tab],[data-fcgo],[data-go],[data-choose]');if(!el)return;
  const d=el.dataset;
  if(d.fcgo){const [id,si]=d.fcgo.split('|');const fi=caseById(id);if(fi>=0){closeChart();startCase(fi,+si)}return}
  if(d.chartTab){chartTab=d.chartTab;renderChart();return}
  if(d.chartOpen){openChart();return}
  if(d.notesGo){ev.preventDefault();const t=$(d.notesGo);if(t)t.scrollIntoView({block:'start'});return}
  if(d.notesDec){ev.preventDefault();const t=document.querySelectorAll('#ndoc .dec')[+d.notesDec];if(t)t.scrollIntoView({block:'start'});return}
  if(d.notesOpen){openNotes();return}
  if(d.choose){const [n,k]=d.choose.split('|');const dd=DECISIONS[+n];CH[dd.id]=k;const was=P.si;playTo(P.fi,was);S.log.unshift({title:`Choice ${+n+1} set to ${L(k)}: the phones are redrawn`,cnt:{},t:clock(S.n)});render();return}
  if(d.go){const [fi,si]=d.go.split('|').map(Number);startCase(fi,si);return}
  if(d.pick){ptab='play';startCase(+d.pick,0);if(mode()==='phone'){sheetTab=null;render()}return}
  if(d.step){startCase(P.fi,+d.step);return}
  if(d.stepby){stepBy(+d.stepby);return}
  if(d.replay){if(P.replay){stopReplay();render()}else replay();return}
  if(d.real){openReal();return}
  if(d.qa){const k=CASES[P.fi].id+'#'+P.si;
    if(d.qa==='pass'||d.qa==='fail'){const r=Q.r[k]||{};r.s=r.s===d.qa?null:d.qa;Q.r[k]=r;qsave();render();return}
    if(d.qa==='report'){copyReport();return}
    if(d.qa==='clear'){if(TESTRUN||confirm('Clear every Pass, Fail and Note?')){Q.r={};qsave();render()}return}}
  if(d.chanTog){const k=d.chanTog;if(chan[k]&&phonesOn().length===1){toastUi('At least one phone stays on');return}chan[k]=!chan[k];render();return}
  if(d.ptab){ptab=d.ptab;render();return}
  if(d.tab){tab1=d.tab;render();return}
  if(d.sheet){sheetTab=sheetTab===d.sheet?null:d.sheet;render();return}
  if(d.tap!==undefined){const nx=CASES[P.fi].steps[P.si+1];if(nx&&nx.by&&nx.by.tap!=null&&(nx.by.tap===d.tap||R(nx.by.tap)===R(d.tap))){stepBy(1)}else toastUi('Shown here; where it leads is played in another journey or situation');return}
  if(d.act==='push'){if(!multi()&&chan.app){tab1='app';render()}else toastUi('The notification opens the Wiom app');return}
  if(d.act==='na'){toastUi('Today\'s app: not part of this page');return}
}
function onInput(ev){const t=ev.target;
  if(t.id==='pickSearch'){pickQ=t.value;$('pickBox').innerHTML=vPicker();const s=$('pickSearch');s.focus();s.setSelectionRange(s.value.length,s.value.length)}
  if(t.id==='qaNote'){const k=CASES[P.fi].id+'#'+P.si;const r=Q.r[k]||{};r.n=t.value;Q.r[k]=r;qsave()}
  if(t.id==='qaTested'){Q.tested=t.value;qsave()}
}
function onKey(ev){
  if(ev.key==='Escape'){if(!$('notes').hidden)closeNotes();if(!$('real').hidden)$('real').hidden=true;if(!$('chart').hidden)closeChart();return}
  const g=ev.target.closest&&ev.target.closest('[data-fcgo]');if(g&&(ev.key==='Enter'||ev.key===' ')){ev.preventDefault();g.dispatchEvent(new MouseEvent('click',{bubbles:true}));return}
  if(ev.target.matches&&ev.target.matches('input,textarea'))return;
  if(ev.key==='ArrowRight')stepBy(1);if(ev.key==='ArrowLeft')stepBy(-1);
}

/* ---------- start ---------- */
const params=new URLSearchParams(location.search);
const TESTRUN=params.has('selftest');
function init(){
  document.title=PAGE.title;$('modeTag').textContent=M.tag+(BUILD.apk&&M.real?' · APK '+BUILD.apk:'');
  if(!M.qa)$('btnQA').hidden=true;
  buildDevices();
  for(const k of CHANNELS)if(params.get('ph'+k)==='0')chan[k]=false;
  if(M.qa&&params.has('qa'))QA=params.get('qa')!=='0';
  let fi=0;if(params.get('case')){const i=caseById(params.get('case'));if(i>=0)fi=i}
  if(params.get('ptab'))ptab=params.get('ptab');if(params.get('sheet'))sheetTab=params.get('sheet');if(params.get('tab'))tab1=params.get('tab');
  document.addEventListener('click',onClick);document.addEventListener('input',onInput);document.addEventListener('keydown',onKey);
  window.addEventListener('resize',()=>render());
  $('btnRestart').onclick=()=>startCase(P.fi,0);
  $('btnNotes').onclick=openNotes;$('btnNotesClose').onclick=closeNotes;
  $('btnChart').onclick=openChart;$('btnChartClose').onclick=closeChart;
  $('btnRealClose').onclick=()=>{$('real').hidden=true};
  $('btnQA').onclick=()=>{QA=!QA;qsave();ptab='play';if(mode()==='phone')sheetTab='play';render()};
  playTo(fi,+(params.get('step')||1)-1);render();
  if(params.get('notes'))openNotes();
  if(params.get('chart')){chartTab=params.get('chart');openChart()}
  if(params.get('real'))openReal();
  if(TESTRUN)document.fonts.load("24px 'Material Symbols Rounded'").then(()=>document.fonts.ready).then(()=>setTimeout(runSelfTest,50));
}
document.addEventListener('DOMContentLoaded',init);
