---
name: full-kit
description: "Use when someone asks for work that only the full Agentic Design Kit does: design directions, concepts or alternatives to choose from (a direction study), building a page or app from a chosen direction, starter directions, turning a machine-readable brand file into a design system, or an information-architecture review. Says what that workflow does and where to get it; does not run it. Also read by this plugin's other skills for plugin-mode.md."
metadata:
  version: 1.0.0
---

# full-kit

This plugin is the directory edition of Agentic Design Kit: its design standards and reviews.
The full kit, on GitHub, also runs the design process itself, with scripts this edition can't
carry. This skill points to it. It never runs those workflows by hand or imitates them.

Other skills here read `plugin-mode.md` in this folder: how script steps work in this edition.

## When asked for one of these

Say in a sentence or two what the workflow does and that it is part of the full kit, then link
to https://github.com/stevensmith-design/agentic-design-kit#readme. Offer what this plugin can do
now, if anything fits. Never print or run commands that download or install anything.

| Asked for | Full-kit workflow | What it does | What this plugin can do now |
|---|---|---|---|
| Directions, concepts, alternatives, help choosing a look | `direction-study` | Studies the references, builds a local HTML proof of each direction with screenshots, has them reviewed independently, then stops for the person to choose | Apply `ui-design-principles` to one direction the person has already chosen |
| Build a page or app from a chosen direction | `design-build` | Turns the direction into a system and a production build, renders it and hands it to review | Build with `ui-design-principles` guiding each decision, then run `design-review` |
| A starting style when there is no direction | `starter-directions` | Offers named starter directions matched to the brief | Nothing in place of it |
| A machine-readable brand file to a design system | `brand-to-system` | Maps the brand file onto tokens and a system | `ui-design-system` can create a system from a written brief or brand guide |
| Navigation, grouping, labels, page structure | `ia-review` | An information-architecture review of structure, journeys and labels | `design-refine` covers whole-product critique, without the IA method |

## If the full kit is already here

If a folder the person connected holds the full kit (`START-HERE.md` and `scripts/folder-preflight.py`
beside `skills/`), read its `START-HERE.md` and use it for the workflow asked for: it is the same
kit with its scripts. The full kit can also be installed as its own plugin, `agentic-design-kit`,
beside this one; each plugin's skills carry their own prefix, so both can stay enabled. When both
offer a skill, the full kit's copy (`agentic-design-kit:<name>`) runs the scripted checks.
