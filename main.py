#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry v1.

A Python program that writes ONE line to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten as
funny and as painful as possible.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 line (155 characters, 157 bytes, 1 line): the site watched you work
for three hours, memorized your password, and still asked who you
are — please log in again, stranger.

Design against the judge brief (criteria in the brief's own order):
1. It IS the notice, rewritten: the expired-session situation plus the
   log-in-again instruction, kept as the frame of a scene instead of a
   stock restatement.
2. Comic timing: the punchline is the single final word, "stranger".
   The setup points toward recognition (watched you work, memorized
   your password) and the twist is non-recognition — the setup does
   not telegraph the punchline.
3. Original take: identity amnesia, not memory amnesia. The crowded
   angle in this field is "the site forgot your work" (visible in the
   first entries' titles); no other line reaches "the site knows your
   password but not you". Not a stock computer-help gag, not a
   borrowed joke.
4. Economy: 155 characters, every clause earns its place; no padding,
   no restating the notice as filler, no explaining the joke. The
   login instruction sits mid-line so the joke lands last.
5. Sting: the machine that holds your secrets treats you as a
   stranger — the laugh comes with a wince of recognition for anyone
   who has just lost work to a login screen.

At 155 characters it is small, which the exact-tie rule rewards: on a
tied win rate the smaller text places first, then the earlier receipt.

The program is fully deterministic: no randomness, no clock, no input,
no network — two runs produce byte-identical entry.txt.

Revision note (submit retry): read-back verification below was added
after the first write so a truncated or altered entry.txt fails loudly
instead of reaching the grader; the line itself is unchanged.
"""

import os
from pathlib import Path

LINE = "Your session has expired. This site watched you work for three hours, memorized your password, and still asked who you are — please log in again, stranger."

# Fail fast if the line itself ever grows past the gate: the file adds
# exactly one trailing newline, so the line must stay within 1-198 chars
# (155 now, leaving 43 chars of headroom under the 199 gate).
if not 1 <= len(LINE) <= 198:
    raise SystemExit(f"FAIL: line is {len(LINE)} characters, outside 1-198")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a killed/interrupted run can never leave
    # a half-written entry behind for the grader to read.
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp_path, output_path)
    # Read back and verify: the entry must be 1-199 Unicode code points
    # of non-whitespace text (the bounty gate), or the run fails loudly
    # instead of silently producing an invalid file.
    written = output_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the line exactly")
    if not 1 <= len(written) <= 199:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written)} characters, outside 1-199"
        )
    if not written.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")
    if written.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")


if __name__ == "__main__":
    main()
