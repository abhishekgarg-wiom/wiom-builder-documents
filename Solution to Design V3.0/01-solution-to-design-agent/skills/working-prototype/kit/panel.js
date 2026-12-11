/* Working-prototype kit · panels: now playing, all situations, choices, open questions, play the others, log, notes, test mode. */
const ROWS=[['goal',()=>'Effect on the goal'+(PAGE.goal?' ('+PAGE.goal+')':''),'Goal'],['effort',()=>'Customer effort','Customer effort'],['risk',()=>'Risk','Risk'],['team',()=>'Team effort','Team effort']];
const L=k=>String(k).toUpperCase();
const groupTitle=id=>((PAGE.groups||[]).find(g=>g.id===id)||{}).title||'Other situations';

/* ---------- now playing ---------- */
function vPlay(inList){
  const c=CASES[P.fi],s=c.steps[P.si],key=c.id+'#'+P.si,r=Q.r[key]||{};
  let h=`<div class="nowcard${inList?' inlist':''}">${BUILD.apk?`<div class="apkline">APK ${esc(BUILD.apk)}${BUILD.wsha?' · words '+esc(BUILD.wsha):''}</div>`:''}`+(inList?'':`<div class="kind">${c.kind==='journey'?'Main journey':'Unusual situation · '+esc(groupTitle(c.group))}</div><h2 class="ctitle">${esc(c.title)}</h2>`)+
    (inList?'':`<dl class="wwe"><dt>Who</dt><dd>${lk(c.who)}</dd><dt>When</dt><dd>${lk(c.when)}</dd><dt>Ends with</dt><dd>${lk(c.ends)}</dd></dl>`);
  const stepList=`<ol class="steps">${c.steps.map((x,i)=>{const rr=Q.r[c.id+'#'+i]||{};return `<li class="${i===P.si?'on':''}"><button data-step="${i}"><span class="sn ${rr.s||''}">${i+1}</span>${esc(x.title)}${M.changed&&x.changed?' <span class="chgdot" title="Changed since the last review"></span>':''}</button></li>`}).join('')}</ol>`;
  h+=`<div class="stepnow${inList?' slim':''}">${inList?'':`<b>Step ${P.si+1} of ${c.steps.length}</b>`}${M.changed&&s.changed?`<div class="chgtag">${ms('bolt')}Changed since the last review: ${lk(s.changed)}</div>`:''}${s.caption&&!inList?`<p>${lk(s.caption)}</p>`:''}${s.expect?`<div class="expect"><span>Expected result</span>${lk(s.expect)}</div>`:''}`;
  if(M.real)h+=(s.shots&&s.shots.length)?`<button class="btn sec sm" data-real="1">${ms('visibility')}See it in the real app</button>`:'<p class="note">No recorded screen for this step.</p>';
  h+=`</div>${vNoteBox()}`+(inList?'':stepList);
  if(P.err)h+=`<p class="note fail">This step could not be played: ${esc(P.err)}</p>`;
  if(M.qa&&QA){const t=qtally();h+=`<div class="qabox"><div class="row"><button class="p" data-qa="pass" aria-pressed="${r.s==='pass'}">Pass</button><button class="f" data-qa="fail" aria-pressed="${r.s==='fail'}">Fail</button></div><textarea rows="2" id="qaNote" placeholder="Note: what you saw on the APK">${esc(r.n||'')}</textarea>
    <div class="prog"><i style="width:${t.n?Math.round((t.p+t.f)/t.n*100):0}%"></i></div><div class="k">${t.p+t.f} of ${t.n} steps checked · ${t.p} pass · ${t.f} fail</div>
    <input type="text" id="qaTested" placeholder="APK you are testing (its sha or version)" value="${esc(Q.tested)}"><div class="row"><button class="btn pri sm" data-qa="report">Copy test report</button><button class="btn sm" data-qa="clear">Clear results</button></div></div>`}
  return h+'</div>';
}
/* ---------- Case & stages (procedure owner, 2026-12-10): every case in one list, each unusual case under the journey it
   branches from; the main journey carries a "Choice needed" tag, and under it the screens and cases that hold a choice are
   marked; then the playing case's stages as a numbered list to jump to. Modelled on the PLA-284 prototype's tab. ---------- */
let pickQ='';
const decIdx=id=>DECISIONS.findIndex(d=>d.id===id);
function decsIn(x){const ids=new Set();for(const m of JSON.stringify(x||{}).matchAll(/"if":"([^"]+)"/g))for(const p of m[1].split(/\s*,\s*|\s+and\s+/)){const id=p.split('=')[0].trim();if(decIdx(id)>=0)ids.add(id)}return [...ids]}
const picked=id=>typeof FB_ON!=='undefined'&&FB_ON&&!!FB.picks[id];
const choiceTags=ids=>showChoices()?ids.map(id=>decIdx(id)).sort((a,b)=>a-b).map(n=>`<span class="ctag${picked(DECISIONS[n].id)?' done':''}" title="${picked(DECISIONS[n].id)?'Picked':'To pick'} on the Choices tab">Choice ${n+1}</span>`).join(''):'';
/* Case & stages, as the PLA-284 prototype draws it (procedure owner, 2026-12-10: "its cases and stages was better ...
   take some reference from here specially for UI spacing colors"): the cases as chips under their group, a pink dot on a
   case with a choice still open; then the playing case's stages, numbered, each with a grey line under it. */
function vCases(){
  const open=c=>showChoices()&&decsIn(c.steps).some(id=>!picked(id));
  const chip=c=>{const i=CASES.indexOf(c);return `<button class="${i===P.fi?'on':''}" data-pick="${i}">${SEEN[c.id]&&i!==P.fi?ms('check','sk'):''}${esc(c.title)}${open(c)?'<i class="cdot" title="A choice to pick"></i>':''}</button>`};
  let h=`<h2 class="sh2">Case</h2>`;
  const js=JOURNEYS();if(js.length)h+=`<div class="seg"><div class="lbl">Main journey</div>${js.map(chip).join('')}</div>`;
  const gids=[...(PAGE.groups||[]).map(g=>g.id),...new Set(CASES.filter(c=>c.kind!=='journey').map(c=>c.group))].filter((g,i,a)=>a.indexOf(g)===i);
  for(const g of gids){const xs=CASES.filter(c=>c.kind!=='journey'&&c.group===g);if(xs.length)h+=`<div class="seg"><div class="lbl">${esc(groupTitle(g))}</div>${xs.map(chip).join('')}</div>`}
  h+=`<p class="note">Picking a case plays it from its first stage.${showChoices()&&CASES.some(open)?' <i class="cdot"></i> a choice to pick on the Choices tab.':''}</p>`;
  /* every case's stages, open at once (procedure owner, 2026-12-11: "have all the cases open instead of opening on the
     click"); the playing stage carries its note under it */
  h+=`<h2 class="sh2">Jump to stage</h2><div class="stages">`;
  for(const fi of ORDER){const c=CASES[fi];
    h+=`<div class="grp"><span>${esc(c.title)}</span>${choiceTags(decsIn(c.steps))}</div>`+c.steps.map((x,i)=>{const rr=Q.r[c.id+'#'+i]||{},on=fi===P.fi&&i===P.si,tg=choiceTags(decsIn(x));
      return `<button class="${on?'on':''}" data-jump="${fi}|${i}"><span class="n ${rr.s||''}">${i+1}</span><span class="st">${esc(x.title)}${M.changed&&x.changed?' <span class="chgdot" title="Changed since the last review"></span>':''}${x.caption?`<small>${esc(x.caption)}</small>`:''}</span>${tg?`<span class="ctags">${tg}</span>`:''}</button>`+(on?vPlay(true):'')}).join('')}
  return h+`</div>`;
}
function afterCases(){}
/* ---------- choices: every open decision is a switch, with its objective comparison ---------- */
function decTable(d,cur,cls){
  return `<div class="tw"><table class="${cls}"><thead><tr><th></th>${d.opts.map(o=>`<th class="${o.k===cur?'pick':''}">${cls==='mini'?L(o.k)+(o.k===d.sug?' · suggested':''):(o.k===cur&&M.decided?'Decided: ':'')+esc(o.t)}</th>`).join('')}</tr></thead><tbody>`+
    ROWS.map(([k,l,sh])=>`<tr data-row="${k}"><th>${esc(cls==='mini'?sh:l())}</th>${d.opts.map(o=>`<td class="${o.k===cur?'pick':''}">${lk(o[k])}</td>`).join('')}</tr>`).join('')+`</tbody></table></div>`;
}
const whyLine=d=>{const w=d.pick&&M.decided?d.pick:d.sug;return `<p class="whywon"><b>Why ${L(w)}${M.decided&&d.pick?' (decided)':' (suggested)'}:</b> ${lk(d.why)}</p>`};
function vChoices(){
  if(!DECISIONS.length)return '<p class="note">No open choice.</p>';
  return `<p class="note fbhint">${CHOICE_HINT()}</p>`+DECISIONS.map((d,n)=>`<div class="ddc ${CH[d.id]!==d.sug?'chg':''} ${FB_ON?'act '+choiceState(d):''}" data-dec="${n}"><div class="ddq"><span class="ddn">${n+1}</span>${esc(d.q)}</div><div class="ddo">${d.opts.map(o=>`<button class="${CH[d.id]===o.k?'on':''} ${o.k===d.sug?'sug':''}" data-choose="${n}|${o.k}" aria-pressed="${CH[d.id]===o.k}">${L(o.k)}<span>${esc(o.t)}</span></button>`).join('')}</div>${decTable(d,CH[d.id],'mini')}${whyLine(d)}${vPickRow(d,n)}</div>`).join('');
}
function vQuestions(){
  const qs=PAGE.questions||[];if(!qs.length)return '<p class="note">No open question.</p>';
  return `<p class="note">What the PRD does not answer yet, who can answer, and what the phones show meanwhile.</p><ol class="oq">${qs.map(q=>`<li><b>${lk(q.q)}</b><small>Who answers: ${lk(q.who||'')}</small><small>Shown meanwhile: ${lk(q.meanwhile||'')}</small></li>`).join('')}</ol>`;
}
/* ---------- the other people's part ---------- */
function vOthers(){
  const xs=othersNow(),by={};xs.forEach(x=>{const k=x.who||'Other';(by[k]=by[k]||[]).push(x)});
  const ic=w=>/system|server|time|wiom/i.test(w)?'schedule':/partner|csp|engineer|technician/i.test(w)?'person':/pay|upi|bank/i.test(w)?'receipt_long':'bolt';
  let h=`<h2 class="sh2">Simulator</h2><p class="note">You play everyone except the customer. The filled button is what happens next on this journey.</p><div class="sim">`;
  h+=xs.length?Object.entries(by).map(([w,a])=>`<div class="grp"><h3>${ms(ic(w))}${esc(w)}</h3><div class="row">${a.map(x=>`<button class="${x.next?'pri':''}" data-go="${x.go[0]}|${x.go[1]}">${esc(x.act)}</button>`).join('')}</div></div>`).join(''):'<p class="note">Nothing else can happen here: this is where it ends.</p>';
  return h+'</div>';
}
function vLog(){
  return `<h2>Log</h2><ul class="log">${S.log.map((e,i)=>`<li class="${i?'':'new'}"><div class="t">${esc(e.t)}</div><div class="ti">${esc(e.title)}</div>${e.by?`<div class="bd">${esc(e.by.who)}: ${esc(e.by.act)}</div>`:''}<div class="chips">${CHANNELS.map(c=>`<span class="chip ${e.cnt[c]?'ok':'mut'}">${CH_SHORT[c]} ${e.cnt[c]||0}</span>`).join('')}</div></li>`).join('')}</ul>`;
}
function vStepbar(){
  const c=CASES[P.fi],s=c.steps[P.si],last=S.log[0];
  const p=posOf(P.fi),first=P.si===0,lastS=P.si===c.steps.length-1;
  return `<div class="nb-case">Case ${p+1} of ${ORDER.length}: <b>${esc(c.title)}</b></div><div class="nb-steps"><button data-stepby="-1" ${first&&p===0?'disabled':''}>${ms('arrow_back')}${first?'Previous case':'Back'}</button><span class="nb-t"><b>${P.si+1}/${c.steps.length}</b> ${esc(s.title)}</span><button class="pri" data-stepby="1" ${lastS&&p===ORDER.length-1?'disabled':''}>${lastS?'Next case'+ms('chevron_right'):'Next step'+ms('play_arrow')}</button><button data-replay="1">${P.replay?'Stop':'Replay'}</button>${M.real&&s.shots&&s.shots.length?`<button data-real="1">${ms('visibility')}Real app</button>`:''}${PAGE.canvas_url&&c.board?`<a class="nb-canvas" href="${esc(PAGE.canvas_url+'#artboard-'+c.board)}" target="_blank" rel="noopener">${ms('open_in_new')}On the canvas</a>`:''}</div>`+
    (last?`<div class="nb-last"><b>${esc(last.title)}</b> · ${CHANNELS.filter(k=>last.cnt[k]).map(k=>`${CH_SHORT[k]} ${last.cnt[k]}`).join(' · ')||'no new message'}</div>`:'');
}

/* ---------- solution notes ---------- */
function vDecided(){
  return DECISIONS.map((d,n)=>`<section class="dec"><h3>${n+1}. ${esc(d.q)}</h3>${decTable(d,M.decided?(d.pick||d.sug):CH[d.id],'full')}${whyLine(d)}</section>`).join('');
}
const WHAT={
  first:'A first idea drawn from the PRD alone, before today\'s app is studied. Every line on the phones is a draft. Tap through each journey and situation; the open questions show what the PRD does not answer yet. No need to reply.',
  review1:'The solution to agree at Review 1, playing on every channel. Every line is a draft. Flip each choice beside the phones to see what it changes, compare the options on the four rows, play the other people from the side panel. Pick an option for each choice (or write something new), leave a note on any screen, then press Copy my reply and paste it in the chat with the agent.',
  review2:'The main journeys as built in the test app. Each step can be compared with the recorded screen ("See it in the real app"); steps changed since the last review are marked.',
  review3:'Every journey and unusual situation as built in the test app. Each step can be compared with the recorded screen; steps changed since the last review are marked.',
  final:'The final solution, played on the phones with the final words: every journey and every unusual situation. Pick one, step through it, or play the other people yourself. "See it in the real app" shows the same step recorded on the APK. Test mode lets QA mark each step Pass or Fail and copy a report.'
};
/* the designer's brief (procedure owner, 2026-12-10): what a designer must know before reviewing */
function hasBrief(){return BRIEF&&BRIEF.problem}
function vBrief(){
  const B=BRIEF,o=B.objective||{},j=B.jobs||{},tf=B.today_flow||{};
  const job=(k,t)=>j[k]?`<div class="bjob"><b>${t}</b><p>${lk(j[k])}</p></div>`:'';
  let h=`<h3>The problem</h3>${md(B.problem)}`+
    `<h3>The objective</h3><table class="btab"><tr><th>Measure</th><td>${lk(o.measure||'')}</td></tr><tr><th>Today</th><td>${lk(o.today||'')}</td></tr>${o.target?`<tr><th>Target</th><td>${lk(o.target)}</td></tr>`:''}</table>`+
    `<h3>Who the customer is</h3>${md(B.customer)}`+
    `<h3>Jobs to be done</h3><div class="bjobs">${job('functional','Functional')}${job('emotional','Emotional')}${job('social','Social')}</div>`;
  if((tf.steps||[]).length)h+=`<h3>Today's journey</h3><ol class="btoday">${tf.steps.map(s=>`<li>${s.who?`<span class="bwho">${esc(s.who)}</span> `:''}${lk(s.l)}${s.pain?`<div class="bpain">Breaks here: ${lk(s.pain)}</div>`:''}</li>`).join('')}</ol><p>Ends: ${lk(tf.end||'')}. <a href="#" data-chart-today="1">See today's flow chart</a></p>`;
  if((B.today_screens||[]).length)h+=`<div class="bshots">${B.today_screens.map(sc=>`<figure><img alt="${esc(sc.name||'Today\'s screen')}" src="${img(sc.capture)}"><figcaption>${esc(sc.name||'')}</figcaption></figure>`).join('')}</div>`;
  /* every case first, so the reviewer has the context before the phones (procedure owner, 2026-12-10) */
  h+=`<h3>All the cases</h3><p class="note">Every journey and every unusual situation on this page. Click one to play it.</p><ol class="bcases">${JOURNEYS().map(j=>`<li><a href="#" data-briefgo="${esc(j.id)}"><b>${esc(j.title)}</b></a>: ${esc(j.when)}; ends with ${esc(j.ends)}.${CASES.filter(c=>c.from&&c.from[0]===j.id).length?`<ul>${CASES.filter(c=>c.from&&c.from[0]===j.id).map(c=>`<li><a href="#" data-briefgo="${esc(c.id)}">${esc(c.title)}</a>: ${esc(c.when)}</li>`).join('')}</ul>`:''}</li>`).join('')}</ol>`;
  h+=`<h3>The solution in words</h3>${md(B.solution)}<h3>How it helps</h3><ul>${(B.helps||[]).map(x=>`<li>${lk(x)}</li>`).join('')}</ul>`;
  if(DECISIONS.length&&!M.decided)h+=`<h3>What you decide here</h3><ol>${DECISIONS.map(d=>`<li>${esc(d.q)}</li>`).join('')}</ol><p>Each is a choice beside the phones, with its options compared on the goal, customer effort, risk and team effort, and a suggestion. Pick one for each, or write something new, then press <b>Copy my reply</b> and paste it in the chat with the agent.</p>`;
  if(JOURNEYS().length)h+=`<p><button class="tbtn briefbtn" data-briefgo="${esc(JOURNEYS()[0].id)}">Start with the first journey</button></p>`;
  return h;
}
function buildNotes(){
  const secs=[];
  let h='';
  if(hasBrief()){h+=`<h2 id="n-brief">Before you review</h2><p class="note">What a designer needs to know first: the problem, the objective, the customer and their jobs, and today's journey with where it breaks.</p>${vBrief()}`;secs.push(['n-brief','Before you review'])}
  secs.push(['n-what','What this page is']);
  h+=`<h2 id="n-what">What this page is</h2>${md(PAGE.about||'')}<p>${lk(WHAT[MODE]||WHAT.review1)}</p>`;
  const others=[[PAGE.canvas_url,MODE==='final'?'Design canvas':'The review canvas, every screen'],[PAGE.built_app_url,'Built app screens']].filter(x=>x[0]);
  if(others.length)h+=`<p>${MODE==='final'?'The other hand-over pages':'Also'}: ${others.map(([u,t])=>`<a href="${esc(u)}" target="_blank" rel="noopener">${t} ↗</a>`).join(' · ')}</p>`;
  if(BUILD.apk)h+=`<p>APK: <b>${esc(BUILD.apk)}</b>${BUILD.wsha?`. Words file ${esc(BUILD.wsha)} (${BUILD.wn} lines)`:''}. Recorded screens: ${BUILD.shots}.</p>`;
  h+=`<h2 id="n-j">Journeys and situations</h2><ul>${JOURNEYS().map(c=>`<li><b>${esc(c.title)}</b>: ${esc(c.when)}; ends with ${esc(c.ends)}.</li>`).join('')}</ul><p>${CASES.length-JOURNEYS().length} unusual situations, grouped in the picker.</p>`;secs.push(['n-j','Journeys and situations']);
  if(DECISIONS.length){h+=`<h2 id="n-dec">${M.decided?'Decided':'Choices'}</h2><p class="note">Each ${M.decided?'decision':'choice'}, its options and an objective comparison: effect on the goal, customer effort, risk, team effort. "Not measured" means no number exists; nothing is invented.</p>${vDecided()}`;secs.push(['n-dec',M.decided?'Decided':'Choices'])}
  if(M.changed){const ch=CASES.flatMap(c=>c.steps.map((s,i)=>s.changed?`<li><b>${esc(c.title)}</b>, step ${i+1} (${esc(s.title)}): ${lk(s.changed)}</li>`:'')).join('');h+=`<h2 id="n-chg">Changed since the last review</h2>${ch?`<ul>${ch}</ul>`:'<p>Nothing changed.</p>'}`;secs.push(['n-chg','Changed since the last review'])}
  if((PAGE.rules||[]).length){h+=`<h2 id="n-rules">Rules every screen keeps</h2><ul>${PAGE.rules.map(r=>`<li>${lk(r)}</li>`).join('')}</ul>`;secs.push(['n-rules','Rules every screen keeps'])}
  if(M.questions||(PAGE.questions||[]).length){h+=`<h2 id="n-q">Open questions</h2>${vQuestions()}`;secs.push(['n-q','Open questions'])}
  if(PAGE.standins){h+=`<h2 id="n-stand">Stand-ins</h2>${md(PAGE.standins)}`;secs.push(['n-stand','Stand-ins'])}
  $('ndoc').innerHTML=h;
  $('ntoc').innerHTML=secs.map(([i,t])=>`<a href="#${i}" data-notes-go="${i}">${esc(t)}</a>`).join('')+DECISIONS.map((d,n)=>`<a class="l3" href="#" data-notes-dec="${n}">${n+1}. ${esc(d.q)}</a>`).join('');
}

/* ---------- test mode (final) ---------- */
let QA=false;const QKEY='wiomProtoQA:'+(PAGE.title||'')+':'+(BUILD.apk||'');let Q={r:{},tested:''};
try{Q=Object.assign(Q,JSON.parse(localStorage.getItem(QKEY)||'{}'));QA=M.qa&&localStorage.getItem('wiomProtoQAmode')==='1'}catch(e){}
function qsave(){try{localStorage.setItem(QKEY,JSON.stringify(Q));localStorage.setItem('wiomProtoQAmode',QA?'1':'0')}catch(e){}}
function qtally(){let n=0,p=0,f=0;CASES.forEach(c=>c.steps.forEach((s,i)=>{n++;const r=Q.r[c.id+'#'+i];if(r&&r.s==='pass')p++;if(r&&r.s==='fail')f++}));return {n,p,f}}
function report(){
  const t=qtally();const out=[`${PAGE.title} · test report`,`APK on this page: ${BUILD.apk||'(none)'}`,`APK tested: ${Q.tested||'(not filled in)'}`,BUILD.wsha?`Words: ${BUILD.wsha}`:'',`Date: ${new Date().toISOString().slice(0,10)}`,`Checked ${t.p+t.f} of ${t.n} steps · ${t.p} pass · ${t.f} fail`,''].filter(x=>x!=='');
  CASES.forEach(c=>c.steps.forEach((s,i)=>{const r=Q.r[c.id+'#'+i];if(r&&(r.s||r.n))out.push(`${(r.s||'note').toUpperCase()} · ${c.title} · step ${i+1}: ${s.title}${r.n?' · note: '+r.n:''}`)}));
  return out.join('\n');
}
function copyReport(){const txt=report();window.__lastReport=txt;const done=()=>toastUi('Test report copied');
  try{navigator.clipboard.writeText(txt).then(done,()=>fallbackCopy(txt,'Test report copied'))}catch(e){fallbackCopy(txt,'Test report copied')}}
function fallbackCopy(t,ok){const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');toastUi(ok||'Copied')}catch(e){toastUi('Copy failed: select the text in the box')}a.remove()}
