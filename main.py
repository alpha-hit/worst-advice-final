"""One Line: The Worst Advice You Ever Actually Followed.

Final-round entry. Writes the single confession line to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output, where the
grader reads it).

Three original candidates were drafted in-session, keeping the structure
that climbed in round 2 (trusted person's advice, obeyed literally, the
damage and the punchline landing together in the final clause) with a
fresh scenario:

1. CHOSEN (130 chars): Uncle Ray's "never ask for directions" obeyed for
   300 miles past the narrator's own wedding, arriving "in time for the
   divorce" -- named adviser, concrete number, highest stakes, and the
   sharpest final-clause twist of the three.
2. REJECTED (111 chars): "Mom said play hard to get, so I ignored my
   crush for a month; she married my cousin, who was very easy to find."
   Clean mirror-twist, but hard-to-get is a well-worn angle and the
   damage is smaller.
3. REJECTED (120 chars): "Grandpa swore an onion in your sock draws out
   a fever; by morning mine was gone, and so was everyone else at the
   hostel." Good folk-remedy shape, but it sits closest to the round-2
   remedy entry and the consequence is softer.
"""

import os

LINE = (
    "Uncle Ray said a real man never asks for directions, so I drove "
    "300 miles past my own wedding and arrived in time for the divorce."
)


def check(line: str) -> str:
    """Enforce the gate: one UTF-8 line of 1 to 140 characters."""
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check(LINE))


if __name__ == "__main__":
    main()
