# theopenventure / skills

Practical skills for designing and building digital products, drawn from decisions made in real projects and written for anyone to use.

## Install

Install the collection:

```sh
npx skills add theopenventure/skills
```

Install a single skill:

```sh
npx skills add theopenventure/skills --skill feels-native
npx skills add theopenventure/skills --skill read-the-room
```

Or copy any folder under `skills/` into your agent's supported skills directory. Each skill is plain Markdown (plus small standard-library scripts where noted) and needs no specific framework or paid service.

## Skills

| Skill | What it helps with |
| --- | --- |
| [feels-native](skills/feels-native/README.md) | Making mobile web apps feel native: stable keyboards and viewports, touch feedback, sheets, gesture ownership, scroll restoration, motion and continuity. |
| [read-the-room](skills/read-the-room/README.md) | Practicing brainstorm facilitation: reading each participant's Character, Mindset and Condition, rehearsing against simulated participants, and forecasting a team's dynamics. |

## Try it

> Use feels-native to audit this mobile app. Find where keyboard, scrolling, gestures and navigation break the feeling of continuity. Show the causes and a prioritized correction plan.

> Use feels-native to fix this bottom sheet. It should track the finger, preserve internal scrolling, and restore the page and focus when closed.

> Use feels-native with the tuned profile to refine this onboarding flow. Keep the real inputs, preserve drafts, and use the shared 360ms navigation budget.

> Use read-the-room to rehearse. Roll four participants and let me facilitate a brainstorm on how we might make someone's first week at a new job feel less lonely.

> Use read-the-room to forecast a team of five for my workshop next week. Show where they'll collide and which facilitation moves to plan for.

## What makes this collection useful

Each skill captures decisions, implementation traps and verification criteria, not just preferences. General defaults stay the default; opinionated product settings live in explicit, optional profiles. Automated checks and physical-device validation are reported separately.

Instructions are written in English for reuse across projects and agents; prompts and responses can be in Portuguese or another language.

## Adding the next skill

Create a new `skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter. The folder name must match `name`, and the description should say in the third person what the skill does and when to use it. Keep the main workflow concise (under 500 lines) and put detailed guidance in `references/`, one level deep. Put deterministic steps in `scripts/`, add a `README.md` for human readers, and add `evals/evals.json` with at least three test prompts. Add a row above, validate the metadata and local links, and exercise it on a realistic task before publishing. Keep each skill self-contained; never copy secrets, private data or unlicensed assets into this collection.
