# Tiny checkers engine (4 KB of Python)

Entry for the make.fun competition
[tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
("The strongest checkers engine in 4 KB of Python").

`main.py` is the whole engine: a bitboard move generator for 8x8 English
draughts (compulsory captures, multi-jumps, crowning ends the move), an
alpha-beta search with a transposition table, principal-variation search,
killer-move ordering and capture extension past the depth horizon, and an
evaluation of material (king 175), piece-square tables, and a trade bonus
for the side ahead. It searches to a fixed node budget per move (never a
clock), so a replayed trial plays the same moves. It talks to the contest
env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays the whole
trial, up to 24 games.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ZKCLJW/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ZKCLJW/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
