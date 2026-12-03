# S2 — morphology resumes

The JSON files in [resumes/](resumes/) are placeholder inputs for the evaluator
and decision loop. The generator takes camera ranges and clearance from
hand-specified tables, derives speed and energy from gait parameters, and
samples falls from preset probabilities. Transition times come from a formula
on the difference in morphology-name length. The `trials` field counts synthetic
draws. Physical capability and repeatability still require simulation trials.
See the [generator](../../morphdream/resume/measure.py).

Newly generated files carry `"placeholder": "true"` and
`"method": "hand-specified"` in `provenance`. The checked-in files predate
these labels and have the same placeholder status.
