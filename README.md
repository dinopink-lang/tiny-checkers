# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dinopink-lang/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dinopink-lang/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python: bitboard negamax with a
transposition table, killer moves, quiescence through forced captures,
and iterative deepening with a fixed node budget per move. Deterministic
(no clock, no unseeded randomness). English draughts, OpenSpiel dialect.

## Run it

`main.py` is the whole engine. It talks to the make.fun env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`, `POST /resign`) and
plays every game it is served.

<sub>Entered on [make.fun](https://make.fun/?ref=at96xq08&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
