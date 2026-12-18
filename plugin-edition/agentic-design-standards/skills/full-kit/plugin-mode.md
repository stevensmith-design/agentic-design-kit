# Plugin edition: how this differs from the full kit

This is the plugin-directory edition of Agentic Design Kit. It carries the full kit's design
standards and review skills as Markdown and JSON only: the directory doesn't accept scripts, HTML
or CSS from unverified publishers, and limits each plugin's size. Where a skill and this file
differ, this file wins.

**In this edition:** `ui-design-principles` (its `rules.md` holds the decision tiers; the design
standards are indexed in `quick-rules.md`), `ui-design-review`,
`ui-design-system`, `design-refine`, `distinctiveness-review`, `design-review`, and
`design-build/references/skill-invocation.md` (a shared reference, not a skill here).

## No scripts

This edition runs nothing from outside the plugin: no script, package or tool, and no
instructions from another copy of the kit. Where a skill names a script, do the step as the table
below says. Say in the report that it ran as the plugin edition and which checks were done by
review, not by script. Someone who wants the scripted checks can use the full kit (the `full-kit`
skill says where it is).

## Script steps in this edition

| Full kit | Plugin mode |
|---|---|
| `validate-tokens.py` (token validator) | Read `tokens.json`. Compute and record each declared contrast pair and its ratio, the type-scale steps, the background-to-card value step and the elevation ramp, against the table in `ui-design-system/references/validator-checks.md`. `--strict` still applies: an unresolved required role is a FAIL, never a skip |
| `measure-padding.mjs`, `measure-contrast.mjs` (rendered checks) | With a browser tool that can run JavaScript in the page: rendered padding on all four sides of containers with a bottom-anchored child, and composited contrast of text over coloured or image backgrounds. No browser tool: UNVERIFIED |
| `detect/findings.mjs` (AI-tell detector) | No detector runs. After the first-pass visual judgement, check the code and render against `distinctiveness-review/references/gates.md` and `rules.md` → **AI-tell risk indicators**, and label the evidence "judged by review; detector not run". Never report the detector as clean |
| `scan.sh` (code scan) | Read the files in scope for the banned patterns in `ui-design-review/references/code-review.md`. Report it as done by reading |
| A skill's `check-report.mjs` | Check the report's shape by hand against the format the skill names |
| `folder-preflight.py` | Not needed: this plugin's skills are registered as `agentic-design-standards:<name>` |
| `tests/run.sh`, `check-mirror.sh`, scanner fixtures | Kit maintenance; not part of this edition |
| Build-record integrity check | Not run in this edition: say so |
| A third-party tool | Not used in this edition |

A check you couldn't run is UNVERIFIED, never a pass. `design-review` may not report `READY` when a
required check is UNVERIFIED.

## Skills not in this edition

| A skill hands off to | In this edition |
|---|---|
| `ia-review` | Not included. In `design-review` it is conditional: when structure, navigation or labels are material, record it as not invoked. When the person asks for an IA review, use the `full-kit` skill |
| `direction-study/references/similarity-review.md` (`design-review` step 5) | Not included: record the similarity review as not run |
| `direction-study`, `design-build`, `starter-directions`, `brand-to-system` | Use the `full-kit` skill. Never imitate these workflows by hand |
| A `rules.md` section under **Design standards** | Not in this edition: the lines for that section in `quick-rules.md` are the rule |
| Build records (`design-build/log.jsonl`) | Use them if the project already has them; never create them |

## Run rules

From the full kit's agent instructions, which a plugin doesn't load:

- Run each review lens as a new agent with no conversation history. Give it the artifact, the
  renders, the brief and the system, never another lens's conclusions or your own notes. Don't
  reuse an agent for a second role. If separate agents aren't available, say the lenses were not
  independent; `design-review` then reports `REVIEWED`, never readiness.
- Render and look before judging: desktop and 375 px at least. Source inspection is not visual
  review; what couldn't be rendered is unassessed.
- Nothing is edited until the person has seen the plan or the findings and said which to apply.
- Keep the person's approved direction, brand and system as the source of truth; report drift
  rather than silently redefining them.
