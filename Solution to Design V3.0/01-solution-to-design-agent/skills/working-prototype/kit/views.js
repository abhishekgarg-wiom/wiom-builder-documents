/* Working-prototype kit · views: the phones (Wiom app, WhatsApp, lock screen, SMS) drawn from the player's state. */
/* Wiom logo and system glyphs (from the Wiom app). */
const SVG={
logo:`<svg viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg"><rect width="40" height="40" rx="20" fill="#fff"/><path fill-rule="evenodd" clip-rule="evenodd" fill="#D9008D" d="M12.81 12.32a.86.86 0 1 1-1.72 0 .86.86 0 0 1 1.72 0Zm1.92 11.77c-.48.35-1.04.6-1.62.75a5.6 5.6 0 0 1-1.82.12 5.6 5.6 0 0 1-1.79-.5c-.17-.09-.35-.17-.5-.27l-.4-.26-.2-.15c-.33-.26-.64-.5-.93-.83a5.67 5.67 0 0 1-1.5-3.47 5.73 5.73 0 0 1 2.72-5.12c.15-.08.3-.17.46-.24l.33-.15.47-.17.24-.07c.29-.07.55-.14.81-.17a5.95 5.95 0 0 1 3.88.56c.59.27 1.14.6 1.66.99l.37.28c.24.19.47.38.7.58.12.1.23.2.34.29.91.8 1.77 1.64 2.61 2.46l1.26 1.24c.42.41.84.8 1.27 1.18.85.76 1.76 1.44 2.72 1.89.48.22.98.38 1.48.45.5.06 1 .03 1.5-.08.25-.06.5-.14.74-.24l.36-.17.35-.2c.29-.18.6-.36.83-.6.2-.16.38-.35.55-.55.16-.2.31-.42.44-.64.12-.23.24-.46.32-.71.08-.25.16-.5.2-.76l.03-.3c.02-.13.04-.27.03-.39 0-.4.03-.7-.05-1.06-.05-.27-.13-.52-.23-.77-.08-.19-.15-.38-.31-.64-.15-.22-.31-.45-.5-.65-.17-.2-.38-.38-.6-.56l-.17-.13-.17-.12-.18-.11-.18-.11a3.86 3.86 0 0 0-1.58-.56 5.8 5.8 0 0 0-3 .44 6.13 6.13 0 0 1 3.47-.86l.48.05.34.06.34.09c.14.03.27.08.4.13l.33.14.32.16.26.15c.26.18.52.37.75.59.23.21.44.46.64.71.11.15.23.31.32.48.15.24.29.51.39.82.08.31.16.62.2.94.02.27.06.53.05.8l-.02.38c-.03.33-.1.65-.19.97-.09.32-.21.62-.36.92-.06.11-.11.22-.18.33l-.13.21-.14.2c-.2.27-.42.52-.67.75-.12.11-.25.21-.38.32l-.17.12a4.3 4.3 0 0 1-.6.37 5.9 5.9 0 0 1-1.6.59c-.32.09-.66.15-1 .18-.34.03-.68.02-1.02-.01-.67-.07-1.32-.26-1.92-.52-.2-.09-.4-.19-.59-.3-.28-.15-.54-.33-.8-.5-.52-.36-1-.74-1.47-1.14-.46-.4-.9-.81-1.33-1.23l-1.28-1.25c-.83-.83-1.67-1.65-2.53-2.42l-.32-.29-.33-.28-.33-.28-.16-.13-.16-.12a7.07 7.07 0 0 0-1.37-.85 4.83 4.83 0 0 0-3.02-.54l-.17.04-.1.02-.18.06-.1.03-.18.08c-.13.05-.25.11-.37.17-.47.23-.88.55-1.23.92l-.12.15-.16.22c-.08.13-.15.27-.2.42l-.04.07-.04.1-.07.2-.03.1-.03.09-.04.2c-.04.26-.07.52-.07.78 0 .27.01.54.06.8.03.17.07.33.1.49l.05.15.06.19.08.18.04.1.05.09.1.18.1.17.06.09.11.16.13.16.12.15.14.15.15.14.15.13.17.12.08.07.17.11c.48.29 1.01.49 1.57.62.55.12 1.13.15 1.71.08.56-.06 1.13-.24 1.65-.52Zm13.22 4.18a.86.86 0 1 0 0-1.73.86.86 0 0 0 0 1.73Z"/><circle cx="20" cy="20" r="19.5" stroke="#E8E4F0"/></svg>`,
call:`<svg viewBox="0 0 24 24" fill="none"><path fill="#352D42" d="M6.66 2.01c1.8 0 2.8.9 3 2.7l.3 2.5c.13.93-.17 1.73-.9 2.4l-1.3 1.4a12.5 12.5 0 0 0 5.2 5.1l1.3-1.3c.67-.67 1.5-.94 2.5-.8l2.5.3c1.8.2 2.7 1.17 2.7 2.9v1.8c0 .8-.33 1.5-1 2.1-.6.6-1.33.9-2.2.9-4.47-.33-8.33-2.1-11.6-5.3-3.2-3.2-4.93-7.07-5.2-11.6-.07-.87.2-1.6.8-2.2.6-.6 1.33-.9 2.2-.9h1.7Zm-1.67 1.5c-.4 0-.77.17-1.1.5-.27.27-.4.6-.4 1 .27 4.2 1.87 7.77 4.8 10.7 2.93 2.93 6.47 4.53 10.6 4.8.4 0 .77-.17 1.1-.5.33-.27.5-.6.5-1v-1.8c0-.87-.47-1.37-1.4-1.5l-2.5-.2c-.47-.07-.87.07-1.2.4l-1.9 1.8c-.1.2-.4.2-.5.1a14.4 14.4 0 0 1-6.9-6.8c0-.2 0-.4.1-.6l1.9-1.8c.33-.33.47-.77.4-1.3l-.3-2.5c-.07-.87-.57-1.3-1.5-1.3h-1.7Z"/></svg>`,
more:`<svg viewBox="0 0 24 24"><path fill="#352D42" d="M12 8a2 2 0 1 0 0-4 2 2 0 0 0 0 4Zm0 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4Zm0 6a2 2 0 1 0 0 4 2 2 0 0 0 0-4Z"/></svg>`,
home:`<svg viewBox="0 0 24 24"><path fill="#A7A1B2" d="M10.8 1.4a2 2 0 0 1 2.4 0l8 5.77a2 2 0 0 1 .8 1.6V20a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V8.77a2 2 0 0 1 .8-1.6l8-5.77ZM4 8.77V20h16V8.77L12 3 4 8.77ZM8 13a1 1 0 0 1 1 1v3a1 1 0 1 1-2 0v-3a1 1 0 0 1 1-1Zm4-2a1 1 0 0 1 1 1v5a1 1 0 1 1-2 0v-5a1 1 0 0 1 1-1Zm4-2a1 1 0 0 1 1 1v7a1 1 0 1 1-2 0v-7a1 1 0 0 1 1-1Z"/></svg>`,
send:`<svg viewBox="0 0 24 24"><path fill="#FAF9FC" d="M4.4 20.4l17.45-7.48c.81-.35.81-1.49 0-1.84L4.4 3.6c-.66-.29-1.39.2-1.39.91L3 9.12c0 .5.37.93.87.99L18 12 3.87 13.88c-.5.07-.87.5-.87 1l.01 4.61c0 .71.73 1.2 1.39.91Z"/></svg>`,
wifi:`<svg viewBox="0 0 16 16"><path fill="#352D42" d="M8 2C5.19 2 2.47 2.94.25 4.67L8 14.33l7.77-9.66A12.4 12.4 0 0 0 8 2Z"/></svg>`,
cell:`<svg viewBox="0 0 16 16"><path fill="#352D42" d="M1.35 14.67 14.68 1.33v13.34H1.35Z"/></svg>`,
batt:`<svg viewBox="0 0 16 16"><path fill="#352D42" d="M11.11 2.67H10V1.33H6v1.34H4.89c-.49 0-.89.4-.89.88v10.23c0 .49.4.89.89.89h6.22c.49 0 .89-.4.89-.89V3.55c0-.48-.4-.88-.89-.88Z"/></svg>`
};
const NOW=()=>S?clock(S.n):clock(0);
function sbar(bg){return `<div class="sbar" style="background:${bg}"><span>${esc(NOW().replace(/ (am|pm)$/,''))}</span><span class="ic">${SVG.wifi}${SVG.cell}${SVG.batt}</span></div>`}
function gbar(bg){return `<div class="gbar" style="background:${bg}"><i></i></div>`}
const kcls=k=>k==='d'&&!M.draft?' isdraft':'';
const isNew=x=>S&&x.n===S.last;

/* ---------- the Wiom app: a chat, or a screen built from blocks ---------- */
let IMGS=null;
const img=id=>{if(!IMGS){try{IMGS=JSON.parse($('imgData').textContent)}catch(e){IMGS={}}}return IMGS[id]||''};
/* a draft screen on a shipped-app capture: the capture fills the phone, the new or changed parts sit on top
   (x, y, w, h in px of the 360 x 784 phone screen; "new": true outlines a part as new or changed) */
function vCapture(sc){
  const ov=pick(sc.over).map(o=>`<div class="capover${o.new?' isnewpart':''}${o.clear?' clear':''}" style="left:${+o.x||0}px;top:${+o.y||0}px;width:${+o.w||328}px;${o.h?`height:${+o.h}px;`:''}">${o.new?'<span class="newtag">New</span>':''}${pick(o.blocks).map(block).join('')}</div>`).join('');
  let extra='';if(S.dialog)extra+=vDialog(S.dialog);if(S.toast)extra+=`<div class="toast">${esc(S.toast)}</div>`;
  return `<div class="capscr"><img class="capimg" alt="${esc(R(sc.alt||'~Today\'s screen'))}" src="${img(sc.capture)}">${ov}</div>`+extra;
}
function vApp(){
  const sc=S.screen;let inner,bg='var(--bg)';
  if(sc&&sc.capture)return vCapture(sc);
  if(sc){inner=vScreen(sc)}else{inner=vChat();bg='#fff'}
  let ov='';
  if(S.dialog)ov+=vDialog(S.dialog);
  if(S.toast)ov+=`<div class="toast">${esc(S.toast)}</div>`;
  return sbar(bg)+`<div class="view">${inner}</div>`+gbar(sc?bg:'var(--chat-canvas)')+ov;
}
function vChat(){
  const c=PAGE.chat||{};
  let h=`<div class="cbar"><span class="av">${SVG.logo}</span><div class="nm"><b>${esc(R(c.name||'~Wiom'))}</b><small>${esc(R(c.status||'~online'))}</small></div><button class="ibtn" data-act="na" aria-label="call">${SVG.call}</button><button class="ibtn" data-act="na" aria-label="more">${SVG.more}</button></div>`;
  h+=`<div class="chat kchat" id="chatScroll">`;
  if(!S.chat.length)h+=`<div class="annot">No message in the chat yet</div>`;
  for(const m of S.chat)h+=bubble(m,'app');
  h+=`</div><div class="comp"><div class="fld"><input disabled placeholder="${esc(R(c.placeholder||'~Type here'))}" aria-label="type"></div><button class="send" data-act="na" aria-label="send">${ms('mic','fill')}</button></div>`;
  return h;
}
function bubble(m,chan){
  const nw=isNew(m)?' isnew':'';
  if(chan==='wa'){
    if(m.user)return `<div class="wamsg user first${nw}"><div class="md pre${kcls(m.k)}">${esc(m.text)}</div><div class="ts">${esc(m.t)}${ms('done_all')}</div></div>`;
    return `<div class="wamsg first${nw}"><div class="md${kcls(m.k)}">${md(m.text)}</div><div class="ts">${esc(m.t)}</div>${m.buttons.map(b=>`<button class="wabtn${kcls(b.k)}" data-tap="${esc(b.raw)}">${ms('open_in_new')}${esc(b.label)}</button>`).join('')}</div>`;
  }
  if(chan==='sms')return `<div class="smsmsg${m.user?' user':''}${nw}"><div class="md${kcls(m.k)}">${md(m.text)}</div><div class="ts">${esc(m.t)}</div></div>`;
  if(m.user)return `<div class="bub user first${nw}"><div class="md${kcls(m.k)}">${esc(m.text)}</div><div class="ts">${esc(m.t)}${ms('done_all')}</div></div>`;
  return `<div class="bub first${nw}"><div class="md${kcls(m.k)}">${md(m.text)}</div><div class="ts">${esc(m.t)}</div>${m.buttons.map(b=>`<button class="cta${kcls(b.k)}" data-tap="${esc(b.raw)}">${esc(b.label)}</button>`).join('')}</div>`;
}
/* blocks: h, h2, p, pl, card, note, row, badge, icon, btn, input, list, img, skeleton, spinner */
function T(t){return `<span class="${kcls(kindOf(t)).trim()}">${esc(R(t))}</span>`}
function block(b){
  if(typeof b==='string')b={type:'p',text:b};
  switch(b.type){
    case 'h':return `<h3 class="h-lg">${T(b.text)}</h3>`;
    case 'h2':return `<h4 class="h-md">${T(b.text)}</h4>`;
    case 'p':return `<p class="p-md">${T(b.text)}</p>`;
    case 'pl':return `<p class="p-lg">${T(b.text)}</p>`;
    case 'card':return `<div class="${b.tone==='brand'?'infocard':'card'}">${b.title?`<div class="vl">${T(b.title)}</div>`:''}${pick(b.rows).map(r=>`<div class="kv"><span class="lb">${T(r[0])}</span><b>${T(r[1])}</b></div>`).join('')}${b.text?`<p>${T(b.text)}</p>`:''}</div>`;
    case 'note':return `<div class="note-${b.tone||'neu'}">${b.icon?ms(b.icon,'fill'):''}<span>${T(b.text)}</span></div>`;
    case 'row':return `<button class="mrow ${b.hl?'hl':''}" data-tap="${esc(b.title)}"><span class="ib ${b.hl?'br':''}">${ms(b.icon||'chevron_right')}</span><span class="t"><b>${T(b.title)}</b>${b.sub?`<small>${T(b.sub)}</small>`:''}</span>${ms('chevron_right','chev')}</button>`;
    case 'badge':return `<span class="badge ${b.tone||'neu'}">${T(b.text)}</span>`;
    case 'icon':return `<div class="ibadge ${b.tone||'brand'}">${ms(b.icon||'check_circle','fill')}</div>`;
    case 'btn':return btn(b);
    case 'input':return `<label class="flabel">${T(b.label)}</label><div class="finput ${b.state||''}"><input disabled value="${esc(R(b.value||''))}" placeholder="${esc(R(b.placeholder||''))}"></div>${b.error?`<p class="ferr">${ms('error')}${T(b.error)}</p>`:''}${b.help?`<p class="helper">${T(b.help)}</p>`:''}`;
    case 'list':return `<ul class="slist">${pick(b.items).map(i=>`<li>${T(i)}</li>`).join('')}</ul>`;
    case 'skeleton':return `<div class="skel line"></div><div class="skel line short"></div><div class="skel line"></div>`;
    case 'img':return `<img class="blockimg" alt="${esc(R(b.alt||'~Today\'s screen'))}" src="${img(b.src)}">`;
    case 'spinner':return `<div class="center"><div class="spin"></div>${b.text?`<p class="p-md">${T(b.text)}</p>`:''}</div>`;
    default:return `<p class="p-md">${T(b.text||'')}</p>`;
  }
}
function btn(b){if(typeof b==='string')b={text:b};return `<button class="btn ${b.kind||'pri'}${b.sm?' sm':''}" data-tap="${esc(b.text)}">${T(b.text)}</button>`}
function vScreen(s){
  let h=s.bar!=null?`<div class="pbar">${s.noBack?'<span style="width:12px"></span>':`<button class="ibtn" data-act="na" aria-label="back">${ms('arrow_back')}</button>`}<h2>${T(s.bar)}</h2></div>`:'';
  h+=`<div class="body">${pick(s.blocks).map(block).join('')}</div>`;
  const f=pick(s.foot);if(f.length)h+=`<div class="foot">${f.map(btn).join('')}</div>`;
  return h;
}
function vDialog(d){return `<div class="dialog-scrim"><div class="dialog">${d.icon?`<div class="ibadge sm ${d.tone||'brand'}">${ms(d.icon,'fill')}</div>`:''}<h3>${T(d.title)}</h3>${pick(d.body).map(t=>`<p>${T(t)}</p>`).join('')}<div class="btns">${pick(d.buttons).map(btn).join('')}</div></div></div>`}

/* ---------- WhatsApp ---------- */
function vWA(){
  const c=PAGE.whatsapp||{};
  let h=sbar('#008069')+`<div class="wahd"><button class="ibtn" data-act="na" aria-label="back">${ms('arrow_back')}</button><span class="av">${SVG.logo}</span><div class="nm"><b>${esc(R(c.name||'~Wiom'))} ${ms('verified','fill')}</b><small>${esc(R(c.status||'~Business account'))}</small></div><button class="ibtn" aria-hidden="true">${ms('videocam')}</button><button class="ibtn" aria-hidden="true">${ms('call')}</button></div><div class="wachat" id="waScroll">`;
  if(!S.wa.length)h+=`<div class="wa-empty">Nothing on WhatsApp yet</div>`;else h+=`<div class="wadate">${esc(R(c.today||'~Today'))}</div>`;
  for(const m of S.wa)h+=bubble(m,'wa');
  h+=`</div><div class="wacomp"><div class="fld">${ms('mood')}<input disabled placeholder="${esc(R(c.placeholder||'~Message'))}" aria-label="WhatsApp message">${ms('attach_file')}</div><button class="send" aria-label="send">${ms('mic','fill')}</button></div>`+gbar('#EFEAE2');
  return h;
}
/* ---------- lock screen with the notifications ---------- */
function vPush(){
  const list=S.push.length?S.push.map(n=>`<button class="notif${isNew(n)?' isnew':''}" data-act="push"><span class="ai">${SVG.logo}</span><span class="hx"><small>${esc(R(PAGE.push_app||'~Wiom'))} · ${esc(n.t)}</small><b class="${kcls(n.kt).trim()}">${esc(n.title)}</b><p class="${kcls(n.kb).trim()}">${esc(n.body)}</p></span></button>`).join(''):`<div class="empty">No notifications yet</div>`;
  return sbar('transparent')+`<div class="clk">${esc(NOW().replace(/ (am|pm)$/,''))}</div><div class="dt">${esc(R(PAGE.date||'~Today'))}</div><div class="nlist">${list}</div><div class="hint">Lock screen: tap a notification to open the app.</div>`+gbar('transparent');
}
/* ---------- SMS ---------- */
function vSMS(){
  let h=sbar('#fff')+`<div class="smshd"><button class="ibtn" data-act="na" aria-label="back">${ms('arrow_back')}</button><span class="sav">${ms('person','fill')}</span><b>${esc(R(PAGE.sms_sender||'~WIOM'))}</b></div><div class="smschat" id="smsScroll">`;
  if(!S.sms.length)h+=`<div class="wa-empty">No SMS yet</div>`;
  for(const m of S.sms)h+=bubble(m,'sms');
  return h+`</div>`+gbar('#fff');
}
const VIEW={app:vApp,wa:vWA,push:vPush,sms:vSMS};
const CH_LABEL={app:'Wiom app',wa:'WhatsApp',push:'Lock screen · notifications',sms:'SMS'};
const CH_SHORT={app:'App',wa:'WhatsApp',push:'Push',sms:'SMS'};
const CH_ICON={app:'smartphone',wa:'chat',push:'notifications',sms:'sms'};
