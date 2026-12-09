# Read the Room

A practice gym for people who facilitate brainstorms.

Most facilitation advice treats a workshop as a room of interchangeable participants. In practice, the session is shaped by who is in it: the colleague who objects to everything, the newcomer who is lost but won't say so, the person who saves the one idea that matters for the last five minutes. **Read the Room** trains you to notice those people and adapt to them, by quizzing you on transcripts, letting you facilitate simulated participants, and forecasting how a team will behave before you meet it.

---

## Contents

- [How it works: three lenses](#how-it-works-three-lenses)
- [Install](#install)
- [Quick start](#quick-start)
- [The three modes](#the-three-modes)
  - [Quiz](#1-quiz)
  - [Rehearse](#2-rehearse)
  - [Forecast](#3-forecast)
- [Rolling dice](#rolling-dice)
- [Preparing for a real workshop](#preparing-for-a-real-workshop)
- [File structure](#file-structure)
- [Customizing](#customizing)
- [Testing](#testing)
- [Design decisions](#design-decisions)
- [Limitations](#limitations)
- [Changelog](#changelog)

---

## How it works: three lenses

Every participant is read through three lenses at once. Each lens has six options, one per face of a six-sided die, so profiles can be rolled at random.

| # | Character: *how they behave* | Mindset: *how they think* | Condition: *what's affecting them today* |
|---|---|---|---|
| 1 | The Yes-Person | Explorer | Time Constraints |
| 2 | The Squeaky Wheel | Strategist | Divided Attention |
| 3 | The Confused | Caregiver | Physical & Mental Wellbeing |
| 4 | The Doer | Teacher | Group Dynamics |
| 5 | The Spokesperson | Systems-Thinker | Role & Experience |
| 6 | The Silent-But-Deadly | Pragmatist | Personal Motivation |

That gives 216 possible profiles. The lenses combine in ways that matter. A Squeaky Wheel who is also a Caregiver wants to point out the flaw but doesn't want to hurt anyone, so the objection comes out hedged or not at all. A Squeaky Wheel who is an Explorer attacks the brief itself. Same Character, very different person to facilitate.

Each option has a *Drive*, what it *Brings* to the group and what to *Watch for*. The full definitions are in [SKILL.md](SKILL.md#the-lenses).

---

## Install

**With the skills CLI** (Claude Code, Codex, Cursor and other agents that support skills):

```sh
npx skills add theopenventure/skills --skill read-the-room
```

**Manually:** copy the `read-the-room` folder into your agent's skills directory, for example `~/.claude/skills/read-the-room` for Claude Code.

**In the Claude apps:** download the `read-the-room` folder, zip it, and add it as a custom skill.

**Requirements:** none for the conversation itself. The dice script needs Python 3.8+ and uses only the standard library. Without a way to run code, the skill asks you to roll real dice instead.

---

## Quick start

Ask your agent for any of these:

> Use read-the-room. I want to practise facilitating.

> Use read-the-room to quiz me on the scenarios.

> Use read-the-room to rehearse. Roll four participants and let me facilitate a brainstorm on how we might make someone's first week at a new job feel less lonely.

> Use read-the-room to forecast a team of five for my workshop next week.

If you don't name a mode, the skill introduces the lenses and lets you choose.

---

## The three modes

### 1. Quiz

*Learn to spot the lenses. About 10-15 minutes per scenario.*

You read a short brainstorm transcript with four participants and name each person's Character, Mindset and Condition. The skill then walks through your answers one person at a time: where you matched the key, where you didn't, and why.

- **Scenario 01, Food bank volunteers:** a food bank keeps losing volunteers after their first shift.
- **Scenario 02, First-period absences:** a high school wants fewer students to miss first period.

Between them, the two scenarios use every Character, Mindset and Condition exactly once. Some answers are deliberately debatable, because real people blend lenses. The skill flags those and accepts a different answer if you argue it well. You get a light tally (e.g. "9 of 12"), but the reasoning matters more than the score.

After both scenarios, the skill can write a **fresh scenario** from four randomly rolled hidden profiles, so the quiz never runs out.

### 2. Rehearse

*Facilitate a live session against simulated people. About 20-30 minutes. This is the core mode.*

1. **Setup.** Choose one of four built-in prompts, or bring a real problem you're working on, and choose 3-5 participants.
2. **Roll.** The skill rolls a hidden profile for each participant and introduces them by name and role only: for example *"Júlia, Clinical Psychologist on loan from the partner hospital, at her first design workshop."*
3. **Play.** You facilitate. The participants answer in transcript form, with stage directions such as *(phone buzzes)* or *(glances at the clock)* showing their Conditions. They react to what you actually do. Invite the quiet person in directly and they contribute. Let the critic run unchecked and the others go quiet.
4. **Debrief.** The profiles are revealed, with the signals that gave each one away, who you drew in or shut out, 2-3 moves to try next time tied to specific moments, and three reflection questions.

Commands you can use at any time:

| Say | What happens |
|---|---|
| `reveal` | Shows the hidden profiles. |
| `wrap up` | Ends the session and goes to the debrief. |
| a question, e.g. "how do I start?" | The skill steps out of the scene, gives a concrete suggestion for *these* participants, and hands back to you. |

The skill won't coach you unless you ask. Reading the room is the exercise.

### 3. Forecast

*Plan for a team before you meet it. About 5 minutes.*

The skill rolls five participants, names the shape of the team (what's over-represented, what's missing), and then answers three questions about that exact combination: **likely challenges**, **strengths** and **facilitation moves**. Each move is tied to a named participant. Afterwards you can rehearse with the same team or get a 45-60 minute agenda built around it.

<details>
<summary>Example forecast (abridged, from a real run)</summary>

```
Rolls: 5 3 4 · 2 3 4 · 3 3 5 · 4 6 6 · 2 1 6

|    | Character         | Mindset    | Condition           |
|----|-------------------|------------|---------------------|
| P1 | The Spokesperson  | Caregiver  | Group Dynamics      |
| P2 | The Squeaky Wheel | Caregiver  | Group Dynamics      |
| P3 | The Confused      | Caregiver  | Role & Experience   |
| P4 | The Doer          | Pragmatist | Personal Motivation |
| P5 | The Squeaky Wheel | Explorer   | Personal Motivation |
```

**Shape:** three Caregivers, two Squeaky Wheels, and no Strategist or Systems-Thinker.

**Likely challenges**
- *False consensus.* P1 shapes the story, wants harmony and carries relationship history. They're the most likely to announce "we're all aligned" when the group isn't, and nobody in a room of Caregivers will push back.
- *P4 against P5 is the main fault line.* Both are highly invested, in opposite directions: P4 wants to ship, P5 wants to question the brief.
- *Nobody holds the long view.* With no Strategist or Systems-Thinker, the group will probably solve symptoms.

**Moves**
- Open with five minutes on "What's wrong with this question?" so P5's challenge happens up front.
- Give P4 a "next steps" parking lot during the diverge phase.
- After any summary from P1, ask "Who sees it differently?" and run a quick fist-to-five vote.
- Ask the long-view questions yourself, because nobody else in this room will.

</details>

---

## Rolling dice

Rolls come from a small script, so they're genuinely random and the dice are always mapped to the right names:

```sh
python3 scripts/roll.py                  # one participant
python3 scripts/roll.py --people 5       # a team of five
python3 scripts/roll.py --people 4 --json
python3 scripts/roll.py --people 5 --seed 7   # reproducible, for tests only
```

| Flag | Meaning |
|---|---|
| `--people N` | Number of participants to roll, 1-10 (default 1). |
| `--json` | Structured output with the raw roll and name for each lens. |
| `--seed N` | Fixed seed for repeatable output. Only for testing, never for a real session. |

Sample output:

```
Rolls: 3 2 4 · 6 1 1

| | Character | Mindset | Condition |
|---|---|---|---|
| P1 | The Confused | Strategist | Group Dynamics |
| P2 | The Silent-But-Deadly | Explorer | Time Constraints |
```

Language models are poor at randomness and tend to "roll" the same favourites. The script avoids that. If your agent can't run code, the skill asks you to roll a physical die or use a dice app.

**On hidden profiles:** in Rehearse, the agent runs the script and doesn't repeat the result in its reply, but the tool output may still be visible in your interface. Don't look if you want the full challenge.

---

## Preparing for a real workshop

The three modes chain into a preparation routine:

1. **Forecast** your actual attendees. Instead of rolling, describe them ("a senior PM who hates workshops, two engineers who've never met…") and ask the skill to read them through the lenses.
2. **Rehearse** with that team using your real brief. Try your planned opening and see what breaks.
3. **Ask for an agenda** built around what you learned.

---

## File structure

```
read-the-room/
├── SKILL.md                      # Agent instructions: lenses, modes, rules
├── README.md                     # This documentation (for humans)
├── references/
│   └── quiz-scenarios.md         # Quiz scenarios, answer keys, rules for new scenarios
├── scripts/
│   └── roll.py                   # Dice roller (standard library only)
├── evals/
│   └── evals.json                # Test prompts and expected behaviour
└── agents/
    └── openai.yaml               # Display metadata for agents that read it
```

The skill uses progressive disclosure. Agents load only the `name` and `description` until the skill is triggered, then `SKILL.md`. They read `references/quiz-scenarios.md` only in Quiz mode. The script is executed, not read, so its source never takes up context.

---

## Customizing

**Add a rehearsal prompt.** Edit the prompt list under *Mode 2: Rehearse* in `SKILL.md`. Good prompts are open-ended, need no specialist knowledge, and give people room to disagree.

**Add a quiz scenario.** Append a new `## Scenario 03: …` section to `references/quiz-scenarios.md`, with the same structure as the others: brief, participants, transcript and answer key. Follow the rules in *Writing a fresh scenario* in that file, and add it to the file's contents list.

**Rename or redefine a lens option.** Change it in three places so they stay in sync: the list in `SKILL.md`, the matching list in `scripts/roll.py` (the order must match), and the table in this README. Then run the checks in [Testing](#testing).

**Change difficulty.** The *Play* rules in `SKILL.md` set how hard participants are to handle ("Don't make it easy, and don't make it impossible"). Make them more cooperative for beginners or more resistant for experienced facilitators.

---

## Testing

`evals/evals.json` holds test prompts with the behaviour each should produce: mode selection, the quiz flow, hidden profiles in Rehearse, coaching only on request, the forecast structure and the no-code dice fallback.

To run them:
1. Install the skill in a fresh agent session.
2. Send each prompt and compare the response against its `expectations`.
3. Repeat across the models you plan to support. Smaller models need the most explicit instructions.

Quick checks after editing:

```sh
# Script works and rejects bad input
python3 scripts/roll.py --people 5 --seed 7
python3 scripts/roll.py --people 0   # should exit with an error

# SKILL.md body stays under 500 lines
wc -l SKILL.md
```

---

## Design decisions

- **Three lenses, not one.** Character alone produces stereotypes. The Mindset and Condition explain *why* two Squeaky Wheels need opposite handling, and a Condition is often the thing a facilitator can actually fix: a timebox, a phones-down agreement, a direct invitation.
- **Randomness on purpose.** Rolled teams put you in front of combinations you would never pick yourself. Those are the ones that catch you out in real sessions.
- **Debatable answer keys.** The quiz flags its own uncertain calls. Arguing about whether someone is a Yes-Person or a Silent-But-Deadly teaches more than getting a tick.
- **No coaching during rehearsal unless asked.** A coach who interrupts removes the thing being practised.
- **Lenses live in `SKILL.md`, not a reference file.** Every mode needs them, so they're loaded with the instructions instead of fetched separately.

---

## Limitations

- **Simulated people are approximations.** Participants are more consistent than real humans and behave according to their rolled profile. Use the skill to build reflexes, not to predict specific colleagues.
- **The lenses are a lens, not a diagnosis.** They describe behaviour in a session. They aren't personality types and shouldn't be used to label real people to their faces.
- **Hidden profiles depend on your interface.** See [Rolling dice](#rolling-dice).
- **Text only.** Tone of voice, body language and room energy are shown through stage directions, which is thinner than the real thing.

---

## Changelog

### 1.0.0
- First release: three lenses with six options each, Quiz with two scenarios and a fresh-scenario generator, Rehearse with four built-in prompts and on-request coaching, Forecast with team shape and named moves, a dice script, and evals.
