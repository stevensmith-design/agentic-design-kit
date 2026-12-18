# Invoking the skills in this edition

This plugin's skills are registered as `agentic-design-standards:<name>`. Skill names in instructions are logical
names: invoke the registered skill through the host's native mechanism (in Claude Code, the Skill
tool with `skill: "agentic-design-standards:<name>"`). Use these, never same-named design skills from somewhere
else. Everything a skill needs is in this plugin; nothing is installed or loaded from elsewhere.

- **Reading is not running.** Reading a skill's file only loads it. A lens counts as invoked when
  its workflow ran and produced its report.
- **Independent lenses.** Give each reviewer the artifact, renders, brief and system, and have it
  run its own workflow. Never replace unavailable delegation with a claimed fresh-context review.
- **Missing work stays missing.** A lens that could not run is reported as not invoked; a check that
  could not run is UNVERIFIED. Neither supports a positive recommendation.
- Record **executed** with what was read and what was produced, and **completed** only when the
  scoped work finishes.

Ordinary file, browser, rendering and image tools stay available; they must not introduce an
outside design workflow or aesthetic source.
