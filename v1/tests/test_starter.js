// Offline prompt-logic smoke test. This is not a browser or visual test.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '../..');
const html = fs.readFileSync(path.join(root, 'START_HERE.html'), 'utf8');
const elements = {};
for (const match of html.matchAll(/id="([^"]+)"/g)) {
  elements[match[1]] = {value: '', textContent: '', handlers: {},
    addEventListener(event, callback) { this.handlers[event] = callback; },
    focus() { this.focused = true; }, select() { this.selected = true; }};
}
const context = vm.createContext({document: {getElementById: id => elements[id]}});
vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], context);
elements.endpoint.value = 'concept';
elements.prepare.handlers.click();
assert.match(elements.status.textContent, /problem first/);
assert.equal(elements.prompt.value, '');
const literal = '<script>alert(1)</script> Hindi हिन्दी $(echo text)';
elements.problem.value = literal;
elements.success.value = 'Preserve restoration';
elements.constraints.value = 'No extra queue';
elements.repos.value = '/project/app';
for (const endpoint of ['concept', 'design', 'implementation', 'release']) {
  elements.endpoint.value = endpoint;
  elements.prepare.handlers.click();
  assert.ok(elements.prompt.value.includes(literal));
  assert.match(elements.prompt.value, /Success: Preserve restoration/);
  assert.match(elements.prompt.value, /Extra boundaries: No extra queue/);
  assert.match(elements.prompt.value, /Code repository folders: \/project\/app/);
  assert.match(elements.prompt.value, /independent verification/);
}
assert.match(elements.prompt.value, /explicitly recorded authority/);
assert.equal(context.alert, undefined);
for (const match of html.matchAll(/href="([^"]+)"/g)) {
  assert.ok(fs.existsSync(path.join(root, match[1])), `Missing link: ${match[1]}`);
}
assert.ok(!/<script[^>]+src=|https?:\/\//.test(html), 'Starter should have no network dependency');
console.log('PASS: empty input, four endpoints, literal text, optional fields, local links, offline dependencies. Browser/clipboard/download rendering not tested.');
