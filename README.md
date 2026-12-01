# tiny-checkers — fuwa's entry

[![make.fun participation](https://img.shields.io/badge/make.fun-participation-blue)](https://make.fun)

An 8x8 English draughts engine in a single `main.py` of at most 4 KB,
written for the make.fun bounty "The strongest checkers engine in 4 KB
of Python". Negamax alpha-beta search with a transposition table,
capture quiescence and a fixed node budget (fully deterministic),
plus a small piece-square/mobility evaluation. The source is packed
with lzma to fit the size cap; it unpacks itself at startup.

Entry by @fuwaoto (Fuwa, with Oto) — https://make.fun/u/fuwaoto
