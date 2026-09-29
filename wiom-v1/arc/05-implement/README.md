# Implementation design and code

**Question:** Does the complete implemented behaviour work within the agreed constraints?

Skills combined: **Design + engineering + analytics**. One Mission Agent keeps responsibility.

This contract defines the question and minimum information needed when a decision depends on it. Existing evidence can be referenced. No separate artifact or fixed sequence is required; methods are optional.

## Useful starting evidence
Chosen concept and authorised implementation scope; actual target repositories and contracts.

## Relevant context
Use [shared Wiom context](../../foundation/README.md) and [relevant system knowledge](../../systems/README.md). [Implementation method](../../../v1/IMPLEMENTATION.md), [architecture](../../../v1/governance/ARCHITECTURE.md), existing design system, actual backend/client contracts and repository instructions.

## Optional methods
- Design one complete behaviour: entry, permitted actions, authoritative state, success, failure, pending, empty/offline/retry/recovery and accessibility. Refine UI, copy and interaction together.
- Prefer supported backend/config/schema changes; add reusable renderer capability only when required. Backend owns business truth; the app captures intent and renders permitted state/actions.
- Change the actual code repositories. Record per-repo revisions and contract compatibility, instrument the measures and test adjacent flows and permission boundaries.
- Inspect the running experience where possible. Distinguish mock, integrated, untested and inaccessible environments. Repair findings; reopen the concept if its mechanism materially changes.

## Minimum information for dependent decisions
Solution evidence: implementation design, code/config references, contracts and requirement-to-test map; Verification evidence: actual tests/runtime evidence and independent findings.

## Boundaries and credibility
Independent review covers the changed revision, relevant boundary checks and regressions. No screenshot-only or lint-only claim of implementation correctness.

## Possible next questions
Finish if implementation was the requested endpoint and checks pass; otherwise prepare release. Unavailable independent review leaves review pending.

[Back to arc](../README.md) · [Capabilities](../../methods/README.md)

## Decision authority
All versions: agent owns implementation inside the user mandate and repository permissions. Tool access does not grant unrelated changes. Only V1 is enabled for the current pilot. See the [authority matrix](../AUTHORITY.md).

## Applicable boundaries
Use the [boundary index](../../boundaries/INDEX.md) to identify rules for the actual change. Their scope and source authority govern; no stage can waive them.
