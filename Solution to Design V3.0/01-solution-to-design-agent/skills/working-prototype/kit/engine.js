'use strict';
/* =====================================================================
   Working-prototype kit · engine: modes, words, choices, the player.
   Framework only. Everything about a run comes from the data build.py
   injects: PAGE, CASES_IN, DECISIONS, FLOW, WORDS, MODE, BUILD.
   ===================================================================== */
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
/* lk(): escaped text with every web address a link that opens in a new tab (2026-12-11, STA-128: the canvas link in the
   notes showed as plain text). Trailing punctuation stays outside the link. */
const URL_RX=/https?:\/\/[^\s<>"']+/g;
function lk(v){const t=String(v??'');let out='',i=0;
  for(const m of t.matchAll(URL_RX)){let u=m[0];const tail=(u.match(/[.,;:!?)\]]+$/)||[''])[0];if(tail)u=u.slice(0,-tail.length);
    out+=esc(t.slice(i,m.index))+`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(u)}</a>`;i=m.index+u.length}
  return out+esc(t.slice(i))}
function md(t){return String(t).split(/\n\n+/).map(p=>'<p>'+p.split('\n').map(l=>lk(l).replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>')).join('<br>')+'</p>').join('')}
const ms=(n,cls='')=>`<span class="ms ${cls}" aria-hidden="true">${n}</span>`;

/* ---------- modes: one page, five stages ---------- */
const MODES={
  first:  {tag:'First idea · from the PRD alone',  draft:true, switches:true, questions:true},
  review1:{tag:'Review 1 · draft, for agreement',  draft:true, switches:true, questions:true, feedback:true},
  review2:{tag:'Review 2 · built in the app',      real:true, changed:true, decided:true, feedback:true},
  review3:{tag:'Review 3 · built in the app',      real:true, changed:true, decided:true, feedback:true},
  final:  {tag:'Final solution',                   real:true, decided:true, qa:true, finalWords:true}
};
const M=MODES[MODE]||MODES.review1;
const CHANNELS=(PAGE.channels||['app','wa','push']).filter(c=>['app','wa','push','sms'].includes(c));
const MAXMSG=PAGE.max_messages||3;

/* ---------- words: "@key" = from the words file, "~text" = today's app (stand-in), plain = draft ---------- */
const MISSING=new Set(), DRAFTS=new Set();
function R(t){
  if(t==null)return '';
  t=String(t);
  if(t.startsWith('@')){const k=t.slice(1);if(k in WORDS)return WORDS[k];MISSING.add(k);return '['+k+']'}
  if(t.startsWith('~'))return t.slice(1);
  DRAFTS.add(t);return t;
}
const kindOf=t=>t==null?'w':String(t).startsWith('@')?'w':String(t).startsWith('~')?'s':'d';

/* ---------- choices: every decision, its option on now ---------- */
const CH={};
for(const d of DECISIONS)CH[d.id]=d.pick||d.sug;
const decById=id=>DECISIONS.find(d=>d.id===id);
/* "if": "DD-1=b" or "DD-1=b|c, DD-2=a": shown only when every named decision is on one of those options */
function cond(x){
  if(!x||typeof x!=='object'||!x.if)return true;
  return String(x.if).split(/\s*,\s*|\s+and\s+/).every(p=>{const m=p.match(/^\s*([^=\s]+)\s*=\s*([a-z|]+)\s*$/i);if(!m)return false;return m[2].toLowerCase().split('|').includes(String(CH[m[1]]||'').toLowerCase())});
}
const pick=l=>(l==null?[]:Array.isArray(l)?l:[l]).filter(cond);
function alt(x){if(Array.isArray(x)){return x.find(cond)||null}return cond(x)?x:null}

/* ---------- cases: journeys and situations ---------- */
const CASES=CASES_IN.cases.map(c=>({kind:'situation',group:'',who:'',when:'',ends:'',...c,steps:c.steps||[]}));
const caseById=id=>CASES.findIndex(c=>c.id===id);
const JOURNEYS=()=>CASES.filter(c=>c.kind==='journey');

/* ---------- the player ---------- */
let S=null;
function fresh(){return {chat:[],screen:null,dialog:null,toast:null,wa:[],push:[],sms:[],n:0,log:[],step:null,raw:{chat:[],wa:[],push:[],sms:[]}}}
function clock(n){const b=(PAGE.clock||'10:15').split(':').map(Number);const m=b[0]*60+b[1]+n;const h=Math.floor(m/60)%24,mm=m%60;return `${(h%12)||12}:${String(mm).padStart(2,'0')} ${h<12?'am':'pm'}`}
function msg(m,t,n){if(typeof m==='string')m={text:m};return {text:m.user?String(m.text).replace(/^[@~]/,''):R(m.text),k:m.user?'w':kindOf(m.text),buttons:pick(m.buttons).map(b=>typeof b==='string'?{label:R(b),k:kindOf(b),raw:b}:{label:R(b.text),k:kindOf(b.text),raw:b.text,url:b.url}),user:!!m.user,t,n}}
function applyStep(st,prelude){
  S.n++;const t=clock(S.n),n=S.n;
  const cnt={app:0,wa:0,push:0,sms:0};
  const a=st.app;
  if(a){
    const ch=pick(a.chat);ch.forEach(m=>{const x=msg(m,t,n);S.chat.push(x);if(!x.user)cnt.app++});
    if('screen' in a)S.screen=a.screen==null?null:alt(a.screen);else if(ch.length)S.screen=null;
    S.dialog=a.dialog?alt(a.dialog):null;S.toast=a.toast?R(a.toast):null;
  } else {S.dialog=null;S.toast=null}
  pick(st.wa).forEach(m=>{const x=msg(m,t,n);S.wa.push(x);if(!x.user)cnt.wa++});
  pick(st.push).forEach(p=>{S.push.unshift({title:R(p.title),body:R(p.body),kt:kindOf(p.title),kb:kindOf(p.body),t,n});cnt.push++});
  pick(st.sms).forEach(m=>{const x=msg(m,t,n);S.sms.push(x);if(!x.user)cnt.sms++});
  if(!prelude)S.log.unshift({title:st.title,by:st.by,cnt,t});
  S.cnt=cnt;S.last=n;
}
const P={fi:0,si:0,err:null,replay:null};
function playTo(fi,si){
  const c=CASES[fi];P.fi=fi;P.si=Math.max(0,Math.min(si,c.steps.length-1));P.err=null;S=fresh();
  try{
    if(c.from){const j=CASES[caseById(c.from[0])];if(!j)throw new Error('branches off a journey that is not on the page');for(let k=0;k<=Math.min(c.from[1],j.steps.length-1);k++)applyStep(j.steps[k],true)}
    for(let k=0;k<=P.si;k++)applyStep(c.steps[k],false);
    S.step=c.steps[P.si];
  }catch(e){P.err=String(e.message||e);console.error(c.id,e)}
}
/* what the other people can do now: the next step's mover, and the situations that branch off here */
function othersNow(){
  const c=CASES[P.fi],out=[];const nx=c.steps[P.si+1];
  if(nx&&nx.by)out.push({who:nx.by.who,act:nx.by.act,go:[P.fi,P.si+1],next:true});
  CASES.forEach((x,i)=>{if(x.from&&x.from[0]===c.id&&x.from[1]===P.si){const tr=x.trigger||{who:'',act:x.title};out.push({who:tr.who,act:tr.act,go:[i,0]})}});
  if(c.from){const ji=caseById(c.from[0]);if(ji>=0)out.push({who:'',act:'Back to the main journey',go:[ji,c.from[1]],back:true})}
  return out;
}
