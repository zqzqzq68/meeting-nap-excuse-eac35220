"""Write the funniest one-line excuse for falling asleep in a meeting.

The program is deliberately tiny and deterministic: it writes a single
clean, everyday one-liner (well under the 160-character cap) to the
grader's output file, /output/entry.txt. When /output is not available
(e.g. a local smoke test), it falls back to ./entry.txt so the line can
still be inspected.
"""

import os

# The excuse: meeting jargon ("let's circle back") mistaken for a
# lullaby, capped with a shameless admission that it worked.
EXCUSE = (
    "Sorry - my brain heard 'let's circle back' for the ninth time, "
    "took it as a lullaby, and honestly, it worked beautifully."
)


def main() -> None:
    assert len(EXCUSE) <= 160, f"excuse is {len(EXCUSE)} chars, cap is 160"
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
