/* Working-prototype kit · the reviewer's reply (review1, review2, review3).
   Flip A / B / C and the phones jump to the first screen that option changes.
   Per choice: Pick what is on, or "Something new" in your own words. A note on any step, saved with the choices on.
   One answer (Lock it / Changes first) and one "Copy my reply" that the reviewer pastes in chat with the agent. */
const FB_ON=!!M.feedback;
const FKEY='wiomProtoFB:'+(PAGE.title||'')+':'+MODE;
let FB={picks:{},bysug:{},idea:{},notes:{},general:'',answer:''};
try{if(FB_ON)FB=Object.assign(FB,JSON.parse(localStorage.getItem(FKEY)||'{}'))}catch(e){}
function fsave(){try{localStorage.setItem(FKEY,JSON.stringify(FB))}catch(e){}}
const STAGE=String(M.tag||'Review').split('·')[0].trim();

/* ---------- where an option changes the phones ---------- */
function deepCut(x){if(Array.isArray(x))return x.filter(cond).map(deepCut);if(x&&typeof x==='object'){const o={};for(const k in x)if(k!=='if')o[k]=deepCut(x[k]);return o}return x}
function phoneSig(){return JSON.stringify(deepCut({c:S.chat,s:S.screen,d:S.dialog,t:S.toast,w:S.wa,p:S.push,m:S.sms}))}
function differsAt(id,a,b,fi,si){const keep=CH[id];CH[id]=a;playTo(fi,si);const x=phoneSig();CH[id]=b;playTo(fi,si);const y=phoneSig();CH[id]=keep;return x!==y}
/* the step to show after a switch moves from option a to b: the step on screen if it changed, else the first changed step of this case, else of any case */
function whereChanges(id,a,b){
  const fi0=P.fi,si0=P.si;let hit=null;
  if(differsAt(id,a,b,fi0,si0))hit=[fi0,si0];
  else{const order=[fi0,...CASES.map((c,i)=>i).filter(i=>i!==fi0)];
    outer:for(const fi of order)for(let si=0;si<CASES[fi].steps.length;si++)if(differsAt(id,a,b,fi,si)){hit=[fi,si];break outer}}
  playTo(fi0,si0);return hit;
}
function flashPhones(){const el=$('devices');if(!el)return;el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash')}
function switchTo(n,k,mine){
  const d=DECISIONS[n],was=CH[d.id];CH[d.id]=k;
  if(mine&&FB_ON){FB.picks[d.id]=k;delete FB.bysug[d.id];fsave()}
  if(was===k){playTo(P.fi,P.si);render();if(mine)toastUi(`Picked ${L(k)} for choice ${n+1}`);return}
  const hit=whereChanges(d.id,was,k);
  S.log.unshift({title:`Choice ${n+1} set to ${L(k)}: the phones are redrawn`,cnt:{},t:clock(S.n)});
  if(hit){const same=hit[0]===P.fi&&hit[1]===P.si;if(mode()==='phone')sheetTab=null;startCase(hit[0],hit[1]);flashPhones();if(!same)flashCase();
    toastUi(`Option ${L(k)} is on. ${same?'This screen changed':`Showing where it changes: ${CASES[hit[0]].title}, step ${hit[1]+1}`}`)}
  else{playTo(P.fi,P.si);render();toastUi(d.no_screen?'This choice changes no screen: compare it on the four rows':`Option ${L(k)} is on. No screen changes with it`)}
}

/* ---------- state and counts ---------- */
const stepKey=()=>CASES[P.fi].id+'#'+P.si;
const onNow=()=>DECISIONS.map((d,n)=>`${n+1} ${L(CH[d.id])}`).join(', ');
const noteList=()=>Object.entries(FB.notes).filter(([k,v])=>v&&String(v.t||'').trim());
const pickable=()=>M.switches?DECISIONS:[];
const unpicked=()=>pickable().filter(d=>!FB.picks[d.id]||(FB.picks[d.id]==='new'&&!String(FB.idea[d.id]||'').trim()));
const ideas=()=>pickable().filter(d=>FB.picks[d.id]==='new'&&String(FB.idea[d.id]||'').trim());
const changeCount=()=>noteList().length+ideas().length+(String(FB.general||'').trim()?1:0);
function answerNow(){if(changeCount())return 'change';return FB.answer==='lock'?'lock':FB.answer==='change'?'change':''}
function todoText(){const a=[];const u=unpicked().length;if(u)a.push(`${u} choice${u>1?'s':''} to pick`);if(!answerNow())a.push('your answer');return a}

/* ---------- the choices panel: a pick row under each switch ---------- */
function vPickRow(d,n){
  if(!FB_ON)return '';const p=FB.picks[d.id],cur=CH[d.id];
  const lbl=p&&p!=='new'?(p===cur?`Picked ${L(p)}`:`Picked ${L(p)} (now showing ${L(cur)})`):`Pick ${L(cur)}`;
  return `<div class="mypick"><span class="mpl">Your pick</span><button class="${p&&p!=='new'?'on':''}" data-fbpick="${n}" aria-pressed="${!!p&&p!=='new'}">${ms('check')}${lbl}${FB.bysug[d.id]?' · suggested':''}</button><button class="${p==='new'?'on':''}" data-fbnew="${n}" aria-pressed="${p==='new'}">Something new</button></div>`+
    (p==='new'?`<textarea class="fbta" id="fbIdea-${n}" rows="3" placeholder="Describe what you want instead, in your words. It can mix options, for example: A's screen with B's message.">${esc(FB.idea[d.id]||'')}</textarea>`:'');
}
const choiceState=d=>!FB_ON?'':FB.picks[d.id]&&!(FB.picks[d.id]==='new'&&!String(FB.idea[d.id]||'').trim())?'mine':'need';
const CHOICE_HINT=()=>FB_ON?'Tap A, B or C: the phones jump to the screen that option changes. Compare on the four rows, then press <b>Pick</b>, or <b>Something new</b> to describe your own. The suggested option has a green dot.':'Each switch redraws the phones and jumps to the screen it changes. The suggested option is on and marked with a green dot. Compare the options on the four rows, not on the look.';

/* ---------- the note box under the step ---------- */
function vNoteBox(){
  if(!FB_ON)return '';const r=FB.notes[stepKey()]||{};
  return `<div class="fbbox act ${String(r.t||'').trim()?'done1':''}"><label for="fbNote"><span class="acttag">Your note</span> on this screen (optional)</label><textarea id="fbNote" rows="3" placeholder="What should change on this screen? For example: put the password above the name.">${esc(r.t||'')}</textarea><small>${DECISIONS.length?`Saved with the choices on now (${esc(onNow())}). `:''}It goes into Copy my reply.</small></div>`;
}

/* ---------- the strip and the reply sheet ---------- */
function vStrip(){
  if(!FB_ON)return '';const t=todoText(),n=noteList().length,i=ideas().length;
  const have=[n?`${n} note${n>1?'s':''}`:'',i?`${i} new idea${i>1?'s':''}`:''].filter(Boolean).join(' · ');
  return `<div class="fbs-t">${t.length?`<b>To do:</b> ${esc(t.join(' · '))}`:'<b>Ready to send</b>'}${have?`<span>${esc(have)}</span>`:''}</div><div class="fbs-b"><button class="tbtn" data-reply-open="1">Your reply</button><button class="tbtn pri" data-fb="copy">Copy my reply</button></div>`;
}
function replyText(){
  const out=[`${STAGE} reply: ${PAGE.title}`,`From the prototype page, ${new Date().toISOString().slice(0,10)}`];
  if(pickable().length){out.push('','Choices');pickable().forEach((d,n)=>{const p=FB.picks[d.id],o=d.opts.find(x=>x.k===p);
    out.push(`${n+1}. ${d.q}`);
    if(p==='new'&&String(FB.idea[d.id]||'').trim())out.push(`   Something new: ${String(FB.idea[d.id]).trim()}`);
    else if(o)out.push(`   Pick: ${L(o.k)}, ${o.t}${FB.bysug[d.id]?' (the suggestion)':''}`);
    else out.push('   Not picked yet')})}
  const ns=noteList();if(ns.length){out.push('','Notes on screens');ns.forEach(([k,v])=>{const [cid,si]=k.split('#');const fi=caseById(cid);const c=CASES[fi];const st=c&&c.steps[+si];
    out.push(`- ${c?c.title:'A screen'}, step ${+si+1}${st?` (${st.title})`:''}${v.on?`, with choices ${v.on}`:''}: ${String(v.t).trim()}`)})}
  if(String(FB.general||'').trim())out.push('','Other notes',String(FB.general).trim());
  const a=answerNow();
  out.push('',a==='lock'?'Answer: Lock it.':a==='change'?'Answer: Change: make the picks and notes above, then send me the page again.':'Answer: not given yet.');
  return out.join('\n');
}
function buildReply(){
  const a=answerNow(),ch=changeCount();
  let h=`<section class="rsec"><h3>1. Choices</h3>`;
  if(!pickable().length)h+='<p class="note">No open choice on this page.</p>';
  else{h+=`<ol class="rlist">${pickable().map((d,n)=>{const p=FB.picks[d.id],o=d.opts.find(x=>x.k===p);const st=choiceState(d);
      return `<li class="${st}"><b>${esc(d.q)}</b><span>${p==='new'?(String(FB.idea[d.id]||'').trim()?'Something new: '+esc(FB.idea[d.id]):'Something new: not written yet'):o?`${L(o.k)}, ${esc(o.t)}${FB.bysug[d.id]?' (the suggestion)':''}`:'Not picked yet'}</span><button class="linkbtn" data-fbgo-choice="${n}">Open</button></li>`}).join('')}</ol>`;
    if(unpicked().length)h+=`<button class="tbtn" data-fb="acceptrest">Take the suggestion for the ${unpicked().length} I have not picked</button>`}
  h+=`</section><section class="rsec"><h3>2. Notes on screens</h3>`;
  const ns=noteList();
  h+=ns.length?`<ul class="rlist">${ns.map(([k,v])=>{const [cid,si]=k.split('#');const fi=caseById(cid);const c=CASES[fi];return `<li class="mine"><b>${esc(c?c.title:'')}, step ${+si+1}</b><span>${esc(v.t)}</span><span class="rbtns"><button class="linkbtn" data-fbgo="${fi}|${si}">Show</button><button class="linkbtn" data-fbdel="${esc(k)}">Remove</button></span></li>`}).join('')}</ul>`:'<p class="note">No note yet. Write one under any stage in Case &amp; stages.</p>';
  h+=`</section><section class="rsec"><h3>3. Anything else</h3><textarea class="fbta" id="fbGeneral" rows="3" placeholder="A change that is not about one screen, or a question.">${esc(FB.general||'')}</textarea></section>`;
  h+=`<section class="rsec act ${a?'done1':''}"><h3><span class="acttag">Your answer</span></h3>`+
    (ch?`<p class="note">You asked for ${ch} change${ch>1?'s':''}, so the answer is <b>Change</b>: the agent makes them and sends you the page again to lock.</p>`:
    `<div class="ranswer"><label class="${a==='lock'?'on':''}"><input type="radio" name="fbAnswer" value="lock" ${a==='lock'?'checked':''}> <b>Lock it</b>: build this as it is</label><label class="${a==='change'?'on':''}"><input type="radio" name="fbAnswer" value="change" ${a==='change'?'checked':''}> <b>Not yet</b>: I will say what to change</label></div>`)+`</section>`;
  h+=`<section class="rsec"><h3>What you will send</h3><pre class="rpre" id="replyPre">${esc(replyText())}</pre><button class="btn pri sm" data-fb="copy">Copy my reply</button><p class="note">Paste it in the chat with the agent. Nothing is sent from this page.</p></section>`;
  $('replyBody').innerHTML=h;
}
function openReply(){buildReply();$('reply').hidden=false;document.body.classList.add('noscroll')}
function closeReply(){$('reply').hidden=true;document.body.classList.remove('noscroll')}
function refreshFb(){const s=$('fbStrip');if(s)s.innerHTML=vStrip();const b=$('btnReply');if(b){const n=todoText().length;b.innerHTML=`Your reply${n?` <span class="cnt">${unpicked().length+(answerNow()?0:1)}</span>`:''}`}
  const pre=$('replyPre');if(pre&&!$('reply').hidden)pre.textContent=replyText()}
function copyReply(){const txt=replyText();window.__lastReply=txt;const done=()=>toastUi('Reply copied: paste it in the chat with the agent');
  try{navigator.clipboard.writeText(txt).then(done,()=>fallbackCopy(txt,'Reply copied: paste it in the chat with the agent'))}catch(e){fallbackCopy(txt,'Reply copied: paste it in the chat with the agent')}}

/* ---------- events (called from main.js) ---------- */
function fbClick(d){
  if(d.fbpick!==undefined){const n=+d.fbpick,dd=DECISIONS[n];if(FB.picks[dd.id]===CH[dd.id]){delete FB.picks[dd.id];delete FB.bysug[dd.id]}else{FB.picks[dd.id]=CH[dd.id];delete FB.bysug[dd.id]}fsave();render();return true}
  if(d.fbnew!==undefined){const n=+d.fbnew,dd=DECISIONS[n];if(FB.picks[dd.id]==='new')delete FB.picks[dd.id];else{FB.picks[dd.id]='new';delete FB.bysug[dd.id]}fsave();render();if(FB.picks[dd.id]==='new'){const t=$('fbIdea-'+n);if(t)t.focus()}return true}
  if(d.fb==='copy'){copyReply();return true}
  if(d.fb==='acceptrest'){unpicked().forEach(x=>{FB.picks[x.id]=x.sug;FB.bysug[x.id]=true;CH[x.id]=x.sug});fsave();playTo(P.fi,P.si);render();buildReply();return true}
  if(d.replyOpen){openReply();return true}
  if(d.fbgo){const [fi,si]=d.fbgo.split('|').map(Number);closeReply();ptab='play';startCase(fi,si);return true}
  if(d.fbgoChoice!==undefined){closeReply();ptab='choices';if(mode()==='phone')sheetTab='choices';render();const c=document.querySelectorAll('#choicesBox .ddc')[+d.fbgoChoice];if(c)c.scrollIntoView({block:'center'});return true}
  if(d.fbdel){delete FB.notes[d.fbdel];fsave();buildReply();render();return true}
  return false;
}
function fbInput(t){
  if(t.id==='fbNote'){const k=stepKey();FB.notes[k]={t:t.value,on:onNow()};fsave();refreshFb();t.closest('.fbbox').classList.toggle('done1',!!t.value.trim());return true}
  if(t.id&&t.id.startsWith('fbIdea-')){const dd=DECISIONS[+t.id.slice(7)];FB.idea[dd.id]=t.value;fsave();refreshFb();const c=t.closest('.ddc');if(c){c.classList.toggle('mine',!!t.value.trim());c.classList.toggle('need',!t.value.trim())}return true}
  if(t.id==='fbGeneral'){FB.general=t.value;fsave();refreshFb();return true}
  if(t.name==='fbAnswer'){FB.answer=t.value;fsave();buildReply();refreshFb();return true}
  return false;
}
