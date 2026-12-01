# Build notes

entry/ is the intended snapshot. Local only: no push, submission or contact.
Engine authored in patch calls, without packing.

Fixed 16,000-node budget; visit 16,001 aborts to the last completed iteration.
Lone moves bypass search. Alpha-beta/PVS, aspiration, capture quiescence,
forced-move extensions, late-move reductions, TT, killers/history. Material,
centralization, advancement, back-rank guards and exchange evaluation.
No clock or randomness controls search.

## Re-run
From workspace root set K=kit/tiny-checkers-01-run-20261201-kit, T=0 (or 1/2),
S=/tmp/checkers-repeat-$T (fresh directory). Start server:

    MAKEFUN_ENV_DATA_DIR=$K/practice/trial-$T/input/env MAKEFUN_STATE_DIR=$S MAKEFUN_ENV_PORT=8080 taskset -c 0 node $K/program/env/server.mjs

After $S/ready appears, run in another terminal:

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 MAKEFUN_TRIAL_SEED=917 taskset -c 0 python3 entry/main.py

After completion SIGTERM the server, then score:

    MAKEFUN_OUTPUT_DIR=$S/export MAKEFUN_REFERENCE_DIR=$K/practice/trial-$T/reference MAKEFUN_SCORES_DIR=$S/scores node $K/program/scorer/score.mjs

Loopback permission enabled actual trials.
Fresh practice runs change house variations.

## In-window rebuild (v2)

Codex session start 2026-12-01T04:08:25.219Z.
main.py, README.md, LICENSE and .makefun/owner.json fully re-authored
via its own apply_patch calls; no copying or packing.
main.py: 3817 bytes. Fixed 16,000 visits; 16,001 aborts to last iteration.
One CPU: 77,199 visits/s, max 0.263 s (24 decisions). Referee matched
6,269 positions/27,662 moves, including loops; apply/undo passed.
Python 3.12 locally; 3.13 unavailable. Local env/scorer, seed 917:
Trial | Elo | W/D/L | clock seconds
0 | 1281 | 6/8/10 | 230.867
1 | 1300 | 5/12/7 | 302.655
2 | 1205 | 5/13/6 | 257.857
All 1,321 trial-0 decisions reproduced offline.
AST and MIT license match passed.
No time losses or move refusals in trials 0/1/2.
