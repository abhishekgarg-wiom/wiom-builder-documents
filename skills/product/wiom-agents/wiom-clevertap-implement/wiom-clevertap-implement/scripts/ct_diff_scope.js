#!/usr/bin/env node
/**
 * ct_diff_scope.js — what does this feature branch add or change, for CleverTap purposes?
 *
 * Usage:
 *   node ct_diff_scope.js --repo <app repo> --base <ref, e.g. origin/development> [--head HEAD]
 *        [--out <scope.json>] [--md <scope.md>] [--gate]
 *
 * Reads `git diff <merge-base(base, head)>..<head>` (Kotlin / Java, tests excluded) and lists:
 *   screens       new or changed composables named *Screen / *Sheet / *Dialog / *Host / *Content / *Overlay
 *   routes        route strings added (navigation)
 *   actions       ViewModel entry points added or changed (fun on…/handle…/submit…/confirm…/assign…)
 *   api_calls     repository / API calls added (…Repository.x( / …Api.x( / …Service.x()
 *   analytics     tracking lines added or removed (analytics.track, track…(, Events., EventProps.,
 *                 SheetNames., entry-source constants): what the developer already did
 *   files         changed source files
 * These are the candidate moments for the agent (SKILL.md D3). It is a lead list, not a verdict:
 * the agent reads the code at each one.
 *
 * --gate (advisory CI): exit 2 when the branch adds screens or API calls but changes no analytics
 * line and has no analytics/specs/<feature>/ct_spec.csv; prints why. Exit 0 otherwise.
 */
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const argv = process.argv.slice(2);
const a = {};
for (let i = 0; i < argv.length; i++) if (argv[i].startsWith('--')) a[argv[i].slice(2)] = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : true;
if (!a.repo || !a.base) { console.error('need --repo and --base'); process.exit(2); }
const REPO = path.resolve(a.repo);
const HEAD = a.head || 'HEAD';
const git = cmd => execSync(`git -C "${REPO}" ${cmd}`, { encoding: 'utf8', maxBuffer: 256 * 1024 * 1024 });

const mb = git(`merge-base ${a.base} ${HEAD}`).trim();
const files = git(`diff --name-status ${mb} ${HEAD}`).split('\n').filter(Boolean).map(l => { const [s, ...p] = l.split('\t'); return { status: s[0], path: p[p.length - 1] }; });
const src = files.filter(f => /\.(kt|java)$/.test(f.path) && !/[\\/](test|androidTest)[\\/]/.test(f.path) && f.status !== 'D');
const diff = src.length ? git(`diff -U0 ${mb} ${HEAD} -- ${src.map(f => `"${f.path}"`).join(' ')}`) : '';

const out = { base: a.base, merge_base: mb.slice(0, 9), head: git(`rev-parse --short ${HEAD}`).trim(), branch: a.head ? String(a.head).replace(/^origin\//, '') : git('rev-parse --abbrev-ref HEAD').trim(),
  files: src.map(f => `${f.status} ${f.path}`), screens: [], routes: [], actions: [], api_calls: [], analytics: [] };
let file = '', line = 0;
const seen = new Set();
const push = (k, v) => { const key = k + v.name + v.at; if (!seen.has(key)) { seen.add(key); out[k].push(v); } };
for (const raw of diff.split('\n')) {
  if (raw.startsWith('+++ b/')) { file = raw.slice(6); continue; }
  const h = raw.match(/^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@\s*(.*)$/);
  if (h) { line = +h[1]; const ctx = h[2] || '';
    // Changes inside an existing function: the hunk header names it.
    const fnCtx = ctx.match(/fun\s+(\w+)/);
    if (fnCtx && /^(on|handle|submit|confirm|assign|accept|decline|start|resolve|retry|cancel|open|show)/.test(fnCtx[1])) push('actions', { name: fnCtx[1], at: `${file}:${line}`, change: 'changed' });
    if (fnCtx && /(Screen|Sheet|Dialog|Host|Content|Overlay)$/.test(fnCtx[1])) push('screens', { name: fnCtx[1], at: `${file}:${line}`, change: 'changed' });
    continue; }
  if (!raw.startsWith('+') && !raw.startsWith('-')) continue;
  if (raw.startsWith('+++') || raw.startsWith('---')) continue;
  const added = raw[0] === '+';
  const t = raw.slice(1);
  const at = `${file}:${added ? line : '-'}`;
  if (added) {
    let m;
    if ((m = t.match(/fun\s+(\w+(?:Screen|Sheet|Dialog|Host|Content|Overlay))\s*\(/))) push('screens', { name: m[1], at, change: 'added' });
    if ((m = t.match(/fun\s+((?:on|handle|submit|confirm|assign|accept|decline|start|resolve|retry|cancel|open|show)\w*)\s*\(/))) push('actions', { name: m[1], at, change: 'added' });
    if ((m = t.match(/route\s*=\s*"([^"]+)"|composable\(\s*"([^"]+)"|const val \w*ROUTE\w*\s*=\s*"([^"]+)"/))) push('routes', { name: m[1] || m[2] || m[3], at, change: 'added' });
    for (const c of t.matchAll(/\b(\w*(?:Repository|Api|Service))\.(\w+)\s*\(/g)) if (!/^(log|analytics)$/i.test(c[1])) push('api_calls', { name: `${c[1]}.${c[2]}`, at, change: 'added' });
  }
  // Tracking calls and analytics constants only (not settings keys or comments).
  if (/analytics\.track|\btrack[A-Z]\w*\(|\bEvents\.[A-Z_]+|\bEventProps\.[A-Z_]+|\bSheetNames\.[A-Z_]+|ENTRY_SOURCE|entry_source/.test(t) && !/^\s*(\/\/|\/\*|\*)/.test(t))
    out.analytics.push({ change: added ? 'added' : 'removed', line: t.trim().slice(0, 160), at });
  if (added) line++;
}

// A spec counts only if it is in the analysed head, not just in whatever is checked out.
const isSpec = (() => { try { return /ct_spec\.csv/.test(git(`ls-tree -r --name-only ${HEAD} -- analytics/specs`)); } catch { return false; } })();
out.summary = { files: out.files.length, screens: out.screens.length, routes: out.routes.length, actions: out.actions.length, api_calls: out.api_calls.length, analytics_lines: out.analytics.length, has_ct_spec: isSpec };
if (a.out) fs.writeFileSync(a.out, JSON.stringify(out, null, 2));
if (a.md) {
  const sec = (title, rows, f) => [`### ${title} (${rows.length})`, ...(rows.length ? rows.map(f) : ['- none']), ''];
  fs.writeFileSync(a.md, [`## Branch scope: ${out.branch} vs ${a.base} (merge-base ${out.merge_base})`, '',
    ...sec('Screens / sheets / dialogs', out.screens, r => `- \`${r.name}\` (${r.change}) — ${r.at}`),
    ...sec('Routes', out.routes, r => `- \`${r.name}\` — ${r.at}`),
    ...sec('Actions', out.actions, r => `- \`${r.name}\` (${r.change}) — ${r.at}`),
    ...sec('API / repository calls added', out.api_calls, r => `- \`${r.name}\` — ${r.at}`),
    ...sec('Analytics lines already changed on the branch', out.analytics, r => `- ${r.change}: \`${r.line}\` — ${r.at}`)].join('\n'));
}
console.log(JSON.stringify(out.summary));
if (a.gate && (out.screens.length || out.api_calls.length) && !out.analytics.length && !isSpec) {
  console.error('CT gate (advisory): this branch adds screens or API calls but no CleverTap change and no analytics/specs/<feature>/ct_spec.csv. Run the wiom-clevertap-implement skill before UAT.');
  process.exit(2);
}
