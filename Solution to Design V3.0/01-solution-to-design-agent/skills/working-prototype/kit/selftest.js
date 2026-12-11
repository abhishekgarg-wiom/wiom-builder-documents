/* Working-prototype kit · ?selftest=1 walks every case through the same code a tap uses and checks the page.
   Prints "SELFTEST PASS <check>" or "SELFTEST FAIL <check>: <why>" per check, then "SELFTEST PASS (n checks)" or "SELFTEST FAIL (k of n)",
   into <pre id="selftest-out"> (read it with Chrome's --dump-dom; build.py selftest does). */
const CODE_RX=new RegExp(PAGE.code_regex||'\\b(HF|CC|DD|PRD|SW|SB|PT|SOL)-\\d+|\\bS-\\d+\\b');
function visibleText(root){const out=[];const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(n.parentElement.closest('.ms,svg title'))continue;const t=n.nodeValue.trim();if(t)out.push(t)}return out.join(' ')}
function runSelfTest(){
  const out=[];const add=(name,ok,why)=>out.push({name,ok,why:why||''});
  const keepFi=P.fi,keepSi=P.si,keepCH={...CH};
  const allTexts=[];
  /* 1. every case and step plays and renders on every channel, under every option of every choice */
  const walk=(label)=>{let steps=0;const errs=[],empty=[],over=[];
    CASES.forEach((c,fi)=>c.steps.forEach((s,si)=>{steps++;playTo(fi,si);if(P.err)errs.push(`${c.title} #${si+1}: ${P.err}`);
      try{render()}catch(e){errs.push(`render ${c.title} #${si+1}: ${e.message}`);return}
      CHANNELS.forEach(k=>{if(!$('L-'+k).innerHTML.trim())empty.push(c.title+' '+k)});
      for(const k of ['app','wa','sms'])if((S.cnt||{})[k]>MAXMSG)over.push(`${c.title} #${si+1} ${k}`);
      allTexts.push(CHANNELS.map(k=>visibleText($('L-'+k))).join(' '));
    }));return {steps,errs,empty,over}};
  const w0=walk('as set');
  add(`Every journey and situation plays, every step (${CASES.length} cases, ${w0.steps} steps)`,!w0.errs.length,w0.errs.slice(0,8).join(' | '));
  add(`Every channel renders (${CHANNELS.map(k=>CH_SHORT[k]).join(', ')}) on every step`,!w0.empty.length,w0.empty.slice(0,6).join(' | '));
  add(`At most ${MAXMSG} messages per event on each channel`,!w0.over.length,w0.over.slice(0,6).join(' | '));
  add('Every words key resolves',!MISSING.size,[...MISSING].slice(0,12).join(', '));
  if(M.finalWords)add('Every line on the phones is a final word or a marked stand-in (no draft line)',!DRAFTS.size,[...DRAFTS].slice(0,8).map(t=>`"${t}"`).join(' | '));
  /* 2. the choices: every decision has its four rows and a reason; switches only where the mode has them */
  const bad=DECISIONS.filter(d=>!d.q||!d.why||!d.opts||d.opts.length<2||!d.opts.some(o=>o.k===d.sug)||d.opts.some(o=>ROWS.some(([k])=>!String(o[k]||'').trim())));
  add(`Every decision shows its options with the four rows and why (${DECISIONS.length})`,!bad.length,bad.map(d=>d.q||d.id).join(' | '));
  if(M.switches){
    const errs=[],dead=[];
    for(const d of DECISIONS){const sigs=new Set();for(const o of d.opts){Object.assign(CH,keepCH);CH[d.id]=o.k;const w=walk(d.id+o.k);errs.push(...w.errs);sigs.add(allTexts.splice(-w.steps).join('|'))}if(sigs.size<2&&!d.no_screen)dead.push(d.q)}
    Object.assign(CH,keepCH);
    add('Every switch plays every case under each option',!errs.length,errs.slice(0,6).join(' | '));
    add('Every switch redraws the phones (or is marked "no_screen")',!dead.length,dead.join(' | '));
    render();add('A switch is on the page for every choice, the suggested one on',document.querySelectorAll('#choicesBox .ddc').length===DECISIONS.length&&DECISIONS.every(d=>CH[d.id]===(d.pick||d.sug)));
  } else {
    render();add('No A/B switch left on the page',!document.querySelector('[data-choose]'));
    if(M.decided)add('Every decision is decided',DECISIONS.every(d=>d.pick),DECISIONS.filter(d=>!d.pick).map(d=>d.q).join(' | '));
  }
  /* 3. situations hang off a journey, with who, when, ends with */
  const sits=CASES.filter(c=>c.kind!=='journey');
  const loose=sits.filter(c=>!c.who||!c.when||!c.ends||!c.from||caseById(c.from[0])<0);
  add(`Every situation has who, when, ends with and the journey step it branches from (${sits.length})`,!loose.length,loose.map(c=>c.title).join(' | '));
  add(`Main journeys on the page (${JOURNEYS().length})`,JOURNEYS().length>0&&JOURNEYS().every(c=>c.who&&c.when&&c.ends));
  /* 4. the flow chart: overview with every journey, one chart per journey, every box plays */
  const O=FLOW.overview||{nodes:[],edges:[]};const ids=new Set(O.nodes.map(n=>n.id));
  const badEdge=O.edges.filter(e=>!ids.has(e[0])||!ids.has(e[1])).map(e=>e[0]+'>'+e[1]);
  const badGo=O.nodes.filter(n=>n.go&&(caseById(n.go[0])<0||!(n.go[1]<CASES[caseById(n.go[0])].steps.length))).map(n=>n.l);
  const inOv=new Set(O.nodes.filter(n=>n.go).map(n=>n.go[0]));const missJ=JOURNEYS().filter(c=>!inOv.has(c.id)&&!sits.some(s=>s.from[0]===c.id&&inOv.has(s.id))).map(c=>c.title);
  add(`Overview chart renders (${O.nodes.length} boxes) with every journey in it`,O.nodes.length>0&&!badEdge.length&&!badGo.length&&!missJ.length&&O.nodes.some(n=>n.t==='dia')&&O.nodes.some(n=>n.t==='end'),[...badEdge,...badGo,...missJ].join(' | '));
  let chartTxt='',chartOk=true;const keepTab=chartTab;
  for(const t of ['overview',...JOURNEYS().map(c=>c.id)]){chartTab=t;try{renderChart()}catch(e){chartOk=false}if(!$('chartBody').querySelector('svg'))chartOk=false;chartTxt+=$('chartBody').textContent+' '}
  chartTab=keepTab;
  const sitBoxes=sits.filter(c=>!chartTxt.includes(c.title));
  add('Each journey has its own chart; every situation branches off one',chartOk&&!sitBoxes.length,sitBoxes.map(c=>c.title).join(' | '));
  const g=$('chartBody');chartTab='overview';renderChart();const box=g.querySelector('[data-fcgo]');let played=false;
  if(box){const [id,si]=box.dataset.fcgo.split('|');box.dispatchEvent(new MouseEvent('click',{bubbles:true}));played=CASES[P.fi].id===id&&P.si===+si}
  add('Clicking a chart box plays that step',played);
  /* 4a. the designer's brief: problem, objective, customer, three jobs, today's flow chart (required at Review 1) */
  if(MODE==='review1'||hasBrief()){
    openNotes();const bt=($('n-brief')?$('notes').innerText:'');closeNotes();
    const need=['All the cases','The problem','The objective','Who the customer is','Functional','Emotional','Social',"Today's journey",'The solution in words','How it helps'];
    const miss=need.filter(x=>!bt.toLowerCase().includes(x.toLowerCase()));
    add('Before you review: problem, objective, customer, all three jobs, today\'s journey, solution, how it helps',hasBrief()&&!miss.length,hasBrief()?miss.join(' | '):'no brief.json');
    const kt=chartTab;chartTab='today';let tOk=false,tTxt='';try{renderChart();tOk=chartTab==='today'&&!!$('chartBody').querySelector('svg');tTxt=$('chartBody').textContent}catch(e){}chartTab=kt;
    const tf=(BRIEF.today_flow||{}),nows=x=>String(x).replace(/\s/g,''),painShown=(tf.steps||[]).filter(s=>s.pain).every(s=>nows(tTxt).includes(nows('Breaks: '+s.pain)));
    add(`Today's flow chart tab (${(tf.steps||[]).length} steps, where it breaks in red)`,tOk&&painShown);
    chartTxt+=' '+tTxt;
    const sh=(BRIEF.today_screens||[]).filter(sc=>!img(sc.capture)).map(sc=>sc.capture);
    add(`Today's screens in the brief are embedded (${(BRIEF.today_screens||[]).length})`,!sh.length,sh.join(', '));
  }
  /* 4b. draft screens on shipped-app captures: every capture they sit on is embedded */
  {const ids=new Set();JSON.stringify(CASES_IN).replace(/"(?:capture|src)":"([^"]+)"/g,(m,id)=>{ids.add(id);return m});
   const miss=[...ids].filter(id=>!img(id));add(`Every shipped-app capture a screen sits on is embedded (${ids.size})`,!miss.length,miss.join(', '))}
  /* 5. real captures, changed marks, test mode */
  if(M.real){const RI=realImgs();const miss=[];CASES.forEach(c=>c.steps.forEach((s,i)=>(s.shots||[]).forEach(id=>{if(!RI[id])miss.push(`${c.title} #${i+1} ${id}`)})));
    const n=CASES.reduce((a,c)=>a+c.steps.filter(s=>(s.shots||[]).length).length,0);
    add(`Every step with a real capture has its picture (${n} steps)`,!miss.length&&n>0,miss.slice(0,8).join(' | '))}
  if(M.real)add('The page names the APK its screens come from',!!BUILD.apk&&$('modeTag').textContent.includes(BUILD.apk));
  if(M.changed){const n=CASES.reduce((a,c)=>a+c.steps.filter(s=>s.changed).length,0);playTo(0,0);render();add(`Changed screens are marked (${n})`,n===0||document.querySelectorAll('#playBox .chgdot').length+document.querySelectorAll('#playBox .chgtag').length>0||CASES[0].steps.every(s=>!s.changed))}
  if(M.qa){QA=true;playTo(0,0);render();document.querySelector('[data-qa="pass"]').click();const t=qtally();Q.tested='selftest';copyReport();const rep=window.__lastReport||'';
    add('Test mode: Pass is kept, progress counts it, the report names the APK',t.p===1&&rep.includes(BUILD.apk)&&rep.includes('PASS')&&!!localStorage.getItem(QKEY));
    Q.r={};Q.tested='';QA=false;qsave()}
  /* 5b. the reviewer's reply: a switch jumps to a changed screen; picks, something new, a note and the answer reach Copy my reply */
  if(FB_ON){
    const keepFB=JSON.stringify(FB);
    const d0=M.switches?DECISIONS.find(d=>!d.no_screen):null;
    if(d0){const n=DECISIONS.indexOf(d0),was=CH[d0.id],other=d0.opts.find(o=>o.k!==was).k;playTo(0,0);render();
      switchTo(n,other,false);const fi=P.fi,si=P.si;const ok=differsAt(d0.id,was,other,fi,si);
      add('Flipping an option jumps the phones to a screen it changes',ok,`${CASES[fi].title}, step ${si+1}`);CH[d0.id]=was}
    FB={picks:{},bysug:{},idea:{},notes:{},general:'',answer:''};
    const withSw=M.switches&&DECISIONS.length>0;
    if(withSw){FB.picks[DECISIONS[0].id]='new';FB.idea[DECISIONS[0].id]='selftest idea'}
    playTo(0,0);render();const ta=$('fbNote');if(ta){ta.value='selftest note';ta.dispatchEvent(new Event('input',{bubbles:true}))}
    if(withSw&&DECISIONS.length>1)fbClick({fb:'acceptrest'});
    openReply();const rt=$('replyBody').innerText;closeReply();copyReply();const rep=window.__lastReply||'';
    const ok=!!ta&&rep.includes('selftest note')&&rep.includes(CASES[0].title)&&rep.includes('Answer: Change')&&(!withSw||rep.includes('Something new: selftest idea'))&&(!(withSw&&DECISIONS.length>1)||rep.includes('(the suggestion)'));
    add('Your reply: picks, something new, a note on a screen and the answer reach Copy my reply',ok,rep.slice(0,160).replace(/\n/g,' / '));
    add('The reply bar and the Your reply button are on the page',!$('fbStrip').hidden&&!!$('fbStrip').textContent.trim()&&!$('btnReply').hidden);
    allTexts.push(rep,rt);
    FB=JSON.parse(keepFB);fsave();Object.assign(CH,keepCH);
  } else add('No reply bar in this mode',$('fbStrip').hidden&&$('btnReply').hidden);
  /* 5c. moving between cases: Next at the last step plays the next case in the list; picking from the list keeps the list open */
  if(ORDER.length>=3){const keepTab=ptab;ptab='play';const c0=CASES[ORDER[0]];startCase(ORDER[0],c0.steps.length-1);$('nextbar').querySelector('[data-stepby="1"]').click();
    const a=P.fi===ORDER[1]&&P.si===0;$('nextbar').querySelector('[data-stepby="-1"]').click();const b=P.fi===ORDER[0]&&P.si===0;
    $('casebar').querySelector('[data-casego="1"]').click();const c=P.fi===ORDER[1];
    render();const it=document.querySelector(`#playBox [data-pick="${ORDER[2]}"]`);if(it)it.click();const e=P.fi===ORDER[2]&&ptab==='play'&&!!document.querySelector('#playBox .seg button.on');
    add('Next and Previous cross into the next and previous case; picking a case opens it in the list',a&&b&&c&&e,[a,b,c,e].join(' '));ptab=keepTab}
  add('The case bar shows where you are (case n of all, step, seen)',/case \d+ of \d+/.test($('casebar').textContent)&&/seen/.test($('casebar').textContent));
  /* 5d. links from the review canvas (#case-<id>-step-<n>) open that case and step, in every mode */
  {const fi=ORDER[ORDER.length-1],c=CASES[fi],n=c.steps.length;const q=new URLSearchParams(hashQ('#case-'+c.id+'-step-'+n));
    const i=caseById(q.get('case'));if(i>=0)startCase(i,Math.max(0,+(q.get('step')||1)-1));
    add('A canvas link #case-<id>-step-<n> opens that case at that step',P.fi===fi&&P.si===n-1&&$('casebar').textContent.includes('Step '+n+' of '+n),q.toString())}
  /* 5e. the hand-over's three pages link each other: the top bar links the canvas and the built app when set */
  {const miss=[['canvas_url','btnCanvas'],['built_app_url','btnBuilt']].filter(([k,id])=>PAGE[k]&&($(id).hidden||$(id).getAttribute('href')!==PAGE[k]||$(id).target!=='_blank'));
    add('The top bar links the review canvas and the built app screens when set',!miss.length,miss.map(x=>x[0]).join(', '))}
  /* 5f. web addresses in the notes are links */
  {openNotes();const raw=[...$('ndoc').querySelectorAll('p,li,td,dd')].filter(e=>/https?:\/\//.test(e.textContent)&&[...e.childNodes].some(n=>n.nodeType===3&&/https?:\/\//.test(n.nodeValue)));closeNotes();
    add('Every web address in the notes is a link',!raw.length,raw.slice(0,2).map(e=>e.textContent.slice(0,80)).join(' | '))}
  /* 6. plain words: no code, no em dash, every icon drawn */
  openNotes();const nt=$('notes').innerText;closeNotes();
  playTo(keepFi,keepSi);render();
  const pageTxt=[document.body.innerText,nt,chartTxt,allTexts.join(' ')].join(' ');
  const code=pageTxt.match(CODE_RX);add('No internal code or key name visible (phones, panels, notes, charts)',!code,code?code[0]:'');
  add('No em dash anywhere a person reads',!/\u2014/.test(pageTxt));
  const glyphs=[...document.querySelectorAll('.ms')].filter(e=>e.offsetWidth>40).map(e=>e.textContent);
  add('Every icon is drawn (none falls back to its name)',!glyphs.length,[...new Set(glyphs)].join(', '));
  add('No sideways scroll at this width',document.scrollingElement.scrollWidth<=window.innerWidth+1,document.scrollingElement.scrollWidth+' > '+window.innerWidth);
  if(M.questions&&(PAGE.questions||[]).length)add(`Open questions shown (${PAGE.questions.length})`,nt.includes(PAGE.questions[0].q));
  const fails=out.filter(r=>!r.ok);
  const lines=out.map(r=>`SELFTEST ${r.ok?'PASS':'FAIL'} ${r.name}${!r.ok&&r.why?': '+r.why:''}`);
  lines.push(fails.length?`SELFTEST FAIL (${fails.length} of ${out.length})`:`SELFTEST PASS (${out.length} checks)`);
  const pre=$('selftest-out');pre.textContent=lines.join('\n');pre.hidden=false;
}
