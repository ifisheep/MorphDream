# MorphDream status

## Stage status

`scaffold` marks a stage whose main output is a placeholder or smoke fixture.
`implemented` marks working components with stage validation still pending.
`validated-against-gate` requires a recorded pass covering the full applicable gate.

| Stage | state | Evidence |
| --- | --- | --- |
| S0 | implemented | The [A100 MuJoCo Warp benchmark](S0.2/mujoco_warp.json) measures depth and segmentation throughput. The [vision-language model check](S0.3/vlm_benchmark.json) exercises the output schema offline. |
| S1 | implemented | The [superset robot design study](design/README.md) evaluates static poses. G1 v2 still needs gait and transition trials. |
| S2 | scaffold | The [résumé generator](../morphdream/resume/measure.py) fills capability fields from hand-specified tables. Physical measurements are pending. |
| S3 | implemented | The [memory boundary tests](../tests/leakage/test_memory_boundary.py) check that only verified real-render observations update the voxel map. Known gap: `SceneMemory.add_object` is public, and the [decision loop](../morphdream/decision/loop.py) and the [experiment runner](../morphdream/eval/experiments.py) use it to write the target's true position before any observation. The shared G2 ranking gate is pending. |
| S4 | implemented | The [evaluator](../morphdream/imagination/evaluator.py) ranks candidates. Known gap: morphology-level candidates carry no viewpoint, so [tier-0 ray casting](../morphdream/imagination/tier0_raycast.py) casts their rays from the identity pose and gives every morphology the same visibility score. The [smoke benchmark](S4.6/README.md) uses a fixed answer index, leaving G2 visibility agreement unverified. |
| S5 | scaffold | The [decision loop](../morphdream/decision/loop.py) reuses one snapshot and generates success from the evaluator score. |
| S6 | scaffold | The [baseline policies](../morphdream/baselines/policies.py) produce candidate actions. A comparison against the fixed-morphology continuous-posture baseline is pending. |
| S7 | scaffold | The [E1 smoke run](experiments/e1_smoke/README.md) exercises logging with synthetic outcomes. G3 requires observed outcomes and a strong-baseline comparison. |
| S8 | scaffold | The [summary helper](../morphdream/viz/summary.py) aggregates log records. Paper figures and the G4 abstract registration remain pending. |

## G1 v2 and design study

Static pose results are available. Candidate selection awaits review.

- Frozen configuration is `configs/g1v2.yaml`.
- Pre-tuning checks are in `tests/test_g1_integrity.py`.
- The required model is one four-spine, three-pair, three-DOF-per-leg
  superset robot with an unactuated free base.
- Neck lock fields were removed. The neck remains available for gaze control.
- Previous camera-height targets are withdrawn. The dimensional report
  is retained for geometry comparisons.
- The [candidate comparison](design/candidate_comparison.md) covers static
  design trade-offs. Gait and transition tuning are pending.
- G1 v2 now uses a two-body-length minimum net displacement only to reject
  stationary runs. Measuring speed for the résumés remains pending.
- The locomotion backend is planned as mjlab velocity tracking. Proposed
  transition tolerances remain unfrozen until review.
- The [archived G1 run](G1/README.md) used the deprecated v1 actuated base.
  G1 v2 requires a new run with the unactuated free base.
