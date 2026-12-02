# E1 development smoke run

The [step log](seed-0/episodes.jsonl) and [episode summary](seed-0/summary.json)
are fixtures for checking the runner and its output format. Every episode uses
the same target snapshot.

At each scored step, success is sampled from a probability derived from the
evaluator's lower-bound gain score. A score above the runner's threshold sets
success directly. The resulting flags and success rate provide no evidence of
target detection or E1 search performance. See the
[episode runner](../../../morphdream/decision/loop.py) for the scoring rule.
