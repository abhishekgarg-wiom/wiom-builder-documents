/* Working-prototype kit · flow chart tab: hand-authored inline SVG from data (no library).
   Overview: FLOW.overview {w,h,caption,nodes:[{id,x,y,t:start|step|dia|end,l,go:[case,step],happy}],edges:[[from,to,label,happy,[[x,y]...]]]}.
   One chart per journey is drawn from the journeys and the situations' "from". Click a box to play it. */
const BRAND='#D9008D';
function wrapText(s,max){const w=String(s).split(' ');const out=[];let cur='';for(const x of w){if((cur+' '+x).trim().length>max&&cur){out.push(cur);cur=x}else cur=(cur+' '+x).trim()}if(cur)out.push(cur);return out.slice(0,4)}
function nodeSize(n){if(n.t==='dia')return {w:150,h:70};const k=wrapText(n.l,22).length;return {w:n.w||150,h:n.h||Math.max(48,k*13+18)}}
function svgNode(n){
  const {w,h}=nodeSize(n),x=n.x,y=n.y,cx=x+w/2,cy=y+h/2,col=n.happy?BRAND:'currentColor';
  let shape;
  if(n.t==='dia')shape=`<polygon points="${cx},${y} ${x+w},${cy} ${cx},${y+h} ${x},${cy}" fill="var(--fc-bg)" stroke="${col}" stroke-width="1.5"/>`;
  else if(n.t==='start')shape=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h/2}" fill="var(--fc-bg)" stroke="${col}" stroke-width="1.5"/>`;
  else if(n.t==='end')shape=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="var(--fc-bg)" stroke="${col}" stroke-width="3"/>`;
  else if(n.t==='sit')shape=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="var(--fc-bg)" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/>`;
  else shape=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="var(--fc-bg)" stroke="${col}" stroke-width="1.5"/>`;
  const lines=wrapText(n.l,n.t==='dia'?16:22),lh=13,y0=cy-(lines.length-1)*lh/2+4;
  return `<g class="fcn ${n.go?'go':''}" ${n.go?`data-fcgo="${esc(n.go[0])}|${n.go[1]}" tabindex="0" role="button"`:''}><title>${esc(n.l)}</title>${shape}${lines.map((l,i)=>`<text x="${cx}" y="${y0+i*lh}" text-anchor="middle" font-size="${n.t==='sit'?11:12}" fill="currentColor">${esc(l)}</text>`).join('')}</g>`;
}
function anchorTo(n,p){const {w,h}=nodeSize(n);const cx=n.x+w/2,cy=n.y+h/2,dx=p[0]-cx,dy=p[1]-cy;if(Math.abs(dx)/w>=Math.abs(dy)/h)return [dx>0?n.x+w:n.x,cy];return [cx,dy>0?n.y+h:n.y]}
function svgEdge(A,B,label,happy,via){
  const ca=[A.x+nodeSize(A).w/2,A.y+nodeSize(A).h/2],cb=[B.x+nodeSize(B).w/2,B.y+nodeSize(B).h/2];
  const pts=[anchorTo(A,via&&via.length?via[0]:cb),...(via||[]),anchorTo(B,via&&via.length?via[via.length-1]:ca)];
  const col=happy?BRAND:'currentColor',d='M'+pts.map(p=>p.join(',')).join(' L');
  let si=0,best=-1;for(let i=0;i<pts.length-1;i++){const len=Math.hypot(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1]);if(len>best){best=len;si=i}}
  const m=[(pts[si][0]+pts[si+1][0])/2,(pts[si][1]+pts[si+1][1])/2],vert=pts[si][0]===pts[si+1][0];
  return `<path d="${d}" fill="none" stroke="${col}" stroke-width="${happy?2:1.2}" marker-end="url(#${happy?'ah':'an'})"/>`+(label?`<text x="${m[0]+(vert?6:0)}" y="${m[1]-5}" text-anchor="${vert?'start':'middle'}" font-size="11" fill="currentColor" class="elab">${esc(label)}</text>`:'');
}
function svgWrap(w,h,inner,cap,id){
  return `<figure class="fc" data-chart="${esc(id)}"><div class="fcs"><svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" role="img" aria-label="${esc(cap)}"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="${BRAND}"/></marker><marker id="an" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>${inner}</svg></div><figcaption>${esc(cap)}</figcaption></figure>`;
}
function chartOverview(){
  const O=FLOW.overview||{nodes:[],edges:[],w:600,h:200,caption:''},k=O.sx||1,nodes=O.nodes.map(n=>({...n,x:Math.round(n.x*k)}));
  const N=Object.fromEntries(nodes.map(n=>[n.id,n]));
  const inner=O.edges.filter(e=>N[e[0]]&&N[e[1]]).map(([a,b,l,h,v])=>svgEdge(N[a],N[b],l,h,v&&v.map(p=>[Math.round(p[0]*k),p[1]]))).join('')+nodes.map(svgNode).join('');
  return svgWrap(O.w,O.h,inner,O.caption||'All journeys: decisions as diamonds, the main path in brand colour, end states in bold boxes. Click a box to play it.','overview');
}
function journeySits(jid){const m=new Map();CASES.forEach(c=>{if(c.from&&c.from[0]===jid){if(!m.has(c.from[1]))m.set(c.from[1],[]);m.get(c.from[1]).push(c.id)}});return [...m.entries()].sort((a,b)=>a[0]-b[0])}
function chartJourney(jid){
  const c=CASES[caseById(jid)],nodes=[],edges=[],X0=10,DX=170;
  nodes.push({id:'st',x:X0,y:20,t:'start',l:c.when,go:[jid,0]});
  c.steps.forEach((s,i)=>nodes.push({id:'s'+i,x:X0+(i+1)*DX,y:20,l:s.title,go:[jid,i],happy:1}));
  nodes.push({id:'en',x:X0+(c.steps.length+1)*DX,y:20,t:'end',l:c.ends,happy:1,w:170,h:60});
  edges.push(['st','s0','',1]);c.steps.forEach((s,i)=>edges.push(['s'+i,i<c.steps.length-1?'s'+(i+1):'en','',1]));
  let cx=X0,maxY=120;
  for(const [a,ids] of journeySits(jid)){
    const cols=Math.min(3,ids.length),rows=Math.ceil(ids.length/cols),fw=cols*160+10,top=140;
    ids.forEach((id,k)=>{const x=CASES[caseById(id)];nodes.push({id:'x'+id,x:cx+5+(k%cols)*160,y:top+Math.floor(k/cols)*66,w:150,h:56,t:'sit',l:x.title,go:[id,0]})});
    edges.push(['s'+a,'x'+ids[0],'if unusual',0,[[X0+(a+1)*DX+75,top-40],[cx+80,top-40]]]);
    cx+=fw+20;maxY=Math.max(maxY,top+rows*66);
  }
  const W=Math.max(cx,X0+(c.steps.length+2)*DX+40),H=maxY+20,N=Object.fromEntries(nodes.map(n=>[n.id,n]));
  const inner=edges.map(([a,b,l,h,v])=>svgEdge(N[a],N[b],l,h,v)).join('')+nodes.map(svgNode).join('');
  return svgWrap(W,H,inner,`${c.title}: the steps left to right on the brand line; dashed boxes are the unusual situations that branch off at the step above them. Click any box to play it.`,jid);
}
/* today's journey, from the brief: steps left to right, where it breaks in red, what goes wrong in dashed boxes below */
const PAIN='#D92130';
function chartToday(){
  const tf=(BRIEF&&BRIEF.today_flow)||{steps:[]},st=tf.steps||[],X0=10,DX=180,nodes=[],edges=[];
  nodes.push({id:'st',x:X0,y:40,t:'start',l:'Start',w:150,h:76});
  st.forEach((s,i)=>nodes.push({id:'s'+i,x:X0+(i+1)*DX,y:40,l:(s.who?s.who+': ':'')+s.l,pain:s.pain,w:160,h:76}));
  nodes.push({id:'en',x:X0+(st.length+1)*DX,y:40,t:'end',l:tf.end||'Done',w:160,h:76});
  edges.push(['st','s0','',0]);st.forEach((s,i)=>edges.push(['s'+i,i<st.length-1?'s'+(i+1):'en','',0]));
  let maxY=170;
  (tf.branches||[]).forEach((b,k)=>{const x=X0+(b.at+1)*DX,id='b'+k;
    const same=(tf.branches||[]).slice(0,k).filter(q=>q.at===b.at).length;
    nodes.push({id,x,y:200+same*96,t:'sit',l:b.l,w:160,h:64});edges.push(['s'+b.at,id,'if '+b.if,0]);maxY=Math.max(maxY,200+same*96+80)});
  const N=Object.fromEntries(nodes.map(n=>[n.id,n]));
  const painBox=n=>{if(!n.pain)return svgNode(n);const {w,h}=nodeSize(n);return svgNode(n).replace(/stroke="currentColor" stroke-width="1.5"/,`stroke="${PAIN}" stroke-width="2.5"`)+wrapText('Breaks: '+n.pain,24).map((l,i)=>`<text x="${n.x+w/2}" y="${n.y+h+14+i*13}" text-anchor="middle" font-size="11" fill="${PAIN}">${esc(l)}</text>`).join('')};
  const inner=edges.map(([a,b,l,h])=>svgEdge(N[a],N[b],l,h)).join('')+nodes.map(painBox).join('');
  const W=X0+(st.length+2)*DX+20;
  return svgWrap(W,maxY+40,inner,tf.caption||'Today\'s journey as the customer lives it. Red boxes are where it breaks; dashed boxes are what happens when a step goes wrong. Nothing here is the new design.','today');
}
let chartTab=(typeof BRIEF!=='undefined'&&BRIEF.today_flow&&(BRIEF.today_flow.steps||[]).length&&MODE==='review1')?'today':'overview';
function renderChart(){
  const hasToday=BRIEF&&BRIEF.today_flow&&(BRIEF.today_flow.steps||[]).length;
  if(chartTab==='today'&&!hasToday)chartTab='overview';
  $('chartTabs').innerHTML=(hasToday?`<button class="${chartTab==='today'?'on':''}" data-chart-tab="today">Today</button>`:'')+`<button class="${chartTab==='overview'?'on':''}" data-chart-tab="overview">${hasToday?'New: all journeys':'Overview'}</button>`+JOURNEYS().map(c=>`<button class="${chartTab===c.id?'on':''}" data-chart-tab="${esc(c.id)}">${esc(c.title)}</button>`).join('');
  $('chartBody').innerHTML=chartTab==='today'?chartToday():chartTab==='overview'?chartOverview():chartJourney(chartTab);
}
function openChart(){renderChart();$('chart').hidden=false}
function closeChart(){$('chart').hidden=true}
