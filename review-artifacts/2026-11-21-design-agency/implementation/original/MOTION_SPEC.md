# Motion Spec — final rating recovery
PROPOSAL / ADAPTED. Operator applied original wiom-motion SKILL.md in full, §9; inputs JOURNEY_MAP revision2, SCREEN_HIERARCHY and COMPONENT_SPEC current. All motion below governed by package wiom-motion §§2–6; prototype can disable motion without changing meaning. No app motion verified.

## 1. Transitions (Journey §3)
| Edge | Container change | Pattern | Tokens | Authority |
|---|---|---|---|---|
| Running wizard → rating default | Existing in-route wizard step | Forward slide/fade, mirrored exit | motion.page / ease.standard | §5 step-change; §2 |
| Home/task → rating via conditional resume | Nav destination | Symmetric crossfade | motion.page / ease.standard | §3.1–3.3 |
| default → loading | None | Immediate state replacement | motion.instant | §2; §6.6 |
| loading → receipt-pending/unknown/error/partial/success/blocked | None | Immediate semantic data update | motion.instant | §2; §6.6; no delayed truth |
| unknown/receipt-pending/offline/stale/unavailable → loading read | None | Immediate state replacement | motion.instant | §2; §6.6 |
| correctable error → default | None | Immediate data replacement | motion.instant | §6.6 |
| partial/blocked → existing required step | Existing wizard step if supported | Forward slide/fade, mirrored return | motion.page / ease.standard | §5 step-change |
| success → Home/work | Nav destination | Symmetric crossfade | motion.page / ease.standard | §3.1–3.3 |
| Every state → work via deliberate escape | Existing exit sheet then nav | Sheet enter/exit then page crossfade | motion.surface / ease.standard; motion.page / ease.standard | §4; §3 |
| Every unresolved state → external dialer | External app | OS-owned; no bespoke app animation | N/A OS-owned | §1 scope; preserve existing route |
| Reopen → lookup → recovered rating disposition | Same restored context | Immediate data update after platform restoration | motion.instant | §2; §6.6 |

## 2. State changes
| State/slot | Change | Idiom | Tokens | Authority |
|---|---|---|---|---|
| default rating selection | Existing selection color | Color state change; no count animation | Default spring, named §5 idiom | §5 value/color |
| primary appears after selection/eligible next action; disappears on submission/permission loss | Reveal/withdraw | Paired fade/expand entrance and exit; never delay guard activation | spring.settle | §5 reveal; G-5 |
| loading submission vs lookup | Result text replaces prior observation | Immediate, no indefinite looping animation | motion.instant | §2; §6.2–6.3 |
| empty, receipt-pending, unknown, offline, stale, unavailable, error, blocked, partial, success | Data/result text update in retained body | Immediate; no moving feed or rearrangement | motion.instant | §6.6 |
| result/remaining conditional presence | Authoritative data change | Immediate; no animated layout size | motion.instant | §6.6; §1.3 |
| success | Final rating is commit/step completion | Classified confirmation, never celebration; no added icon/motif surface because Component Spec supplies ordinary text only | motion.instant text; if later source adds confirmation motif it requires component amendment | §5 D-4; §6.4 |
| existing exit sheet open / stay / confirm | Existing modal boundary | Slide up/down with paired scrim fade | motion.surface / ease.standard | §4 |

## 3. Component-internal motion — deferred
No loader component is specified. Existing button press/ripple remains component-owned (app WiomButton baseline). No new spinner, shimmer, progress fill or success animation is invented. External dialer animation is OS-owned.

## 4. No-motion declarations
All ordinary result/freshness/permission text updates and restored data use motion.instant. Static I6/I8 boards do not animate, per visual-render§7. Interactive simulator uses the specified page/sheet transitions only when available and disables all CSS motion under prefers-reduced-motion; reduced-motion keeps identical text, actions and ordering. No automatic timed navigation or delayed receipt. Prototype data response delay is a simulator event, never a production timeout promise.

## 5. Open flags
- M-EXIT-INVENTORY: H-EXIT-ID/U-EXIT-ID inherited; existing exit sheet supported by baseline but absent explicit Journey inventory. Motion maps inherited boundary without creating a new screen.
- M-STEP-TIMING: §5 wizard-step idiom does not name a dedicated duration; §2 motion.page used provisionally for its fade/slide tween. Human/source-owner ruling needed before app implementation, no invented raw duration.
- M-BASELINE: baseline shipped primary reveal has enter-only fade; planned paired exit follows locked G-5 rather than preserving the known motion defect. No app change made.
