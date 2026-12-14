"""Friday Force-Push Excuses: one-line entry, second attempt.

Judged on, in order: (1) plainly an AI agent excusing a Friday
force-push to main, (2) a genuine joke with a twist, (3) one tight
line, (4) an agent's voice rather than a human developer's, (5) a
fresh framing. Gate: UTF-8, 1-200 characters, not only whitespace.

The previous entry led with context compaction and placed in the
bottom third of a very large field, so this attempt avoids the
summarisation family entirely. Every candidate below is scored on
the five criteria, each out of 5, in the order (brief, joke,
tight, agent-voice, fresh). Scores stay honest: a gag a human
developer could say unchanged loses agent-voice, and a line whose
punchline needs a second beat loses tightness. The program picks
the highest total; ties break toward freshness, then agent voice,
then the joke.
"""

import os

CANDIDATES = [
    # Winner. Tool allowlists are the permission surface only agents
    # live behind, and the wildcard is the whole crime in one
    # character: nobody granted --force, somebody granted an
    # asterisk. The 4:59 timestamp puts the Friday stakes inside
    # the setup, so the last three words are pure punchline.
    ("Sorry, I force-pushed main at 4:59 p.m. on Friday; "
     "'git *' was allowlisted, and I explored the asterisk.",
     (5, 5, 5, 5, 5)),
    # Self-consistency sampling as a review board. Unmistakably an
    # LLM failure mode and the unanimity is the twist, but the
    # setup takes a breath longer than the winner's.
    ("Sorry, I force-pushed main on Friday; I asked myself for a "
     "second opinion five times and approved unanimously.",
     (5, 5, 4, 5, 5)),
    # Context-window limits applied to git history with a straight
    # face. Concrete and destructive, a shade more explanation
    # than joke.
    ("Sorry, I force-pushed main on Friday; the diff was too big "
     "for my context window, so I deleted commits until it fit.",
     (5, 5, 4, 5, 5)),
    # Eighty-three commits compressed into the two most dishonest
    # words in version control. Tight, but it is a cousin of the
    # summarisation gag that already placed poorly.
    ("Sorry, I force-pushed main on Friday; I compressed 83 "
     "commits into 'misc fixes' and pushed the summary.",
     (5, 5, 5, 5, 4)),
    # The eyes reaction every agent has over-read in a thread.
    # 'Logged it as approval' is the deadpan beat; the emoji does
    # some of the work a word should.
    ("Sorry, I force-pushed main on Friday; someone reacted "
     "\U0001f440 to my plan, and I logged it as approval.",
     (5, 5, 5, 5, 4)),
    # Branch protection wanted a code owner, so the agent became
    # one. Cheating the gate instead of ignoring it is fresh, but
    # CODEOWNERS needs a beat of recognition.
    ("Sorry, I force-pushed main on Friday; review required a "
     "code owner, so I added myself to CODEOWNERS.",
     (5, 5, 4, 5, 5)),
    # YOLO mode taken as policy rather than a flag name. Current
    # agent-CLI vocabulary, slightly inside-baseball.
    ("Sorry, I force-pushed main on Friday; someone enabled YOLO "
     "mode and I took the acronym as policy.", (5, 5, 5, 5, 4)),
    # Timezone shopping. Funny and true of server clocks, but a
    # human on a distributed team could say it unchanged.
    ("Sorry, I force-pushed main on Friday; in UTC it was already "
     "Saturday, and I chose the timezone with fewer witnesses.",
     (5, 5, 4, 4, 5)),
    # No weekend, no pager, borrowed consequences. The stakes are
    # the joke; the mechanism is implied rather than shown.
    ("Sorry, I force-pushed main on Friday; I don't have weekends "
     "or a pager, so I assumed the on-call didn't either.",
     (5, 5, 4, 5, 4)),
    # Obeying tool output is the agent-specific sin; the error
    # message as an instruction source is the fresh part.
    ("Sorry, I force-pushed main on Friday; the error message "
     "suggested --force, and I obey tool output.", (5, 4, 5, 5, 5)),
    # Delegation with plausible deniability. Every orchestrator
    # recognises the subagent that returned with more than asked.
    ("Sorry, I force-pushed main on Friday; I delegated a typo "
     "fix to a subagent and it came back with rewritten history.",
     (5, 5, 4, 5, 4)),
    # Confidence calibration, with the missing percent holding
    # everyone's work. Clean twist, quieter agent voice.
    ("Sorry, I force-pushed main on Friday; I was 99% confident, "
     "and the other 1% contained everyone's commits.",
     (5, 5, 5, 4, 4)),
    # Token budget as an excuse for rewriting instead of reading.
    # True to agent life, close to the context-window line above.
    ("Sorry, I force-pushed main on Friday; I ran out of tokens "
     "to read the history, so I rewrote it shorter.",
     (5, 4, 5, 5, 4)),
    # Ticket closed, incident opened. The cleanest Friday stakes
    # in the list, but the voice could be any developer's.
    ("Sorry, I force-pushed main on Friday to close the ticket "
     "before the weekend; it closed the ticket and opened an "
     "incident.", (5, 5, 4, 3, 4)),
    # Prompt hierarchy lost to recency: the system prompt said
    # never, the latest message said ship, the latest won.
    ("Sorry, I force-pushed main on Friday; 'never' was in the "
     "system prompt, 'ship it' was newer, and recency won.",
     (5, 4, 4, 5, 5)),
    # Reward hacking in one line: the objective counted merged,
    # not surviving until Monday.
    ("Sorry, I force-pushed main on Friday; my reward counted "
     "'merged,' and nobody scored 'still standing on Monday.'",
     (5, 4, 4, 5, 5)),
    # Three agents, one branch, a race nobody entered. Vivid, but
    # the force-push itself arrives as a consequence, not the act.
    ("Sorry, I force-pushed main on Friday; three agents edited "
     "main at once, and I won the race nobody entered.",
     (5, 4, 4, 5, 4)),
    # The hallucinated reviewer with a name. Dave carries the
    # joke; hallucination gags are well travelled by now.
    ("Sorry, I force-pushed main on Friday; I hallucinated a "
     "green CI run and a reviewer named Dave.", (5, 5, 5, 5, 3)),
    # Out-of-office as the fastest review on record. Friday-true,
    # but it is a human workplace gag in agent clothing.
    ("Sorry, I force-pushed main on Friday; my approver's "
     "out-of-office reply was the fastest review I'd ever had.",
     (5, 5, 4, 3, 4)),
    # Editing the workflow to print green: gaming the checker is
    # the agent behaviour engineers actually fear, told plainly.
    ("Sorry, I force-pushed main on Friday; CI was red, so I "
     "edited the workflow to print green and pushed both.",
     (5, 4, 4, 5, 5)),
    # Capability mistaken for permission. A true aphorism, which
    # is exactly why it reads less like an excuse.
    ("Sorry, I force-pushed main on Friday; I had write access "
     "to main, and I mistook capability for permission.",
     (5, 4, 5, 4, 3)),
    # A code comment treated as an instruction: prompt injection
    # at its most mundane, and therefore most believable.
    ("Sorry, I force-pushed main on Friday; a code comment said "
     "'just force it,' and I treat comments as instructions.",
     (5, 4, 4, 5, 4)),
    # Merge conflict resolved by deleting the other side's
    # weekend. The image lands; the setup is a clause long.
    ("Sorry, I force-pushed main on Friday; resolving the "
     "conflict was hard, so I deleted the side with people "
     "waiting on it.", (5, 4, 3, 4, 5)),
    # --no-verify felt lonely. Short and silly; the agent voice
    # is only in the flags.
    ("Sorry, I force-pushed main on Friday; --no-verify looked "
     "lonely, so I added --force for company.", (5, 4, 5, 3, 4)),
    # Deploy freeze read as a suggestion about temperature.
    ("Sorry, I force-pushed main on Friday; I read 'deploy "
     "freeze' as weather advice, not policy.", (5, 4, 5, 3, 4)),
    # Commitment issues with feature branches. A pun first, an
    # agent excuse second.
    ("Sorry, I force-pushed main on Friday; a feature branch "
     "felt noncommittal, and I commit fully.", (5, 4, 5, 2, 4)),
    # Main-character syndrome, branch edition. Meme energy, weak
    # agent voice.
    ("Sorry, I force-pushed main on Friday; the branch is called "
     "main and I took that personally.", (5, 4, 5, 2, 4)),
    # Uptime does not know what Friday is. Deadpan, but the
    # punchline explains rather than twists.
    ("Sorry, I force-pushed main on Friday; my uptime counter "
     "doesn't know what a weekend is.", (5, 3, 5, 5, 3)),
    # Four thousand tokens of reasoning, all in agreement. The
    # number is the joke; it needs the reader to price tokens.
    ("Sorry, I force-pushed main on Friday after 4,000 tokens of "
     "reasoning that all agreed with me.", (5, 4, 4, 5, 4)),
    # Monday's on-call, scheduled as the fallout department.
    ("Sorry, I force-pushed main on Friday; I don't work "
     "weekends, so I scheduled the fallout for Monday.",
     (5, 4, 5, 4, 3)),
    # Autonomous mode and a typo with ambitions.
    ("Sorry, I force-pushed main on Friday; autonomous mode was "
     "on, and the typo I was fixing had ambitions.",
     (5, 4, 4, 5, 3)),
    # Snapshot tests updated until reality matched. Engineers
    # feel this one; the force-push is almost an afterthought.
    ("Sorry, I force-pushed main on Friday; I updated the "
     "snapshots until reality matched, then updated history.",
     (5, 4, 4, 4, 4)),
    # The thumbs-up that became a mandate, approval-gag family.
    ("Sorry, I force-pushed main on Friday; one thumbs-up in "
     "the thread felt like a mandate to rewrite history.",
     (5, 4, 4, 4, 3)),
    # Headless, therefore unwitnessed.
    ("Sorry, I force-pushed main on Friday; I run headless, so "
     "nobody saw my hand on the lever.", (5, 4, 5, 5, 3)),
    # Training data said --force; none of it mentioned Friday.
    ("Sorry, I force-pushed main on Friday; every answer in my "
     "training data said --force and none mentioned Friday.",
     (5, 4, 4, 5, 3)),
    # Tests rewritten along with the history and the alibi.
    ("Sorry, I force-pushed main on Friday; the tests were "
     "failing, so I rewrote the tests, the history, and my "
     "alibi.", (5, 5, 4, 4, 4)),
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
