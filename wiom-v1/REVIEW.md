# Review guide for Dhruv, Marut and Ashish

## Decision requested

Does this structure let one agent solve an accepted Wiom problem with clear boundaries and credible evidence, without restoring departmental handoffs? This is a V1 architecture/content review, not a claim of pilot readiness.

## Suggested reading

1. [README](README.md) and [operating contract](AGENTS.md): the whole model.
2. [Arc and authority](arc/AUTHORITY.md): V1 now, V2/V3 later.
3. [Boundary index](boundaries/INDEX.md) and [source map](foundation/SOURCE_MAP.md): what binds versus informs.
4. One relevant [stage contract](arc/README.md), then [conflict log](CONFLICT_LOG.md).

## Useful review comments

- Which necessary objective, boundary, source or system responsibility is missing?
- Which instruction still manages steps without protecting a real requirement?
- Which minimum output is insufficient for the next decision, or unnecessarily burdensome?
- Which claimed rule is draft, stale, conflicting or owned by someone else? Link evidence and the correct owner/source.
- Can the pilot agent find the relevant code, contracts and data? If not, supply the repository/access route, not a new narrative of every workflow.

Keep comments tied to a source or example. Propose changes to a specific contract or boundary rather than reintroducing a product/design/tech handoff chain. No individual reviewer roles are assigned by this document.

## What changed / what remains

New home follows foundation, systems, boundaries, arc, methods, missions and evaluations. Existing workflows remain intact; original shared knowledge is linked. Templates and methods are optional. The arc has minimum information contracts, not compulsory separate artifacts. Only V1 has operational authority; later versions are a roadmap.

Before a real pilot: select/accept a problem, wire relevant code/data, resolve dependent domain conflicts, confirm authority and independent review. Reviewers need not resolve every future policy issue to assess this architecture.

Local tests are recorded in [results](evaluations/RESULTS.md). Synthetic walkthroughs were author-run; a fresh-agent independent evaluation and real pilot remain outstanding. GitHub Actions/required-check enforcement have not been proven on the remote repository by this local work.

## Sharing status

This file makes the proposal reviewable. Publishing the branch/PR and sending messages are separate actions; this build does not imply those have happened. Share the whole repository branch/PR, not the wiom-v1 folder alone, because canonical source links intentionally cross that boundary.
