#!/usr/bin/env node
// Serves the files allow-listed in serve/publish.txt to AI agents over plain HTTP.
// Every content route sits behind a secret path segment: /<ACCESS_TOKEN>/...
// No dependencies; see serve/README.md.

const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

const REPO_ROOT = path.resolve(__dirname, '..');
const PUBLISH_LIST = path.join(__dirname, 'publish.txt');
const ENTRY_POINT = 'context/context-index.md';

// ---- Allowlist -------------------------------------------------------------

function readRules() {
  const includes = [];
  const excludes = [];
  for (const raw of fs.readFileSync(PUBLISH_LIST, 'utf8').split('\n')) {
    const line = raw.replace(/#.*$/, '').trim();
    if (!line) continue;
    if (line.startsWith('!')) excludes.push(line.slice(1).trim());
    else includes.push(line);
  }
  return { includes, excludes };
}

// "!_archive/" or "!.DS_Store" match that name anywhere in the path;
// "!context/foo/" (a slash before the end) matches that path prefix from the repo root.
function isExcluded(rel, excludes) {
  const segments = rel.split('/');
  return excludes.some((rule) => {
    const bare = rule.replace(/\/$/, '');
    if (bare.includes('/')) return rel === bare || rel.startsWith(bare + '/');
    return segments.includes(bare);
  });
}

function walk(absDir, out) {
  for (const entry of fs.readdirSync(absDir, { withFileTypes: true })) {
    if (entry.isSymbolicLink()) continue;
    const abs = path.join(absDir, entry.name);
    if (entry.isDirectory()) walk(abs, out);
    else if (entry.isFile()) out.push(abs);
  }
}

function buildPublishedList() {
  const { includes, excludes } = readRules();
  const found = new Set();
  for (const rule of includes) {
    const abs = path.resolve(REPO_ROOT, rule);
    if (!abs.startsWith(REPO_ROOT + path.sep)) throw new Error(`publish.txt: "${rule}" is outside the repo`);
    if (!fs.existsSync(abs)) {
      console.warn(`publish.txt: "${rule}" does not exist, skipping`);
      continue;
    }
    const files = [];
    if (fs.lstatSync(abs).isDirectory()) walk(abs, files);
    else files.push(abs);
    for (const f of files) found.add(path.relative(REPO_ROOT, f).split(path.sep).join('/'));
  }
  return [...found]
    .filter((rel) => !isExcluded(rel, excludes))
    .sort((a, b) => (a === ENTRY_POINT ? -1 : b === ENTRY_POINT ? 1 : a.localeCompare(b)))
    .map((rel) => {
      const content = fs.readFileSync(path.join(REPO_ROOT, rel), 'utf8');
      const heading = (content.match(/^#\s+(.+)$/m) || [])[1] || '';
      return { rel, content, heading: heading.trim(), bytes: Buffer.byteLength(content) };
    });
}

const files = buildPublishedList();

if (process.argv.includes('--list')) {
  for (const f of files) console.log(f.rel);
  console.log(`\n${files.length} files published`);
  process.exit(0);
}

// ---- Server ----------------------------------------------------------------

const TOKEN = process.env.ACCESS_TOKEN;
if (!TOKEN || TOKEN.length < 16) {
  console.error('ACCESS_TOKEN must be set (16+ characters). Refusing to start.');
  process.exit(1);
}

const byPath = new Map(files.map((f) => [f.rel, f]));

function tokenMatches(candidate) {
  const a = Buffer.from(candidate);
  const b = Buffer.from(TOKEN);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

function encodePath(rel) {
  return rel.split('/').map(encodeURIComponent).join('/');
}

function llmsTxt(base) {
  const lines = [
    '# Wiom context',
    '',
    '> Grounding documents for AI agents reasoning about Wiom: what is true about the company, market, settled tradeoffs and vocabulary, and how to decide what to build.',
    '',
    `Start with \`${ENTRY_POINT}\`: it gives the routing table, load order and precedence. If in doubt, load the whole set; \`${base}/all.md\` returns every file below in one response.`,
    '',
    '## Files',
    '',
  ];
  for (const f of files) {
    const label = f.heading ? `${f.rel}: ${f.heading}` : f.rel;
    lines.push(`- [${label}](${base}/${encodePath(f.rel)}) (${(f.bytes / 1024).toFixed(1)} KB)`);
  }
  return lines.join('\n') + '\n';
}

function allMd() {
  return files.map((f) => `<!-- file: ${f.rel} -->\n\n${f.content.trimEnd()}\n`).join('\n\n');
}

const server = http.createServer((req, res) => {
  res.setHeader('X-Robots-Tag', 'noindex, nofollow, noarchive');
  res.setHeader('Referrer-Policy', 'no-referrer');
  res.setHeader('X-Content-Type-Options', 'nosniff');

  const send = (status, body, type = 'text/plain; charset=utf-8') => {
    res.writeHead(status, { 'Content-Type': type, 'Cache-Control': status === 200 ? 'private, max-age=300' : 'no-store' });
    res.end(req.method === 'HEAD' ? undefined : body);
  };

  if (req.method !== 'GET' && req.method !== 'HEAD') return send(405, 'Method not allowed\n');

  const pathname = (req.url || '/').split('?')[0];
  if (pathname === '/robots.txt') return send(200, 'User-agent: *\nDisallow: /\n');
  if (pathname === '/healthz') return send(200, 'ok\n');

  const [, token = '', ...rest] = pathname.split('/');
  if (!tokenMatches(token)) return send(404, 'Not found\n');

  let rel;
  try {
    rel = rest.map(decodeURIComponent).join('/');
  } catch {
    return send(404, 'Not found\n');
  }

  const proto = (req.headers['x-forwarded-proto'] || 'http').split(',')[0].trim();
  const base = `${proto}://${req.headers.host}/${token}`;

  if (rel === '' || rel === 'llms.txt') return send(200, llmsTxt(base));
  if (rel === 'all.md') return send(200, allMd(), 'text/markdown; charset=utf-8');

  const file = byPath.get(rel);
  if (!file) return send(404, 'Not found\n');
  return send(200, file.content, rel.endsWith('.md') ? 'text/markdown; charset=utf-8' : 'text/plain; charset=utf-8');
});

const port = Number(process.env.PORT) || 8080;
server.listen(port, () => console.log(`Serving ${files.length} files on :${port}`));
