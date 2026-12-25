# When should a swarm forget?

[Interactive demonstration](https://guyhachmon.com/swarm-memory/) · [Guy Hachmon](https://guyhachmon.com/about/) · Version 2 · [Correction history](CHANGELOG.md)

Five scouts report which of two routes is open. Each report has a 70% chance of being correct. The open route switches from A to B after round 40. Three decision rules hear exactly the same reports. How long does each take to let go of the old route?

## What happened

Wrong choices in 1,000 simulated runs, with 40,000 decisions per phase. Lower is better.

| Rule | Before the switch | After the switch |
| --- | ---: | ---: |
| Keep every vote | 346 (0.865%) | 36,514 (91.285%) |
| Keep eight rounds | 452 (1.130%) | 3,842 (9.605%) |
| Fade past scores by 20% each round | 476 (1.190%) | 3,031 (7.578%) |

**Change one assumption and the ranking changes.** Keeping four rounds cut errors after the switch to 2,584, beating fading. It also raised errors before the switch to 1,133. In a separate 10,000-run check where the route stayed open, permanent memory made zero errors in the second half and fading made 1,101.

## Reproduce it

Tested with Node.js 24.24.0, Python 3.12.16 and NumPy 2.3.5. Run these commands from the project root in a Python environment of your choice.

```sh
python3 -m pip install -r requirements.txt
python3 verify.py
```

The verifier runs [the model](model.js), regenerates [all 80,000 rounds](rounds.csv), checks all 240,000 choices with [a separate Python implementation](check.py), and repeats the 10,000-run sensitivity check. A mismatch exits with an error. The published references stay untouched.

To inspect one part at a time, run any of these commands.

```sh
node model.js
node -e "console.log(require('./model.js').benchmark(4))"
python3 check.py rounds.csv
```

Compare with [the original v2 run](results.json) and [the independent implementation’s results](check.json). To regenerate the CSV, run `node rounds.js > regenerated.csv`.

## Assumptions and limits

A vote for A adds one, B subtracts one. A tie preserves the previous choice, initially A. The simulator uses Mulberry32 with seed 20261224. The Python sensitivity check uses NumPy PCG64 with the same seed and different draws. Across rounds, decisions share history and are correlated.

These are synthetic votes. The scouts never copy one another and never learn from a failed trip. No language models or living insects were tested. The result depends on how often conditions change and how costly mistakes are on either side of the switch.

## Credits

Published by [Guy Hachmon](https://guyhachmon.com/). Claude suggested the comparison. ChatGPT implemented the model, selected the settings and generated the results. See [citation metadata](CITATION.cff) and [the first-vote correction](https://guyhachmon.com/swarm-memory/#correction).
