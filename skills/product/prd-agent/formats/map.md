# Map format

The map lists everything in today's system that the approved change can meet: what it reads, what it writes, and what can happen to the same record, screen or message while it is in play. An item the change cannot touch does not belong in the tables; if it is on the usual list, it goes under "Usual events not reached". A smaller, exact map makes a smaller grid. It is built from code before any behaviour is written. Two maps are made: yours, and one by a fresh reader who sees only the Gate 1 page. Merge them into `map.md` and keep every item either found.

Each item is one line with an ID and a code location. No behaviour for the change is written here.

```
# Map: <idea name>

**Repos and commits read:** <repo@commit, ...>

## States
Every state or status the change reads or sets, on any record.
| ID | Record and state | Where set and read (repo@commit:path:line) |
| M-S1 | ... | ... |

## Events
Everything that can happen to a connection, customer or CSP while the change is in play: user actions, timers, scheduled jobs, support actions, events from other systems.
| ID | Event | Started by | Code |
| M-E1 | ... | ... | ... |

## Calls to other systems
Each can fail, time out or happen twice.
| ID | Call | Code |
| M-C1 | ... | ... |

## Screens and messages
Each screen, message, call or notice that shows something the change affects.
| ID | Screen or message | Seen by | Code |
| M-U1 | ... | ... | ... |

## Callers, consumers and old versions
Other services, jobs, reports, teams and old app versions that read or write the touched records.
| ID | Who | What it reads or writes | Code |
| M-K1 | ... | ... | ... |

## Usual events not reached
Each item of `lifecycle-events.md` that has no ID above, with the search you ran.
| Item | Why the change cannot meet it (evidence, search run) |

## Not reachable
Items in repos that could not be cloned. Each goes to Decide before build in the PRD.
| Item | Repo | Who owns it |

## Merge note
Items only one reader found: <IDs>. Items dropped: none without evidence.
```
