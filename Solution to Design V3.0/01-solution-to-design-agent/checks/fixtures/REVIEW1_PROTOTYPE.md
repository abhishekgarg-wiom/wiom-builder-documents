# Review 1 prototype · example-payout-delay (CSP)

Version: v1 · Workflow: v1.r0 · Storyboard: v1 · Built: 2027-01-02 11:20
Options played: DD-1 (a), the suggested option
Switches: DD-1 (A suggested / B)
Selftest: PASS (4 walks)
Channels: app screens, push

## Coverage

| Id | What | Shows | Channels | How to reach |
|---|---|---|---|---|
| HF-1 | See a delay from the push | S-1, S-2 | push, app | Case picker: "Payout late"; Simulator: Backend · payout delayed, then tap the push |
| HF-2 | Ask for a callback | S-2, S-3 | app | From the end of HF-1, tap "Call me back" |
| CC-1 | Asks again for the same delay | S-2 | app | Case picker: "Already asked", then tap "Call me back" |
| CC-2 | No network | S-3 | app | Simulator: Network off, then tap "Call me back" |
