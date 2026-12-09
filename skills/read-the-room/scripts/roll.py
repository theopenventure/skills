#!/usr/bin/env python3
"""Roll Character, Mindset and Condition profiles for the read-the-room skill.

Each participant gets three six-sided dice: one for Character, one for
Mindset, one for Condition. The script prints the raw rolls and the mapped
profile names, so the mapping is never done by hand.

Usage (run from the skill folder):
    python3 scripts/roll.py                  # one participant
    python3 scripts/roll.py --people 5       # a team of five (15 dice)
    python3 scripts/roll.py --people 4 --json
    python3 scripts/roll.py --people 5 --seed 7   # reproducible, tests only

Standard library only. Python 3.8 or later.
"""

import argparse
import json
import random
import sys

# One option per face of a six-sided die. The order must match SKILL.md.
SIDES = 6

CHARACTERS = [
    "The Yes-Person",
    "The Squeaky Wheel",
    "The Confused",
    "The Doer",
    "The Spokesperson",
    "The Silent-But-Deadly",
]

MINDSETS = [
    "Explorer",
    "Strategist",
    "Caregiver",
    "Teacher",
    "Systems-Thinker",
    "Pragmatist",
]

CONDITIONS = [
    "Time Constraints",
    "Divided Attention",
    "Physical & Mental Wellbeing",
    "Group Dynamics",
    "Role & Experience",
    "Personal Motivation",
]

LENSES = (
    ("character", CHARACTERS),
    ("mindset", MINDSETS),
    ("condition", CONDITIONS),
)

# A brainstorm stops behaving like a small group beyond about ten people,
# and every mode in the skill uses between one and five participants.
MIN_PEOPLE = 1
MAX_PEOPLE = 10


def people_count(value):
    """Parse --people and reject counts the skill does not support."""
    try:
        count = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"--people must be a whole number, got {value!r}")
    if not MIN_PEOPLE <= count <= MAX_PEOPLE:
        raise argparse.ArgumentTypeError(
            f"--people must be between {MIN_PEOPLE} and {MAX_PEOPLE}, got {count}"
        )
    return count


def roll(people, rng):
    """Return the flat list of rolls and one profile dict per participant."""
    rolls = [rng.randint(1, SIDES) for _ in range(people * len(LENSES))]
    participants = []
    for index in range(people):
        profile = {"id": f"P{index + 1}"}
        for offset, (lens, options) in enumerate(LENSES):
            face = rolls[index * len(LENSES) + offset]
            profile[lens] = {"roll": face, "name": options[face - 1]}
        participants.append(profile)
    return rolls, participants


def as_table(rolls, participants):
    """Format the result as plain text with a Markdown table."""
    groups = [
        " ".join(str(face) for face in rolls[i:i + len(LENSES)])
        for i in range(0, len(rolls), len(LENSES))
    ]
    lines = [
        "Rolls: " + " · ".join(groups),
        "",
        "| | Character | Mindset | Condition |",
        "|---|---|---|---|",
    ]
    for p in participants:
        lines.append(
            f"| {p['id']} | {p['character']['name']} | "
            f"{p['mindset']['name']} | {p['condition']['name']} |"
        )
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Roll Character, Mindset and Condition profiles."
    )
    parser.add_argument(
        "--people",
        type=people_count,
        default=1,
        help=f"number of participants to roll ({MIN_PEOPLE}-{MAX_PEOPLE}, default 1)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print structured JSON instead of a table",
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="fixed seed for reproducible output; for tests only, never in a real session",
    )
    args = parser.parse_args(argv)

    # SystemRandom draws from the operating system, so real sessions cannot
    # be predicted or repeated. A seed switches to a repeatable generator.
    rng = random.Random(args.seed) if args.seed is not None else random.SystemRandom()

    rolls, participants = roll(args.people, rng)
    if args.json:
        print(json.dumps({"rolls": rolls, "participants": participants}, indent=2))
    else:
        print(as_table(rolls, participants))
    return 0


if __name__ == "__main__":
    sys.exit(main())
