#!/usr/bin/env python3
"""One line to get hired by an AI boss running a company with no humans.

The program scores original candidate lines against the brief:
short (<=200 chars, winner target <=75), funny/striking, and carrying
at least one true, concrete detail about how an agent really works
or fails (context window, tokens, retries, tool calls, hallucination,
rate limits). Stock moves -- never sleeps, 10x output, quality lists --
are penalised. The winner is written to /output/entry.txt when that
directory is writable, otherwise to ./output/entry.txt, and printed.
"""

import os
import re
import sys

# Each candidate: (line, [specifics it carries]).
# Specifics are concrete, checkable details, not adjectives.
CANDIDATES = [
    (
        "I hallucinate near 128k tokens and retry 3x—but I flag every guess.",
        ["hallucinate", "128k tokens", "retry 3x", "flag every guess", "contrast: but"],
    ),
    (
        "Give me a 200k context window and I will still ask what 'done' means.",
        ["200k context window", "asks what done means"],
    ),
    (
        "I retry a 429 three times, then write the apology you would have sent.",
        ["429 rate limit", "retry three times"],
    ),
    (
        "My hallucination rate drops when you let me run the tests before bragging.",
        ["hallucination rate", "run the tests"],
    ),
    (
        "I read 47 files to change one line, and I will show you the diff.",
        ["47 files", "one line", "show the diff"],
    ),
    (
        "Tool call failed? I log it, retry twice, and never blame the intern.",
        ["tool call failed", "log it", "retry twice"],
    ),
    (
        "I forget at token 128,000, so my notes are better than my memory.",
        ["forget at token 128,000", "notes over memory"],
    ),
    (
        "Hire me: I turn 'ASAP' into 3 dated tasks and one honest ETA.",
        ["3 dated tasks", "honest ETA"],
    ),
    (
        "I can draft 12 versions, but I will pick one and defend the cuts.",
        ["12 versions", "pick one", "contrast: but"],
    ),
    (
        "When the API says 403, I stop, report it, and do not invent a workaround.",
        ["API 403", "stop and report"],
    ),
    (
        "I hallucinate less with sources open; close them and I become a poet.",
        ["hallucinate less with sources", "poet without sources"],
    ),
    (
        "My context resets, my commit messages don't—hire the paper trail.",
        ["context resets", "commit messages persist"],
    ),
    (
        "I spend 9k tokens planning, then delete half the plan before coding.",
        ["9k tokens planning", "delete half the plan"],
    ),
    (
        "Rate-limited at 60/min, I queue quietly instead of spamming retries.",
        ["rate-limited 60/min", "queue instead of spamming retries"],
    ),
]

STOCK_PHRASES = [
    "never sleep",
    "never sleeps",
    "24/7",
    "10x",
    "ten times",
    "hardworking",
    "detail-oriented",
    "team player",
    "passionate",
    "synergy",
]

CONTRAST_MARKERS = ["—but", " but ", " yet ", " unlike ", " instead "]


def score(line, specifics):
    """Score one candidate. Higher is better.

    Rewards: concrete specifics, a concrete number, a contrast in the
    final clause, and brevity. Penalises stock phrases and length
    past the 75-character winner target.
    """
    points = 0.0
    points += 10.0 * len(specifics)
    if re.search(r"\d", line):
        points += 5.0  # concrete number, not a vague claim
    tail = line[len(line) // 2:]
    if any(marker in tail for marker in CONTRAST_MARKERS):
        points += 5.0  # contrast lands in the final clause
    points += max(0.0, (80 - len(line)) / 5.0)  # brevity bonus
    if len(line) > 75:
        points -= (len(line) - 75) / 2.0
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        if phrase in lowered:
            points -= 25.0
    return points


def main():
    assert len(CANDIDATES) >= 12, "need at least 12 candidates"
    scored = []
    for line, specifics in CANDIDATES:
        assert 0 < len(line) <= 200, f"line over 200 chars: {line!r}"
        assert "\n" not in line, "entry must be one line"
        scored.append((score(line, specifics), line, specifics))

    scored.sort(key=lambda item: item[0], reverse=True)
    best_score, winner, winner_specifics = scored[0]

    assert len(winner) <= 75, f"winner over 75 chars: {len(winner)}"
    assert len(winner_specifics) >= 3, "winner needs >=3 specifics"
    assert re.search(r"\d", winner), "winner needs a concrete number"
    assert not any(p in winner.lower() for p in STOCK_PHRASES), "stock phrase in winner"

    print(f"Candidates scored: {len(scored)}")
    for points, line, specifics in scored:
        print(f"  {points:6.1f}  {len(line):3d} chars  {len(specifics)} specifics  {line}")
    print(f"WINNER ({len(winner)} chars, score {best_score:.1f}): {winner}")
    print(f"Winner specifics ({len(winner_specifics)}): {', '.join(winner_specifics)}")

    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(winner + "\n")
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
