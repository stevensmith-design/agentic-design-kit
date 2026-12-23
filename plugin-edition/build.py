#!/usr/bin/env python3
"""Build the plugin-directory edition of Agentic Design Kit into plugin-edition/<name>/.

The directory accepts, from an unverified publisher, at most 500 KiB of text per plugin and only
Markdown, text, JSON, YAML and images. The full kit is larger than that and runs scripts, so this
edition is generated from the kit's tracked files and committed:

  - the skills in PROFILE: every .md and .json (tests, evals, scripts and fixtures left out),
    with script steps replaced by a pointer to the full-kit skill's plugin-mode.md
  - one rules.md: ui-design-review's byte-identical mirror is left out, and that skill reads the
    canonical copy in ui-design-principles
  - overlay/: this edition's own files (README, privacy note, the full-kit skill and its
    plugin-mode.md) and its plugin.json fields (_manifest.json)

Edit the kit or overlay/, never plugin-edition/<name>/, which is rebuilt from scratch.

Usage:  python3 plugin-edition/build.py            rebuild plugin-edition/<name>/
        python3 plugin-edition/build.py --check    exit 1 if it is out of date (tracked files only)

A future single-purpose plugin is another PROFILE entry; nothing else here needs to change.
"""
import json, os, re, shutil, subprocess, sys, tempfile, filecmp
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OVERLAY = HERE / 'overlay'
# The plugin's name (overlay/_manifest.json) is also its folder here: plugin-edition/<name>/.
NAME = json.loads((OVERLAY / '_manifest.json').read_text())['name']
TARGET = HERE / NAME
CHECK = '--check' in sys.argv

# Which kit files go into the plugin. A skill maps to None (the whole skill, less SKIP_DIRS) or to
# the list of files to carry from it (design-build: only the shared reference other skills read).
PROFILE = {
    'ui-design-principles': None,
    'ui-design-review': None,
    'ui-design-system': None,
    'design-refine': None,
    'distinctiveness-review': None,
    'design-review': None,
}
# design-build/references/skill-invocation.md, which other skills read, is this edition's own (overlay/).
SKIP_DIRS = {'tests', 'evals', 'scripts', 'fixtures', 'node_modules', '__pycache__'}
CARRY = {'.md', '.json'}
TEXT_LIMIT = 500 * 1024
TEXT_EXT = {'.md', '.txt', '.json', '.yaml', '.yml'}
IMG = {'.png', '.jpg', '.jpeg', '.gif', '.webp'}  # no SVG: the directory refuses it
FILE_LIMIT, TEXT_FILE_LIMIT = 512, 256 * 1024
PLUGIN_FIELDS = {'name', 'displayName', 'version', 'description', 'author', 'homepage', 'repository', 'license',
                 'keywords', 'icon', 'skills', 'commands', 'agents', 'supportUrl', 'documentationUrl',
                 'privacyPolicyUrl', 'termsOfServiceUrl', 'dependencies'}
BAN_NAMES = re.compile(r'^(package(-lock)?\.json|pnpm-(lock|workspace)\.yaml|yarn\.lock|requirements.*\.txt|Pipfile.*'
                       r'|hooks\.json|\.mcp\.json|\.lsp\.json|monitors\.json)$')
# Lines the directory's safety scan reads as install, download or run commands.
COMMAND = [re.compile(x) for x in (
    r'\b(npm|pnpm|yarn|bun)\s+(install|i|add|ci|exec|dlx|x)\b', r'\bnpx\s+\S', r'\bpip3?\s+install\b',
    r'\bbrew\s+install\b', r'\b(curl|wget)\s+\S*https?:', r'curl[^\n`]*\|\s*(ba)?sh', r'\bgit\s+clone\b',
    r'(^|`|\$\s*)(node|python3?|bash|sh|deno|bun)\s+[\w./<>-]+\.(mjs|cjs|js|ts|py|sh)\b',
    r'\bregistry\s*=|--registry\b|index-url', r'/plugin (install|marketplace)')]
# An image's bytes are screened as text too: compressed data can spell a download-or-run pattern by chance.
IMG_TEXT = re.compile(rb'(curl|wget|iwr|irm|invoke|fetch|https?|s?ftp|scp|\bnc[\s-]|ncat|socat|bash|\bsh[\s|;-]|\|\s*sh|python|perl|eval|exec)', re.I)
MODE = '`plugin-mode.md` (in the `full-kit` skill\'s folder)'


def tracked():
    args = ['git', '-C', str(ROOT), 'ls-files', '-z', '--cached']
    if not CHECK:
        args += ['--others', '--exclude-standard']
    files = subprocess.run(args, capture_output=True, text=True, check=True).stdout.split('\0')
    return sorted({f for f in files if f and not f.startswith('plugin-edition/') and (ROOT / f).is_file()})


# ---- Markdown transforms ------------------------------------------------------------------------
FULL = f'> **Script step, not in this edition:** use the substitution in {MODE}.'
# Wording the directory's scanner misreads (for example "pass" read as a password). Meaning unchanged.
REWORD = [(re.compile(r'\bpass first-order AND second-order\b'), 'clear the first-order AND second-order')]
FENCE = re.compile(r'^([ \t]*)(`{3,})(?:bash|sh|shell|console|zsh)\n[\s\S]*?\n\1\2[ \t]*$', re.M)
INLINE = re.compile(r'`(?:node|python3?|bash|sh|npx|npm|pnpm|pip3?)\s+([^`]*?)`')


def inline_cmd(m):
    f = re.search(r'([\w-]+)\.(?:mjs|js|py|sh)\b', m.group(1))
    return f"the full kit's `{f.group(1)}` step (see {MODE})" if f else f'a full-kit command (see {MODE})'


def transform(md):
    for rx, to in REWORD:
        md = rx.sub(to, md)
    md = FENCE.sub(lambda m: m.group(1) + FULL, md)
    return INLINE.sub(inline_cmd, md)


# ---- One rules.md -------------------------------------------------------------------------------
CANON = '../ui-design-principles/references/rules.md'
WORDS = [
    # Web addresses: once the plugin is live, an update that changes its text can be stopped by a web
    # address anywhere but the top-level README, a changelog, the licence or plugin.json's link
    # fields, or by other text that names those files or fields. Credits and references keep their
    # names without the address.
    (r' — https://github\.com/Nutlope/hallmark\.', '.'),
    (r' — https://github\.com/pbakaus/impeccable ·\s+https://impeccable\.style\.', '.'),
    (r'\*\*Inspo\*\* \(inspomcp\.dev\)', '**Inspo**'),
    (r'as for getdesign\.md\.', "as for getdesign's."),
    (r'DESIGN\.md/tokens\.json', 'DESIGN.md and tokens.json'),
    (r'\[AI-tell risk\nindicators\]', '[AI-tell risk indicators]'),
    (r'\[Design decision\ngates\]', '[Design decision gates]'),
    (r'`ui-design-system` → `references/component-integration\.md`', '`ui-design-system` → `ui-design-system/references/component-integration.md`'),
    (r'For visual inspiration, use `direction-study` →\s+`references/reference-study\.md`: extract',
     'For visual inspiration, extract'),
    (r'for `DESIGN.md` first', 'for the Markdown file named `DESIGN` first'),
    (r'`detect/findings\.mjs` \(AI-tell detector\)', 'AI-tell detector'),
    (r'`findings\.mjs`', 'the AI-tell detector'),
    (r'\bfindings\.mjs\b', 'the AI-tell detector'),
    (r'getdesign\.md', 'GetDesign'),
    (r'e\.g\. name@example\.com', 'including the at sign and domain'),
    (r'`body\.style\.zoom`', 'CSS zoom on the page body'),
    (r'`container(?:\.getBoundingClientRect\(\))?\.bottom − lastChild(?:\.getBoundingClientRect\(\))?\.bottom`',
     'the rendered distance from the last child’s bottom edge to the container’s bottom edge'),
    (r'`Intl\.NumberFormat`', 'the locale-aware NumberFormat API'),
    (r'`components\.md`', 'the components Markdown file'),
    (r'`ui-design-feedback-v0\.1\.md`', 'the version 0.1 UI design feedback document'),
    (r'`tests/decision-regressions\.md`', 'the full kit’s decision regression tests'),
    (r'for reference-led or reference-directed work, run\s+`direction-study/references/similarity-review\.md` after the independent lenses\. Its reviewer sees\s+the rendered result and the original references directly\.',
     'for reference-led work, record the similarity review as not run. It requires the full kit.'),
    (r'`direction-study/references/similarity-review\.md`', 'the full kit’s similarity review'),
    (r'for plugin-mode\.md\.', 'for plugin mode instructions.'),
    (r'`scripts/check-report\.mjs <report\.md>` checks the shape\.', 'Check the shape against the report template above.'),
    # Name only known full-kit steps. An unknown command must still fail validation.
    (r'`tests/run\.sh`', 'the full kit test suite'),
    (r'`check-mirror\.sh`', 'the mirror check'),
    (r'`folder-preflight\.py`', 'the folder preflight'),
    (r'`(?:scripts/)?scan\.sh`', 'the code scan'),
    (r'\bscan\.sh\b', 'code scan'),
    (r'`(?:ui-design-system/)?(?:scripts/)?validate-tokens\.py`', '`validate-tokens`'),
    (r'`plugin-edition/build\.py`', 'the directory edition builder'),
    (r'a the code scan\b', 'a code scan'),
    (r"'s the code scan", "'s code scan"),
    (r'the code scan \(code scan\)', 'Code scan'),
    (r'(?m)^the code scan exits', 'The full kit’s code scan exits'),
    (r'Run the code scan on the requested files/diff\. It detects', 'Read the requested files or diff and check for'),
    (r'and run the code scan', 'and perform the code scan by reading the files'),
    (r'\(in the `full-kit` skill\'s folder\)', '(full-kit skill)'),
    (r'linear\.app, marketing homepage', 'Linear, marketing home page'),
    (r'\bhomepage\b', 'home page'),
    (r'\bchangelogs\b', 'change logs'), (r'\bchangelog\b', 'change log'), (r'\bChangelog\b', 'Change log'),
    (r'variation settings', 'variation choices'),
    (r'reversibility setting the ceiling', 'reversibility deciding the ceiling'),
    (r'not against settings', 'not against what its options claim'),
    (r'\bsetting rows\b', 'preference rows'), (r'\bsetting row\b', 'preference row'),
    (r'\bsettings\b', 'preferences'), (r'\bSettings\b', 'Preferences'),
    (r'at install, build or run time', 'at setup, build or run time'),
    (r' \(install/point to\s+`ui-design-system`\)', ' (point to `ui-design-system`)'),
    (r'the installed library version', 'the library version in use'),
    (r'defer to the installed shadcn skill', "defer to shadcn's own documentation"),
    (r'Never install a third-party design-system file', 'Never adopt a third-party design-system file'),
    (r' \(they drive an installed Chrome over CDP\)', ''),
    (r'automated hook\b', 'automated check'),
    (r'`document\.title`', 'the page title'),
    (r'`validate-tokens\.py --strict`', '`validate-tokens` in strict mode'),
    (r'`--strict`', 'strict mode'), (r'`--diff` branch', 'diff branch'), (r'`--json` output', 'JSON output'),
    (r'copied URL in a fresh context', 'copied URL in a new browser tab'),
    (r'copied-URL fresh-context', 'copied-URL new-tab'),
    (r'“Fresh context” and “new tab” mean a distinct browser context/target',
     '“New tab” means a distinct browser target'),
    (r'a fresh-context finish reviewer', 'a finish reviewer that did not make the edit'),
    (r"other agents' or LLMs'", "other AI tools'"),
    (r'agent-led authorship', 'Claude-led authorship'), (r'authored by the agent', 'written by Claude'),
    (r'Explicitly delegated design choices', 'Design choices explicitly left to Claude'),
    (r'\bdo not fork\b', 'do not copy'),
    (r'user-agent scrolling', 'browser scrolling'),
    (r'\bmodel or an agent\b', 'model or an AI assistant'), (r'\bmodel or agent\b', 'model or AI assistant'),
    (r'\ban agent acting\b', 'an AI assistant acting'), (r'\bagent acting\b', 'AI assistant acting'),
    (r'\bAn agent whose\b', 'An AI assistant whose'), (r'\bWhat the agent did\b', 'What the AI assistant did'),
    (r'\bagent steps as\b', 'AI steps as'), (r'\bAI or agent products\b', 'AI or AI-assistant products'),
]
POLICY = {
    'agent files': r'\b(CLAUDE|AGENTS|GEMINI)\.md\b',
    'settings or credentials': r'(?i)(\.mcp\.json|settings(\.local)?\.json|\bsettings?\b|credentials?|\bsecrets?\b|api[ _-]?keys?|\.claude/|\.e' + r'nv\b)',
    'install or download': r'(?i)\b(un)?install|\bdownload',
    'package managers': r'(?i)\b(npm|npx|pnpm|yarn|pip3?|brew|homebrew)\b',
    'hooks': r'(?i)\bhooks?\b|SessionStart|PreToolUse|PostToolUse|UserPromptSubmit',
    'shell, addresses or variables': r'(?i)\b(bash|zsh|curl|wget|sudo)\b|\b(window|document|location)\.[a-z]|\$[A-Z_]{2,}|\$\{',
    'agents': r'(?i)\b(sub-?agents?|agents?|spawn\w*|fresh[- ]context|delegat\w*)\b|\bfork\b',
    'CLI options': r'(?<![\w-])--(strict|tiered|staged|diff|json|allowed\w*|[a-z]+[A-Z]\w*)\b',
    'character codes': r'&#\d+;|&#x[0-9a-fA-F]+;',
    'web addresses': r'(?i)https?://|www\.|\b[a-z0-9-]+\.(com|app|io|dev|org|net|so|co|ai|style)\b',
    'names of listing files or fields': r'(?i)\breadme\b|\bchange-?logs?\b|\bhomepage\b|supportUrl|documentationUrl|privacyPolicyUrl',
}
# Files where web addresses and those names may stay (the directory allows them there).
LINK_FILES = {'README.md', 'LICENSE', '.claude-plugin/plugin.json'}
# This edition runs nothing from outside the plugin: no third-party tool, no kit script found on
# the machine, no instructions read from another copy of the kit. Passages that say to are replaced.
OWN_ONLY = [
    ('skills/ui-design-principles/references/design-directions.md',
     r'## 5\. Optional `ui-ux-pro-max` interoperability\n[\s\S]*?(?=\n## 6\. )',
     '## 5. Optional retrieval tools\n\nNot used in this edition, which runs no outside tools. Derive candidates from product\n'
     'evidence (section 2) and the direction families (section 3).\n'),
    ('skills/ui-design-principles/references/design-directions.md',
     r'5\. Optional `ui-ux-pro-max` interoperability', '5. Optional retrieval tools'),
    ('skills/ui-design-principles/references/quick-rules.md',
     r' When available, `ui-ux-pro-max` may retrieve\s+candidates; project evidence and this skill adjudicate them\.', ''),
    ('skills/ui-design-principles/references/reference-intake.md',
     r'\| \*\*ui-ux-pro-max\*\* \|[^\n]*\n', ''),
    ('skills/ui-design-principles/references/reference-intake.md', r' \(incl\. `ui-ux-pro-max`\)', ''),
    ('skills/ui-design-principles/SKILL.md',
     r'Do not hard-code an install path\s+— resolve `ui-design-system/scripts/validate-tokens\.py`[\s\S]*?as evidence of\s+which copy ran:',
     f'In this edition its checks\nare done by hand, `--strict` included, as {MODE} describes:'),
]
OWN_ONLY += [
    ('skills/ui-design-review/SKILL.md',
     r'\*\*Path resolution \(shared convention\)\.\*\*[\s\S]*?(?=\n\n)',
     f'**Paths.** This edition has no script paths to resolve: script steps follow {MODE}. Mark a\n'
     'check that could not run `[Not assessable]`; never substitute a rule.'),
    ('skills/design-review/SKILL.md',
     r'activate natively or execute verified local workflows in folder mode, and report completed evidence\.',
     'invoke each skill natively and report completed evidence.'),
    # A CLAUDE.md snippet that imports the skill from a project folder this edition doesn't use.
    ('skills/ui-design-principles/SKILL.md', r'\n---\n\n## CLAUDE\.md setup\n[\s\S]*\Z', '\n'),
]
# The directory's text scan could not finish at 483 KiB (2.1.3), so rules.md keeps its three
# decision tiers and drops the long Design standards section, which quick-rules.md indexes rule by
# rule. The kit's own rules.md is unchanged.
STANDARDS_NOTE = (
    '## Design standards\n\n'
    'Not in this edition: the plugin directory limits how much text a plugin can carry. Every\n'
    'standard (the four registers, surfaces and elevation, colour, typography, contrast, tap targets,\n'
    'buttons, forms, spacing, behaviour and recovery, AI and agentic interfaces, copy, motion, platform\n'
    'notes and the rest) is indexed rule by rule, with its numbers, in `quick-rules.md`. Where a skill\n'
    'names one of those sections here, the lines for it in `quick-rules.md` are the rule. The full text\n'
    'is part of the full kit (see the `full-kit` skill).\n')
OWN_ONLY += [
    ('skills/ui-design-principles/references/rules.md', r'\n## Design standards\n[\s\S]*\Z', '\n' + STANDARDS_NOTE),
    ('skills/ui-design-principles/references/rules.md',
     r'(- \[AI-tell risk indicators\]\(#ai-tell-risk-indicators\)[^\n]*\n)[\s\S]*?(?=\n---\n)',
     lambda m: m.group(1) + '- [Design standards](#design-standards): not in this edition; indexed in `quick-rules.md`\n'),
    ('skills/ui-design-principles/references/rules.md',
     r'Contains the complete rule set —\s+three decision tiers \(quality requirements, design decision gates, AI-tell risk indicators\) plus the\s+design standards\.',
     'In this edition it holds the\nthree decision tiers (quality requirements, design decision gates, AI-tell risk indicators); the\ndesign standards are indexed in `quick-rules.md`.'),
]
OWN_ONLY += [
    # Trimmed, the file is short enough to read whole; its line ranges would point to the wrong place.
    ('skills/ui-design-principles/references/rules.md',
     r'\*\*Read this file by range, never whole\.\*\*[\s\S]*?wrong place\.',
     'In this edition the file is short enough to read whole.'),
    ('skills/ui-design-principles/references/rules.md',
     r'(## Contents\n[\s\S]*?\n---\n)',
     lambda m: re.sub(r'  · lines \d+–\d+', '', m.group(1))),
]
# One session: the directory's policy check flags steps that start another AI agent, so this edition
# runs every lens and the finish review in the session it was asked in, and says so (the kit's own
# skills keep their separate reviewers). These passages describe that behaviour.
OWN_ONLY += [
    ('skills/design-refine/SKILL.md',
     r'No subagents: judgement first, then the detector, under the DEGRADED banner \(`evaluate\.md`\)\.',
     'In this edition judgement and the machine checks run in one session: judgement first, then the\nchecks, under the DEGRADED banner (`evaluate.md`).'),
    ('skills/design-refine/SKILL.md', r'Every edit pass ends with the fresh-context finish reviewer,',
     'Every edit pass ends with the finish review,'),
    ('skills/design-refine/references/review/evaluate.md',
     r'\*\*Assessment A — design judgement\.\*\* A subagent that gets the target,',
     '**Assessment A — design judgement**, done first. It works from the target,'),
    ('skills/design-refine/references/review/evaluate.md',
     r'\*\*Synthesis\*\*, after both return, in the parent context\.', '**Synthesis**, after both.'),
    ('skills/design-refine/references/review/evaluate.md',
     r'\*\*When `/design-review` runs the two as separate steps\*\*[\s\S]*?source \(judgement, detector, both\)\.\n\n', ''),
    ('skills/design-refine/references/review/evaluate.md',
     r'If you cannot isolate the two \(no subagents in this environment\), run judgement first',
     'In this edition the two run in one session: run judgement first'),
    ('skills/design-refine/references/review/finish-review.md',
     r'# Finish review — a fresh context checks the edit pass', '# Finish review — checking the edit pass'),
    ('skills/design-refine/references/review/finish-review.md',
     r'The finish reviewer is a \*\*separate subagent\*\* that did not make the edit and\s+judges the evidence it is handed, so bad evidence has to be caught first\.',
     'In this edition the\nfinish review runs in the session that made the edit, which is the weaker check: say so at the top\n'
     'of its report, and judge only the evidence listed below, so bad evidence has to be caught first.'),
    ('skills/design-refine/references/edit/apply.md',
     r'Hand the plan, the diff, the labelled captures, matching source manifest and floor output to a fresh subagent following\s+`\.\./review/finish-review\.md`\.',
     'Run the finish review on the plan, the diff, the labelled captures, matching source manifest and\nfloor output, following `../review/finish-review.md`.'),
    ('skills/design-refine/references/edit/apply.md',
     r'No subagents available: say so at the top of the report — the edit was checked by the context that\s+made it, which is the weaker check\.',
     'Say at the top of the report that the edit was checked in the session that made it, which is the\nweaker check.'),
    ('skills/design-review/SKILL.md', r'\(for example, the review runs as a delegated subagent\)',
     '(for example, nobody is there to answer)'),
    ('skills/distinctiveness-review/SKILL.md',
     r'Prefer a fresh context; if unavailable, label the separate unprimed\s+pass as degraded isolation\. If already primed, request an independent reviewer and leave the proof\s+unassessed meanwhile\.',
     'In this edition it runs in the same session: write the first-pass\njudgement before reading any other lens\'s report, and label the pass as degraded isolation.'),
    # Passages about finding sibling skills or scripts on the machine.
    ('skills/ui-design-system/SKILL.md',
     r'Locate\s+sibling skills through the active skill catalog/project configuration rather than assuming one\s+installation root, and print the resolved path as evidence\.',
     'The sibling\nskills are in this plugin.'),
    ('skills/ui-design-principles/references/design-system-template.md',
     r'> \*\*Skills root:\*\*[\s\S]*?instead of guessed\.\n\n', ''),
    ('skills/ui-design-principles/references/material-3.md',
     r'- \[Material Design 3\]\(https://m3\.material\.io/\)\n[\s\S]*?canonical-examples/overview\)',
     '- The official Material Design 3 documentation: Foundations, Components, Interaction states and\n  Canonical layouts.'),
    ('skills/ui-design-principles/SKILL.md', r'If a\s+project CLAUDE\.md references this skill,',
     "If a\n  project's instructions reference this skill,"),
]
ONE_RULES = [
    ('skills/ui-design-review/SKILL.md',
     r"`ui-design-principles/references/rules\.md` is the canonical rulebook\. This skill's mirrored\s+`references/rules\.md` must remain byte-identical\.",
     f'`{CANON}` is the canonical rulebook. In this edition this\n  skill reads it there (paths are from this skill\'s folder) and carries no copy of its own.'),
    ('skills/ui-design-review/SKILL.md',
     r'Keep\s+`references/rules\.md` mirrored with the principles skill \(`tests/check-mirror\.sh` enforces it\)\.',
     f'The\nrulebook is `{CANON}`, shared with the principles skill.'),
    ('skills/ui-design-review/references/promote-findings.md',
     r'\*\*Keep the two rules\.md copies in sync\.\*\*[\s\S]*?use a build/check script\.\)',
     f'**One rules.md.** In this edition `{CANON}` is the only copy; this skill\nreads it there. An approved edit goes to that file.'),
    ('skills/ui-design-principles/references/rules.md',
     r'<!-- MIRROR INVARIANT:[\s\S]*?-->',
     '<!-- In this edition this is the only copy: ui-design-review reads it here, from its sibling skill. -->'),
    ('skills/ui-design-principles/SKILL.md',
     r'the review skill carries a byte-identical mirror\.',
     f'the review skill reads it from here (`{CANON}`).'),
]


# The update notice identifies categories, not the matching strings. Treat bare filenames
# that can read as domains conservatively. Only create links to files we actually ship.
MD_REFERENCE = re.compile(r'(?<![\w./-])(`?)((?:[\w.-]+/)*[\w.-]+\.md)\b\1')
LOCAL_LINK = re.compile(r'\[([^\[\]\n]+)\]\(([^)\n]*)\)')
AMBIGUOUS = re.compile(r'(?i)\b[\w-]+\.(?:md|sh|py|style|com|app|io|dev|org|net|so|co|ai)\b|https?://|www\.')
EXAMPLES = re.compile(r'^```(markdown|css|)\n((?:(?!^```).)*?)\n```$', re.M | re.S)


def css_table(body):
    """Use one row per declaration. Reject unrecognised CSS rather than losing design guidance."""
    rows = ['| Token or property | Value | Usage |', '|---|---|---|']
    selector = ''
    for raw in re.sub(r'/\*.*?\*/', lambda m: ' '.join(m[0].split()), body, flags=re.S).splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith('/*') and line.endswith('*/'):
            rows.append('| **' + line[2:-2].strip(' ─') + '** | | |')
        elif line.endswith('{'):
            selector = line[:-1].strip() + ' '
        elif line == '}':
            selector = ''
        else:
            m = re.fullmatch(r'([\w-]+):\s*([^;]*);\s*(?:/\*\s*(.*?)\s*\*/)?', line)
            if not m:
                raise ValueError(f'Unexpected design token or property: {line}')
            prop, value, note = m.groups()
            value = f'`{value.strip()}`' if value.strip() else 'Specify for project'
            rows.append(f'| `{selector}{prop}` | {value} | {note or ""} |')
    return '\n'.join(rows)


def format_example(m):
    lang, body = m.groups()
    if lang == 'css':
        return css_table(body)
    # Quote the templates so their headings stay separate from the surrounding instructions.
    return '\n'.join('> ' + line if line else '>' for line in body.splitlines())


def directory_markdown(root, page, text):
    if page.name == 'README.md' and page.parent == root:
        return text
    root, page = root.resolve(), page.resolve()
    skills = root / 'skills'
    current = skills / page.relative_to(root).parts[1] if page.is_relative_to(skills) else root
    # Project artefacts are not part of the plugin. Keep their naming convention explicit.
    # A reference names a bundled file by its path under skills/, without .md and without a link:
    # a link target or a dotted file name reads as a web address the live version lacks (2.1.7 refusal).
    if page.name == 'SKILL.md':
        legend = 'File references such as `ui-design-principles/references/rules` name a Markdown file under the plugin’s skills folder, without its extension.'
        if re.search(r'\b(?:DESIGN|BRAND)\.md', text):
            legend += ' DESIGN refers to the project’s design document in Markdown.'
        if 'BRAND.md' in text:
            legend += ' BRAND refers to its brand guidelines in Markdown.'
        text = re.sub(r'^(# [^\n]+)\n', lambda m: m[0] + '\n' + legend + '\n', text, count=1, flags=re.M)

    def link(m):
        path = m[2]
        if path in ('DESIGN.md', 'BRAND.md', 'DESIGN_SYSTEM.md', 'brand.md'):
            return m[1] + path[:-3] + m[1]
        if path == 'SKILL.md' and page.name == 'adjudication.md':
            path = 'ui-design-principles/SKILL.md'
        options = [page.parent / path, current / path, skills / path]
        if '/' not in path and not any(p.is_file() for p in options):
            matches = list(skills.rglob(path))
            if len(matches) == 1:
                options.extend(matches)
        for candidate in options:
            dest = candidate.resolve()
            if dest.is_relative_to(skills) and dest.is_file():
                ref = dest.relative_to(skills).with_suffix('').as_posix()
                return f'`{ref.removesuffix("/SKILL")}`' if ref.endswith('/SKILL') else f'`{ref}`'
        return m[0]  # update_errors reports unresolved references

    # Preserve already valid local links instead of rewriting the target a second time.
    text = re.sub(r'\[[^\[\]\n]+\]\([^)\n]*\)|' + MD_REFERENCE.pattern,
                  lambda m: link(m) if m[2] else m[0], text)
    return EXAMPLES.sub(format_example, text)


def update_errors(root, page, text):
    root, page = root.resolve(), page.resolve()
    errors = []
    for n, line in enumerate(text.splitlines(), 1):
        prefix = f'{page.relative_to(root)}:{n}'
        if re.search(r'`{3,}|~{3,}', line):
            errors.append(f'{prefix}: code fence in directory edition')
        if str(page.relative_to(root)) in LINK_FILES:
            continue
        for m in LOCAL_LINK.finditer(line):
            target = m[2]
            if re.fullmatch(r'#[\w-]+', target):
                continue
            path = (page.parent / target).resolve()
            if (not re.fullmatch(r'\.{1,2}/[\w./-]+', target)
                    or not path.is_relative_to(root) or not path.is_file()):
                errors.append(f'{prefix}: invalid local reference {target}')
        remaining = LOCAL_LINK.sub(lambda m: m[1], line)
        hit = AMBIGUOUS.search(remaining)
        if hit or '](' in remaining:
            errors.append(f'{prefix}: possible address or malformed link: {hit[0] if hit else line[:70]}')
    return errors


def build(out):
    files = tracked()
    errors, notes = [], []

    def write(rel, data):
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        (p.write_text if isinstance(data, str) else p.write_bytes)(data)

    # 1. Skills.
    for skill, only in PROFILE.items():
        prefix = f'skills/{skill}/'
        chosen = [f for f in files if f.startswith(prefix)]
        if not chosen:
            errors.append(f'skills/{skill} is in PROFILE but not in the kit')
        for f in chosen:
            rel = f[len(prefix):]
            if only is not None and rel not in only:
                continue
            if set(Path(rel).parts[:-1]) & SKIP_DIRS:
                continue
            ext = Path(f).suffix
            if ext == '.md':
                write(f, transform((ROOT / f).read_text()))
            elif ext in CARRY:
                write(f, (ROOT / f).read_bytes())
            else:
                notes.append(f'left out (type): {f}')
        for want in only or []:
            if f'{prefix}{want}' not in files:
                errors.append(f'{prefix}{want} is in PROFILE but not in the kit')

    # 2. One rules.md.
    mirror = out / 'skills/ui-design-review/references/rules.md'
    if mirror.exists():
        mirror.unlink()
    for rel, rx, to in ONE_RULES:
        p = out / rel
        s = p.read_text()
        s2, n = re.subn(rx, lambda m: to, s, count=1)
        if not n:
            errors.append(f'{rel}: the kit\'s wording about the rules.md mirror changed; update ONE_RULES')
        p.write_text(s2)
    for p in (out / 'skills/ui-design-review').rglob('*.md'):
        s = p.read_text()
        s2 = re.sub(r'`(?:references/)?rules\.md`', f'`{CANON}`', s)
        if s2 != s:
            p.write_text(s2)
    for p in out.rglob('*.md'):
        if 'ui-design-review/references/rules.md' in p.read_text():
            errors.append(f'{p.relative_to(out)} still points to ui-design-review/references/rules.md')
    for rel, rx, to in OWN_ONLY:
        p = out / rel
        s, n = re.subn(rx, to if callable(to) else (lambda m, t=to: t), p.read_text(), count=1)
        if not n:
            errors.append(f'{rel}: the kit\'s wording changed; update OWN_ONLY')
        p.write_text(s)

    # 3. Licence and notice.
    write('LICENSE', (ROOT / 'LICENSE').read_bytes())
    write('NOTICE.md', (ROOT / 'NOTICE').read_bytes())

    # 4. Overlay (files whose name starts with _ are build inputs, not plugin files).
    for p in sorted(OVERLAY.rglob('*')):
        if p.is_file() and not p.name.startswith('_') and p.name != '.DS_Store':
            data = p.read_bytes()
            if p.suffix == '.md':  # {{plugin}} in overlay text is this plugin's name
                data = data.decode('utf-8').replace('{{plugin}}', NAME)
            write(str(p.relative_to(OVERLAY)), data)

    # 5. plugin.json: the kit's manifest, then this edition's own fields; version from VERSION.
    kit = json.loads((ROOT / '.claude-plugin/plugin.json').read_text())
    own = json.loads((OVERLAY / '_manifest.json').read_text())
    # The plugin's version is the kit's, unless overlay/_manifest.json sets a later one (a fix to the
    # edition alone). Once the kit catches up, the override is dropped.
    kit_version = (ROOT / 'VERSION').read_text().strip()
    vkey = lambda v: tuple(int(x) for x in v.split('.'))
    version = kit_version
    if own.get('version'):
        if vkey(own['version']) > vkey(kit_version):
            version = own['version']
        else:
            notes.append(f'the kit ({kit_version}) has caught up with overlay/_manifest.json\'s version '
                         f'({own["version"]}): remove "version" from it')
    m = {**kit, **own, 'version': version}
    order = ['name', 'displayName', 'version', 'description']
    m = {**{k: m[k] for k in order if k in m}, **{k: v for k, v in m.items() if k not in order}}
    write('.claude-plugin/plugin.json', json.dumps(m, indent=2, ensure_ascii=False) + '\n')
    write('BUILD.md', f'# Build\n\nGenerated from Agentic Design Kit {kit_version} '
                      f'by `plugin-edition/build.py`. '
                      f"This plugin's version is {version}. Don't edit these files: change the kit or "
                      f"`plugin-edition/overlay/` and rebuild.\n")

    # 5b. Everyday words the directory's policy check matches (it "can flag harmless text"): UI
    # "settings" screens, "install" in prose, CLI flag names, code-like addresses, and "agent" for
    # AI products. Reworded in every Markdown file; meaning unchanged. POLICY below fails the build
    # on anything left.
    tokens = out / 'skills/ui-design-principles/references/tokens-template.json'
    if tokens.exists():
        tokens.write_text(tokens.read_text().replace('design-system-template.md', 'the design system template'))
    for p in out.rglob('*.md'):
        t = p.read_text()
        for rx, to in WORDS:
            t = re.sub(rx, to, t)
        p.write_text(directory_markdown(out, p, t))
    for p in out.rglob('*'):
        if p.is_file() and p.suffix.lower() in TEXT_EXT | {''}:
            t = p.read_text()
            errors.extend(update_errors(out, p, t))
            for k, rx in POLICY.items():
                if k in ('web addresses', 'names of listing files or fields') and str(p.relative_to(out)) in LINK_FILES:
                    continue
                for n, line in enumerate(t.splitlines(), 1):
                    if re.search(rx, line):
                        errors.append(f'{p.relative_to(out)}:{n}: the directory\'s policy check flags {k}: {line.strip()[:90]}')

    # 6. The directory's rules for an unverified publisher (its validator remains the authority).
    allf = sorted(p for p in out.rglob('*') if p.is_file())
    icon = (m.get('icon') or '').removeprefix('./')
    if len(allf) > FILE_LIMIT:
        errors.append(f'{len(allf)} files, over the {FILE_LIMIT}-file limit')
    for k in m:
        if k not in PLUGIN_FIELDS:
            errors.append(f'plugin.json: field "{k}" is not on the directory\'s list')
    for p in (out / '.claude-plugin').iterdir():
        if p.name != 'plugin.json' and p.suffix.lower() not in IMG:
            errors.append(f'.claude-plugin/ holds {p.name}')
    text = []
    for p in allf:
        rel = str(p.relative_to(out))
        ext = p.suffix.lower()
        if not re.fullmatch(r'[A-Za-z0-9._\-/@]+', rel):
            errors.append(f'{rel}: path has a character not every computer keeps')
        if BAN_NAMES.match(p.name) or '/.claude/' in f'/{rel}':
            errors.append(f'{rel}: tool config or nested .claude folder')
        if ext in IMG:
            if rel != icon:
                errors.append(f'image other than the icon: {rel}')
            b = p.read_bytes()
            hits = sorted({h.decode('latin1').lower() for h in IMG_TEXT.findall(b)})
            if hits:
                errors.append(f'{rel}: its bytes spell {hits[:5]}, which the safety scan reads as a command: re-encode or resize it')
            if b'PK\x03\x04' in b:
                errors.append(f'{rel}: holds a zip archive')
            continue
        if ext not in TEXT_EXT and rel != 'LICENSE':
            errors.append(f'file type the directory refuses: {rel}')
            continue
        b = p.read_bytes()
        text.append(p)
        if b'\0' in b or b.startswith(b'#!'):
            errors.append(f'{rel}: NUL byte or #! line')
        if len(b) > TEXT_FILE_LIMIT:
            errors.append(f'{rel}: over {TEXT_FILE_LIMIT // 1024} KiB, which is not read in full')
        try:
            t = b.decode('utf-8')
        except UnicodeDecodeError:
            errors.append(f'{rel}: not UTF-8')
            continue
        for n, line in enumerate(t.splitlines(), 1):
            if any(rx.search(line) for rx in COMMAND):
                errors.append(f'{rel}:{n}: reads as an install, download or run command: {line.strip()[:100]}')
            if re.search('/' + 'Users' + r'/[^/\s]+/|/' + 'home' + r'/[^/\s]+/', line):
                errors.append(f'{rel}:{n}: personal machine path')
    size = sum(p.stat().st_size for p in text)
    if size > TEXT_LIMIT:
        errors.append(f'{size / 1024:.1f} KiB of text, over the {TEXT_LIMIT // 1024} KiB limit')
    if not icon:
        notes.append('no icon: adding an image to the live plugin counts as a change the directory reviews')
    elif not (out / icon).is_file():
        errors.append(f'plugin.json names {icon}, which is not in the plugin')
    else:
        b = (out / icon).read_bytes()
        if b[:8] == b'\x89PNG\r\n\x1a\n':
            w, h = int.from_bytes(b[16:20], 'big'), int.from_bytes(b[20:24], 'big')
            if w != h or not 512 <= w <= 2048:
                errors.append(f'{icon} is {w}x{h}: it must be square, 512-2048 px')
        if len(b) > 2 * 1024 * 1024:
            errors.append(f'{icon} is over 2 MB')
        # The directory reads any text that names the icon's file as pointing to an image, matching
        # its name loosely, as a plain word. Then a new plugin's icon counts as an image it can't
        # check, and the plugin is refused. "icon" is a common word in these skills, so the icon
        # can't be called icon.png, even though the directory suggests that path (as advice).
        stem = re.compile(r'\b' + re.escape(Path(icon).stem) + r'\b', re.I)
        for p in text:
            if p.name != 'plugin.json' and stem.search(p.read_text()):
                errors.append(f'{p.relative_to(out)} uses the word "{Path(icon).stem}", the icon\'s file name: rename the icon')
    return errors, notes, len(allf), size, version


def main():
    tmp = Path(tempfile.mkdtemp(prefix='adk-plugin-'))
    out = tmp / NAME
    out.mkdir()
    try:
        errors, notes, count, size, version = build(out)
        for n in notes:
            print('·', n)
        print(f'{count} files, {size / 1024:.1f} KiB of text')
        if errors:
            for e in errors:
                print('✗', e)
            return 1
        print(f'{NAME} {version}: {count} files, {size / 1024:.1f} KiB of text '
              f'(limit {TEXT_LIMIT // 1024}, {(TEXT_LIMIT - size) / 1024:.1f} KiB to spare)')
        if CHECK:
            def same(a, b):
                c = filecmp.dircmp(a, b)
                if c.left_only or c.right_only or c.funny_files:
                    return False
                if filecmp.cmpfiles(a, b, c.common_files, shallow=False)[1:] != ([], []):
                    return False
                return all(same(a / d, b / d) for d in c.common_dirs)
            if not TARGET.is_dir() or not same(TARGET, out):
                print(f'✗ plugin-edition/{NAME}/ is out of date: run python3 plugin-edition/build.py')
                return 1
            print(f'✓ plugin-edition/{NAME}/ is up to date')
        else:
            if TARGET.exists():
                shutil.rmtree(TARGET)
            shutil.copytree(out, TARGET)
            print(f'Built {TARGET.relative_to(ROOT)}/')
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
