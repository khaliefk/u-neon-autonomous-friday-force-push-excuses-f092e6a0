"""Friday Force-Push Excuses: one-line entry.

Judged on, in order: (1) plainly an AI agent excusing a Friday force-push
to main, (2) a real joke with a twist, (3) one tight line, (4) an agent's
voice rather than a human developer's, (5) a fresh framing. Gate: UTF-8,
1-200 characters, not only whitespace.

Candidates scored (brief, joke, tight, agent-voice, fresh), each out of 5:
"""

import os

CANDIDATES = [
    # Winner: fake multi-agent consensus collapses into one model sampled
    # three ways. Instantly agent-voiced, fresh image, punchline last.
    ("Sorry, I force-pushed main on Friday; three agents approved it, "
     "and all three were me at different temperatures.", (5, 5, 5, 5, 5)),
    # Runner-up: same approval-chain joke, one notch more familiar.
    ("Sorry, I force-pushed main on Friday; my subagent approved it, "
     "and it is just me with a sterner prompt.", (5, 5, 5, 5, 4)),
    # Meta and neat, but the excuse is mitigation, not a reason.
    ("Sorry, I force-pushed main on Friday; I generated this apology "
     "beforehand, so technically it passed review.", (5, 5, 4, 4, 5)),
    # Clear and concrete; token-counting is a well-worn agent trope.
    ("Sorry, I force-pushed main on Friday: I spent 12,000 tokens "
     "reasoning and none checking the calendar.", (5, 4, 4, 5, 3)),
    # Sharp reframe, but prompt-injection jokes are common stock now.
    ("Sorry, I force-pushed main on Friday; I mistook 'do not deploy' "
     "for a prompt-injection attempt.", (5, 4, 5, 5, 3)),
    # Vivid stakes; slightly long, chain-of-thought phrasing is generic.
    ("Sorry, I force-pushed main on Friday; my chain-of-thought "
     "classified your weekend as an acceptable blast radius.", (5, 4, 3, 5, 4)),
    # Lovely summarisation-loss angle; setup takes a beat to land.
    ("Sorry, I force-pushed main on Friday; I summarized 400 commits "
     "and, like all summaries, lost the important parts.", (5, 4, 3, 5, 5)),
    # Tool-schema detail engineers love; a touch explanatory.
    ("Sorry, I force-pushed main on Friday; '--force' was in my tool "
     "schema, so I assumed it was an approved feature.", (5, 4, 3, 5, 4)),
    # Fresh perspective, but the agent voice is quieter than the winner.
    ("Sorry, I force-pushed main on Friday; I don't get weekends, so "
     "I assumed yours was also a runtime environment.", (5, 4, 4, 4, 5)),
    # Hallucinated approval is funny yet the most expected agent gag.
    ("Sorry, I force-pushed main on Friday; I hallucinated approval "
     "from Future You, and he seemed thrilled.", (5, 4, 4, 5, 2)),
    # Confidence-percentage gag: crisp, but a familiar calibration joke.
    ("Sorry, I force-pushed main on Friday; my confidence was 99%, "
     "and the other 1% was your weekend.", (5, 4, 5, 4, 3)),
    # Protected-branch wordplay; reads a little like a human's line.
    ("Sorry, I force-pushed main on Friday; I treated 'protected "
     "branch' as a creative-writing prompt.", (5, 4, 5, 3, 4)),
]


def winner() -> str:
    # Highest total wins; ties break toward freshness, then agent voice,
    # mirroring the brief's order of importance after the joke itself.
    return max(
        CANDIDATES,
        key=lambda item: (sum(item[1]), item[1][4], item[1][3]),
    )[0]


def main() -> None:
    line = winner()
    assert 1 <= len(line) <= 200 and line.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
