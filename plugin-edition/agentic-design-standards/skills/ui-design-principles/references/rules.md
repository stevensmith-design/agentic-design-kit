# UI Design Rules

Shared reference for `ui-design-principles` and `ui-design-review`. In this edition it holds the
three decision tiers (quality requirements, design decision gates, AI-tell risk indicators); the
design standards are indexed in `ui-design-principles/references/quick-rules`. Nothing here is banned absolutely except the Tier-1 quality requirements;
everything else earns its place through legible, systematic reasoning. Both skills load this file.

<!-- In this edition this is the only copy: ui-design-review reads it here, from its sibling skill. -->

Maintainer evidence IDs `C1`–`C27` below are traceability labels from the review that informed
these rules. They preserve source scope and uncertainty; they are not a new severity scale.


## Contents

In this edition the file is short enough to read whole.

- [Decision tiers and the override process](#decision-tiers-and-the-override-process)
- [Quality requirements](#quality-requirements) — correctness and completeness, non-negotiable
- [Design decision gates](#design-decision-gates) — patterns that must earn their place with legible, systematic reasoning
- [AI-tell risk indicators](#ai-tell-risk-indicators) — scrutiny triggers, not automatic failures; weight rises when several co-occur
- [Design standards](#design-standards): not in this edition; indexed in `ui-design-principles/references/quick-rules`

---

## Decision tiers and the override process

The rules below sort into three tiers. **Only the first is a hard line. Nothing in the other two is
banned absolutely — but a Tier-2 pattern is *presumed a defect by default*, and the design carries
the burden of a documented, functional justification to keep it.** Absence of that justification —
silence, "no reason found," or a reason that rests only on consistency/polish — *is* the finding;
the pattern's mere presence, unjustified, resolves to remove. The reviewer still assesses
*reasoning* rather than reflexively failing a technique that names a real job (the anti-dumb-linter
carve-outs stand — see the functional exceptions throughout), but the burden has flipped: "I
couldn't find a reason to keep it" now resolves to **remove it**, not leave it. "Failure: gradient
found" is still the wrong *phrasing*; "the gradient has no defined role and isn't documented —
presumed decorative, remove or justify" is the right one.

**Tier 1 — Quality requirements.** Correctness, completeness, accessibility, or demonstrated
performance failure. Wrong regardless of aesthetic intent; cannot be overridden. A failed contrast
ratio, inaccessible semantics, or a missing reachable/error state is a defect, not taste.
Performance patterns require scale and evidence: a layout animation across a large or repeated
subtree that measurably janks is a defect; a small isolated transition is a reviewable risk, not
automatically a correctness failure.

**Tier 2 — Design decision gates.** The patterns that read as AI slop *by default* — not because
they're forbidden, but because their unexplained use signals no decision was made. A gate is not a
"no"; it is a set of questions the choice must survive. A pattern passes the gate when it satisfies
**all** of:

1. **Purpose** — it does a specific job here (not "looks better").
2. **Direction-fit** — it follows from the Step-1 aesthetic commitment, the product, the audience,
   and the platform.
3. **Systematic** — applied as a system decision, not a one-off; the same choice recurs wherever the
   same condition does.
4. **Still communicates without it** — hierarchy/meaning don't *depend* on the effect (it survives
   grayscale / removal).
5. **No accessibility or hierarchy cost** — it doesn't break contrast, tap targets, or the reading
   order.
6. **Legible** — the reasoning is written where a reviewer can find it (`DESIGN` override log),
   not carried in the author's head, and applied where an existing brand/product language already
   points. Legibility requires the decision to **pre-date** the use: an override entry created in
   the *same* change that introduces the pattern is self-justification, not legibility — and is
   itself a finding.

**The bar is legible intent.** An unexplained choice reads as AI even when it's good — "I don't
understand why this button has a gradient" is a failed review regardless of the gradient's quality.
Some treatments also carry a cultural tax: guilt-by-association from AI-era overuse, so the intent
must be strong enough to outweigh the association *and* legible enough that the design itself
communicates it. A pattern that clears the six questions and is logged in `DESIGN` is a design
decision; the same pattern dropped in unexplained is a tell.

- **Legitimate:** a brand whose identity IS a warm cream palette uses a warm canvas, logged in
  `DESIGN`. Purpose, direction-fit, systematic, legible — it clears the gate.
- **Illegitimate:** the model self-decides a gradient button "looks better here." No purpose, no
  system, nothing written — the gate exists for exactly this.

**Tier 3 — AI-tell risk indicators.** Assemblies and co-occurrences that are *scrutiny triggers, not
failures on their own* (centered-hero assembly, icon-tile feature-card grids, badge-above-H1, stat
banner rows). One in isolation may be fine; several together is strong evidence the screen was
assembled from defaults rather than designed. Raise scrutiny as they stack — see the [AI-tell risk indicators](#ai-tell-risk-indicators) tier.

---

## Quality requirements

**Tier 1.** These cannot be overridden. They are not taste decisions — they are correctness,
completeness, accessibility, or performance failures. (Formerly "hard bans.")

| Requirement (violation) | Why it's non-negotiable |
|-----|--------------|
| **Placeholder text (Lorem Ipsum) in production** | Unfinished work shipped as complete. |
| **Demonstrably harmful layout animation** | Animating layout properties can trigger repeated layout. Treat large/repeated animations or measured jank as defects. For a small isolated control, review duration, affected subtree, frequency, and device performance before ruling; prefer `transform`/`opacity` when they preserve the intended geometry. |
| **No edge-case states designed** | Loading, empty, error, and zero-data states are part of the feature, not optional polish. A screen without these states is incomplete. |
| **Colour, desaturation, or opacity as the only state signal** (`C1`, `C27`) | A change within the colour channel is still colour-only: hue, greying, fading, desaturation, or opacity may reinforce state but must not carry meaningful state alone. Pair it with a persistent non-colour channel — an icon/mark, label, shape, border, weight, size, or position — and expose the state programmatically where it matters. The second channel does not have to be a check or icon: for a single-select segmented/tab control the selected item's fill + border + weight + position can already provide it (see *Single-select vs multi-select* under Color — semantic roles). There is no blanket prohibition on a grey avatar; the failure is state becoming ambiguous or unavailable when the appearance treatment is removed. |
| **Controls without a persistent accessible name/context** | Placeholder-only data-entry fields lose context after entry. Visible labels are the strong default for forms; compact search/filter controls may use another persistent accessible labelling pattern when purpose remains clear before, during, and after input. |
| **Semantic-palette leak** (semantic/index ramp used for decoration) | The palette that is supposed to *mean* something — safety, order, status, category — must not be spent on non-semantic decoration. Drawing a decorative bar, border, or fill from the semantic/index ramp (e.g. phase bars from `index-a/b/c`, a "goal" label tinted from the status ramp) corrupts the meaning-carrying layer: once the ramp appears where it encodes nothing, it can no longer be trusted where it encodes something. This is a correctness failure in the signalling system, not a taste call — it is **not waivable by an override** and essentially never clears sign-off. Fix: carry decoration/hierarchy with the neutral ramp, surface, weight, or structure; reserve the semantic ramp for real encoded meaning. |
| **Deceptive patterns** (dark patterns) | The interface works against the person it serves. Check every sign-up, purchase, subscription, consent and exit path for: **sneaking** (costs, fees or auto-renewal revealed late or not at all; items added to a basket unasked) · **interface interference** (pre-ticked opt-ins, confirmshaming such as "No thanks, I like paying more", the costly choice styled as the default, key terms hidden in low contrast or small print) · **obstruction** (leaving, cancelling or deleting harder than joining — the test is that exit takes no more steps or channels than entry) · **nagging** (a dismissed prompt that keeps returning) · **forced action** (an account, contact detail or consent demanded before the person gets what they came for, when the task does not need it) · **false urgency or social proof** (fake timers, invented stock or viewer counts). A brief or client request does not waive it — surface the conflict to the person instead. |

---

## Design decision gates

**Tier 2.** These are the reach-for-it defaults that produce generic output *when unexamined*. Each
row below names a pattern and its usual failure. Read it as a **gate, not a ban — but a gate whose
default is closed**: the pattern is *presumed a defect*, and becomes available only to a design that
actively runs it through the six gate questions (Purpose · Direction-fit · Systematic ·
Still-communicates-without-it · No a11y/hierarchy cost · Legible) *and logs the decision in*
`DESIGN`. The reviewer assesses whether that documented reasoning exists and holds; **absence of
it is the finding, not a reason to wait for proof of failure.** An unexplained instance is a defect
to remove-or-justify; a justified, documented, systematic one is a design decision. Consistency
alone does not clear the gate — a repeated decorative gesture is systematic *decoration* (see the
"What does NOT count as justification" list under *Decision tiers and the override process* → this
file's adjudication guidance, mirrored in `design-refine/references/review/adjudication`).
(Formerly "default bans.")

**Reviewer stance — assess the reasoning, both directions:**

- ✗ *"Gradient on the primary button. No entry in DESIGN, used on one button only, no stated
  purpose — the gate isn't cleared. Finding: reads as decoration/AI-default."*
- ✓ *"Gradient on the onboarding hero. DESIGN logs it: brand palette, immersive surface, 2 stops
  within 40° hue, one direction system-wide, hierarchy survives grayscale. Gate cleared — no
  issue."*

The verdict language is the tell: write "the gradient lacks a defined role and isn't documented,"
never "failure: gradient found."

### Study-proof authority

For `/direction-study` proofs, the dated human reference-intake answer is the authority for
approved Tier-2 traits. Record the trait, scope, purpose and answer in the study brief and link it
from the provisional contract; no production `DESIGN`, tokens or scan exception is required.
The human may approve in the current session before proof-building. This is not model-authored
self-authorization. Pending or declined traits are not silently implemented or silently removed;
settle the conflict with the person before proposing the affected direction.

In this mode, aesthetic defaults such as one accent, a tinted near-white canvas, a radius ceiling,
flat cards or a single family are fallback heuristics, not quality floors. Choose values from the
approved reference intent and the content. Gradients, layering, large radii, illustration and other
approved traits still need a clear role and a coherent implementation. Contrast, readable type,
focus, interaction clarity, responsive integrity and reduced-motion requirements remain binding.
Review the rendered result for evidence of harm or generic assembly; neither the presence nor the
absence of a named pattern establishes quality. Production authoring below resumes after selection.

### Authoring resolution — ship the default, propose the pattern

When *authoring* a Tier-2 gated pattern (the recurring five — gradient, elevation shadow,
glass/blur, oversized radius, dark theme — plus colored side-stripe borders and tinted shadows),
"propose" does **not** mean "implement the gated form and write its authorizing `DESIGN` entry in
the same change." That is self-authored justification, and self-authored justification is not
legibility (gate question 6). Instead:

- **Implement the default (flat / solid / neutral) form now** — the form that needs no gate.
- **Surface the gated pattern as a labeled suggestion** carrying its six-gate justification (Purpose
  · Direction-fit · Systematic · Still-communicates-without-it · No a11y/hierarchy cost · Legible),
  for a human to ratify.

**A `DESIGN` the model wrote is a proposal, not an authority.** The gate asks whether a decision
was made and logged; it cannot distinguish a human's decision from the model's own output written
down in the same session. When the system file was authored (or materially extended) by the model in
this session, it does not carry authority over that session's own gated choices — citing it is the
self-authored justification this section already rejects, one step earlier in the chain. Two
consequences:
- **Pre-existing beats same-session.** An override entry authored *before* the work began, by a
  human or in a ratified prior session, clears the gate. One written alongside the code it
  authorizes does not.
- **The system itself is reviewable.** A design system can be internally coherent, cleanly
  documented, consistently applied — and made of unexamined defaults. Coherence checks measure
  agreement between tokens; they say nothing about whether the tokens were chosen. When a defect
  traces back to a value in `DESIGN`, the finding is against the *system*, not just the screen,
  and "the system says so" is the thing being questioned rather than the answer.

This generalises beyond the recurring five to any gated choice the model both made and documented —
type stack, display scale, spacing rhythm, canvas colour.

The gated form ships only after **(a)** a human ratifies the proposal, or **(b)** a **pre-existing**
`DESIGN` override entry (resolved through `scan-exceptions.conf`) already authorizes it. Absence
of a prior decision resolves as "no": ship the default, keep the pattern as a proposal. This
restores the hard-ban's friction at the point of *shipping* while keeping the escape hatch at the
point of *proposing* — good design surfaces as a reviewable proposal instead of being silently
dropped, and the model cannot self-authorize the pattern into the code. (The review-side mirror of
this resolution is in `design-refine/references/review/adjudication` → NEEDS INTENT.)

### Decision gates for the recurring five

The five patterns that most often show up unexamined. Each is legitimate through its gate; the
questions below are how the reviewer (and the author) tell a decision from a reflex.

| Pattern | Passes the gate when… | Fails when… |
|---------|----------------------|-------------|
| **Gradient** (button/surface) | Documented in DESIGN: named surfaces, 2–3 stops within ~90° hue (or single-hue), one direction system-wide, hierarchy survives grayscale, no contrast interference. The one button gradient is the same-hue ≤5% lightness light-cue applied to *every* primary. | No DESIGN entry; per-element; two distant hues through gray; hierarchy leans on it; on chrome/text. |
| **Shadow** for elevation | Neutral (near-black), role-based from the `--elev` ramp, positive y-offset, spent only where the element floats/is tappable (elevation-by-role). | Brand-tinted or glow; offsetless `0 0`; on a static data card; eye-tuned per element. |
| **Glass / blur** | On native chrome that overlays *scrolling* content (nav/tab bar, sheet) — one place, justified by the overlay relationship. | On resting content cards/panels as a default surface treatment; more than the one justified instance. |
| **Oversized radius** (>16px) | A committed soft/playful **mobile** direction sets 20–24px as one named token, and every nested radius derives concentrically (inner = outer − gap). | Ad-hoc large radius; mixed radii; nesting that ignores the concentric rule. |
| **Dark theme** | A system feature paired with light, or a committed aesthetic direction in DESIGN; contrast re-checked on the dark surface; accents desaturated. | Dark-by-default "because it looks premium"; medium-grey body text failing AA; no light pair. |

### Visual

| Default-off pattern | Why | Fix (or the gate it must clear) |
|-----|-----|-----|
| **Gradient buttons / interactive elements** | Single most recognizable AI-design tell. Adds false depth with no meaning. | Flat solid color from the semantic color system. Exception: a same-hue vertical gradient of ≤ ~5% lightness on a primary button is a light-source cue (top lighter — see Shadows), not decoration. Commit it in DESIGN and apply it to every primary. |
| **Gradient text** | `background-clip: text` + gradient. Decorative, never meaningful. | Solid color — emphasize with weight or size instead |
| **Colored side-stripe borders** | `border-left/right` as a colored accent on cards, lists, callouts. Always a shortcut. | Full border, background tint, leading icon, or nothing |
| **Decorative accent border / stripe / top-bar** | A coloured top-bar, side-stripe, or accent border on a card or section that **encodes no data** — presumed decorative by default. Hierarchy and order are carried by structure, weight, or surface, not an applied accent. "The three phases each get a coloured bar" does **not** justify it: consistency is systematic decoration, and encoding only *position* (leftmost = phase 1) is not encoding meaning. Clears the gate only when the colour maps to a **real documented status/category** (not mere order) and is logged. If the colour comes from the semantic/index ramp, it is a Tier-1 semantic-palette leak, not this gate. | Carry order/hierarchy with structure, weight, spacing, or surface; drop the accent, or map it to a real status and log it |
| **Ghost-card pattern** | `border: 1px solid` AND `box-shadow` with blur ≥ 16px on the same element. Looks unresolved. | Pick one: solid border, OR shadow ≤ 8px blur |
| **Border radius ≥ 24px on cards / containers** | Ad-hoc oversized radius reads as AI default. The deeper tell is incoherence: mixed radii, or nesting that ignores geometry. | Cards top out at 16px by default. A soft/playful **mobile** aesthetic commitment may set 20–24px as the system value — one named token, committed in DESIGN (Habee-class apps do this). Every nested radius then follows the concentric-radius rule (see Border radius scale). |
| **Warm/cream/sand backgrounds as unmotivated default** | Token names like `--paper`, `--cream`, `--sand`, `--bone`, `--linen` are tells in themselves. The ban is on warm tints unrelated to the brand — not on warmth. | Derive the canvas from the brand hue at 2–5% saturation (see Choosing the canvas). A warm canvas is legitimate exactly when the brand is warm (Habee: yellow brand → warm neutral canvas) and it's committed in DESIGN. Saturation above ~8% reads as "cream paper" regardless of motivation. |
| **Purple gradient on white / violet as the default accent** | The single most clichéd AI color scheme. Violet, indigo or lavender is what the model reaches for when no brand colour is given. | Take the accent from the brand hue. With no brand colour, take it from the subject (its materials, place or product) and log the reason in DESIGN. Violet only when the brand is violet |
| **Glassmorphism as decoration** | Blurs and glass cards as default surface treatment. | Purposeful only — one element maximum, justified by context |
| **Generic feature-card template** | The icon-tile + heading + blurb card, ×3–6, is the universal AI template. The tell is the template — and screens mixing 4+ card treatments — not repetition itself. | Design one strong card primitive and repeat it consistently (repetition of a considered primitive is a signature, not a tell), or use a non-card pattern. Never the icon/heading/blurb template; never 4+ different card treatments on one screen. |
| **Nested cards** | Cards inside cards. No cost function for visual weight. | Flatten with spacing, typography, and dividers |
| **Card wrapping individual preference rows** | Each toggle or preference row gets its own card container. The card boundary implies "I am a distinct object" when the row is just a list item. Inflates visual weight with no semantic meaning. | One card container per preferences section; rows inside it separated by dividers |
| **Unmotivated cards on homogeneous lists** | Repeating a heavy container around every same-type item can obscure grouping and inflate visual weight. | Start with rows/dividers for dense scanning; use cards when grouping, variable content, drag behaviour, selection, or the established product language gives the boundary a real job. |
| **Eyebrow text on every section** | Small all-caps tracked labels above every heading. AI editorial grammar. | Let each heading name its section, and group sections with spacing or a surface change. One deliberate kicker, applied as a system, is the only other route |
| **Numbered section markers (01 / 02 / 03)** | Display numbers as section labels when content is not a true sequence. | A real sequence gets an ordered list or a step indicator; otherwise the headings carry the order |
| **Rounded-square icon tile above heading** | Small icon in a rounded-square container above a heading. The universal AI feature-card template. | Side-by-side icon + heading, or icon in flow without its own container |
| **Hand-drawn / sketchy SVG illustrations** | Crude hand-coded SVG scenes. Reads as amateurish. | A real product screenshot or photograph; with none, let type lead (the headline or one key figure set large) |
| **Decorative stripe / grid backgrounds** | Diagonal stripes or CSS grid overlays as texture. | Plain surface, product structure, or real assets |
| **Radial glow orbs / dark aurora background** | Radial gradients behind hero content. Learned as "premium dark mode" without purpose. | Plain dark surface, or a purposeful background image |
| **Neon / high-chroma palette on dark surface** | 5+ high-chroma accent colors on a dark background. Dribbble "modern SaaS" by reflex. | One saturated accent maximum; all others from the semantic role system |
| **Emoji as system / chrome icons** | Core UI elements (buttons, nav, notifications) use emoji. Chrome must stay visually distinct from content — when the content itself is emoji or emoji-labelled categories, emoji chrome destroys the distinction entirely. | SVG icon set throughout system chrome. Emoji in content and section labels is a legitimate JP consumer-app convention when it's a documented system (one emoji per category, logged in DESIGN) — never in buttons, nav, or notifications. |
| **Status dots on every item** | Colored dots on every list item with no semantic system. | Dots only where real status exists; use a label if the state isn't obvious from color |
| **Rainbow side tabs / multicolored card accents** | Multiple competing accent colors on adjacent card borders. No color budget. | One brand accent; semantic colors only (success/warning/error); never decorative |
| **Oversized italic serif hero headline** | A frequently repeated generic landing-page treatment when unrelated to the brand or content. | Set it roman, choose a product-specific display treatment, or document why it fits |
| **Image scale or rotate on hover** | Recurring AI-generated signature with no interaction meaning. | Let imagery sit still; use a color overlay or caption reveal if feedback is needed |
| **Stock or library imagery passed off as the client's own** | A stock photo framed as the client's product, team or place misleads the visitor, and a product page that never shows the product reads as a template. | The client's real photographs and screens. A stand-in is named as a stand-in in the handoff, never captioned or framed as theirs |
| **Drawn look-alike of a real logo or brand icon** | A hand-drawn approximation of a real mark is both wrong and recognisably fake. | The real asset from the client or the brand's own press kit; with none, the name set in type |
| **Generic fonts as the design choice** | A default system/grotesk—or a fashionable display face—used without a product-specific typographic reason. | Choose type for the product's register; a utilitarian system font may be correct when intentionally handled |
| **Translucent fills on resting content cards** | `rgba(255,255,255,0.7–0.9)` on cards/panels/rows over a tinted or gradient canvas never resolves to a clean surface; the colour varies across the card and separation reads as mush. Glassmorphism's quieter cousin — a top cheapness tell on light UI. | Opaque solid fill for all resting content surfaces. Reserve translucency + blur for native chrome that overlays scrolling content (nav/tab bars, sheets) — never content cards. |
| **Gradient or glow layer as the page/app background** | A `linear/radial-gradient` body background, or fixed "ambient" glow blobs behind content, is the light-mode twin of the banned dark-aurora orbs. Behind a card it destroys the value step. | One flat solid canvas colour. Separation comes from the surface system, not the background. |
| **Brand-tinted or coloured shadows for elevation** | Teal/purple-tinted `box-shadow`, or `glow` tokens used to lift elements, reads as decoration not depth — and at low opacity it's invisible, so nothing separates. | Neutral near-black shadow (`rgba(17,24,22,…)`). Glows are never an elevation tool. |
| **Pill badge directly above the hero H1** | The "✨ Now with AI" chip stacked over a centered headline — a near-universal slop marker. | Cut it, or fold the message into the headline or subhead |
| **Eyebrow / kicker / mono-cap label directly above the hero H1** | The *text* twin of the badge above — same slot, same job, and it survives every other rule in this file because they are all scoped to **repetition**. "Eyebrow on *every* section" and the Tier-3 co-occurrence count both permit a single instance, and the hero is where that allowance invariably gets spent. Scoped here to the hero specifically: an eyebrow above the hero H1 is **presumed decorative regardless of whether it repeats**. | Fold the message into the headline or the subhead, or cut it. It clears the gate only through Tier 2 with a stated purpose logged in `DESIGN` — and *"it labels the section"* is not a purpose when the H1 directly below already names it. A named brand system that uses kickers deliberately and systematically can still clear this; what changes is that the hero instance is no longer the free one. Where a kicker does clear the gate, it stacks vertically above the heading — never tag-left / heading-right. |
| **Stat banner row** | 3–4 big numbers with labels in a horizontal band, used as decorative scaffold. | Put each number in the sentence it proves. A row only of plain facts the brief gives (a price, the hours, a count) |
| **Permanent dark theme as unmotivated default** | Dark-by-default used as atmosphere without product/platform rationale, often with weak secondary-text contrast. | Treat dark mode as a system feature or committed aesthetic direction, and verify every contrast relationship |
| **The default SaaS nav bar** | Wordmark hard-left · 3–5 inline text links centred or right-grouped · a CTA button hard-right · full viewport width · sticky · white background · 1px hairline border-bottom. The most-recognised navigation fingerprint, emitted by default because nearly every SaaS site in the training data shipped it. Its failure is that it is **genre-blind**: the identical shape lands on a wedding photographer's portfolio, a bakery, a B2B dashboard and a manifesto. When the nav cannot tell you what kind of product you are on, the page was templated rather than designed. A minimal two-link version of it is the weakest case of all. | Decide the navigation archetype deliberately and record it in `DESIGN` (see Platform notes → Page navigation (web)). Alternatives that are equally standard and not fingerprints: a detached floating pill, a masthead, a side rail, an edge-aligned minimal bar, a command-palette-first nav, a banner-plus-retract. Reach for the bare wordmark-plus-two-links shape only when the page genuinely has two destinations. A dense, deliberately-composed marketing bar (wordmark · 4–6 centred links · CTA) is a legitimate archetype — what is presumed a defect is the *unexamined reflex*, not the shape's existence. |
| **Centered-hero assembly** | Badge + centered H1 in a generic sans + two-button pair: the complete AI landing-page template, even when each part passes individually. | Break the assembly: asymmetric layout, product-first hero, or a real screenshot as the anchor |

### Motion

| Default-off pattern | Why | Fix (or the gate it must clear) |
|-----|-----|-----|
| **Bounce / elastic easing** | Spring physics on flat UI surfaces. Bounce is not a property of digital panels. | ease-out-quart/quint/expo. Reserve spring for physically simulated elements (drag, scroll-linked) |
| **Parallax on text / scroll-jacking** | Text moving at a different speed from the page, or scroll taken over to drive a sequence, makes reading fight the input. | Text scrolls with the page and scroll stays the user's. Put motion on media, or use one orchestrated entrance (see Motion) |

### Copy

| Default-off pattern | Why | Fix (or the gate it must clear) |
|-----|-----|-----|
| **Marketing buzzwords in UI copy** | "Supercharge," "streamline," "empower," "enterprise-grade," "world-class," "next-generation," "game-changing" in buttons, headings, microcopy. | Specific verb + noun describing what the product literally does |
| **Em-dash overuse** | More than 2 em-dashes per text block is an AI cadence tell. | Use commas, colons, periods, or parentheses |

---

## AI-tell risk indicators

**Tier 3 — scrutiny, not failure.** These are *assemblies* — combinations of individually-defensible
choices that, stacked, are the signature of a screen generated from defaults rather than designed.
No single indicator is a finding on its own; a considered design can carry one deliberately. **The
evidence is cumulative: weight rises as they co-occur.** One is a shrug; three on the same screen is
a strong tell worth a direct conversation about whether any decision was actually made.

The reviewer treats these as a co-occurrence count, not a checklist of bans:

- **Centered-hero assembly** — badge + centered H1 in a generic sans + a two-button pair. Each part
  passes alone; together they are the complete AI landing-page template.
- **Icon-tile feature-card grid** — the rounded-square-icon + heading + blurb card, repeated ×3–6.
  The template is the tell, not the repetition.
- **Badge-above-H1** — the "✨ Now with AI" chip stacked over the headline, or its text twin, the
  hero eyebrow/kicker above the H1 (which is separately gated under *Design decision gates* — it
  does not need a second instance to be a finding).
- **Stat banner row** — 3–4 big numbers in a horizontal band used as decorative scaffold rather than
  real, sourced data.
- **Eyebrow-on-every-section** — small all-caps tracked labels above every heading (AI editorial
  grammar).
- **Numbered section markers** (01 / 02 / 03) where the content is not a true sequence.
- **Symmetry-everywhere** — every section centered, equal weight, no focal asymmetry.
- **Tracked capitals as the label voice** — nav links, tags, table heads and captions all in small
  spaced-out capitals: the eyebrow's grammar spread across the page.
- **Pill everything** — every button, tag, input and badge fully rounded whatever its role.
- **Near-black with one acid accent** — a dark ground and a single neon lime, cyan or orange as
  the whole palette.
- **Hairline broadsheet** — thin rules between every block, a serif display and newspaper columns
  standing in for an editorial idea.
- **Glyph punctuation** — meta lines joined by middle dots (`Mar 3 · 5 min · Design`), arrows
  glued onto link text (`Read more →`).
- **Imitation material** — CSS bevels, embossing, stamped-metal, chalk or paper effects faking a
  material the page never really shows. Show the real material as a photograph or produced asset,
  or drop the effect.
- **Geometric crop on an organic subject** — a circle, polygon or blob mask standing in for a
  person's or object's real outline. Use the uncropped photograph or a cut-out with a real edge.

**How to weigh it:** name the indicators you see and count them. One, with a plausible reason, is
noted and passed. Two or more with no unifying rationale downgrade **Contextual fitness / Craft**
and warrant the first-principles question: *was this designed, or assembled?* The fix is never
"remove the gradient" — it's "break the assembly": introduce asymmetry, lead with the product,
anchor on a real screenshot, cut the scaffold.

The individual patterns keep their detailed rows under [Design decision gates](#design-decision-gates) (each still has its own gate); this tier is about what their
**combination** signals.

**Substitutes.** A ban without a positive move leaves a gap, and the model fills it with the
nearest stand-in that does the same job. Every row above names its positive move in the Fix column;
use it. When a pattern is removed, check what took its slot: a stand-in doing the same job is the
same finding.

| Removed | Stand-in that takes its slot | Positive move |
|---|---|---|
| Badge above the hero H1 | Eyebrow or mono-cap kicker in the same slot | The message in the headline or subhead |
| Eyebrow on every section | Numbered markers, mono tags, coloured pills | Headings that name the section |
| Gradient or glow background | Cream or tinted canvas, blurred image wash | One flat canvas from the brand hue |
| Icon-tile feature cards | The same grid with numbers or emoji in the tile | One considered card primitive, or rows |
| Purple accent | Indigo, blue-violet, lavender tint | The accent from the brand hue or the subject |
| "Not X but Y" | "rather than", "instead of", "without the" | State the positive fact alone |
| Hype words | Virtue words: quietly, honest, steady, thoughtful | A fact in place of the adjective |
| Em dashes | Comma splices, every sentence a full stop | Colons, brackets or semicolons where natural |
| "Be specific" | Invented numbers and anecdotes | The brief's facts, or a plainer line |
| Short, punchy lines | A drumbeat of fragments | Let one sentence per section run long |
| Tracked-caps labels | Mono labels, bold small caps | The body face a step smaller, sentence case |
| Pills everywhere | Every corner at the scale's largest radius | Radius by role from the radius scale |
| Middle-dot meta, glued arrows | Slashes or pipes between items; a chevron icon after every link | Meta items in their own slots; link text that names the destination |

Don't over-correct: a list of three when there are three things, plain "is" and "has", and selling
on a sales page are not tells.

---

## Design standards

Not in this edition: the plugin directory limits how much text a plugin can carry. Every
standard (the four registers, surfaces and elevation, colour, typography, contrast, tap targets,
buttons, forms, spacing, behaviour and recovery, AI and agentic interfaces, copy, motion, platform
notes and the rest) is indexed rule by rule, with its numbers, in `ui-design-principles/references/quick-rules`. Where a skill
names one of those sections here, the lines for it in `ui-design-principles/references/quick-rules` are the rule. The full text
is part of the full kit (see the `full-kit` skill).
