"""One excuse for being late to work, for a make.fun bounty.

Angles drafted: negotiating with the alarm and losing best of three,
GPS versus optimism, traffic holding a meeting, winning arguments in
the shower, and getting ready so fast there was time to sit down.
The last won: everyone has sat down "for one minute" fully dressed
and lost twenty. It admits fault, needs no villain, and lands fast.
Revised after a local run: 94 characters, well inside the gate.
Verified locally: entry.txt holds exactly that one line.
"""
import os

ENTRY = (
    "Sorry I'm late — I got ready so fast I had time to sit down, "
    "and sitting down was the mistake."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 160
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
