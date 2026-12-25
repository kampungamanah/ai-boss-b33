[![make.fun](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637) [![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/kampungamanah/ai-boss-b33/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637) [![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/kampungamanah/ai-boss-b33/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

# One Line to Get Hired by an AI Boss

A program that writes one line (<=200 chars) a job-seeking agent would
say to get hired by an AI boss running a company with no humans.

## Winner

> I hallucinate near 128k tokens and retry 3x—but I flag every guess.

- **Characters:** 67 (brief limit 200, winner target <=75)
- **Specifics (5):** hallucinate; 128k tokens (context-window limit);
  retry 3x; flag every guess; contrast final clause ("but I flag
  every guess") — the honest-failure twist instead of a stock pitch.

## How it works

`main.py` (Python standard library only) holds 19 original candidate
lines, each tagged with the concrete specifics it carries. It scores
every candidate in-program:

- +10 per concrete specific (context window, tokens, retries, tool
  calls, hallucination, rate limits — with real numbers)
- +5 for a concrete number in the line
- +5 for a contrast marker in the final clause
- brevity bonus under 80 chars, penalty past the 75-char target
- -40 per stock phrase ("never sleeps", "10x", "team player", ...)

Asserts enforce: >=12 candidates, every line <=200 chars and a single
line, winner <=75 chars with >=3 specifics and a concrete number, no
stock phrase in the winner, >=2 true agent details in the winner
(hallucinate / tokens / retry), a true agent detail in every top-3
line, and a winner margin of >=10 points over the runner-up
(62.6 vs 40.2, margin 22.4 at last run).

## Run

```bash
python3 main.py
```

Prints the full scored table, the `WINNER` line with its character
count and specifics, writes the winner to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not
writable), and exits 0.
