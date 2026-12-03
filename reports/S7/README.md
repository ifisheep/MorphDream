# S7 — experiment and analysis scaffolds

The E1–E5 configurations call the same [experiment runner](../../morphdream/eval/experiments.py).
Each episode uses a fixed target snapshot, hand-specified morphology resumes
and score-based success. The checked-in [E1 smoke logs](../experiments/e1_smoke/)
exercise configuration loading and episode logging. Their success flags and
timings describe the synthetic CPU run only.

The G3 comparison still requires observed target discoveries and a run of the
fixed-morphology baseline with continuous posture and gaze control on the
same scenes and seeds.
