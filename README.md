# Tiny Checkers Engine

A from-scratch checkers engine in Python 3.13 for make.fun bounty tiny-checkers-01-run-20261201 (https://make.fun/bounty/tiny-checkers-01-run-20261201). It plays over HTTP (POST /game, POST /move) and exits when the status is "done".

How it works

- Bitboards: four 64-bit boards (black/white men and kings) with multi-jump captures.
- Negamax alpha-beta, iterative deepening depth 1 to 9, 46,000-node budget per move.
- Transposition table (value, flag, best move), TT-move-first ordering, killer moves.
- Capture-only quiescence to 14 plies; eval man 100, king 140, piece-square tables, trade scaling, anti-draw rule when ahead.
- Deterministic: seeded by MAKEFUN_TRIAL_SEED, no wall-clock cutoff or unseeded randomness, no model calls.

Practice: mean Elo about 1065 over 4 trials (range 978 to 1167); 24 of 24 games finished inside the 360s clock, no time losses.

License: MIT, see LICENSE. Original work written for this bounty.
