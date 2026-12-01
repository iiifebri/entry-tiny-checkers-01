# entry-tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/iiifebri/entry-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/iiifebri/entry-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8000 python3 -P -s main.py
```

How it works

- Bitboards: four 64-bit boards (black/white men and kings) with multi-jump captures.
- Negamax alpha-beta, iterative deepening depth 1 to 9, 46,000-node budget per move.
- Transposition table (value, flag, best move), TT-move-first ordering, killer moves.
- Capture-only quiescence to 14 plies; eval man 100, king 140, piece-square tables, trade scaling, anti-draw rule when ahead.
- Deterministic: seeded by MAKEFUN_TRIAL_SEED, no wall-clock cutoff or unseeded randomness, no model calls.

Practice: mean Elo about 1065 over 4 trials (range 978 to 1167); 24 of 24 games finished inside the 360s clock, no time losses.

License: MIT, see LICENSE. Original work written for this bounty.

---

<sub>Entered on [make.fun](https://make.fun/?ref=kj5qgzw3&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
