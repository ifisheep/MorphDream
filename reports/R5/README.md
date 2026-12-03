# R5 — placeholder results

The [stage table](../STATUS.md) records working implementations for S0, S1,
S3 and S4, and scaffolds for S2 and S5–S8. Each row links to the code or
artifact behind the classification. Full-stage gate validation remains open.

## Changes

- The [S2 report](../S2/README.md) identifies both new and archived morphology
  résumés as placeholders. Newly generated files carry `"placeholder": "true"`
  and `"method": "hand-specified"` in their provenance.
- The [S4.6 benchmark](../S4.6/README.md) uses a fixed answer index. The
  [S5–S6](../S5-S6/README.md), [S7](../S7/README.md) and
  [E1 smoke](../experiments/e1_smoke/README.md) reports explain how the
  evaluator score supplies synthetic success labels.
- The [S0 integration report](../integration/S0/README.md) limits the A100
  throughput result to the renderer. The [G1 v1 model](../../morphdream/g1/model.py)
  is marked deprecated because it actuates the base.

## Verification

On the Mac CPU with Python 3.12.16 and MuJoCo 3.13.0,
`make check PYTHON=.g1v2-venv/bin/python` passed. Ruff passed. Pytest
reported 55 passed, 0 failed, 1 skipped and 2 GPU tests deselected. The
skipped test requires a G1 v2 runner report.

The [regression test](../../tests/test_resume.py) checks both provenance
strings in saved JSON. Across all five default morphologies, the generated
résumés matched their pre-R5 output after excluding those two keys.

## Open questions

Physics trials are still needed to populate measured résumés. G2 ranking
agreement needs independent visibility labels, and E1 needs observed target
discoveries for comparison with the fixed-morphology baseline.

## Follow-up: known gaps in the stage table

Review added three facts that the first version left out:

- S3: `SceneMemory.add_object` is public. The decision loop and the experiment
  runner use it to write the target's true position before any observation.
- S4: morphology-level candidates carry no viewpoint. Tier-0 ray casting then
  starts from the identity pose, so every morphology gets the same visibility
  score.
- S2: transition times in the résumés come from a formula on the difference
  in morphology-name length.

These are documentation changes only. The fixes are planned in research plan
v2 (tasks B1, B2 and B4).
