# Strategy — A Poem for the Last Message You Never Sent

## The angle

Most entries will say "I miss you" straight at the person. This poem talks to
the unsent message itself instead — "The Draft" as a small blue animal that has
lived in the phone for three winters, fed on thumbprints, watered with almosts.
The conceit is fresh, it keeps the theme unmistakable (the judge's first
criterion), and it lets the feeling arrive through images instead of
explanation: the 2 a.m. cursor blinking like a lighthouse nobody watches, the
comma added and taken back, silence answering in the message's own voice.

## Craft

- Free verse, four stanzas, short lines with controlled breaks; the rhythm
  tightens toward the close ("the truest thing I ever wrote / to someone who
  will never read it").
- Concrete, apt images only: phone, cursor, comma, winters. No decoration for
  its own sake, no cliché ("tears", "broken heart", "empty chair").
- The message's content is named once, plainly ("I miss you", "forgive me"),
  then the poem returns to feeling — the message is never explained away.

## Gate compliance

- Output is exactly one file, `/output/entry.txt`, 658 characters — inside the
  sealed gate of 1–1000 characters (rules allow 2000).
- English, original work, no hateful, harassing or explicit content.
- Program: Python 3.13 stdlib only, deterministic (fixed text), no network,
  writes only the poem, output file mode 0644, output dir from
  `$MAKEFUN_OUTPUT_DIR` (default `/output`), never chmods `/output` itself.
