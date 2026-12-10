# Screen hierarchy (made-up example for the review-canvas kit)
> **In plain words** · An example of the slot tables the kit reads to write each screen's "What changed" note.
> - **What you need to do:** nothing.

| # | Slot | Role | Intent | Priority | Disclosure |
|---|---|---|---|---|---|
| 1 | edit-email.field | input (shipped) | the new email, as today | above-fold | always |
| 2 | edit-email.time-line | support (new) | how long the change takes, said once above save | above-fold | always |
| 3 | edit-email.refused-line | status (new) | the save was refused; the old email stays | above-fold | on-demand |
| 4 | on-its-way.screen | status (new) | the change is on its way; replaces today's "saved" screen | above-fold | always |
