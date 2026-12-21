"""Grandpa's Funniest One-Liner — make.fun entry.

Writes one line (1-200 characters) to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable (local runs).

Brainstormed candidates, with a quick critique of each:

1. "I learned to text just to send your grandma a heart. She replied
   'who is this?' from the other end of the couch."
   Warm and true, but the tech-confusion angle is well worn.

2. "Your grandma says I need a hearing aid, but I heard her hide the pie
   in the oven, so let's not rush into anything."
   Good twist, though the hearing-aid setup is a familiar grandpa trope.

3. "I fixed the dripping tap with a wrench, a towel, and forty years of
   confidence. Now we have two dripping taps."
   Self-deprecating and visual; the punchline is a little predictable.

4. "I hid a twenty in my shoe for emergencies and forgot which shoe, so
   now every walk to the mailbox is a treasure hunt."
   Specific and charming, but it smiles more than it makes you laugh.

5. "Your grandma hid the cookies on the top shelf again, so I stood on
   the good chair. Tell your mother the dent in the ceiling is from
   Christmas."
   Domestic detail works; the ceiling dent needs a beat too long to land.

6. "I waved at a man at the store for a full minute before I realised it
   was my reflection, and honestly, he looked friendly."
   Sweet, but it reads like a greeting card rather than a text.

7. "I put the TV remote in a safe place so your grandma wouldn't lose it.
   That was Tuesday. Now we watch whatever the cat steps on."
   Winner: a believable older-relative voice, a specific domestic mishap,
   self-inflicted blame shifted onto grandma, and the laugh is saved for
   the final words — the cat is in charge of the television now. Every
   word earns its place and the idea feels fresh rather than recycled.
   "That was Tuesday" does the quiet work: it dates the loss, admits he
   has already given up searching, and sets up the cat as the household's
   new programme director without needing to say so.
"""

import os

LINE = (
    "I put the TV remote in a safe place so your grandma wouldn't lose it. "
    "That was Tuesday. Now we watch whatever the cat steps on."
)


def output_path() -> str:
    """Return /output/entry.txt if writable, else a local fallback."""
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        probe = os.path.join(primary_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join(primary_dir, "entry.txt")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main() -> None:
    assert isinstance(LINE, str), "entry must be text"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"

    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
