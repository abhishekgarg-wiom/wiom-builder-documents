export const meta = {
  name: 'generate-workflow-context',
  description: 'Build, migrate, refresh or test a workflow context folder (core, stage cards, issues) against the ten questions, with leads-not-fixes safeguards',
  whenToUse: 'Creating, refreshing, migrating or testing context/02-workflow-context/<slug>/ in wiom-builder-documents',
  phases: [
    { title: 'Scope', detail: 'stages, decision points, interfaces' },
    { title: 'Cards', detail: 'per stage: write, check, apply change set' },
    { title: 'Issues', detail: 'merge, confirm, grade, write' },
    { title: 'Core', detail: 'write core, check against cards, apply' },
    { title: 'Tidy', detail: 'citations out, budgets, lint (mechanical tags only)' },
    { title: 'Test', detail: 'three problems per round; leads -> re-derived change sets -> exact apply -> check' },
    { title: 'Record', detail: 'provenance' },
  ],
}

// ======================================================================= args
const A = args || {}
const MODE = A.mode || 'generate'                     // generate | migrate | refresh | evaluate
const SLUG = A.slug, TITLE = A.title || A.slug
const PFX = (A.issuePrefix || SLUG || 'WF').toUpperCase().replace(/[^A-Z0-9]+/g, '')
const DIR = A.folder, SRC = A.src, CTX = A.ctx, SKILL = A.skillDir
if (!SLUG || !DIR || !SRC || !CTX || !SKILL) throw new Error('args need slug, folder, src, ctx, skillDir')
const USING = A.usingDoc || `${CTX}/02-workflow-context/USING-WORKFLOW-CONTEXT.md`
const TEMPLATE = `${SKILL}/TEMPLATE.md`, RUBRIC = `${SKILL}/RUBRIC.md`, VOCAB = `${SKILL}/VOCABULARY.md`
const LINT = `${SKILL}/scripts/lint-folder.sh`
const TERMS = `${CTX}/00-global-context/Wiom-Operational-Terminology.md`
const MAINT = `${DIR}/_maintainer`
const V2 = A.v2Dir || `${MAINT}/v2`                   // migrate: the previous folder, copied here by the orchestrator
const MAX_ROUNDS = A.maxRounds || 4, PER_ROUND = A.problemsPerRound || 3
const SONNET = 'sonnet', HAIKU = 'haiku'              // Opus = the inherited session model

const CODE = `Code: read-only snapshots of the DEPLOYED branches under ${SRC}/ (${A.shas || 'refs in provenance'}).
Facts come from code and config only. Never use specs, OS docs, PRDs, or docs/ and *.md files in repos as facts or
intent. Cite code as repo/path:line.`
const WRITE_RULES = `Follow ${TEMPLATE} (format, the ten questions, what goes in) and ${VOCAB} (terms, labels, severity,
switch states, set phrasings, plain writing: short words, active voice, name who acts). Terms: ${TERMS} wins on every
word. Decision level only: information flow (who sees or hears what, when), never copy, screens, links or routing.
Intent from code only. Never call behaviour "fixed" or "required".`
const scope = files => `WRITE SCOPE: you may create or edit ONLY ${files}. Do not create, edit, move or delete any other
file, and do not touch ${SKILL}/, any PLAN or SPEC file, context-index.md, or any run log.`

// one retry on a dead agent; null = failed twice
const run = async (p, o) => (await agent(p, o)) ?? (await agent(p, { ...o, label: `${o.label}:retry` }))
const pad = n => String(n).padStart(2, '0')

// ======================================================================= schemas
const STAGES = { type: 'object', properties: {
  stages: { type: 'array', items: { type: 'object', properties: {
    n: { type: 'number' }, slug: { type: 'string' }, title: { type: 'string' },
    boundary: { type: 'string' }, decisionPoints: { type: 'string' }, systems: { type: 'string' },
    precedentsToCheck: { type: 'string' }, v2Source: { type: 'string' } },
    required: ['n', 'slug', 'title', 'boundary', 'decisionPoints', 'systems', 'precedentsToCheck'] } },
  interfaces: { type: 'string' } }, required: ['stages', 'interfaces'] }
const CHANGES = { type: 'object', properties: {
  checked: { type: 'number' },
  changes: { type: 'array', items: { type: 'object', properties: {
    file: { type: 'string' }, old: { type: 'string', description: 'exact current text (empty only to append under a heading)' },
    new: { type: 'string' }, under: { type: 'string', description: 'heading to append under when old is empty' },
    why: { type: 'string' }, codeLocation: { type: 'string' } },
    required: ['file', 'old', 'new', 'why', 'codeLocation'] } },
  rejected: { type: 'array', items: { type: 'object', properties: { lead: { type: 'string' }, reason: { type: 'string' } },
    required: ['lead', 'reason'] } },
  issues: { type: 'array', items: { type: 'object', properties: {
    title: { type: 'string' }, stage: { type: 'string' }, what: { type: 'string' }, codeLocation: { type: 'string' },
    changesDecision: { type: 'boolean' } }, required: ['title', 'stage', 'what', 'codeLocation', 'changesDecision'] } } },
  required: ['checked', 'changes', 'rejected', 'issues'] }
const APPLIED = { type: 'object', properties: { results: { type: 'array', items: { type: 'object', properties: {
  index: { type: 'number' }, applied: { type: 'boolean' }, note: { type: 'string' } }, required: ['index', 'applied', 'note'] } } },
  required: ['results'] }
const CHECKED = { type: 'object', properties: { results: { type: 'array', items: { type: 'object', properties: {
  index: { type: 'number' }, ok: { type: 'boolean' }, reason: { type: 'string' } }, required: ['index', 'ok', 'reason'] } } },
  required: ['results'] }
const ISSUELIST = { type: 'object', properties: { issues: { type: 'array', items: { type: 'object', properties: {
  id: { type: 'string' }, title: { type: 'string' }, stage: { type: 'string' }, what: { type: 'string' },
  codeLocation: { type: 'string' }, mergedFrom: { type: 'string' } },
  required: ['id', 'title', 'stage', 'what', 'codeLocation'] } } }, required: ['issues'] }
const GRADED = { type: 'object', properties: { written: { type: 'number' },
  severities: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' },
    severity: { type: 'string', enum: ['Critical', 'High', 'Medium', 'Low', 'builder-note', 'rejected'] } },
    required: ['id', 'severity'] } } }, required: ['written', 'severities'] }
const SCEN = { type: 'object', properties: { problems: { type: 'array', items: { type: 'object', properties: {
  id: { type: 'string' }, voice: { type: 'string' }, statement: { type: 'string' } }, required: ['id', 'voice', 'statement'] } } },
  required: ['problems'] }
const QS = ['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8', 'Q9', 'Q10']
const GRADE = { type: 'object', properties: {
  scores: { type: 'object', properties: Object.fromEntries(QS.map(q => [q, { type: 'number' }])), required: QS },
  accuracy: { type: 'boolean' }, roomToRedesign: { type: 'boolean' },
  cardsRead: { type: 'array', items: { type: 'string' } },
  leads: { type: 'array', items: { type: 'object', properties: {
    question: { type: 'string' }, file: { type: 'string' }, section: { type: 'string' },
    folderSaysOrLacks: { type: 'string' }, codeLocation: { type: 'string' }, searched: { type: 'string' },
    severity: { type: 'string', enum: ['critical', 'major', 'minor'] },
    changesDecision: { type: 'boolean' }, why: { type: 'string' }, newIssue: { type: 'boolean' } },
    required: ['question', 'file', 'section', 'folderSaysOrLacks', 'codeLocation', 'searched', 'severity', 'changesDecision', 'why', 'newIssue'] } },
  summary: { type: 'string' } }, required: ['scores', 'accuracy', 'roomToRedesign', 'cardsRead', 'leads', 'summary'] }

// ======================================================================= safe change pipeline
// Change sets are applied EXACTLY by a constrained applier; a second agent then checks each changed sentence
// against code, and failures are reverted. Used for card checks, the core check, and test fixes.
const agentFacing = `${DIR}/00-core.md, ${DIR}/issues.md, ${DIR}/stages/*.md`
async function applyAndCheck(changes, tag, phaseName) {
  if (!changes.length) return { applied: 0, reverted: 0 }
  const byFile = {}
  changes.forEach((c, i) => (byFile[c.file] = byFile[c.file] || []).push({ ...c, index: i }))
  const results = await parallel(Object.entries(byFile).map(([file, cs]) => async () => {
    const short = file.split('/').pop()
    const ap = await run(`
Apply these changes to ${file} EXACTLY. For each: find the "old" text verbatim and replace it with "new"; if "old" is
empty, add "new" at the end of the section under heading "under". Do not add, cut or reword anything else. If the old
text isn't there verbatim, don't apply it; report it. ${scope(file)}
${JSON.stringify(cs.map(c => ({ index: c.index, old: c.old, new: c.new, under: c.under || '' })), null, 1)}`,
      { label: `apply:${tag}:${short}`, phase: phaseName, model: SONNET, schema: APPLIED })
    const done = new Set((ap?.results || []).filter(r => r.applied).map(r => r.index))
    const toCheck = cs.filter(c => done.has(c.index))
    if (!toCheck.length) return { applied: 0, reverted: 0 }
    const ck = await run(`
Check each changed text in ${file} against the code. ${CODE}
For each: is the NEW text true of the code at the location given (read that code and the code around it)? Does it
keep every fact the old text had that is still true? Does it follow ${VOCAB}? Default to not ok when unsure.
${JSON.stringify(toCheck.map(c => ({ index: c.index, old: c.old, new: c.new, codeLocation: c.codeLocation })), null, 1)}`,
      { label: `check:${tag}:${short}`, phase: phaseName, schema: CHECKED })
    const bad = toCheck.filter(c => ck && ck.results.some(r => r.index === c.index && !r.ok))
    if (bad.length) await run(`
Revert these changes in ${file}: replace each "new" text with its "old" text exactly (if "old" is empty, delete the
"new" text). Nothing else. ${scope(file)}
${JSON.stringify(bad.map(c => ({ new: c.new, old: c.old })), null, 1)}`,
      { label: `revert:${tag}:${short}`, phase: phaseName, model: SONNET })
    return { applied: toCheck.length - bad.length, reverted: bad.length }
  }))
  return results.filter(Boolean).reduce((a, r) => ({ applied: a.applied + r.applied, reverted: a.reverted + r.reverted }), { applied: 0, reverted: 0 })
}

// lint: run the script; fix ONLY mechanical error tags; never change meaning
const lint = (phaseName, label) => run(`
Run: bash ${LINT} ${DIR} ${TERMS}
Fix ONLY lines tagged CODEREF, TERM, SWITCH, LABEL, SEVERITY, LINK or HEADING, with the smallest edit that clears the
tag and keeps the meaning: replace a retired term with its replacement from ${TERMS} §8; turn a code reference into the
owning system's name; use a switch state or label from ${VOCAB}; cite a Critical issue as "(Critical)"; fix a link or a
heading name. Do NOT act on BUDGET, PASSIVE, LONGWORD or ABSOLUTE lines. Do not change any fact. Run the script again
and return its final output. ${scope(agentFacing)}`,
  { label: label || 'lint', phase: phaseName, model: SONNET })

// budgets: Opus proposes cuts of decision-free detail only; Opus approves each; Sonnet applies exactly
async function budgets(phaseName, tag) {
  const over = await run(`Run: bash ${LINT} ${DIR} ${TERMS} — return only the BUDGET lines, verbatim, or the word none.`,
    { label: `budget-scan:${tag}`, phase: phaseName, model: HAIKU })
  if (!over || !/BUDGET:/.test(over)) return
  const prop = await run(`
These files are over their word budgets:\n${over}\nPropose cuts as a change set (old → new) that bring each file under
budget. Cut ONLY detail that changes no decision under ${RUBRIC} ("How the grader decides"): copy, screen detail, field
or event names, repeated identifiers or sentences, wordiness. Never cut what an actor is told and when, a rule, a timer,
a money effect, who handles a case, an intent label and its signal, an issue citation, an unknown, or an interface row.
Write nothing yourself.`, { label: `budget-propose:${tag}`, phase: phaseName, schema: CHANGES })
  if (!prop || !prop.changes.length) return
  const ok = await run(`
Approve or reject each proposed cut. Reject any cut that removes a fact a solution decision could depend on (see
${RUBRIC}, "How the grader decides"). Default to reject when unsure.
${JSON.stringify(prop.changes.map((c, i) => ({ index: i, file: c.file, old: c.old, new: c.new })), null, 1)}`,
    { label: `budget-approve:${tag}`, phase: phaseName, schema: CHECKED })
  const approved = prop.changes.filter((c, i) => ok && ok.results.some(r => r.index === i && r.ok))
  const byFile = {}
  approved.forEach(c => (byFile[c.file] = byFile[c.file] || []).push(c))
  await parallel(Object.entries(byFile).map(([file, cs]) => () => run(`
Apply these approved cuts to ${file} EXACTLY (old → new). Nothing else. ${scope(file)}
${JSON.stringify(cs.map(c => ({ old: c.old, new: c.new })), null, 1)}`,
    { label: `budget-apply:${tag}:${file.split('/').pop()}`, phase: phaseName, model: SONNET })))
}

// ======================================================================= build
let stages = [], interfaces = '', harvested = []
const card = s => `${DIR}/stages/${pad(s.n)}-${s.slug}.md`

if (MODE === 'generate' || MODE === 'migrate' || MODE === 'refresh') {
  phase('Scope')
  const plan = await run(`
Plan the stages of the "${TITLE}" workflow context folder at ${DIR}, per ${TEMPLATE} ("Layout": stages follow the
journey a case takes). ${CODE}
${MODE === 'migrate' ? `This is a migration: the previous folder is in ${V2}/ (00-core.md, stages/, issues.md). Keep its
stage split unless a change clearly serves the ten questions better; give each stage its previous card in v2Source.` : ''}
${MODE === 'refresh' ? `This is a refresh: keep the existing stages in ${DIR}/stages/. The changed code is listed in
${A.driftFile}; ${MAINT}/sources.md maps claims to code. Return only the stages whose claims the changed code touches.` : ''}
${MODE === 'generate' ? `Start from the workflow's profile in ${A.inventoryProfile} (search "${SLUG}") and these hints:
${JSON.stringify(A.stageHints || [])}; seed terms ${JSON.stringify(A.seedTerms || [])}. Treat them as leads; confirm in code.` : ''}
For each stage give: n, slug, title, boundary (entry and exit states), decision points, the systems and client apps
involved, and precedents to check (sibling modules or other workflows that may already meet a similar need). Also
list the workflow's interfaces (in / out / shared, other workflow, what crosses, record and owner). Write nothing.`,
    { label: 'scope', phase: 'Scope', schema: STAGES })
  stages = plan.stages.map(s => ({ ...s, slug: s.slug.replace(/^\d+[-_]/, '') }))
  interfaces = plan.interfaces
  log(`Scope: ${stages.length} stages: ${stages.map(s => s.slug).join(', ')}`)
  const stageList = stages.map(s => `${pad(s.n)}-${s.slug}: ${s.title} — ${s.boundary}`).join('\n')

  phase('Cards')
  const cardResults = await pipeline(stages,
    s => run(`
${MODE === 'migrate' ? `Rewrite the previous stage card ${V2}/stages/${s.v2Source || '(match by stage)'} into the v3 format at ${card(s)}.
The previous card was checked against code; keep its facts unless code shows them wrong. Move copy, screen, link,
routing and analytics detail out of the card into ${MAINT}/builder-notes.md (append, under the stage name). Add the
decision-point and information-flow table. Apply the vocabulary and plain-writing rules throughout. Read code where the
previous card is thin on what the ten questions need for this stage.` :
MODE === 'refresh' ? `Update the stage card ${card(s)} in place for the changed code listed in ${A.driftFile}; keep everything else.` :
`Write the stage card ${card(s)} for the "${TITLE}" workflow, reading the code yourself.`}
${WRITE_RULES} ${CODE}
STAGE ${s.n} ${s.title}. Boundary: ${s.boundary}. Decision points: ${s.decisionPoints}. Systems and apps: ${s.systems}.
Precedents to check: ${s.precedentsToCheck}. All stages (for upstream and downstream):\n${stageList}
Read each client app at information-flow level: what each actor sees or hears and when, what they can do, and where
that differs from what the server knows. Don't infer what an app shows from what the server sends; read the app.
Use the ten headings of "Stage cards" in ${TEMPLATE}, in order. After each factual sentence you write or change, put
its source as [[src: repo/path:line]] (a later step moves these out). Write to about 1,800 words, not counting the
markers; hard cap 2,000. ${scope(card(s) + ', ' + MAINT + '/builder-notes.md')}
Return a short note: the facts you were least sure of, and every defect you found in code that changes a decision.`,
      { label: `write:${s.slug}`, phase: 'Cards' }),
    (note, s) => note == null ? null : run(`
Check the stage card ${card(s)} against the code. ${CODE} Write nothing; return a change set.
(a) CLAIMS: is every factual claim and [[src]] citation true of the code? Check absolutes ("only", "never", "none") and
comparisons in both directions, on every surface. The writer was least sure of: ${note}
(b) GAPS: for every decision point (${s.decisionPoints}), every actor and every state inside the boundary
(${s.boundary}), does the card answer each of its ten headings? Add each missing fact that could change a decision, as
a change with old empty and "under" = the heading.
(c) RULES: ${VOCAB} (terms, labels, switch states, set phrasings, active voice, short words) and ${TEMPLATE}. Copy,
link or routing detail belongs in builder notes.
Each change: file ${card(s)}, exact old text, new text, why, code location. Also list decision-changing code defects
as issues.`, { label: `check:${s.slug}`, phase: 'Cards', schema: CHANGES }),
    async (cs, s) => {
      if (!cs) return null
      harvested.push(...cs.issues)
      const r = await applyAndCheck(cs.changes.map(c => ({ ...c, file: card(s) })), s.slug, 'Cards')
      return { s, ...r }
    })
  log(`Cards: ${cardResults.filter(Boolean).length}/${stages.length}; issues harvested ${harvested.length}`)

  phase('Issues')
  const FRAG = `${MAINT}/.frag`
  const merged = await run(`
Build the issue list for ${DIR}/issues.md. Sources: ${MODE === 'migrate' ? `the previous issues in ${V2}/issues.md (keep their ISS ids) and ` : MODE === 'refresh' ? `the current ${DIR}/issues.md (keep its ids) and ` : ''}
these issues found while writing the cards:\n${JSON.stringify(harvested)}
Merge duplicates (same underlying behaviour). Keep existing ids; give new issues the next free ISS-${PFX}-NN ids.
Assign each a stage from: ${stages.map(s => `${pad(s.n)}-${s.slug}`).join(', ')}. Write nothing.`,
    { label: 'issues-merge', phase: 'Issues', schema: ISSUELIST })
  const pool = merged ? merged.issues : []
  const batches = []
  for (let i = 0; i < pool.length; i += 20) batches.push(pool.slice(i, i + 20))
  const graded = await parallel(batches.map((b, bi) => () => run(`
For each issue below: confirm it in code (${CODE}); decide whether it changes a decision (${RUBRIC}, "How the grader
decides"); grade it on the severity scale in ${VOCAB} (Critical only for a trust or permission gap, money paid wrongly
or twice, or a corrupted record). Write each confirmed decision-level issue in the issues.md entry format of
${TEMPLATE}: Critical, High and Medium entries to ${FRAG}/${pad(bi)}-<Severity>.md (for example ${FRAG}/${pad(bi)}-High.md),
Low ones as table rows to ${FRAG}/${pad(bi)}-Low.md, and defects that change no decision to ${FRAG}/${pad(bi)}-builder.md.
Status: confirmed / needs prod data / suspected. Mark issues the code refutes as rejected and write nothing for them.
${WRITE_RULES} ${scope(FRAG + '/' + pad(bi) + '-*.md')}
${JSON.stringify(b, null, 1)}`, { label: `issues:${bi + 1}`, phase: 'Issues', schema: GRADED })))
  const sevs = graded.filter(Boolean).flatMap(g => g.severities)
  await run(`
Assemble ${DIR}/issues.md from the fragments in ${FRAG}/ with shell commands (cat), without rewriting them: a header
(title "${TITLE}: issues", "Status: DRAFT", one paragraph on how to read it: by stage, the severity scale from ${VOCAB},
the statuses), then "## Critical" (all *-Critical.md, in file-name order), "## High", "## Medium", then "## Low" as a table
(| ID | Stage | Issue | Status |) from *-Low.md. Append all *-builder.md to ${MAINT}/builder-notes.md. Then delete ${FRAG}.
${scope(DIR + '/issues.md, ' + MAINT + '/builder-notes.md, ' + FRAG)}`, { label: 'issues-assemble', phase: 'Issues', model: HAIKU })
  log(`Issues: ${pool.length} candidates; ${JSON.stringify(sevs.reduce((m, x) => (m[x.severity] = (m[x.severity] || 0) + 1, m), {}))}`)

  phase('Core')
  await run(`
Write ${DIR}/00-core.md per ${TEMPLATE} ("00-core.md": eleven numbered sections). ${WRITE_RULES}
Sources: the cards in ${DIR}/stages/ and ${DIR}/issues.md${MODE === 'migrate' ? `, and the previous core ${V2}/00-core.md
(keep what is still right)` : ''}. Interfaces found while scoping:\n${interfaces}
The journey table links every card. Cite Critical issues as "ISS-${PFX}-NN (Critical)". Write to about 3,600 words; hard
cap 4,000. Put [[src: repo/path:line]] after any fact not already sourced in a card. ${scope(DIR + '/00-core.md')}`,
    { label: 'core-write', phase: 'Core' })
  const coreCheck = await run(`
Check ${DIR}/00-core.md against the stage cards and ${DIR}/issues.md, and against code where they disagree. ${CODE}
Look for: merged facts; intent labels or values that differ from the card; states missing from §4; severities that
differ from issues.md; unknowns the cards answer; interfaces the cards mention but §7 lacks; ${VOCAB} rules.
Write nothing; return a change set (file ${DIR}/00-core.md).`, { label: 'core-check', phase: 'Core', schema: CHANGES })
  if (coreCheck) await applyAndCheck(coreCheck.changes.map(c => ({ ...c, file: `${DIR}/00-core.md` })), 'core', 'Core')

  phase('Tidy')
  await run(`
Move every [[src: ...]] marker out of ${DIR}/00-core.md and ${DIR}/stages/*.md into ${MAINT}/sources.md: for each file a
section listing "claim (a short quote of the sentence) → repo/path:line". Then delete the markers from the folder files,
changing nothing else. ${scope(agentFacing + ', ' + MAINT + '/sources.md')}`, { label: 'sources-out', phase: 'Tidy', model: HAIKU })
  await budgets('Tidy', 'build')
  await lint('Tidy')
}

// ======================================================================= test
phase('Test')
const rounds = [], seen = []
let stall = 0
for (let r = 1; r <= MAX_ROUNDS; r++) {
  const sc = await run(`
Write ${PER_ROUND} problem statements about the Wiom workflow "${TITLE}" (inventory slug ${SLUG}) that a solving agent
would receive. You have NOT seen, and must NOT open, anything under ${DIR}. Ground yourself in the profile in
${A.inventoryProfile} (search "${SLUG}") and in ${CTX}/00-global-context/ and ${CTX}/01-solution-context/. Follow
"Problem mix" in ${RUBRIC}: the voice of the person who raises it, a problem not a solution, 2-4 sentences. Round ${r}.
Don't repeat or paraphrase these:\n${seen.map(s => '- ' + s).join('\n') || '(none)'}`,
    { label: `problems:r${r}`, phase: 'Test', model: SONNET, schema: SCEN })
  if (!sc) { log('Problem author failed twice; stopping'); break }
  sc.problems.forEach(p => seen.push(`${p.voice}: ${p.statement}`))
  const graded = await pipeline(sc.problems,
    p => run(`
You are the solving agent for a Wiom problem. Read ${USING} first and follow it.
You may read ONLY: ${USING}; ${DIR}/00-core.md; the cards in ${DIR}/stages/ you judge relevant (list them);
${DIR}/issues.md; files under ${CTX}/00-global-context/ and ${CTX}/01-solution-context/ (not _archive). Never open
${MAINT}, code, or any other file. You have no data; write the queries you would run.
PROBLEM (${p.voice}): ${p.statement}
Answer Q1-Q10 from ${USING}, then give the options and recommendation it asks for. List FACTS RELIED ON, with the file
and section for each, and the cards you read. Write no files.`,
      { label: `solve:r${r}:${p.id}`, phase: 'Test' }),
    (ans, p) => ans == null ? null : run(`
Grade a workflow context folder by how well it let a solving agent answer the ten questions. Rubric: ${RUBRIC} (read
it, especially "How the grader decides" and "What the grader reports"). The solver could read only ${DIR} (not
_maintainer) and the global context. You have the code (${CODE}). Check every fact the solver relied on, its
assumptions and its open questions against code. Score Q1-Q10 for what the FOLDER enabled, plus the accuracy and
room-to-redesign checks. Report each folder fault as a LEAD: the file, section, what the folder says or lacks, the
code location, what you searched, severity, whether it changes a decision and why. Do NOT write replacement text.
Write no files.
PROBLEM: ${p.statement}\nSOLVER'S ANSWER:\n${ans}`,
      { label: `grade:r${r}:${p.id}`, phase: 'Test', schema: GRADE, effort: 'high' }))
  const gs = graded.filter(Boolean)
  const leads = gs.flatMap(g => g.leads)
  const critical = leads.filter(l => l.severity === 'critical' && l.changesDecision).length
  const okProblem = g => QS.every(q => g.scores[q] >= 2) && g.accuracy && g.roomToRedesign
  const mean = gs.reduce((a, g) => a + QS.reduce((b, q) => b + g.scores[q], 0) / QS.length, 0) / Math.max(gs.length, 1)
  const lintOut = await run(`Run: bash ${LINT} ${DIR} ${TERMS} — return only the last line of its output, verbatim.`,
    { label: `lint-count:r${r}`, phase: 'Test', model: HAIKU })
  const lintClean = /\b0 error/.test(lintOut || '')
  const pass = gs.length === sc.problems.length && gs.every(okProblem) && critical === 0 && lintClean
  rounds.push({ round: r, problems: seen.slice(-sc.problems.length), mean: Math.round(mean * 100) / 100,
    minPerQ: Object.fromEntries(QS.map(q => [q, Math.min(...gs.map(g => g.scores[q]))])),
    accuracy: gs.map(g => g.accuracy), roomToRedesign: gs.map(g => g.roomToRedesign), problemsPassing: gs.filter(okProblem).length,
    critical, major: leads.filter(l => l.severity === 'major').length, minor: leads.filter(l => l.severity === 'minor').length,
    lintClean, cardsRead: gs.map(g => g.cardsRead), pass, fixesApplied: false })
  log(`Round ${r}: mean ${mean.toFixed(2)}, ${gs.filter(okProblem).length}/${gs.length} problems pass, critical ${critical}, lint ${lintClean ? 'clean' : 'not clean'} -> ${pass ? 'PASS' : 'fail'}`)
  if (pass) break
  const prev = rounds[rounds.length - 2]
  stall = prev && !(mean > prev.mean || critical < prev.critical) ? stall + 1 : 0
  const last = r === MAX_ROUNDS || stall >= 2
  // ---- fixes: leads -> re-derived change sets (no grader wording) -> exact apply -> check -> revert failures
  const byFile = {}
  leads.forEach(l => { const f = (l.file || 'folder').split(/[;,(]/)[0].trim(); (byFile[f] = byFile[f] || []).push(l) })
  const sets = await parallel(Object.entries(byFile).map(([f, ls]) => () => run(`
An independent test flagged possible faults in the workflow context folder ${DIR}. You get only WHERE to look, not
what to write. For each lead, read the code at the location given and the code around it (${CODE}), and decide
yourself whether the folder is wrong, or missing a fact that changes a decision. If it is, write the correction as a
change set. Search ALL of ${agentFacing} for every place the same fact appears, and include a change for each. Never cut a
fact to save space; remove a fact only when code shows it is wrong. A detail that changes no decision is not a folder
change; skip it. A new code defect that changes a decision goes in "issues". Reject a lead when the code doesn't support
it, and say why. ${WRITE_RULES} Write nothing yourself.
LEADS (file ${f}):\n${JSON.stringify(ls.map(l => ({ question: l.question, file: l.file, section: l.section,
  folderSaysOrLacks: l.folderSaysOrLacks, codeLocation: l.codeLocation, severity: l.severity })), null, 1)}`,
    { label: `fix:r${r}:${f.split('/').pop() || 'folder'}`, phase: 'Test', schema: CHANGES })))
  const allChanges = sets.filter(Boolean).flatMap(s => s.changes)
  const newIssues = sets.filter(Boolean).flatMap(s => s.issues).filter(i => i.changesDecision)
  if (newIssues.length) allChanges.push(...((await run(`
Confirm these new issues in code (${CODE}). For each real one, write its full issues.md entry per ${TEMPLATE} with the next
free ISS-${PFX}-NN id after the highest in ${DIR}/issues.md, graded on the ${VOCAB} severity scale. Return them as
changes to ${DIR}/issues.md (old empty, under = the severity heading), plus a one-line change to the matching card's
"Issues here". Write nothing yourself.\n${JSON.stringify(newIssues, null, 1)}`,
    { label: `new-issues:r${r}`, phase: 'Test', schema: CHANGES }))?.changes || []))
  const res = await applyAndCheck(allChanges, `r${r}`, 'Test')
  await budgets('Test', `r${r}`)
  await lint('Test', `lint:r${r}`)
  Object.assign(rounds[rounds.length - 1], { fixesApplied: true, changesApplied: res.applied, changesReverted: res.reverted })
  log(`Round ${r} fixes: ${res.applied} applied, ${res.reverted} reverted after checks`)
  if (last) { log(stall >= 2 ? 'No gain for two rounds; stopping' : 'Last round: fixes applied, not re-tested'); break }
}

// ======================================================================= record
phase('Record')
const fin = rounds[rounds.length - 1]
await run(`
Update ${MAINT}/provenance.md (create it if missing; keep earlier entries). Add an entry for this ${MODE} run on ${A.date}:
code refs ${A.shas}; stages ${stages.map(s => s.slug).join(', ') || '(unchanged)'}; and the test rounds as a table:
${JSON.stringify(rounds)}
Result: ${fin && fin.pass ? 'PASS in round ' + fin.round : 'NOT PASSED. Say plainly which questions and checks still fail'}.
List any proposed new terms the run raised under "Proposed terms". ${scope(MAINT + '/provenance.md')}`,
  { label: 'record', phase: 'Record', model: HAIKU })

return { mode: MODE, stages: stages.map(s => s.slug), rounds, passed: !!(fin && fin.pass) }
