#!/usr/bin/env node
/**
 * ct_spec_check.js — does the code implement the CleverTap spec, and nothing else?
 *
 * Usage:
 *   node ct_spec_check.js --repo <app repo> --profile <csp|technician|customer>
 *        --spec analytics/specs/<feature>/ct_spec.csv [--base origin/development]
 *        [--out-status <csv>] [--pr-md <md>]
 *
 * Per spec row (Decision NO_EVENT / AUTO are skipped):
 *   - Status CONFLICT / BLOCKED (written by the agent)  -> NEEDS_PM, reason carried as evidence
 *   - otherwise the event must exist in code, sent as an event, and each listed property key
 *     must appear at a callsite of it (by literal key or its constant). Auto-attached keys of
 *     the app profile are not required at the callsite.
 *       PASS     event + every key found            -> Status IMPLEMENTED (new vs base) or ALREADY_DONE
 *       PARTIAL  event found, some keys not seen near a callsite (maybe built in a helper: check)
 *       MISSING  event not sent anywhere
 *   - NEW_ENUM rows: the new enum value must exist and be referenced.
 * Against --base (git ref), the code must not change events outside the spec:
 *   UNPLANNED  an event name added that no spec row names            (FAIL)
 *   REMOVED    an event name present in base and gone now            (FAIL)
 *   TOUCHED    callsites of an event the spec doesn't name changed    (WARN: review)
 * Writes Status / Evidence back into --out-status, and a PR table into --pr-md.
 * Exit 1 on any MISSING / PARTIAL / UNPLANNED / REMOVED.
 */
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync, execSync } = require('child_process');

const argv = process.argv.slice(2);
const a = {};
for (let i = 0; i < argv.length; i++) if (argv[i].startsWith('--')) a[argv[i].slice(2)] = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : true;
if (!a.repo || !a.spec || !a.profile) { console.error('need --repo --profile --spec'); process.exit(2); }
const REPO = path.resolve(a.repo);
const SPEC = path.isAbsolute(a.spec) ? a.spec : path.join(REPO, a.spec);
const CATALOG = path.join(__dirname, 'ct_catalog.js');
const AUTO = {
  csp: ['module', 'screen', 'key', 'location_status', 'location_lat', 'location_lon', 'location_accuracy_m', 'location_fix_age_sec', 'location_is_mock'],
  technician: ['module', 'screen', 'execution_id', 'page', 'flow', 'Role', 'key'],
  customer: ['app_version', 'session_id', 'mobile', 'ad_id', 'unique_id', 'NewVsRepeat', 'cost_breakdown_flow', 'cost_breakdown_flow_source', 'new_offering_slot_selection', 'page_name', 'flow', 'funnel_step', 'key', 'curr_dateTime'],
}[a.profile] || [];

function parse(t) { const rows = []; let r = [], f = '', q = false;
  for (let i = 0; i < t.length; i++) { const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true; else if (c === ',') { r.push(f); f = ''; }
    else if (c === '\n') { r.push(f.replace(/\r$/, '')); rows.push(r); r = []; f = ''; } else f += c; }
  if (f || r.length) { r.push(f); rows.push(r); } return rows.filter(x => x.some(v => v.trim())); }
const q = v => (/[",\r\n]/.test(String(v)) ? '"' + String(v).replace(/"/g, '""') + '"' : String(v));

function catalogOf(dir, label) {
  const out = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'ctcat-')), 'cat.json');
  const r = spawnSync(process.execPath, [CATALOG, '--repo', dir, '--profile', a.profile, '--out', out, '--version', label], { encoding: 'utf8' });
  if (r.status !== 0) { console.error('ct_catalog failed for ' + label + ':\n' + r.stderr); process.exit(3); }
  return JSON.parse(fs.readFileSync(out, 'utf8'));
}
const cur = catalogOf(REPO, 'working tree');
let base = null;
if (a.base) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ctbase-'));
  // Extract with cwd = the temp dir rather than `tar -C <path>`: Git Bash's tar can't parse a Windows path there.
  try { execSync(`git -C "${REPO}" archive ${a.base} | tar -x`, { cwd: dir, stdio: ['ignore', 'ignore', 'pipe'], shell: true }); }
  catch (e) { console.error(`could not extract ${a.base}: ${e.stderr || e.message}`); process.exit(3); }
  base = catalogOf(dir, a.base);
}

// name -> { callsites[], status } ; key -> constants that hold it
const evIndex = c => { const m = new Map();
  for (const e of c.events) m.set(e.name, { callsites: e.callsites, status: e.status, constant: e.constant });
  for (const e of c.raw_events || []) if (!e.pattern) { const x = m.get(e.name) || { callsites: [], status: 'USED_AS_EVENT', constant: '' }; x.callsites = x.callsites.concat([e.at]); m.set(e.name, x); }
  return m; };
const CUR = evIndex(cur), BASE = base ? evIndex(base) : null;
const keyConsts = new Map();
for (const p of cur.props || []) { const k = p.key; if (!keyConsts.has(k)) keyConsts.set(k, []); keyConsts.get(k).push(String(p.constant).split('.').pop()); }
// file:line of a string literal "value" in main (non-test) Kotlin / Java source.
function literalSites(val) {
  try {
    return execSync(`git -C "${REPO}" grep -n -F "\\"${val}\\"" -- "*.kt" "*.java"`, { encoding: 'utf8' })
      .split('\n').filter(l => l && !/[\\/](test|androidTest)[\\/]/.test(l))
      .map(l => { const [f, n] = l.split(':'); return `${path.basename(f)}:${n}`; });
  } catch { return []; }
}
const enumValues = new Map();
for (const [obj, vals] of Object.entries(cur.enums || {})) for (const v of vals) enumValues.set(v.value, { obj, constant: v.constant, refs: v.callsite_count });

const fileCache = {};
const linesOf = f => (fileCache[f] = fileCache[f] || fs.readFileSync(path.join(REPO, f), 'utf8').split('\n'));
function windowAt(at) { const i = at.lastIndexOf(':'); const f = at.slice(0, i), l = +at.slice(i + 1);
  try {
    const L = linesOf(f);
    // From a few lines above the call to the end of its function: never into the next function,
    // which may well carry the very key being checked.
    const out = [];
    for (let k = Math.max(0, l - 4); k < Math.min(L.length, l + 25); k++) {
      if (k >= l && /^\s*(?:(?:private|internal|public|override|protected|suspend|inline)\s+)*fun\s/.test(L[k])) break;
      out.push(L[k]);
    }
    return out.join('\n');
  } catch { return ''; } }
function keyFound(key, text) {
  if (new RegExp('"' + key.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '"').test(text)) return true;
  return (keyConsts.get(key) || []).some(c => new RegExp('\\b' + c + '\\b').test(text));
}
// Is the callsite inside an `onSuccess` branch of its enclosing function? Scans up to the enclosing
// `fun`. If that function is a `track…` helper, its callers are checked one level up instead.
function enclosing(at) {
  const i = at.lastIndexOf(':'); const f = at.slice(0, i), l = +at.slice(i + 1);
  let L; try { L = linesOf(f); } catch { return { ok: false }; }
  let sawSuccess = false;
  for (let k = l - 1; k >= 0 && k >= l - 80; k--) {
    if (/onSuccess|\.isSuccess\b|is Result\.Success|\.fold\(/.test(L[k])) sawSuccess = true;
    const fm = L[k].match(/\bfun\s+(\w+)/);
    if (fm) return { ok: sawSuccess, fn: fm[1], file: f };
  }
  return { ok: sawSuccess };
}
function inSuccessBranch(at) {
  const e = enclosing(at);
  if (e.ok) return true;
  if (e.fn && /^track/.test(e.fn)) {
    const re =new RegExp('\\b' + e.fn + '\\(');
    const hits = [];
    const walk = d => { for (const x of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, x.name);
      if (x.isDirectory()) { if (!/[\\/](test|build|\.git|generated)$/.test(p)) walk(p); }
      else if (/\.kt$/.test(x.name)) { const s = fs.readFileSync(p, 'utf8'); if (re.test(s)) s.split('\n').forEach((ln, n) => { if (re.test(ln) && !/fun\s/.test(ln)) hits.push(path.relative(REPO, p).split(path.sep).join('/') + ':' + (n + 1)); }); } } };
    walk(path.join(REPO, 'feature')); walk(path.join(REPO, 'app'));
    return hits.length > 0 && hits.every(h => enclosing(h).ok);
  }
  return false;
}
const rel = at => { const i = at.lastIndexOf(':'); return path.basename(at.slice(0, i)) + ':' + at.slice(i + 1); };
// Same number of callsites per file (line numbers shift with any edit, so they aren't compared).
const perFile = l => { const m = {}; for (const s of l) { const f = s.slice(0, s.lastIndexOf(':')); m[f] = (m[f] || 0) + 1; } return Object.keys(m).sort().map(k => k + '=' + m[k]).join('|'); };
const sameCallsiteFiles = (x, y) => perFile(x) === perFile(y);

// ── spec rows ──────────────────────────────────────────────────────────────────────────────
const S = parse(fs.readFileSync(SPEC, 'utf8')); const H = S.shift();
for (const c of ['Spec ID', 'Status', 'Check', 'Evidence']) if (!H.includes(c)) H.push(c);
const col = n => H.indexOf(n);
const rows = S.map(r => { while (r.length < H.length) r.push(''); return r; });
const specNames = new Set(rows.map(r => (r[col('Event')] || '').trim()).filter(Boolean));
const results = [];
for (const r of rows) {
  const id = r[col('Spec ID')] || ('#' + (r[col('#')] || '?'));
  const ev = (r[col('Event')] || '').trim();
  const dec = (r[col('Decision')] || '').trim().toUpperCase();
  const status0 = (r[col('Status')] || '').trim();
  let verdict, status, evidence;
  if (!ev || dec === 'NO_EVENT' || dec === 'AUTO') { verdict = 'SKIP'; status = 'SKIP'; evidence = dec === 'AUTO' ? 'covered by auto event' : 'no event'; }
  else if (/^(CONFLICT|BLOCKED)/i.test(status0)) { verdict = 'NEEDS_PM'; status = status0; evidence = status0.replace(/^(CONFLICT|BLOCKED):?\s*/i, ''); }
  else {
    const e = CUR.get(ev);
    if (!e || !e.callsites.length || e.status === 'UNREFERENCED') { verdict = 'MISSING'; status = 'MISSING'; evidence = `"${ev}" is not sent anywhere`; }
    else {
      const props = (r[col('Properties')] || '');
      const must = (r[col('Must-haves')] || '');
      // Keys the agent marked undecided: "…; BLOCKED(flow_version): …" -> not required yet.
      const blockedKeys = ((status0.match(/BLOCKED\(([^)]*)\)/) || [])[1] || '').split(/[,\s]+/).filter(Boolean);
      const keys = props.split(props.includes(';') ? /;/ : /,/).map(x => x.trim().split(/[\s(:=]/)[0])
        // Must-haves marked "(pass explicitly)" must be at the callsite even if the tracker can auto-attach them.
        .concat([...must.matchAll(/([A-Za-z_][A-Za-z0-9_]*)\s*(?:=\s*[\w-]+)?\s*\(pass explicitly\)/g)].map(m => m[1]))
        .filter((k, i, arr) => /^[A-Za-z][A-Za-z0-9_]*$/.test(k) && arr.indexOf(k) === i && !blockedKeys.includes(k))
        .filter(k => !AUTO.includes(k) || new RegExp('\\b' + k + '\\b[^;]*\\(pass explicitly\\)').test(must));
      // Rows scoped to one module ("module=restore") are checked at that module's callsites only.
      const modM = must.match(/module\s*=\s*([a-z_]+)/);
      const scoped = modM ? e.callsites.filter(cs => new RegExp('Module\\.' + modM[1].toUpperCase() + '\\b|"' + modM[1] + '"').test(windowAt(cs))) : [];
      const sites = scoped.length ? scoped : e.callsites;
      const windows = sites.map(windowAt).join('\n');
      const missingKeys = keys.filter(k => !keyFound(k, windows));
      // Outcome rows the agent implemented must fire inside a success branch (CT-M4).
      // Only where the row's moment is an API / server result; a UI-only submit has no success branch.
      if (/outcome/i.test(r[col('Family')] || '') && /^IMPLEMENT/i.test(status0) && /(\bAPI\b|server|returns|success|confirms)/i.test(r[col('Fires When')] || '')) {
        const early = sites.filter(cs => !inSuccessBranch(cs));
        if (early.length) missingKeys.push('fires outside a success branch at ' + early.map(rel).join(', ') + ' (CT-M4)');
      }
      let enumNote = '';
      if (dec === 'NEW_ENUM') {
        const m = props.match(/:\s*([a-z0-9_]+)\s*\+new value/);
        const val = m && m[1];
        const ev2 = val && enumValues.get(val);
        // Fallback: many values live outside the profile's enum objects (feature-level
        // `const val X = "value"`, or a literal at the callsite). Accept the literal in main source.
        const lit = !ev2 && val ? literalSites(val) : [];
        if (!val) { missingKeys.push('enum value not named in Properties (write `key (type): value +new value`)'); }
        else if (!ev2 && lit.length) enumNote = ` · "${val}" at ${lit.slice(0, 2).join(', ')} (not in an enum object)`;
        else if (!ev2) { missingKeys.push(`enum value ${val} not defined`); }
        else if (!ev2.refs) { missingKeys.push(`enum ${ev2.obj}.${ev2.constant} defined but never used`); }
        else enumNote = ` · ${ev2.obj}.${ev2.constant}`;
      }
      const isNew = BASE ? !(BASE.get(ev) && sameCallsiteFiles(BASE.get(ev).callsites, e.callsites)) : null;
      const where = sites.slice(0, 3).map(rel).join(', ') + (sites.length > 3 ? ` (+${sites.length - 3})` : '');
      if (missingKeys.length) { verdict = 'PARTIAL'; status = 'PARTIAL'; evidence = `${where}; not met: ${missingKeys.join('; ')}`; }
      else {
        verdict = 'PASS';
        // The agent's own classification wins (it read the code at the row's moment); else infer from base.
        const base0 = status0.split(';')[0].trim().toUpperCase();
        status = base0.startsWith('IMPLEMENT') ? 'IMPLEMENTED' : base0 === 'ALREADY_DONE' ? 'ALREADY_DONE' : isNew === false ? 'ALREADY_DONE' : 'IMPLEMENTED';
        const blockedPart = (status0.match(/;\s*(BLOCKED.*)$/i) || [])[1];
        if (blockedPart) status += '; ' + blockedPart;
        evidence = where + enumNote;
      }
    }
  }
  // Status is the agent's classification: only promoted on a pass (IMPLEMENT -> IMPLEMENTED), or filled
  // when the agent left it blank. The check's own verdict goes in Check, so a re-run never loses intent.
  if (!status0 || verdict === 'PASS' || verdict === 'SKIP') r[col('Status')] = verdict === 'PASS' || verdict === 'SKIP' ? status : status0 || status;
  r[col('Check')] = verdict; r[col('Evidence')] = evidence;
  results.push({ id, ev, dec, verdict, status: verdict === 'PASS' || verdict === 'SKIP' || verdict === 'NEEDS_PM' ? status : verdict, evidence });
}

// ── outside the spec, vs base ───────────────────────────────────────────────────────────────
const outside = [];
if (BASE) {
  for (const [n, e] of CUR) if (!BASE.has(n) && !specNames.has(n) && e.status !== 'UNREFERENCED') outside.push({ kind: 'UNPLANNED', name: n, note: 'new event not in the spec: ' + e.callsites.slice(0, 2).map(rel).join(', ') });
  for (const [n, e] of BASE) if (!CUR.has(n) && e.status !== 'UNREFERENCED') outside.push({ kind: 'REMOVED', name: n, note: 'event present in base, gone now' });
  for (const [n, e] of CUR) { const b = BASE.get(n); if (b && !specNames.has(n) && !sameCallsiteFiles(b.callsites, e.callsites)) outside.push({ kind: 'TOUCHED', name: n, note: `callsites changed (${b.callsites.length} -> ${e.callsites.length}); not in the spec, review` }); }
}

// ── outputs ─────────────────────────────────────────────────────────────────────────────────
if (a['out-status']) fs.writeFileSync(path.isAbsolute(a['out-status']) ? a['out-status'] : path.join(REPO, a['out-status']), [H, ...rows].map(r => r.map(q).join(',')).join('\r\n') + '\r\n');
const count = v => results.filter(x => x.verdict === v).length;
const fails = results.filter(x => x.verdict === 'MISSING' || x.verdict === 'PARTIAL').length + outside.filter(x => x.kind !== 'TOUCHED').length;
if (a['pr-md']) {
  const md = [];
  md.push(`**Spec check:** ${fails ? 'FAIL' : 'PASS'}${a.base ? ` (vs \`${a.base}\`)` : ''} · ${results.filter(x => x.status.startsWith('IMPLEMENTED')).length} implemented · ${results.filter(x => x.status.startsWith('ALREADY_DONE')).length} already in code · ${count('NEEDS_PM')} need the PM · ${count('SKIP')} no event · ${count('MISSING') + count('PARTIAL')} missing/partial`);
  md.push('', '| Spec ID | Event | Status | Where / why |', '|---|---|---|---|');
  for (const x of results) md.push(`| ${x.id} | ${x.ev ? '`' + x.ev + '`' : '—'} | ${x.status.split(':')[0]} | ${x.evidence.replace(/\|/g, '/')} |`);
  if (outside.length) { md.push('', '**Outside the spec**', ''); for (const o of outside) md.push(`- ${o.kind} \`${o.name}\`: ${o.note}`); }
  fs.writeFileSync(a['pr-md'], md.join('\n') + '\n');
}
for (const x of results) console.log(`${x.verdict.padEnd(9)} ${x.id.padEnd(12)} ${x.ev.padEnd(28)} ${x.status.split(':')[0]}  ${x.evidence.slice(0, 110)}`);
for (const o of outside) console.log(`${o.kind.padEnd(9)} ${''.padEnd(12)} ${o.name.padEnd(28)} ${o.note}`);
console.log(JSON.stringify({ rows: results.length, pass: count('PASS'), partial: count('PARTIAL'), missing: count('MISSING'), needs_pm: count('NEEDS_PM'), skip: count('SKIP'), unplanned: outside.filter(o => o.kind === 'UNPLANNED').length, removed: outside.filter(o => o.kind === 'REMOVED').length, touched: outside.filter(o => o.kind === 'TOUCHED').length, result: fails ? 'FAIL' : 'PASS' }));
process.exit(fails ? 1 : 0);
