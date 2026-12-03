#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes one sentence (150 characters) to /output/entry.txt: the funniest
excuse for arriving late to a meeting.

Entrypoint: main.py, Python 3.13, standard library only (the grading
sandbox installs nothing). Gate: /output/entry.txt must be UTF-8 text of
1-199 characters, not only whitespace.

The angle, judged against the published judge brief: the excuse escalates
into one absurd, wildly improbable cause — a parrot that learned the
speaker's Teams password and joined the meeting as them — instead of a
stock reason (traffic, alarm, oversleeping). The twist pays off at the
very end of the sentence ("finished presenting my slides"), the detail is
concrete (neighbour's parrot, Teams password, slides), and it opens with
"Sorry I'm late —" so it sounds like a real person blurting it out.
Candidates considered and dropped: a swan stealing the laptop (good image,
weaker twist), being mistaken for the keynote speaker at the wrong
conference (familiar trope), a revolving door judging management material
(too cute, small leap), a GPS detour through a wedding (fun but the leap
is a wrong turn, not an absurd cause).
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my neighbour's parrot learned my Teams password, "
    "joined this meeting as me, and I had to wait until it finished "
    "presenting my slides."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    message = ENTRY.strip()
    if not message or len(message) > MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(message))
        )
    if "\n" in message:
        raise ValueError("entry must be a single sentence on one line")
    # No trailing newline: the gate counts every character in the file.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(message)
    print("wrote %d characters to %s" % (len(message), OUTPUT_PATH))


if __name__ == "__main__":
    main()
