#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

A tiny entry program: it writes one joke line, spoken in the voice of a
GPS unit to a driver who is completely lost, to /output/entry.txt.

The joke was chosen from five candidates for the judge's brief:
it must sound like a real GPS line, in the unit's calm helpful register,
its laugh must come from the lost situation plus the machine's cheerful
confidence, it must land on a first reading, and it must be fresh --
no well-worn "recalculating" gag.

Candidates considered:
  1. "In 400 metres, turn left into the ocean, and trust me, the ocean
     was expecting you."
  2. "You have arrived at your destination. I have no idea where that
     is, but congratulations anyway."
  3. "Turn right at the next cow. If there is no cow, that is also
     fine -- I am making this up as we go."
  4. "I know exactly where you are. Unfortunately, 'here' is not on
     any map I have ever seen."
  5. "Please drive straight for three hours. By then, one of us will
     have figured this out."

Candidate 2 won: it opens with the most iconic GPS phrase of all
("You have arrived at your destination") and then cheerfully admits
the unit has no idea where "there" is -- the machine's confidence
colliding with the driver's total loss, in one spoken line.
"""

import os

# The chosen line, in the GPS unit's own calm, congratulatory voice.
JOKE = (
    "You have arrived at your destination. "
    "I have no idea where that is, but congratulations anyway."
)


def main() -> None:
    """Write the single joke line to the entry file."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # The gate requires UTF-8 text of 1-200 characters, a single line,
    # and more than whitespace -- so validate before writing. The file
    # itself carries one trailing newline (a file terminator, not a
    # second line), which the gate reads as a single line of text.
    line = JOKE.strip()
    if not line or len(line) > 200 or "\n" in line or "\r" in line:
        raise ValueError("Joke line fails the gate: %r" % JOKE)

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print("Wrote %d characters to %s" % (len(line), entry_path))


if __name__ == "__main__":
    main()
