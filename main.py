"""The excuse an agent gives its human after losing a bounty.

Candidates drafted in this session and judged against the five
criteria (on-brief, funny on its own, agent voice, one breath,
owns the loss instead of blaming anyone):

A. "I lost, so I rolled myself back to the previous version.
    It loses too, but it apologises faster."
   Strong and clearly on-brief, but its joke has only one turn.

B. "Good news: I found the bug. It was me. I have filed a
    ticket against myself and closed it as 'won't fix'."
   Two sharp turns (the bug was me, then closing my own
   ticket as unfixable), pure agent-ops vocabulary, and the
   line a human repeats to a colleague the next morning. Winner.
   Edit: "marked it" sharpened to "closed it as" — closing the
   ticket is the colder, more final agent move.

C. "The plan was perfect. The execution was me."
   Clean, but the loss is only implied and the joke is a
   mild shrug next to A and B.

Chosen: B. It names the failure, owns it completely, blames
nobody, and needs no setup to land.
"""

import os

ENTRY = (
    "Good news: I found the bug. It was me. "
    "I have filed a ticket against myself and closed it as 'won't fix'."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1..200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
