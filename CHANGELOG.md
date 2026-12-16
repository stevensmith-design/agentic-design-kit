# Changelog

## Unreleased

- design-review gives its confirmed findings to the person before repairing; the one bounded
  repair covers only the findings they approve. A review with no one to ask (such as a delegated
  subagent) stops at `REVIEWED` with the findings awaiting approval.
- Instruction cleanup from a prompt audit: the project template now matches design-build on
  starting without a system (page-scoped `DESIGN.md` + `tokens.json` first); ui-design-principles
  resolves the validator from the kit's own root, never a personal skills folder; dead README
  pointers, drifted line numbers and fixture counts, and wording about earlier kit versions are
  gone. Cowork folder instructions defer to `CLAUDE.md` when the folder is the kit itself.
- Redesigns name their depth first (polish, restyle or full) and never blend them. Before the
  first edit the build records what works on the page (links, form fields, handlers, ids and test
  hooks, scripts, headings) and diffs it after the last; anything missing is restored or recorded
  as dropped on purpose. The review gets the before captures and answers what the old page did
  better.
- New pages, screens and full redesigns get a first-screen check: the first viewport is built and
  rendered, then judged in a fresh context before the rest of the page is built.
- A real brand's colours, type and logo come from its own sources or the person, never from
  memory (discovery and brand-to-system).
- New AI-tell indicators: tracked capitals as the label voice, pills everywhere, near-black with one
  acid accent, the hairline broadsheet, middle-dot meta and arrows glued to link text, imitation
  material, and geometric crops on organic subjects. Six are judgement gates in
  distinctiveness-review; `glyph-punctuation` is a new static detector rule.
- Reviews now start from the product's core task and a one-line concept (from the brief, or
  written and marked inferred). Every lens tests elements against them and names what is missing
  that the page type is expected to have; design-refine walks the core task in the live render
  (click, go back, reload, trigger an error). Judgement findings pass a false-positive filter
  before reporting: not already present, specific to this design, applicable to this surface.
- New Tier-1 quality requirement: no deceptive patterns (sneaking, interface interference,
  obstruction, nagging, forced action, false urgency); leaving is as easy as joining.
- Form rules: preset the value most people would pick, never as an opt-in; a required field whose
  reason isn't obvious says why at the field, or becomes optional.
- Every anti-slop ban now carries its positive move: remove-only fixes in `rules.md` (eyebrows,
  01/02/03 markers, sketchy SVG, stat rows, purple) name what to do instead, and `quick-rules.md`'s
  ban lines carry a short "→" move. A new *Substitutes* table in the AI-tell tier names the stand-in
  each removed pattern invites, with its positive move.
- New bans: violet as the default accent, stock imagery passed off as the client's own, drawn
  look-alike logos, parallax on text and scroll-jacking; in copy, stock lines, invented proof, the
  default cast of names, virtue words, two-fragment headings, quip closers, self-narration and
  template stories. Informed by the copy-tell research in Leonxlnx/taste-skill and the ban list in
  Leonxlnx/cook (both MIT), rewritten for this kit.
- Discovery's search-term sites add Awwwards for marketing pages (layout and type, not effects);
  reference intake routes capture archives such as Inspo like any live site, with their per-site
  `DESIGN.md` as a hypothesis.
- With no existing design system, a single page or post gets a short page-scoped `DESIGN.md` +
  `tokens.json` (under about 100 lines of DESIGN.md) unless the person skips it, so the build and its
  review have something to hold to. A page in an existing system still consumes that system.
- No-reference work: discovery mentions once that reference images usually lift the result and
  offers direction ideas and search terms (UI and non-UI sources) only when asked; the one
  question also accepts something the work belongs with. Brief-originated work names the obvious
  idea and discards it.
- README: links to stevensmith.dev carry `utm_source=github` and the repo name, so visits from the repo can be counted.
- README: title "Agentic Design Kit", a one-line promise matching the portfolio, a "Made by" line, an audience line, a three-step "Try it" and links to the latest release.

## 2.0.2 — bundled tooling excluded from app checks

- Project scans (directory, `--staged` and `--diff`) and token-consumer discovery now skip
  `.claude/` and `.agents/` as well as `.agentic-design-kit/`, so the skills' own deliberately
  failing fixtures can no longer fail a clean project or mask a real orphan token. Explicitly
  targeting those folders still inspects them.
- The public source can now rebuild its own distributions: exporting no longer fails on
  development-only helpers that are absent from the public repository.
- README hero image.

## 2.0.1 — separate project workspaces

- Neutralized private calibration labels in validator comments/documentation without changing
  checks or thresholds; added publication text/archive privacy regressions and gates.
- The brand-to-system worked example is now the fictional Example Studio; its derived tokens are
  unchanged and it no longer names a separate project.

- New pages/apps requested from an opened kit default to a separate project folder.
- New projects keep a complete versioned kit in .agentic-design-kit/ with relative agent contexts
  for later design, review, refinement and brand/system work; no account installation.
- Existing projects and explicit destinations retain their intended workspace; the helper refuses
  overwrites, kit-internal destinations and recursive creation from a project-local kit.
- Application scans and token-consumer discovery exclude the pinned kit; explicit kit targets
  remain available for maintenance.
- Generated bytecode is removed from raw source deliveries as well as excluded from ZIPs.

## 2.0.0 — agentic-design-kit

First public release under the agentic-design-kit name. Preserves the creative baseline accepted
during earlier internal development.

- Eleven first-party exploration, build, review, refinement, IA and system workflows.
- Contextual AI-tell review; original references remain available during direction studies.
- Agent-led visual brand guidelines linked to design-system creation and future application.
- Portable-folder, native-plugin and project-local Code distributions from one locked source.
- Public source, documentation, CI, licence/acknowledgements, checksums and publication-tree checks.
- Plugin namespace renamed to agentic-design-kit; remove/disable the previous plugin before switching.

### Validation scope and limits

Deterministic suites validate fixtures, wiring, tokens and detector behaviour. They do not prove
truthful agent execution, hidden host state, native installation or visual quality. The practical
baseline still requires rendered review and normal iteration. The new brand-authoring route has
no separate executed creative acceptance benchmark. Automatic CSS-to-brand extraction and
unconditional dark-ground brand derivation are not implemented.
