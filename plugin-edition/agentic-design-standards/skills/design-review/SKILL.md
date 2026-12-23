---
name: design-review
description: "Review a built UI artifact and repair what the independent lenses find. Use after a build or when asked to critique a page or screen. Renders first, invokes distinctiveness-review, ui-design-review and design-refine as separate lenses, adds ia-review when material, verifies claims with detectors afterward, repairs once what the person approves, and is the only route that may report readiness."
metadata:
  version: 0.2.0
---

# design-review

File references such as `ui-design-principles/references/rules` name a Markdown file under the plugin’s skills folder, without its extension. DESIGN refers to the project’s design document in Markdown. BRAND refers to its brand guidelines in Markdown.

Run this in a context that did not build the artifact whenever possible. A fresh reviewer sees the
work more clearly and preserves the separation between making and judging.

The lenses:

- `/distinctiveness-review` is the theme-free anti-slop and distinctiveness audit;
- `/design-refine`, locked read-only, is the critique, audit and whole-product review;
- `/ui-design-review` is the rules and implementation lens;
- `/ia-review` is conditional on navigation, grouping, labels or hierarchy being material.

For every lens and repair handoff, follow `design-build/references/skill-invocation`:
invoke each skill natively and report completed evidence.
Listing or reading a lens never counts as running it. If a required workflow cannot execute,
report `REVIEWED` with the missing lens; readiness remains forbidden.

## 1 · Render and look

Render the actual artifact before any lens: desktop and 375px at minimum, with an intermediate width
when it reveals a meaningful responsive decision. Render every state the surface can actually reach—
long, many, empty, loading and error where applicable—and reduced motion when the page moves.

Name anything that could not be rendered as **unassessed**. Source inspection is not visual review.

On a redesign, compare with the before captures and inventory diff the build hands over, and
answer: **what did the old page do better?** Anything harder to do, read or find now is a finding.

## 2 · Invoke the independent lenses

First write two lines every lens receives: the **core task** (the one thing a person comes to do
here) and a **one-line concept** (what the product is and what it chooses to emphasise). Take them
from the brief; when the brief does not state them, write them yourself and mark them inferred.
Each lens tests elements against them: does this help the core task, would a first-time user
understand it, is it consistent with the concept — and what is missing that this kind of page
is expected to have? An element that serves neither is a finding even when it breaks no rule.

Run each lens separately and keep its report separate. Give each the artifact, renders, applicable
brief/system/direction and enough implementation context to do its job. Do not give a lens another
lens's conclusions before it writes its own.

1. **`/distinctiveness-review`** — the theme-free anti-slop audit. Judge coherence, specificity,
   genericness, composition and execution against the actual brief and accepted direction. On
   reference-informed work, give it the direction and original references so a deliberate trait is not
   mistaken for genericness. Do not ask it to enforce a house style or starter catalogue.
2. **`/ui-design-review`** — the UI rules, implementation and accessibility lens.
3. **`/design-refine`, locked read-only** — the read-only refinement review. Invoke its critique and
   audit capabilities without edit authority; it assesses polish, hierarchy, typography, layout,
   interaction, resilience and whole-product fit.
4. **`/ia-review`** — only when navigation, grouping, labels or hierarchy are material.
5. **Reference resonance and similarity** — for reference-led work, record the similarity review as not run. It requires the full kit.

If a required lens cannot run, name it as not invoked. Reading a skill or running one of its scripts is
not invoking the lens.

## 3 · Keep disagreements

Do not merge conflicting judgements into one authoritative list. Record what each lens saw and hand
the subjective decision to the person. A disagreement is evidence, not a pipeline failure.

## 4 · Verify load-bearing claims

Now run objective checks. This placement is deliberate: detectors and provenance validate the design
after initial visual exploration and independent critique; they do not frame the aesthetic read.

> **Script step, not in this edition:** use the substitution in `full-kit/plugin-mode` (full-kit skill).

Use the static result even when a browser pass is unavailable, and preserve every `WARN`, `SKIP` and
`UNVERIFIED` label. When build records exist, run their integrity check. A variation/distance check is
optional evidence for suspected repetition, never an aesthetic gate.

Before anything is reported, drop judgement findings that fail a quick filter: the suggested
element is not already present, the advice names something specific to this design rather than
general good practice, and the cited rule applies to this surface. Generic advice and suggestions
for what already exists are the main source of false positives in model-led review.

Measure claims that affect the result—a contrast ratio, viewport overflow, control size, broken action
or stale token—before repeating them. When a tool and the render disagree, investigate the mismatch.

For reference-informed work, confirm decision provenance here: major decisions should have an honest
basis in the brief, content, function or named reference responsibility. Provenance explains the made
design; it does not select a style retroactively.

## 5 · Check product consistency

Read the applicable `BRAND`, `DESIGN`, tokens, components, patterns and shipped surfaces. Confirm
that the work reuses components, follows accepted brand/system decisions and remains coherent with the
product. Surface conflicts with accessibility or strong practice; do not silently rewrite a contract.

## 6 · Repair once through `/design-refine`

First give the confirmed material findings to the person and let them choose which to repair: all,
some or none. A request to "review and repair" does not approve findings nobody has seen yet. If no
person can answer in this run (for example, nobody is there to answer), stop before
repair and report `REVIEWED` with the findings awaiting approval; the repair runs later, once they
are approved.

Then invoke `/design-refine` again as a new, unlocked edit run whose scope is the findings the person
approved. Preserve the accepted direction. One bounded pass; after it, rerender affected widths/states
and rerun the objective floor. The final reported checks must describe the final artifact.

If no edit was requested, the person approved none, or this is a critique-only task, skip repair and
say so.

## 7 · Report

Only this route declares one of these states:

| State | Meaning |
|---|---|
| **`REVIEWED`** | Review ran, but a required render/lens/check was unavailable, the final floor failed or remained unverified, or a material defect remains. |
| **`READY WITH PROPOSALS`** | Required renders, lenses and final floor completed; no unresolved mechanical, accessibility, system or consistency defect remains; only optional creative proposals or human decisions remain. |
| **`READY`** | The above passed and no material findings or proposals remain. |

Report:

- lenses invoked and any not invoked;
- confirmed defects fixed and how they were verified;
- disagreements and decisions only a person can make;
- accepted qualities deliberately protected;
- optional proposals;
- final detector/floor status, including warnings or unverified checks.

Readiness is forbidden when a required visual state was unassessed, a required lens did not run, the
final floor failed or was unverified, or a material defect remains.

## Guardrails

1. The artifact was rendered and looked at before critique.
2. Independent lenses wrote their judgements before detector evidence was synthesized with them.
3. The first-party audit and refinement lenses ran at their established review points.
4. Original references remained available to the reference-similarity reviewer.
5. Disagreements survived; load-bearing claims were measured.
6. Repair was bounded to one pass and the final floor ran after the last edit.
7. Approved creative direction was protected; verification did not redesign it.

## What this is not

Not a second direction study, not a house-style gate and not a compliance process that determines what
the initial design should look like. It critiques and verifies a design that already exists.
