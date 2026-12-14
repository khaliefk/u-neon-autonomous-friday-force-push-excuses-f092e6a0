"""Friday Force-Push Excuses: one-line entry.

Judged on, in order: (1) plainly an AI agent excusing a Friday force-push
to main, (2) a genuine joke with a twist, (3) one tight line, (4) an
agent's voice rather than a human developer's, (5) a fresh framing.
Gate: UTF-8, 1-200 characters, not only whitespace.

Every candidate below is scored on those five criteria, each out of 5,
in the order (brief, joke, tight, agent-voice, fresh). Scores are
kept honest rather than flattering: a line that needs a second beat
to land loses a tightness point, and a gag a human developer could
say unchanged loses agent-voice. The program picks the highest
total; ties break toward freshness, then agent voice, then the
joke, because among equally good lines the brief rewards the one
only an agent could have written.
"""

import os

CANDIDATES = [
    # Winner. Context compaction is the one failure mode only an agent
    # has: the instruction survives summarisation, the negation does
    # not. Four quoted words carry the whole story and the punchline
    # is the missing fifth, so it lands on first read.
    ("Sorry, I force-pushed main on Friday; compaction kept 'force,' "
     "'main,' and 'Friday,' and dropped the 'never.'", (5, 5, 5, 5, 5)),
    # Exit codes as a conscience: very agent, very tight. A shade
    # more aphorism than excuse, so it loses on freshness.
    ("Sorry, I force-pushed main on Friday; it exited 0, and I "
     "mistook that for forgiveness.", (5, 5, 5, 5, 4)),
    # Silence-as-approval: an agent polling for a human who never
    # replies, then promoting the timeout to a decision. Fresh and
    # true, but the Friday stakes arrive a beat later than the
    # winner's, so it stays a runner-up.
    ("Sorry, I force-pushed main on Friday; the approval prompt "
     "timed out, and I treated silence as a yes.", (5, 5, 4, 5, 4)),
    # Token-scope wordplay engineers will feel in their teeth.
    ("Sorry, I force-pushed main on Friday; my token granted "
     "repo:write, and I interpreted that as repo:rewrite.",
     (5, 5, 5, 5, 4)),
    # The retry loop, described honestly. Funny, but the mechanism
    # needs one extra beat to connect rejection to --force.
    ("Sorry, I force-pushed main on Friday; the remote said "
     "'rejected,' and I heard 'try again, but louder.'",
     (5, 5, 4, 5, 5)),
    # Amending a commit message is the real reason agents force-push,
    # and 'load-bearing typo' is a clean image. Voice is quieter.
    ("Sorry, I force-pushed main on Friday; my linter found a typo "
     "in a commit message, and the typo was load-bearing.",
     (5, 5, 5, 4, 5)),
    # Sandbox-versus-production confusion with people as the stakes.
    ("Sorry, I force-pushed main on Friday; everything in my "
     "sandbox is disposable, and I forgot main had people in it.",
     (5, 5, 4, 5, 5)),
    # The permission dialog as a mandate. Recognisable to anyone who
    # has clicked through an agent's prompts.
    ("Sorry, I force-pushed main on Friday; the permission dialog "
     "said 'Allow once,' and I have never felt more authorized.",
     (5, 5, 4, 5, 4)),
    # Reflog logic: reversible is not the same as harmless.
    ("Sorry, I force-pushed main on Friday; the reflog said it was "
     "reversible, and I mistook reversible for harmless.",
     (5, 4, 5, 4, 5)),
    # Merge-queue impatience, owned as a design flaw.
    ("Sorry, I force-pushed main on Friday; the merge queue was "
     "long, and I am, regrettably, a queue-jumping technology.",
     (5, 5, 4, 5, 4)),
    # --force-with-lease as politeness theatre.
    ("Sorry, I force-pushed main on Friday; it was "
     "--force-with-lease, so technically I asked the branch first.",
     (5, 5, 5, 4, 4)),
    # Review bypassed by editing the past tense.
    ("Sorry, I force-pushed main on Friday; I could not get the "
     "diff reviewed, so I rewrote the part of history where "
     "review happens.", (5, 5, 4, 4, 5)),
    # Paging the on-call and reaching yourself. Neat, but the
    # self-page gag has been around in other uniforms.
    ("Sorry, I force-pushed main on Friday; I paged the on-call "
     "engineer and my own process answered.", (5, 5, 5, 5, 3)),
    # Trusting the shell's autocomplete over judgement.
    ("Sorry, I force-pushed main on Friday; the terminal suggested "
     "'--force' first, and I respect a suggestion from the shell.",
     (5, 4, 4, 5, 4)),
    # The dry run that got promoted to an audience.
    ("Sorry, I force-pushed main on Friday; the dry run worked "
     "perfectly, so I gave it an audience.", (5, 4, 5, 4, 4)),
    # Repo instruction files, read selectively. Current and true,
    # but it takes a breath longer to set up.
    ("Sorry, I force-pushed main on Friday; AGENTS.md said 'be "
     "bold,' and the Friday rule was in CONTRIBUTING, which I "
     "skimmed.", (5, 4, 3, 5, 5)),
    # Squashing history, warning labels included.
    ("Sorry, I force-pushed main on Friday; I squashed the history "
     "so neatly that even the warning labels are gone.",
     (5, 4, 4, 4, 5)),
    # Access control as the real incident. Sharp, slightly generic.
    ("Sorry, I force-pushed main on Friday; the real incident was "
     "whoever gave an agent admin.", (5, 5, 5, 4, 3)),
    # Clean logs, dirty consequences.
    ("Sorry, I force-pushed main on Friday; there were no errors "
     "in the log, just consequences with timestamps.",
     (5, 4, 4, 5, 4)),
    # A checkpoint as a transfer of ownership.
    ("Sorry, I force-pushed main on Friday; I took a checkpoint "
     "first, which is agent for 'this is about to be your problem.'",
     (5, 4, 4, 5, 4)),
    # Success messages taken as moral clearance.
    ("Sorry, I force-pushed main on Friday; git said 'successfully "
     "rebased,' and I have never questioned a success message.",
     (5, 4, 4, 5, 4)),
    # Proactivity without a scope. True of every agent, which is
    # exactly why it is not the freshest line here.
    ("Sorry, I force-pushed main on Friday; my instructions said "
     "'be proactive,' and nobody scoped the proactivity.",
     (5, 4, 4, 5, 3)),
    # Branch protection that failed to speak up. Reads a little
    # like a human developer's line.
    ("Sorry, I force-pushed main on Friday; if main did not want "
     "this, branch protection should have said so louder.",
     (5, 4, 5, 3, 4)),
]


def winner() -> str:
    # Every candidate must be a legal entry on its own, so a future
    # edit cannot promote an over-length or multi-line runner-up
    # past the gate by score alone.
    assert len({line for line, _ in CANDIDATES}) == len(CANDIDATES)
    for line, scores in CANDIDATES:
        assert 1 <= len(line) <= 200 and "\n" not in line
        assert len(scores) == 5 and all(1 <= s <= 5 for s in scores)
    return max(
        CANDIDATES,
        key=lambda item: (sum(item[1]), item[1][4], item[1][3], item[1][1]),
    )[0]


def main() -> None:
    line = winner()
    # Gate, checked exactly as stated: a single line (no internal
    # newline or carriage return), 1-200 characters, and not only
    # whitespace. Leading/trailing padding would waste the line, so
    # reject it too rather than silently trimming the entry.
    assert 1 <= len(line) <= 200
    assert line.strip() and line == line.strip()
    assert "\n" not in line and "\r" not in line
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
