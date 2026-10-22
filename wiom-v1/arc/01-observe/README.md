# Observe

**Question:** What is happening, to whom, and how reliable is the observation?

Skills combined: **Analytics + business + system investigation**. One Mission Agent keeps responsibility.

This contract defines the question and minimum information needed when a decision depends on it. Existing evidence can be referenced. No separate artifact or fixed sequence is required; methods are optional.

## Useful starting evidence
An observed symptom, customer/CSP report, operational concern or agreed measurement question.

## Relevant context
Use [shared Wiom context](../../foundation/README.md) and [relevant system knowledge](../../systems/README.md). [Evidence principles](../../../context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md), metric definitions, relevant persona and actual instrumentation. Discover connected analytics tools; their absence is not permission to invent numbers.

## Optional methods
- Locate source data, query/report, cohort, time window, denominator and event definition. Separate signal, interpretation and suspected cause.
- Inspect measurement changes and the relevant code path where a technical or instrumentation fault is plausible. Look for contrary evidence and missing cohorts.
- Describe actor impact and its link to the governing objective. Record uncertainty and evidence limitations; do not turn correlation into causality.

## Minimum information for dependent decisions
Mission evidence: observation, source/time/query, affected actors, baseline where known, uncertainty and candidates for investigation.

## Boundaries and credibility
Another reader can trace the observation to evidence. Missing baseline stays unknown. No invented customer quote, metric or cause.

## Possible next questions
Human prioritisation, or return to data collection when the signal is not credible.

[Back to arc](../README.md) · [Capabilities](../../methods/README.md)

## Decision authority
V1: agent investigates within access; human selects the starting concern/priority. V2: investigate the prioritised symptom. V3: discover signals within the strategic mandate. Only V1 is enabled for the current pilot. See the [authority matrix](../AUTHORITY.md).

## Applicable boundaries
Use the [boundary index](../../boundaries/INDEX.md) to identify rules for the actual change. Their scope and source authority govern; no stage can waive them.
