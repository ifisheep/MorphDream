# S4.6 — evaluator ranking smoke test

The [benchmark script](../../scripts/benchmark_evaluator.py) varies one target
coordinate, reuses the same two candidate viewpoints, and labels the first
candidate as correct in every case. The counts and top-ranked agreement in
[evaluator_benchmark.json](evaluator_benchmark.json) describe only this
synthetic fixture. G2 validation still requires rankings derived from
independent ground-truth visibility measurements and passing leakage checks.
