/* dc_logic_test.js CARD.dc.html REPLY.dc.html: runs a decision card and the reply board logic outside the canvas
   (a stub DCLogic and localStorage), so the kit test can check a pick, the shared store and the reply text. */
const fs=require('fs');
function load(f){const t=fs.readFileSync(f,'utf8');const m=t.match(/<script type="text\/x-dc" data-dc-script[^>]*>([\s\S]*?)<\/script>/);
  const store={};global.localStorage={getItem:k=>store[k]||null,setItem:(k,v)=>{store[k]=v}};global.__store=store;
  const src='class DCLogic{constructor(p){this.props=p||{};this.state={}}setState(n){this.state=Object.assign({},this.state,n)}}\n'+m[1]+'\n;Component';
  return eval(src)}
const Card=load(process.argv[2]);const c=new Card({});c.componentDidMount();let v=c.renderVals();
console.log('card status:',v.status,'show:',JSON.stringify(v.show));v.opts[1].pick({preventDefault(){}});v=c.renderVals();
console.log('after pick b:',v.status,JSON.stringify(v.show));v.setNote({target:{value:'Keep it short'}});
const store=JSON.stringify(global.__store);
const Rep=load(process.argv[3]);Object.assign(global.__store,JSON.parse(store));const r=new Rep({});r.componentDidMount();let rv=r.renderVals();
console.log('---reply after read---\n'+rv.text);rv.answers[0].pick({});rv=r.renderVals();console.log('---answer---\n'+rv.text.split('\n').slice(-1)[0]);
const r2=new Rep({});r2.state.picks={};let v2=r2.renderVals();v2.acceptRest({});v2=r2.renderVals();console.log('---accept rest---\n'+v2.text.split('\n').slice(3,6).join('\n'));
