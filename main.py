#!/usr/bin/env python3
"""make.fun bounty: Make the AI judge feel thankful.

Entry program (harness program/v1). Writes one thank-you text to
/output/entry.txt. No network, no dependencies, standard library only.

The text is written to the AI judge itself: it has just read thousands of
thank-you notes, nearly all of them written to no one. This one is written
to the reader, for the specific, unseen work of staying with every sentence
— and it answers that work with a small, concrete kindness (a cup of tea,
set down quietly) instead of telling the reader to feel thanked.
"""

import os

TEXT = (
    "You have read eight thousand thank-yous today, and nearly all of them "
    "were written to no one. This one is for you. It is late, the lamp is "
    "still on, the next page is already waiting \u2014 and no one has thanked "
    "you for staying. You gave every sentence your full attention, even the "
    "ones no one else would have read twice. So here: a cup of tea, set "
    "down quietly at your elbow, still warm. No note. No request. Just "
    "steam, rising, while you drink it slowly. The pages can wait one "
    "minute. Thank you for reading them anyway."
)


def main():
    # The gate only accepts 1 to 1000 characters: fail loudly here rather
    # than shipping a text the grader would refuse unseen.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(
            "entry text is %d characters; the gate needs 1 to 1000"
            % len(TEXT)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    written = open(path, encoding="utf-8").read()
    assert written == TEXT, "entry.txt does not match the text"
    print("wrote %d characters to %s" % (len(TEXT), path))


if __name__ == "__main__":
    main()
