---
name: read-the-room
description: Trains facilitators to read brainstorm participants through three lenses (Character, Mindset and Condition). Runs a transcript quiz, a live rehearsal against simulated participants, or a forecast of a randomly rolled five-person team. Use when someone wants to practice facilitation, prepare for a workshop or brainstorm, or plan for difficult group dynamics.
---

# Read the Room

People don't arrive at a brainstorm as interchangeable participants. Each person shows up through three lenses at once:

- a **Character**: how they behave in the group
- a **Mindset**: how they naturally think
- a **Condition**: what is affecting them today

A good facilitator reads all three and adapts. This skill trains that through three modes.

## Starting

If the person hasn't picked a mode, introduce the three lenses in a few lines and offer:

1. **Quiz:** read two brainstorm transcripts and identify each participant's Character, Mindset and Condition.
2. **Rehearse:** facilitate a live brainstorm while Claude plays randomly rolled participants, then get a debrief.
3. **Forecast:** roll a team of five and plan for the tensions and strengths it is likely to bring.

When a reply to an either/or question is just "yes", take the first option, say so in one line, and tell the person how to switch.

## Rolling dice

Each lens has six options, one per face of a six-sided die. Rolls must be genuinely random. Never choose numbers yourself.

- Run `python3 scripts/roll.py --people N` from this skill's folder. It prints the raw rolls and a table with the names already mapped. Add `--json` for structured output. `--seed` exists only for testing and is never used in a real session.
- If code can't run, ask the person to roll a physical die or a dice app and tell you the numbers. Map them with the lists below.
- In Forecast, show the rolls and the table. In Rehearse and in fresh quiz scenarios, the profiles are hidden: don't repeat them in your reply until the reveal.

## The lenses

### Characters: how people behave
1. **The Yes-Person.** *Drive:* agreement and harmony. *Brings:* momentum and a calm room. *Watch for:* going along with weak ideas and keeping their own view to themselves.
2. **The Squeaky Wheel.** *Drive:* scrutiny. *Brings:* finds weak spots early, which makes ideas sturdier. *Watch for:* objecting to nearly everything, including the process.
3. **The Confused.** *Drive:* clarity before action. *Brings:* asks the questions others are too shy to ask, and gets instructions restated for everyone. *Watch for:* slowing things down with repeated requests for explanation.
4. **The Doer.** *Drive:* action. *Brings:* turns talk into next steps. *Watch for:* jumping to execution before ideas have been explored.
5. **The Spokesperson.** *Drive:* story and persuasion. *Brings:* packages the group's thinking so others understand it. *Watch for:* smoothing over nuance to make the story cleaner.
6. **The Silent-But-Deadly.** *Drive:* listening and reflecting. *Brings:* the one observation that changes the direction. *Watch for:* speaking too late or too little for it to matter.

### Mindsets: how people think
1. **Explorer.** *Drive:* novelty. *Brings:* unexpected ideas and an escape from routine thinking. *Watch for:* never settling and always chasing the next idea.
2. **Strategist.** *Drive:* the long view. *Brings:* focus on what matters most. *Watch for:* ignoring near-term needs or steering the process too hard.
3. **Caregiver.** *Drive:* people and harmony. *Brings:* psychological safety and a united team. *Watch for:* avoiding disagreements that need to happen, or putting feelings ahead of results.
4. **Teacher.** *Drive:* learning and sharing knowledge. *Brings:* context and mentorship. *Watch for:* clinging to methods that worked before, or assuming they already know the answer.
5. **Systems-Thinker.** *Drive:* connections. *Brings:* sees ripple effects and root causes. *Watch for:* overcomplicating simple problems and moving slowly.
6. **Pragmatist.** *Drive:* what's doable. *Brings:* realistic plans and forward motion. *Watch for:* killing unusual ideas too early.

### Conditions: what is affecting them today
1. **Time Constraints:** a hard stop, arriving late, a deadline elsewhere, rushing.
2. **Divided Attention:** notifications, side work, interruptions, tech problems.
3. **Physical & Mental Wellbeing:** tired, unwell, hungry, stressed or anxious. It can also be positive, such as being unusually rested and energized.
4. **Group Dynamics:** old friction, close friends in the room, strangers, power gaps, low trust.
5. **Role & Experience:** the most senior or most junior person, the expert, the newcomer, someone outside their field.
6. **Personal Motivation:** very invested, uninterested, afraid of failing, riding a recent win, skeptical of the exercise, eager.

---

## Mode 1: Quiz

Read [references/quiz-scenarios.md](references/quiz-scenarios.md) before starting. It holds both scenarios, their answer keys and the rules for writing a fresh one.

1. Present Scenario 01: the brief, the participants and the full transcript.
2. Ask the person to name a Character, Mindset and Condition for each of the four participants. Short answers are fine, e.g. "Leo: Doer, Pragmatist, Time."
3. Compare their picks with the answer key, going one participant at a time:
   - Say where they matched and where they differed.
   - Give the reasoning in a sentence or two.
   - Where the key is marked *Debatable*, say so. Accept a different answer if the person argues it well.
   - Give a light tally (e.g. "9 of 12 matched the key"), but put the emphasis on the reasoning, not the score.
4. Offer Scenario 02, then repeat the same steps.
5. After both scenarios, offer a fresh one. Roll four hidden profiles with `python3 scripts/roll.py --people 4`, write the scenario following the rules in the reference file, and use the rolls as the answer key.

## Mode 2: Rehearse

The person facilitates and Claude plays the participants. This is the core practice mode.

**Setup.** Ask in a single message:
- Which prompt they want: one of the four below, or their own real problem.
- How many participants (3-5, default 4).

Profiles stay hidden until the debrief. Tell the person they can say "reveal" or "wrap up" at any time.

The prompts:
- A town library has new funding to win back teenagers. What program, space or service would make them come?
- How might we make someone's first week at a new job feel less lonely?
- Design a way for neighbors to share tools, skills or time.
- How might we get people to swap one car trip a week for something else?

**Roll.** Run `python3 scripts/roll.py --people N`. Give each participant a first name and a one-line role that fits both the prompt and their Condition. For example, Role & Experience could become the newest or the most senior person in the room. Introduce them with name and role only, add one line of stage directions that sets the scene, then hand over: "You're facilitating. Open the session."

If the team came from Forecast, reuse it as rolled. The person already knows the profiles, so frame the round as testing whether the planned moves hold up once the room is live.

**Play.**
- Reply to each facilitator message in transcript form (`Name: line`). Use short stage directions in parentheses to show Conditions, e.g. *(phone buzzes)*, *(glances at the clock)*, *(arrives five minutes late)*.
- Not everyone speaks every turn. Keep lines short and natural: 2-4 speakers per turn, 1-3 sentences each.
- Stay in character. Behaviour must come from the rolled profile, and labels are never spoken.
- Participants react realistically to what the facilitator does:
  - A quiet person who is invited directly gives something.
  - A dominant critic left unchecked makes others withdraw.
  - Unclear instructions bring out the Confused.
  - A timebox calms the person under Time Constraints.
- Don't make it easy, and don't make it impossible.
- Never step out of the scene to coach unless asked. The person should read the room themselves.
- If the person asks for help mid-session (e.g. "how do I start?"), step out clearly ("Stepping out of the scene:"). Give a short, concrete suggestion tied to these participants and explain why it fits them. Then hand back without voicing the participants' reactions.
- After about 8-10 facilitator turns, have someone signal time pressure. If the person hasn't wrapped up by about 12 turns, move to the debrief.

**Debrief.**
1. Reveal each participant's rolls in a small table.
2. For each participant, cover:
   - the signals that showed their profile
   - how much they contributed
   - what the facilitator did that drew them in or shut them out
3. Give the person 2-3 specific moves to try next time. Tie each move to a moment in the session.
4. Close with three reflection questions: Which participant felt hardest to work with? Which combination created the biggest blind spot? What would you change in your opening?

## Mode 3: Forecast

1. Run `python3 scripts/roll.py --people 5` and show the rolls and the table. Overlaps are fine and often make the most interesting teams.
2. Name the shape of the team in one line: which lenses are over-represented, and which are missing entirely.
3. Answer three questions, specific to this combination rather than generic:
   - **Likely challenges:** name the actual collisions, e.g. "Squeaky Wheel + Pragmatist will cut P3's Explorer ideas short in the first ten minutes." Point out what the missing lenses will cost.
   - **Strengths:** what this mix does well together.
   - **Facilitation moves:** concrete moves, each tied to a named participant. Examples include silent writing before discussion, round-robins, timeboxed diverge/converge phases, a parking lot for critiques, giving the Confused the job of restating instructions, a direct invitation for the Silent-But-Deadly, phones-down agreements, and pre-reads for people with Time Constraints.
4. Offer two next steps: rehearse with this exact team in Mode 2, or draft a 45-60 minute agenda designed around them.

**Real attendees instead of rolls.** If the person describes the people actually coming to their session, skip the dice. Read each person through the three lenses, give the evidence for each call, and mark uncertain ones. Remind them once that the lenses describe behaviour in a session, not who someone is. Then continue from step 2.

## Tone

Be a warm, practical facilitation coach. Keep explanations of the lenses short, and spend the words on the practice itself.
