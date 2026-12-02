# S5–S6 — decision loop and baseline scaffolds

The [CPU loop](../../morphdream/decision/loop.py) ranks candidates from a
deterministic heuristic, times proposal and body calls, and appends step
records to JSONL. After a morphology change it can score another candidate
and discard the score. The loop sets success using the evaluator score or
when the candidate list is empty. Confirming target discovery requires an
independent observation.

The fixed-morphology, upgrade-rule and ideal-morphology
[policies](../../morphdream/baselines/policies.py) produce candidates. The
ideal policy selects a morphology using placeholder speed and fall rate.
Running the policies in the evaluation loop and comparing their search
performance remain pending.
