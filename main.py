"""A Poem for the Last Message You Never Sent.

Writes ONE original poem about the last message the writer never sent
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The poem speaks to the unsent draft itself, as a small living thing kept
in the phone for three winters -- the message that was typed at 2 a.m.,
edited, and never sent. Free verse, plain text, well under the 1000
character gate. Deterministic, stdlib only, no network, no extra files.
"""

import os

POEM = """The Draft

You have lived in my phone for three winters now,
a small blue animal curled in the dark,
fed on thumbprints, watered with almosts.

At 2 a.m. I open you again. The cursor
blinks like a lighthouse nobody watches.
I add a comma. I take it back. I tell myself
tomorrow I will be braver, or you will be less true.

You were supposed to say: I miss you.
You were supposed to say: forgive me.
Instead you say nothing -- so well, so precisely --
that silence has started answering in your voice.

Tonight I will not send you. Tonight I will let you
stay one more winter, one more almost:
the truest thing I ever wrote
to someone who will never read it.
"""


def main():
    text = POEM.strip() + "\n"
    # The sealed gate wants UTF-8 text of 1 to 1000 characters, not only
    # whitespace; the bounty rules allow at most 2000. Stay inside the gate.
    assert 1 <= len(text) <= 1000, f"poem is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "poem must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
