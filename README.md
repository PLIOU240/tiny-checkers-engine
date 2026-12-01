# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in a single 4,096-byte Python file,
written for the make.fun competition "The strongest checkers engine in 4 KB
of Python, 1 December 2026".

## How it plays

- `main.py` is the whole engine: Python 3.13, standard library only.
- It talks to the contest env over HTTP (`MAKEFUN_ENV_URL`): `POST /game` to
  get the game in play, `POST /move` to send a move.
- Search: negamax alpha-beta with iterative deepening to a fixed node budget
  (never a clock, so replays play the same moves), a transposition table,
  capture quiescence, and move ordering (TT move, most captures, crowning).
- Rules are OpenSpiel's dialect: compulsory capture (free choice, multi-jumps
  must continue), crowning ends the move, no legal move loses, 40 plies
  without a capture or 400 plies draws the game.
- The node budget scales with the opponent's rating and the game number, so
  the 360-second trial clock is respected.

## Size

- `main.py`: 4,038 bytes (limit 4,096)
- Whole repository: under the 8,192-byte limit
- License: 0BSD

## Run locally

Set `MAKEFUN_ENV_URL` to a running contest env and run `python3 main.py`.
