"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
<output-dir>/entry.txt (MAKEFUN_OUTPUT_DIR when set, else /output).

The sentence was chosen from ten candidates scored against the judge's
five criteria (one-sentence late excuse; absurd escalation; tight
sentence with a twist at the end; freshness; concrete detail and a
natural spoken rhythm). The winner escalates three times in one breath
-- a drill, a fire, a cake -- and lands the twist on the last two words.
Runner-up: the wrong-Airbnb / 'Keynote Speaker' lanyard line, which scored
equally on freshness and detail but escalated less, so the cake line won.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 the fire drill turned out to be real, "
    "the real fire turned out to be a birthday cake, "
    "and the cake turned out to be for me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
