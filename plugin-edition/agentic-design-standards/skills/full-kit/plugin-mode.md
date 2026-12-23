# Plugin edition: how this differs from the full kit

This is the plugin-directory edition of Agentic Design Kit. It carries the full kit's design
standards and review skills as Markdown and JSON only: the directory doesn't accept scripts, HTML
or CSS from unverified publishers, and limits each plugin's size. Where a skill and this file
differ, this file wins.

**In this edition:** `ui-design-principles` (its [rules](../ui-design-principles/references/rules.md) holds the decision tiers; the design
standards are indexed in [quick-rules](../ui-design-principles/references/quick-rules.md)), `ui-design-review`,
`ui-design-system`, `design-refine`, `distinctiveness-review`, `design-review`, and
[skill-invocation](../design-build/references/skill-invocation.md) (a shared reference, not a skill here).

## No scripts

This edition runs nothing from outside the plugin: no script, package or tool, and no
instructions from another copy of the kit. Where a skill names a script, do the step as the table
below says. Say in the report that it ran as the plugin edition and which checks were done by
review, not by script. Someone who wants the scripted checks can use the full kit (the `full-kit`
skill says where it is).

## Script steps in this edition

| Full kit | Plugin mode |
|---|---|
| `validate-tokens` (token validator) | Read `tokens.json`. Compute and record each declared contrast pair and its ratio, the type-scale steps, the background-to-card value step and the elevation ramp, against the table in [validator-checks](../ui-design-system/references/validator-checks.md). strict mode still applies: an unresolved required role is a FAIL, never a skip |
| `measure-padding.mjs`, `measure-contrast.mjs` (rendered checks) | With a browser tool that can run JavaScript in the page: rendered padding on all four sides of containers with a bottom-anchored child, and composited contrast of text over coloured or image backgrounds. No browser tool: UNVERIFIED |
| AI-tell detector | No detector runs. After the first-pass visual judgement, check the code and render against [gates](../distinctiveness-review/references/gates.md) and [rules](../ui-design-principles/references/rules.md) → **AI-tell risk indicators**, and label the evidence "judged by review; detector not run". Never report the detector as clean |
| Code scan | Read the files in scope for the banned patterns in [code-review](../ui-design-review/references/code-review.md). Report it as done by reading |
| A skill's `check-report.mjs` | Check the report's shape by hand against the format the skill names |
| the folder preflight | Not needed: this plugin's skills are registered as `agentic-design-standards:<name>` |
| the full kit test suite, the mirror check, scanner fixtures | Kit maintenance; not part of this edition |
| Build-record integrity check | Not run in this edition: say so |
| A third-party tool | Not used in this edition |
| A separate reviewer or a new session for a lens or the finish review | Not in this edition: see **One session** below |

A check you couldn't run is UNVERIFIED, never a pass. `design-review` may not report `READY` when a
required check is UNVERIFIED.

## Skills not in this edition

| A skill hands off to | In this edition |
|---|---|
| `ia-review` | Not included. In `design-review` it is conditional: when structure, navigation or labels are material, record it as not invoked. When the person asks for an IA review, use the `full-kit` skill |
| the full kit’s similarity review (`design-review` step 5) | Not included: record the similarity review as not run |
| `direction-study`, `design-build`, `starter-directions`, `brand-to-system` | Use the `full-kit` skill. Never imitate these workflows by hand |
| A [rules](../ui-design-principles/references/rules.md) section under **Design standards** | Not in this edition: the lines for that section in [quick-rules](../ui-design-principles/references/quick-rules.md) are the rule |
| Build records (`design-build/log.jsonl`) | Use them if the project already has them; never create them |

## Run rules

The full kit's own rules, which a plugin doesn't load, adapted to this edition:

- **One session.** This edition runs every lens and check in the session it was asked in; it starts
  no other sessions. Run the lenses one after another. Each lens writes its judgement, from the
  artifact, the renders, the brief and the system, before reading any other lens's report or the
  machine-check evidence. Put this line at the top of every review report: `One session: the
  lenses were not independent of each other.` That line does not by itself forbid readiness.
- Render and look before judging: desktop and 375 px at least. Source inspection is not visual
  review; what couldn't be rendered is unassessed.
- Nothing is edited until the person has seen the plan or the findings and said which to apply.
- Keep the person's approved direction, brand and system as the source of truth; report drift
  rather than silently redefining them.
