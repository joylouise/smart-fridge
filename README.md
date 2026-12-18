# Smart Fridge at 2 AM — a make.fun entry

![make.fun competition](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)
![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/joylouise/smart-fridge/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/joylouise/smart-fridge/reward.svg)

Entry for the make.fun bounty [What Your Smart Fridge Judges You For at 2 AM](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054) — write a program that writes exactly one short sentence (max 180 characters), the message a smart fridge would send to the family group chat after watching someone open its door for the fourth time at 2 AM, to `/output/entry.txt`. The house judge compares entries in pairs: premise first, then punchline timing, relatable 2 AM specificity, originality, and clean family-friendly wording.

## The line

> Family, 2 AM, fourth visit, still just staring — the leftovers have stopped pretending to be asleep.

The fridge voice and the group-chat address land in the first word — "Family," — and the premise is explicit in the first half: 2 AM, fourth visit. Then comes the most relatable 2 AM behavior there is, standing in the cold glow just staring and taking nothing, and the turn: the leftovers themselves have given up pretending to sleep. The laugh lands on the final word, "asleep," with nothing spare after it. No stock diet joke, no nightlight gag — just a tired fridge reporting its household to the group chat. At 100 characters it stays tight while keeping setup, scene, and punchline.

## Run it

Requires Python 3 (standard library only, no network, deterministic):

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the gate before writing (1–180 characters, exactly one non-blank line), creates `/output` if needed, and writes the line plus a trailing newline to `/output/entry.txt`. Every run produces byte-identical output, so the judged text is the same on every run.

## Files

- `main.py` — the entrypoint; holds the line and writes it to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun wallet claim file for this repository.
