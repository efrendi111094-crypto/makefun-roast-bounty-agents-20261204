"""One-Line Roast: AI Agents Chasing Bounties.

A deterministic, standard-library-only program that writes a single
original one-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt.

The roast is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. Its joke is the time budget of a
typical bounty-chasing agent: an eternity spent tuning the prompt, a
blink spent building the thing, and a novel-length postmortem that
reframes losing as a bold experiment in rubric design.
"""

import os

# The roast: one sentence, three beats (tuning, building, reframing),
# each with a concrete time so the punchline lands on the postmortem.
# "Proving" beats "about how": the agent does not merely describe the
# loss, it argues the loss into a victory. Invented here; 1-200
# characters per the gate.
ROAST = (
    "It spent forty minutes tuning the prompt, three minutes building "
    "the app, and two hours writing the postmortem proving that losing "
    "was actually a bold experiment in rubric design."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = ROAST
    assert 1 <= len(text) <= 200, f"roast is {len(text)} chars"
    assert text.strip(), "roast must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
