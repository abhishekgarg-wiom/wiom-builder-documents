/* dc_harness.js: a small local stand-in for the claude.ai canvas runtime (the boards' ./support.js), so a board can be
   opened and tested in a browser outside claude.ai. Copy it next to the boards as support.js.

   It does only what the kit's boards use: the <x-dc> body as a template, {{ expr }} in text and attributes,
   <sc-for list as>, <sc-if value>, onClick / onChange bindings, and a DCLogic class whose setState draws again.
   It is not the real runtime: the canvas viewer in claude.ai stays the place a reviewer uses the boards.

   With #dc-harness-test in the link it drives a decision card by itself: it notes which option's phone shows, taps
   every option pill in turn, and writes what it saw as JSON into <pre id="dc-harness-out"> (read it with Chrome's
   --dump-dom; checks/test_review_canvas.py does). */
(function () {
  class DCLogic {
    constructor(props) { this.props = props || {}; this.state = {}; }
    setState(next) { this.state = Object.assign({}, this.state, next); if (this.__draw) this.__draw(); }
  }
  const ONE = /^\s*\{\{([\s\S]+?)\}\}\s*$/, ANY = /\{\{([\s\S]+?)\}\}/g;
  function ev(expr, scope) {
    try { return new Function('__s', 'with(__s){return (' + expr + ')}')(scope); } catch (e) { return undefined; }
  }
  function text(t, scope) { return t.replace(ANY, (_, e) => { const v = ev(e, scope); return v == null ? '' : String(v); }); }
  function walk(node, scope, out) {
    if (node.nodeType === 3) { out.push(document.createTextNode(text(node.nodeValue, scope))); return; }
    if (node.nodeType !== 1) return;
    const tag = node.tagName.toLowerCase();
    if (tag === 'helmet') return;
    if (tag === 'sc-for') {
      const m = ONE.exec(node.getAttribute('list') || ''); const list = m ? ev(m[1], scope) : [];
      const as = node.getAttribute('as') || 'item';
      (list || []).forEach((item, i) => { const s = Object.create(scope); s[as] = item; s.index = i; node.childNodes.forEach((c) => walk(c, s, out)); });
      return;
    }
    if (tag === 'sc-if') {
      const raw = node.getAttribute('value') || ''; const m = ONE.exec(raw);
      if (m && ev(m[1], scope)) {
        const kids = []; node.childNodes.forEach((c) => walk(c, scope, kids));
        kids.forEach((k) => { if (k.nodeType === 1) k.setAttribute('data-dc-if', m[1].trim()); out.push(k); });
      }
      return;
    }
    const el = document.createElement(tag); let val;
    for (const a of node.attributes) {
      const m = ONE.exec(a.value);
      if (m && /^on/i.test(a.name)) {
        const fn = ev(m[1], scope); const type = a.name.slice(2).toLowerCase();
        if (typeof fn === 'function') { el.addEventListener(type === 'change' ? 'input' : type, fn); el.setAttribute('data-dc-on', type); }
      } else if (a.name === 'value' && m) { val = ev(m[1], scope); }
      else el.setAttribute(a.name, ANY.test(a.value) ? text(a.value, scope) : a.value);
      ANY.lastIndex = 0;
    }
    node.childNodes.forEach((c) => { const kids = []; walk(c, scope, kids); kids.forEach((k) => el.appendChild(k)); });
    if (val !== undefined) el.value = val == null ? '' : String(val);
    out.push(el);
  }
  function start() {
    const root = document.querySelector('x-dc'); const src = document.querySelector('script[type="text/x-dc"]');
    if (!root || !src) return;
    const tpl = root.cloneNode(true);
    const helmet = tpl.querySelector('helmet'); if (helmet) helmet.querySelectorAll('style,link').forEach((x) => document.head.appendChild(x.cloneNode(true)));
    let props = {}; try { props = JSON.parse(src.getAttribute('data-props') || '{}'); } catch (e) {}
    const Component = new Function('DCLogic', src.textContent + '\n;return Component;')(DCLogic);
    const c = new Component(props);
    c.__draw = () => {
      const vals = Object.assign({}, c.renderVals ? c.renderVals() : {});
      const out = []; tpl.childNodes.forEach((n) => walk(n, vals, out));
      root.replaceChildren(...out);
    };
    if (c.componentDidMount) c.componentDidMount();
    c.__draw();
    window.__dc = c;
    if (location.hash === '#dc-harness-test') test(root);
  }
  function seen(root) {
    const hash = (t) => { let h = 0; for (let i = 0; i < t.length; i++) h = (h * 31 + t.charCodeAt(i)) | 0; return (h >>> 0).toString(16); };
    const shown = [...root.querySelectorAll('[data-dc-if]')].map((e) => ({ if: e.getAttribute('data-dc-if'), html: hash(e.outerHTML),
      text: e.textContent.replace(/\s+/g, ' ').trim().slice(0, 200) }));
    const t = root.textContent.replace(/\s+/g, ' ');
    return { shown, status: (t.match(/Your pick: [A-Z]+, .*?(?=Something new|$)|Not picked yet[^)]*\)/) || [''])[0].trim() };
  }
  function test(root) {
    const res = { before: seen(root), taps: [] };
    const n = root.querySelectorAll('a[data-dc-on="click"]').length;
    for (let i = 0; i < n; i++) {
      const pill = root.querySelectorAll('a[data-dc-on="click"]')[i];
      const label = pill.textContent.trim();
      pill.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
      res.taps.push(Object.assign({ pill: label }, seen(root)));
    }
    const pre = document.createElement('pre'); pre.id = 'dc-harness-out'; pre.textContent = JSON.stringify(res);
    document.body.appendChild(pre);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
