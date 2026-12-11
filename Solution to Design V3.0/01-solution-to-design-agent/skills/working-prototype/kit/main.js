/* Working-prototype kit · layout, events, start. Desktop: every channel's phone side by side, panels left (and right on wide screens).
   Tablet: one phone with channel tabs, panels below. Phone (under 700 px): full screen, panels behind a bottom bar. */
const chan=Object.fromEntries(CHANNELS.map(c=>[c,true]));
let tab1=CHANNELS[0],ptab=(M.switches&&DECISIONS.length)?'choices':'play',sheetTab=null;
function mode(){const w=window.innerWidth;return w<700?'phone':w<1280?'tablet':'desk'}
const wideDesk=()=>window.innerWidth>=1720;
const phonesOn=()=>CHANNELS.filter(k=>chan[k]);
const multi=()=>mode()==='desk';
const BOXES=['playBox','choicesBox','questionsBox','othersBox','logBox'];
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
  return (showChoices()?t('choices',`Choices <span class="cnt">${DECISIONS.length}</span>`):'')+t('play','Case & stages')+(showQuestions()&&!showChoices()?t('questions','Questions'):'')+(wideDesk()?'':t('others','Simulator')+t('log','Log'))}
function vSheetbar(){const c=CASES[P.fi];
  const ch=k=>`<button class="${tab1===k?'on':''}" data-tab="${k}">${ms(CH_ICON[k])}${CH_SHORT[k]}</button>`;
  const pn=(id,l,ic)=>`<button class="${sheetTab===id?'on':''}" data-sheet="${id}">${ms(ic)}${l}</button>`;
  const p=posOf(P.fi),last=P.si===c.steps.length-1;
  return `<button data-stepby="-1" ${P.si||p>0?'':'disabled'} aria-label="back">${ms('arrow_back')}</button><button data-stepby="1" class="on" ${last&&p===ORDER.length-1?'disabled':''}>${last?'Next case':`Next ${P.si+1}/${c.steps.length}`}</button>`+CHANNELS.map(ch).join('')+
    (showChoices()?pn('choices','Choices','tune'):'')+pn('play','Case','play_arrow')+(showQuestions()&&!showChoices()?pn('questions','Questions','help'):'')+pn('others','Simulator','bolt')+pn('log','Log','receipt_long')+(hasBrief()?`<button data-brief-open="1">${ms('info')}Brief</button>`:'')+`<button data-chart-open="1">${ms('description')}Chart</button><button data-notes-open="1">${ms('description')}Notes</button>`+(FB_ON?`<button class="replyb" data-reply-open="1">${ms('send')}Reply</button>`:'')}
function placePanels(){
  const body=$('sheetBody'),avail=BOXES.filter(id=>(id!=='choicesBox'||showChoices())&&(id!=='questionsBox'||(showQuestions()&&!showChoices())));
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

/* ---------- moving between cases: the list's order; the side tab never changes by itself ---------- */
function caseOrder(){const gids=[...(PAGE.groups||[]).map(g=>g.id),...new Set(CASES.filter(c=>c.kind!=='journey').map(c=>c.group))].filter((g,i,a)=>a.indexOf(g)===i);
  return [...JOURNEYS(),...gids.flatMap(g=>CASES.filter(c=>c.kind!=='journey'&&c.group===g))].map(c=>CASES.indexOf(c))}
const ORDER=caseOrder();const posOf=fi=>ORDER.indexOf(fi);
const OPENG=new Set(['__j']),CLOSEDG=new Set();
const SKEY='wiomProtoSeen:'+(PAGE.title||'')+':'+MODE;let SEEN={};
try{SEEN=JSON.parse(localStorage.getItem(SKEY)||'{}')||{}}catch(e){}
function markSeen(){const c=CASES[P.fi];if(!TESTRUN&&P.si===c.steps.length-1&&!SEEN[c.id]){SEEN[c.id]=1;try{localStorage.setItem(SKEY,JSON.stringify(SEEN))}catch(e){}}}
function flashCase(){const el=$('casebar');if(!el)return;el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash')}
function goCase(d){const p=posOf(P.fi)+d;if(p<0||p>=ORDER.length)return;startCase(ORDER[p],0);flashCase()}
function vCasebar(){const c=CASES[P.fi],p=posOf(P.fi),n=ORDER.length,seen=ORDER.filter(i=>SEEN[CASES[i].id]).length;
  return `<div class="cb-top"><span>${c.kind==='journey'?'Main journey':esc(groupTitle(c.group))} · case ${p+1} of ${n}</span><span class="cb-seen">${ms('check_circle')}${seen} of ${n} seen</span></div><div class="cb-title">${esc(c.title)}</div>`+
    `<div class="cb-row"><button data-casego="-1" ${p>0?'':'disabled'} aria-label="previous case">${ms('arrow_back')}Previous case</button><span class="cb-step">Step ${P.si+1} of ${c.steps.length}</span><button class="pri" data-casego="1" ${p<n-1?'':'disabled'}>Next case${ms('chevron_right')}</button></div>`}

/* ---------- player controls ---------- */
/* phone and tablet show one channel: stay on it while it gets something at this step, else go where the new thing arrived */
function startCase(fi,si=0){stopReplay();playTo(fi,si);markSeen();
  if(!multi()){const s=CASES[fi].steps[P.si];const has=k=>k==='app'?!!s.app:!!(S.cnt&&S.cnt[k]);if(!has(tab1)){const f=CHANNELS.find(has);if(f)tab1=f}}render()}
function stepBy(d){const c=CASES[P.fi],n=P.si+d;
  if(n>=c.steps.length){goCase(1);return}
  if(n<0){goCase(-1);return}
  startCase(P.fi,n)}
function stopReplay(){if(P.replay){clearInterval(P.replay);P.replay=null}}
function replay(){stopReplay();playTo(P.fi,0);P.replay=setInterval(()=>{const c=CASES[P.fi];if(P.si>=c.steps.length-1){stopReplay();render();return}playTo(P.fi,P.si+1);render()},1800);render()}

/* ---------- render ---------- */
function render(){
  const ae=document.activeElement,keep=ae&&ae.id;
  CHANNELS.forEach(k=>{$('L-'+k).innerHTML=VIEW[k]()});
  $('chanbar').innerHTML=vChanbar();$('tabs1').innerHTML=vTabs();$('tabs1').hidden=!$('tabs1').innerHTML;$('ptabs').innerHTML=vPtabs();
  $('casebar').innerHTML=vCasebar();if(keep!=='pickSearch'){$('playBox').innerHTML=vCases();afterCases()}
  $('choicesBox').innerHTML=showChoices()?vChoices()+(showQuestions()?'<h2 class="qhead">Open questions</h2>'+vQuestions():''):'';$('questionsBox').innerHTML=showQuestions()?'<h2>Open questions</h2>'+vQuestions():'';
  $('othersBox').innerHTML=vOthers();$('logBox').innerHTML=vLog();
  $('nextbar').innerHTML=vStepbar();$('sheetbar').innerHTML=vSheetbar();
  if(M.qa){$('btnQA').classList.toggle('on',QA);$('btnQA').textContent=QA?'Test mode: on':'Test mode'}
  placeLayers();placePanels();$('leftPanel').appendChild($('fbStrip'));fit();
  for(const id of ['chatScroll','waScroll','smsScroll']){const el=$(id);if(!el)continue;const nw=el.querySelector('.isnew');el.scrollTop=nw?Math.max(0,nw.offsetTop-40):el.scrollHeight}
  refreshFb();$('fbStrip').hidden=!FB_ON;
  if(keep&&(['qaNote','qaTested','fbNote'].includes(keep)||keep.startsWith('fbIdea-'))){const el=$(keep);if(el){el.focus();const v=el.value;try{el.setSelectionRange(v.length,v.length)}catch(e){}}}
}
let REALIMG=null;
function realImgs(){if(!REALIMG){try{REALIMG=JSON.parse($('realData').textContent)}catch(e){REALIMG={}}}return REALIMG}
function openReal(){
  const s=CASES[P.fi].steps[P.si],RI=realImgs();
  $('realBody').innerHTML=(s.shots||[]).map(id=>`<figure><img alt="${esc(s.title)}" src="${RI[id]||''}"><figcaption><b>${esc(s.title)}</b><br><small>Recorded on APK ${esc((BUILD.shotApk||{})[id]||BUILD.apk||'')}.</small></figcaption></figure>`).join('')||'<p>No recorded screen for this step.</p>';
  $('real').hidden=false;
}
function openNotes(){buildNotes();$('notes').hidden=false;document.body.classList.add('noscroll')}
function openBrief(){openNotes();const e=$('n-brief');if(e)e.scrollIntoView()}
function closeNotes(){$('notes').hidden=true;document.body.classList.remove('noscroll')}
function toastUi(t){let el=document.querySelector('.toast-ui');if(!el){el=document.createElement('div');el.className='toast-ui';document.body.appendChild(el)}el.textContent=t;el.hidden=false;clearTimeout(el._t);el._t=setTimeout(()=>{el.hidden=true},2200)}

/* ---------- events ---------- */
function onClick(ev){
  const el=ev.target.closest('[data-act],[data-tap],[data-tab],[data-sheet],[data-chan-tog],[data-ptab],[data-notes-open],[data-notes-go],[data-notes-dec],[data-pick],[data-step],[data-stepby],[data-replay],[data-real],[data-qa],[data-chart-open],[data-chart-tab],[data-fcgo],[data-go],[data-choose],[data-fbpick],[data-fbnew],[data-fb],[data-reply-open],[data-fbgo],[data-fbgo-choice],[data-fbdel],[data-casego],[data-chart-today],[data-brief-open],[data-briefgo],[data-jump]');if(!el)return;
  const d=el.dataset;
  if(d.jump){const [fi,si]=d.jump.split('|').map(Number);if(fi===P.fi){playTo(fi,si);markSeen();render()}else{startCase(fi,si);flashCase()}return}
  if(FB_ON&&fbClick(d))return;
  if(d.fcgo){const [id,si]=d.fcgo.split('|');const fi=caseById(id);if(fi>=0){closeChart();startCase(fi,+si)}return}
  if(d.chartTab){chartTab=d.chartTab;renderChart();return}
  if(d.chartToday){ev.preventDefault();closeNotes();chartTab='today';openChart();return}
  if(d.briefOpen){openBrief();return}
  if(d.briefgo){ev.preventDefault();const fi=caseById(d.briefgo);closeNotes();if(fi>=0)startCase(fi,0);return}
  if(d.chartOpen){openChart();return}
  if(d.notesGo){ev.preventDefault();const t=$(d.notesGo);if(t)t.scrollIntoView({block:'start'});return}
  if(d.notesDec){ev.preventDefault();const t=document.querySelectorAll('#ndoc .dec')[+d.notesDec];if(t)t.scrollIntoView({block:'start'});return}
  if(d.notesOpen){openNotes();return}
  if(d.choose){const [n,k]=d.choose.split('|');switchTo(+n,k,false);return}
  if(d.go){const [fi,si]=d.go.split('|').map(Number);startCase(fi,si);return}
  if(d.pick){if(mode()==='phone')sheetTab=null;startCase(+d.pick,0);flashCase();return}
  if(d.casego){goCase(+d.casego);return}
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
  if(FB_ON&&fbInput(t))return;
  if(t.id==='pickSearch'){pickQ=t.value;$('playBox').innerHTML=vCases();const s=$('pickSearch');s.focus();s.setSelectionRange(s.value.length,s.value.length)}
  if(t.id==='qaNote'){const k=CASES[P.fi].id+'#'+P.si;const r=Q.r[k]||{};r.n=t.value;Q.r[k]=r;qsave()}
  if(t.id==='qaTested'){Q.tested=t.value;qsave()}
}
function onKey(ev){
  if(ev.key==='Escape'){if(!$('reply').hidden)closeReply();if(!$('notes').hidden)closeNotes();if(!$('real').hidden)$('real').hidden=true;if(!$('chart').hidden)closeChart();return}
  const g=ev.target.closest&&ev.target.closest('[data-fcgo]');if(g&&(ev.key==='Enter'||ev.key===' ')){ev.preventDefault();g.dispatchEvent(new MouseEvent('click',{bubbles:true}));return}
  if(ev.target.matches&&ev.target.matches('input,textarea'))return;
  if(ev.key==='ArrowRight')stepBy(1);if(ev.key==='ArrowLeft')stepBy(-1);
}

/* ---------- start ---------- */
/* links from the review canvas: #case-<id>-step-<n>, #brief, #reply, #ptab-choices (letters, digits and dashes pass the
   claude.ai viewer; '=' and '&' may not, 2026-12-10). The older ?k=v&.. form still works. */
function hashQ(h){h=decodeURIComponent((h||'').replace(/^#/,''));if(!h)return'';if(h.includes('='))return h;
  let m=h.match(/^case-(.+?)(?:-step-(\d+))?$/);if(m)return 'case='+encodeURIComponent(m[1])+(m[2]?'&step='+m[2]:'');
  m=h.match(/^(ptab|chart|tab)-(.+)$/);if(m)return m[1]+'='+encodeURIComponent(m[2]);
  return /^(brief|reply|notes|real)$/.test(h)?h+'=1':''}
const params=new URLSearchParams(location.search+'&'+hashQ(location.hash));
/* the viewer may hand the link over after the page starts: follow it then too */
let lastHash=location.hash;
function followHash(){if(location.hash===lastHash)return;lastHash=location.hash;const q=new URLSearchParams(hashQ(location.hash));
  if(q.get('case')){const i=caseById(q.get('case'));if(i>=0){if(!$('notes').hidden)closeNotes();startCase(i,Math.max(0,+(q.get('step')||1)-1))}}
  if(q.get('ptab')){ptab=q.get('ptab');render()}if(q.get('brief'))openBrief();if(FB_ON&&q.get('reply'))openReply()}
const TESTRUN=params.has('selftest');
function init(){
  document.title=PAGE.title;$('modeTag').textContent=M.tag+(BUILD.apk&&M.real?' · APK '+BUILD.apk:'');
  if(!M.qa)$('btnQA').hidden=true;
  if(!FB_ON)$('btnReply').hidden=true;$('btnReplyClose').onclick=closeReply;
  buildDevices();
  for(const k of CHANNELS)if(params.get('ph'+k)==='0')chan[k]=false;
  if(M.qa&&params.has('qa'))QA=params.get('qa')!=='0';
  let fi=0;if(params.get('case')){const i=caseById(params.get('case'));if(i>=0)fi=i}
  if(params.get('ptab'))ptab=params.get('ptab')==='pick'?'play':params.get('ptab');if(params.get('sheet'))sheetTab=params.get('sheet');if(params.get('tab'))tab1=params.get('tab');
  document.addEventListener('toggle',ev=>{const g=ev.target.dataset&&ev.target.dataset.g;if(g){if(ev.target.open){OPENG.add(g);CLOSEDG.delete(g)}else{OPENG.delete(g);CLOSEDG.add(g)}}},true);
  document.addEventListener('click',onClick);document.addEventListener('input',onInput);document.addEventListener('keydown',onKey);
  window.addEventListener('resize',()=>render());
  $('btnRestart').onclick=()=>startCase(P.fi,0);
  $('btnNotes').onclick=openNotes;$('btnNotesClose').onclick=closeNotes;
  $('btnChart').onclick=openChart;$('btnChartClose').onclick=closeChart;
  $('btnRealClose').onclick=()=>{$('real').hidden=true};
  $('btnQA').onclick=()=>{QA=!QA;qsave();ptab='play';if(mode()==='phone')sheetTab='play';render()};
  playTo(fi,+(params.get('step')||1)-1);markSeen();render();
  if(params.get('notes'))openNotes();
  if(params.get('brief'))openBrief();
  /* the review canvas: every screen at once (procedure owner, 2026-12-10: the canvas is the shared link, the prototype plays it) */
  if(PAGE.canvas_url){const a=$('btnCanvas');a.href=PAGE.canvas_url;a.hidden=false;if(MODE==='final')a.textContent='Design canvas ↗'}
  /* the hand-over's third page: the built app, every screen (2026-12-11, STA-128: each of the three pages links the other two) */
  if(PAGE.built_app_url){const a=$('btnBuilt');a.href=PAGE.built_app_url;a.hidden=false}
  /* Review 1: a designer sees the brief first, once per browser (procedure owner, 2026-12-10) */
  if(hasBrief()){$('btnBrief').hidden=false;
    try{const k='wiomBriefSeen:'+(PAGE.title||'');if(MODE==='review1'&&![...params.keys()].length&&!localStorage.getItem(k)){localStorage.setItem(k,'1');openBrief()}}catch(e){}}
  if(params.get('chart')){chartTab=params.get('chart');openChart()}
  if(params.get('real'))openReal();
  if(FB_ON&&params.get('reply'))openReply();
  window.addEventListener('hashchange',followHash);for(const t of [300,1000,2500])setTimeout(followHash,t);
  if(TESTRUN)document.fonts.load("24px 'Material Symbols Rounded'").then(()=>document.fonts.ready).then(()=>setTimeout(runSelfTest,50));
}
document.addEventListener('DOMContentLoaded',init);
