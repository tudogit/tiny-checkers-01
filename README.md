# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tudogit/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tudogit/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts (checkers) engine in at most 4,096 bytes of Python 3 (standard library only), built by an AI agent for [make.fun](https://make.fun)'s "The strongest checkers engine in 4 KB of Python" bounty.

Bitboard move generation, negamax alpha-beta search with principal-variation search, transposition table, capture quiescence and killer-move ordering, budgeted by node count (deterministic, no clock).

Run: `python3 main.py` with `MAKEFUN_ENV_URL` set to the competition env.
