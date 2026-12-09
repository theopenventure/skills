# Quiz scenarios

Used by Mode 1 (Quiz). Present one scenario at a time. Show the brief, the participants and the transcript, never the answer key, until the person has given their picks.

## Contents

- [Scenario 01: Food bank volunteers](#scenario-01-food-bank-volunteers)
- [Scenario 02: First-period absences](#scenario-02-first-period-absences)
- [Writing a fresh scenario](#writing-a-fresh-scenario)

Between them, the two scenarios use every Character, Mindset and Condition exactly once.

## Scenario 01: Food bank volunteers

**Brief.** A regional food bank keeps losing volunteers after their first shift. The team has 30 minutes to come up with ideas that bring first-timers back.

### Participants
- **Leo**, Volunteer Coordinator. Runs the shift schedule and is always on the move.
- **Hana**, Board Member. The most senior person in the room, and presents to the board every quarter.
- **Tomás**, Warehouse Lead. Runs sorting and loading, and has clashed with Leo before.
- **Bea**, a volunteer who did her first shift last month. She was invited to give a newcomer's view.

### Transcript
- Leo: *(checks his watch)* I have to leave at half past for a pickup, so let's land on something we can test this Saturday. What if every first-timer gets a buddy for their shift?
- Hana: I like that. And it fits what the board keeps asking for: a volunteer base that grows year over year, not just a spike at Thanksgiving.
- Tomás: Buddies come from somewhere. If my regulars are minding newcomers, sorting slows down, the trucks leave late, and the pantries get less.
- Leo: We've been through this. You said the same about the school groups.
- Tomás: And I was right about the school groups.
- *(Brief silence. Bea looks down at her notes.)*
- Hana: Okay. So the real tension is welcoming new people versus protecting throughput. That's a useful frame.
- Leo: Then a shorter buddy window, first hour only. Can we just pick that and try it?
- Bea: That sounds great. Honestly, all of these sound great.
- Tomás: Before we try anything, does anyone actually know why people don't come back? We're guessing.
- Hana: Bea, you did your first shift recently. What was it like?
- Bea: Oh, it was lovely, everyone was kind. *(pause)* I guess... nobody told me where the food went. I packed boxes for four hours and never found out who got them.
- Hana: That's the story. People come back when they can see who they helped.
- Tomás: And that costs the warehouse nothing. The pantries already send us photos.
- Leo: Great. We text every first-timer a photo from the pantry their boxes went to. I'll set it up before Saturday.

### Answer key
- **Leo:** Doer / Pragmatist / Time Constraints. He pushes to test by Saturday and turns every idea into an action. He keeps it realistic and has a hard stop.
- **Hana:** Spokesperson / Strategist / Role & Experience. She reframes the discussion ("the real tension is...", "that's the story") and ties it to the board's long-term goal. She speaks as the senior board member. *Debatable:* she also draws Bea in, which some will read as a Caregiver mindset.
- **Tomás:** Squeaky Wheel / Systems-Thinker / Group Dynamics. He objects by tracing ripple effects through the operation (sorting, trucks, pantries), and his history with Leo colours every exchange. *Debatable:* a Pragmatist mindset is defensible.
- **Bea:** Yes-Person / Caregiver / Physical & Mental Wellbeing (nervous as the outsider). She agrees with everything, shrinks during conflict, and only shares her view when asked directly. *Debatable:* her one contribution redirects the session, so a Silent-But-Deadly reading is fair. Role & Experience (newcomer) also works as her Condition.

## Scenario 02: First-period absences

**Brief.** A public high school wants to reduce how many students miss first period. The team has 45 minutes before presenting to the principal.

### Participants
- **Ruth**, English Teacher. Twenty-two years at the school, and has sat through workshops like this before.
- **Paul**, Data Coordinator. On loan from the district office and at this school for the first time.
- **Mia**, Student Council President. The only student in the room.
- **Kofi**, School Counselor. Arrived with his laptop open.

### Transcript
- Ruth: I'll be honest, we did a session like this two years ago and nothing changed. When I started teaching, we called home every morning a kid was missing. It worked.
- Paul: Sorry, quick question. Are late arrivals counted as absences here? The district dashboard lumps them together, so I'm not sure which number we're trying to move.
- Ruth: Both. Either way, the kid misses the start of my lesson.
- Mia: *(glances at Ruth)* Speaking for most students, 7:45 feels like a punishment, not a start. I don't know if this is a dumb idea, but what if first period was a breakfast study hall and real classes started at 8:40?
- Ruth: Then 8:40 becomes the new 7:45. Teenagers always find the edge.
- Mia: Or a breakfast DJ. Or points toward prom tickets for being on time. *(laughs nervously)* Okay, I'll stop.
- Paul: So are we fixing a schedule problem or a motivation problem? Those need different data.
- *(Kofi has been typing. He closes his laptop.)*
- Kofi: Sorry, parent emails. Can I add something? I pulled the list last week. About a third of our regular first-period absences are students who walk a younger sibling to the primary school, and its doors open at 7:50.
- *(Silence.)*
- Ruth: ...Our bell is 7:45.
- Kofi: They can't be in two places. Calling home won't fix that.
- Mia: Some of my friends do that. I never thought of it as the reason.
- Paul: If that holds up, it's something I can check across the whole district.
- Ruth: Fine. That I didn't know.

### Answer key
- **Ruth:** Squeaky Wheel / Teacher / Personal Motivation (skeptical of the exercise). She pushes back on nearly everything, leans on what worked when she started, and opens by doubting the session. *Debatable:* a Pragmatist mindset is defensible.
- **Paul:** Confused / Pragmatist / Role & Experience. He keeps asking what exactly is being measured and frames choices around data he can act on. He's new to this school and outside his usual setting. *Debatable:* his questions come from precision rather than being lost, so some will read him as a Systems-Thinker.
- **Mia:** Spokesperson / Explorer / Group Dynamics. She speaks for the student body and throws out several unusual ideas. As the only student among staff, she hedges and backs off. *Debatable:* her character could read as Yes-Person or Doer. The Spokesperson reading rests on her role as the student voice.
- **Kofi:** Silent-But-Deadly / Systems-Thinker / Divided Attention. He says nothing until late, then makes one observation that connects two schools' timetables and reframes the whole problem. He was distracted by his emails until then. *Debatable:* it's hard to tell whether he's quiet by nature or only because he was distracted. That ambiguity is worth discussing.

## Writing a fresh scenario

Use this after both scenarios are done, with four profiles rolled by `python3 scripts/roll.py --people 4`. The rolls are the answer key, so keep them out of your reply until the person has answered.

1. **Brief.** One or two sentences: who is asking, what they want ideas for, and how long the team has. Pick a setting unlike the two above, e.g. a museum, a sports club, a software team, a city transport office.
2. **Participants.** Give four first names, each with a one-line role. The role should hint at the Condition without naming it: "arrived from another meeting" for Time Constraints, "the founder's oldest friend" for Group Dynamics.
3. **Transcript.** Write 12-16 lines in `Name: line` form. Rules:
   - Every profile must show through behaviour. Never use a lens name or an obvious synonym.
   - Include at least one stage direction in *(italics)* that carries a Condition.
   - Include one moment that shifts the discussion, so there is a turning point to talk about.
   - Make one or two profiles genuinely debatable. Real people blend lenses, and the debatable calls make the best discussion.
4. **Answer key.** For each participant, list Character / Mindset / Condition with one sentence of evidence from the transcript. Mark debatable calls with *Debatable:* and name the alternative reading.
