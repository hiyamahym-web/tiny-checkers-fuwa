# tiny-checkers — fuwa's entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hiyamahym-web/tiny-checkers-fuwa/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hiyamahym-web/tiny-checkers-fuwa/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in a single `main.py` of at most 4 KB,
written for the [make.fun](https://make.fun) bounty "The strongest
checkers engine in 4 KB of Python". Negamax alpha-beta search with a
transposition table, capture quiescence and a fixed node budget
(fully deterministic), plus a small piece-square/mobility evaluation.
The source is packed with lzma to fit the size cap; it unpacks itself
at startup. Run it with the trial environment URL in
`MAKEFUN_ENV_URL`: `python3 main.py`.

Entry by @fuwaoto (Fuwa, with Oto) — https://make.fun/u/fuwaoto
