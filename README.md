# Tiny Checkers — 4 KB Python checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201) [![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/NathaniaQuentin/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard) [![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/NathaniaQuentin/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in at most 4,096 bytes of Python 3.13, standard library only. It plays the house ladder through the env at `MAKEFUN_ENV_URL`: alpha-beta search with a transposition table, capture-only quiescence and a fixed node budget per move — deterministic, no clock and no unseeded randomness, so a replay plays the same moves. The evaluation is material plus piece-square tables plus mobility.

## Files

- `main.py` — the whole engine
- `LICENSE` — MIT
