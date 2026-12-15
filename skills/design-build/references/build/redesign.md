# Redesign — changing an existing page or site

On demand: "redesign", "rework", "make this better" on something that exists.

## Non-destructive, always

List the files first. Change in place or beside; never delete a page, route, component folder or
asset without a file-level plan the person confirmed. Keep the old version reachable until the
person says otherwise.

## Depth — name it before starting

| Depth | Keeps | Changes | Only when the request says |
|---|---|---|---|
| **polish** | the system and the layout | only what a review finding or rule names: tells, contrast, states, tokens | "polish", "keep our look", "just fix what looks generated" |
| **restyle** | the layout and the content | the visual system: colour, type, radius, shadow, motion, control voice | "keep the layout", "restyle", "reskin" |
| **full** | the content and what works (below) | the system and the composition | "redesign", or nothing narrower |

Depths never blend. A polish or restyle that finds the concept itself wrong says so and recommends
the deeper run; it never smuggles one in. State the depth in the plan and the build log entry.

## What works stays working

Before the first edit, record an inventory of the page as it stands, in the build workspace:
every link target, form and field `name`, button and its handler, `id` and test hook a script or
test reads, script and data call, and the headings. After the last edit, list the same things again
and diff the two. Anything missing is restored, or recorded as dropped on purpose with the person's
reason. Run the project's own type check, build and tests where it has them; a redesign that breaks
one is not finished. Take before captures at the same widths the review will use.

## One page (full depth)

**Keep:** the copy's intent, the information architecture, the brand, and the primary action.
**Replace:** the structural fingerprint (`variation.md` § Fingerprint — heading placement, body
composition, dividers, button voice, image treatment, reveal), the component voice, the rhythm.
A redesign that only recolours is a theme swap; say so if that is all the brief allows.

Name the direction source as for a new build. An existing approved system makes it system-led:
the fingerprint changes inside the system's range.

## Several pages

1. **Read every page first**, then pause and say what they share and where they diverge.
2. **Write the system before any page**: `/ui-design-system` Extract (from what exists) or
   Reconcile (with the direction). It records what every page **must share** — tokens, type roles,
   nav, footer, component voice, motion stance — and what each page **may vary** — section order,
   composition within a family, the hero.
3. **Redesign page by page against it.** Diversification **inverts**: the distance test checks that
   pages match the system (`distance: inverted`), not that they differ. Marketing pages may vary
   their structure within one family; product screens carry no enrichment.

Each page gets its own log entry; the first one after the system is written is `system: locked`.

## Hand-off to review

Give `/design-review` the before captures and the inventory diff with the after build. Besides its
usual lenses, the review answers one question: **what did the old page do better?** Name anything a
visitor could do, read or find before that is harder now, or say there is nothing.
