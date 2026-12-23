# Plugin edition (for the Claude plugin directory)

`<name>/` is the plugin submitted to the plugin directory; its name is `name` in
`overlay/_manifest.json`. It is generated: never edit it by hand. Change the kit's skills or `overlay/`, then rebuild.

```
python3 plugin-edition/test_directory_text.py  # local reference and formatting checks
python3 plugin-edition/build.py           # rebuild plugin-edition/<name>/
python3 plugin-edition/build.py --check   # fail if it is out of date
claude plugin validate plugin-edition/<name>
```

## Why a separate edition

The directory accepts, from an unverified publisher, at most 500 KiB of text per plugin and only
Markdown, text, JSON, YAML and images: no scripts, HTML or CSS. The full kit is about 715 KiB of
Markdown alone, and its workflows run scripts. So the directory edition carries the design
standards and review skills, with `rules.md` trimmed to its decision tiers, and points to the full
kit for the rest.

| In the directory edition | Full kit only |
|---|---|
| `ui-design-principles` (`rules.md` trimmed to its decision tiers; `quick-rules.md` indexes the design standards), `ui-design-review`, `ui-design-system`, `design-refine`, `distinctiveness-review`, `design-review`, and the pointer skill `full-kit` | `direction-study`, `design-build`, `starter-directions`, `brand-to-system`, `ia-review`, and every script (detector, code scan, rendered measurements, token validator, preflight) |

Script steps are replaced in the skills by a pointer to
`overlay/skills/full-kit/plugin-mode.md`, which says how each check is done by review or in the
browser.

**The edition runs nothing from outside the plugin**: no script, package or third-party tool, and
no instructions read from another copy of the kit. The directory's automated check refuses a plugin
that does (its first submission was refused with `AUTO_REFUSED` while the edition still had a
"full mode" that ran the kit's scripts from the workspace and an optional third-party search tool).
The build rewrites such passages (`OWN_ONLY` in `build.py`) and stops if the kit's wording changes.

**One session, and no flagged words.** The directory's policy check matches words: install and
download steps, shell commands, package managers, settings and credentials files, hooks, agent
files such as project instruction files, CLI options, and steps that start another AI agent. So in
this edition every lens and the finish review run in the session they were asked in, one after
another, and say so in their reports (the kit's own skills keep their separate reviewers, which give
better reviews). Everyday words the check matches, such as UI "settings" screens, are reworded
(`WORDS` in `build.py`), and the build fails on any flagged term left (`POLICY`).

## What the build does

- Copies the skills in `PROFILE` (in `build.py`): `.md` and `.json` only; tests, evals, scripts
  and fixtures left out. `design-build/references/skill-invocation.md`, which other skills read,
  is this edition's own version from `overlay/`.
- Keeps one `rules.md`: the review skill's byte-identical mirror is left out and that skill reads
  the canonical copy. If the kit's wording about the mirror changes, the build stops and says so.
- Adds `overlay/` and writes `plugin.json` from the kit's manifest, `overlay/_manifest.json` and
  `VERSION`.
- Fails on a file type the directory refuses, an image other than the icon, more than 500 KiB of
  text, download or install wording the directory's safety scan may flag, or a personal path.

The directory update check can flag harmless filenames as addresses. The build renders bundled
Markdown references as plain relative links and checks that each file exists in the package.
It quotes report templates and turns CSS examples into tables. DESIGN and BRAND denote the
project’s Markdown documents. The kit’s own files keep their original names and examples.

The build reports the remaining space. Its checks approximate the update notice. Only the
directory can confirm acceptance.

## Submitting

Submit this repository with the subfolder `plugin-edition/<name>`. The edition ships **no icon**.
With one, the directory refused it twice as "images or fonts that the automated review can't
check" (as `.claude-plugin/icon.png` in 2.1.1 and as `ads-mark.png` in 2.1.2): its rule counts an
icon as unreviewable when any text "names an image file or points to the icon", and these design
skills talk about icons, SVG and images throughout. Adding an image to a live plugin counts as a
change that needs an appeal. If an icon is added, the build checks its name, size and bytes.

## Installing the full kit as a plugin

The repository root is also a plugin marketplace (`.claude-plugin/marketplace.json`). In Claude
Code:

```
/plugin marketplace add stevensmith-design/agentic-design-kit
/plugin install agentic-design-kit@agentic-design-kit
```

The directory edition has its own name, so both can be installed together: each plugin's skills
carry its own prefix. Never tell people to disable the directory edition; other plugins may
depend on it.

## Later: single-purpose plugins

Each further plugin would be another `PROFILE` with its own overlay, built from these same skills.
The directory takes one plugin per repository, so each would be published from its own repository.
