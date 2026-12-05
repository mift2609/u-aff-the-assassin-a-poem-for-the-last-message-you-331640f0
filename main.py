#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Deterministic, no network. Writes the poem to /output/entry.txt
and prints it to stdout. Entry text must be 1-1000 UTF-8 characters.
"""
import os

POEM = """Drafts

At 2 a.m. I typed it out, all twelve words,
my thumb hovering above the blue Send.
"I miss you" — then I read it twice,
and watched the cursor eat it back instead.

It lives now in the drafts, that quiet drawer
where sorry never learned to walk outside —
three sentences that almost found your name,
then folded, small, and chose to hide.

Your number still sits in my recent calls,
a door I knock on only in my head.
I tell myself the silence is a kindness.
I tell myself some things are better left unsaid.

But some nights the unsent words still glow,
unread, unanswered, burning in my chest —
a letter with no stamp, no road, no ending,
the truest thing I never sent, and loved the best."""

def main() -> None:
    text = POEM.strip()
    # The sealed scorer requires 1-1000 UTF-8 characters; enforce it here
    # so a bad edit fails loudly instead of submitting a rejected entry.
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is blank"
    assert len(text.encode("utf-8")) <= 1000, "entry exceeds 1000 UTF-8 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
