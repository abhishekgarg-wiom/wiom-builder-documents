# Stage checks

One entry per check: what it tests, pass, fail, and the verdict and Rule a fail takes. Which checks run at which stage: `SKILL.md#stage-checks`, which cites `formats/os-review.md` and `standards/os-routing.md`. What to read for each check, and what to look for on your side: sources file, "Which sections for which check". Levels: `SKILL.md#severity-and-rule`.

Contents: objectives · principles · primitives · rules · capability · states · entities · source-of-truth · terms · ac-vs-os · domain · architecture-sla

## objectives

- **Test:** does each part serve, or at least not work against, the objective of every OS it touches? Your side's gate tests or doctrine lines apply here.
- **Pass:** every touched objective holds, and every gate test passes.
- **Fail:** the part makes an OS chase an outcome its objective forbids, or fails a gate test. A failed gate test means redesign, not a trade-off: `CONFLICT`, Rule `os-rule` (`os-money` if money moves).

## principles

- **Test:** no principle, constraint or settled question is broken or reopened. Banned friction counts. So does any run-time discretion or exception: if a part needs someone's judgement at run time to come out fair, the rule is wrong, and that is the finding.
- **Pass:** nothing is broken or reopened.
- **Fail:** one is broken (`CONFLICT`), or the idea reopens a settled question (`CONFLICT`, naming the question). A finding that rests only on reasoning sections of a principles file takes one step lower confidence and says so.

## primitives

- **Test:** every primitive (CSP side) or entity-tier rule (customer side) holds.
- **Pass:** all hold.
- **Fail:** a part breaks one: `CONFLICT`, and `**Needs a person:**` names the CSP OS owner for a CSP primitive. If the owner chooses option B it becomes `NEEDS AMENDMENT`, Who answers `OS owner`, like every other kept conflict.

## rules

- **Test:** does any part break an invariant or rule of an OS it touches? Read each rule's text, not its heading. If the document claims an exception, find the record your sources file names; it counts only if it is in force and matches the part.
- **Pass:** no rule broken, every break covered by an in-force exception record (cite it), and every governed number named with its parameter.
- **Fail:** a rule is broken with no matching record (`CONFLICT`); the document cites an exception record that does not exist, is not in force, or does not match (`CONFLICT`); the rule itself is unsettled (`CANNOT DETERMINE`).

**Numbers.** For every part that sets or changes a number (window, limit, threshold, rate, count, timing), look it up in your side's parameter list (sources file, "Parameters"). Name the parameter ID, key, owning OS and tier or class in the finding.
- **The allowed range** is the range, guard or constraint the OS or the parameter list states for that parameter. Where none is stated, it is any value the parameter's own change process may set (sources file, "Parameters").
- **Inside the allowed range:** `PASS WITH CONDITIONS`, Rule `os-parameter`, Medium. Condition: the change goes through the parameter's owner and process, and the code reads the parameter. Who answers: as your sources file says.
- **Unless** the parameter is constitutional (or fixed by doctrine), or the change removes or bypasses a window or clock: `NEEDS AMENDMENT` (or `CONFLICT` before the owner chooses B), Rule `os-rule`; `os-rule-asserted` on service state, `os-money` on money.
- **Outside the allowed range**, or breaking a cross-parameter guard: `CONFLICT`, Rule `os-rule` (`os-rule-asserted` if an AC asserts it, `os-money` on money).
- **Hardcoding** means the document says the code holds the value itself instead of reading the parameter. An AC that states the expected value is not hardcoding: check that value against the allowed range. Real hardcoding is `PASS WITH CONDITIONS` (read the parameter), `os-rule`.
- **No parameter governs the value:** no finding; write `no parameter found: searched <files>` in the Evidence cell.

## capability

- **Test:** does the idea rebuild something an OS already provides: a computation, a status, a decision, a notification, a service?
- **Pass:** the idea uses what the OS provides, or adds something no OS covers and says who will own it.
- **Fail:** the idea builds a second copy of an OS capability (`PASS WITH CONDITIONS` if pointing to the existing one fixes it, else `CONFLICT`); the idea adds OS content that does not belong in an OS (`PASS WITH CONDITIONS`: move it to the workflow). `os-money` if the copied capability decides money, else `os-rule`.

## states

- **Test:** every state, the way into and out of it, every gate, cut-off and clock in the document matches the OS. No state change is added, skipped or reversed. No manual gate replaces one the OS decides by rule. No state is shown to a user before its conditions are met.
- **Pass:** every state the document uses means and qualifies as the OS says.
- **Fail:** a state, gate, cut-off or terminal state differs (`CONFLICT`); the document adds a new state another OS would read (`NEEDS AMENDMENT`).

## entities

- **Test:** each entity means the same after the change as before. Two distinct things are not treated as one. No new attribute sits on the wrong entity. At `concept`, test the entities the concept names.
- **Pass:** every entity and attribute keeps its meaning and its entity.
- **Fail:** an entity changes meaning, two are merged, or an attribute sits on the wrong entity (`CONFLICT`, or `NEEDS AMENDMENT` if the idea is sound only with an OS change). Rule `os-names` if only the name differs and behaviour is the same.

## source-of-truth

- **Test:** does any part create a second place where an OS-owned fact is decided, stored for decisions, corrected by hand or worked out again? Reading the owner's truth and showing it is fine. Not fine: a separate status other logic relies on, a manual "correct status" edit, an ops sheet used instead of the system, a second calculation of a governed number, a repair that writes state directly, a second record of a sum owed.
- **Pass:** every fact has one writer, its owner.
- **Fail:** a second writer or copy that can disagree (`CONFLICT`; `PASS WITH CONDITIONS` if making it a read of the owner's value fixes it). `os-money` if the fact is money.

## terms

- **Test:** the document's own statements about OS entities, states and roles use the OS's word, in the OS's sense.
- **Screen copy is free.** Labels and copy a person sees may use other words, unless the side's language lock bans the word (sources file, "Language lock"). A banned word on screen is a finding.
- **Pass:** every term matches.
- **Fail:** a synonym, or a term used in another sense: Rule `os-names` when behaviour is the same, `os-wording` for wording only. If the meaning changes, raise it under `entities` instead.

## ac-vs-os

- **Test:** every AC, one by one: does it assert a value, state, gate, cut-off, order of steps, message or visible outcome that differs from the OS? Check the Given against the state's conditions, the Then against the rules, any status or reason against the OS value lists, and any number against the allowed range (`#rules`). An AC that contradicts the OS is wrong, not weak.
- **Pass:** no AC contradicts the OS.
- **Fail:** an AC contradicts the OS: `CONFLICT`, Where = the AC ID, Rule `os-rule-asserted` (`os-money` on money). An AC with a value inside the allowed range follows `#rules` (`os-parameter`). An AC that relies on an exception record must name it.

## domain

- **Test:** does each part sit in the OS whose objective and scope cover that job? Warn when one OS starts doing what another owns, or what its own "does not" list rules out. Warn when a part fits no OS at all. At `concept`, test the owners the concept names.
- **Pass:** each part sits with its owner. A part governed only by a parameter row whose owner the sources file names ("Who owns what") sits with that owner.
- **Fail:** work in the wrong OS (`PASS WITH CONDITIONS` if moving it fixes it, else `CONFLICT`); a part no OS and no parameter row covers (`CANNOT DETERMINE`: new scope that needs a decision, Who answers `OS owner`). Rule `os-names` if only ownership is named wrongly and behaviour is the same.

## architecture-sla

- **Test:** does the document keep every architecture limit, structural assumption, interface ownership, window and clock an OS states?
- **Pass:** every stated limit, window and clock is kept.
- **Fail:** the document removes or bypasses a window or clock, breaks a structural assumption or interface ownership, or changes a constitutional value: `CONFLICT`, Rule `os-rule` (`os-rule-asserted` on service state, `os-money` on money). A value change inside the allowed range follows `#rules` (`os-parameter`).
- **Not covered:** when no source states the limit or value the document relies on, the result is `not covered by the sources`, with no finding. This is a valid result.
