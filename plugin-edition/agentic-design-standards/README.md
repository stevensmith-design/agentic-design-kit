# Agentic Design Standards

**Design standards and independent reviews for the UI you build with Claude.**

This plugin, the directory edition of Agentic Design Kit, holds the design standards and review skills of Agentic Design Kit: a full UI
rulebook applied while you build, independent reviews of what was built, an AI-slop check, and
design-system extraction. Reviews render the page and judge it before any rule is checked, keep
each reviewer's view separate, and change nothing until you approve the fixes.

## Skills

- `ui-design-principles`: the UI rules (an index of every rule, and the full decision gates and
  AI-tell indicators), applied at each decision while a screen is built.
- `ui-design-review`: reviews finished screens, screenshots, rendered HTML or UI code for quality,
  consistency and accessibility.
- `distinctiveness-review`: does it look made for its brief, or generic and AI-made? Judges the
  render first, then the AI-tell gates.
- `design-refine`: whole-product critique and audit, then focused refinements (polish, bolder,
  quieter, harden and more) once you've seen the plan and said go.
- `ui-design-system`: creates, extracts or audits a design system (`DESIGN.md`, `tokens.json`).
- `design-review`: runs the three review lenses separately, keeps their disagreements, and repairs
  once what you approve.
- `full-kit`: says when a request needs the full kit, and what that does.

## Example prompts

- "Build this preferences screen and follow good UI practice." (`ui-design-principles`)
- "Review this page and fix what you find." (`design-review`)
- "Does this landing page look AI-generated?" (`distinctiveness-review`)
- "Extract the design system from this app." (`ui-design-system`)
- "Critique this checkout. What would 'polish' change?" (`design-refine`)

## This edition and the full kit

The plugin directory takes Markdown only, so this edition has no scripts. Where the full kit
measures or scans (contrast, padding, token relationships, an AI-tell detector, a code scan),
these skills do the same check by reading the code or in the browser, and say so in the report.
A check that couldn't run is reported as unverified, never as a pass.

The full kit also runs the design process itself: direction studies with rendered proofs,
building from a chosen direction, starter directions, brand to system, and IA review. It’s free
[on GitHub](https://github.com/stevensmith-design/agentic-design-kit). It is also available as its own
plugin, `agentic-design-kit`, and both can be used together.

## Troubleshooting

- **Reviews say the lenses weren't independent.** This edition runs every lens in one session, one
  after another; the full kit can run them separately.

- **Checks are unverified.** Connect a browser tool that can run JavaScript in the page and take
  screenshots, then ask again.
- **Something else?** [Report an issue](https://github.com/stevensmith-design/agentic-design-kit/issues).

Made by Steven Smith. MIT licence.
