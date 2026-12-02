# S0 integration check

The original Mac and A100 checks exercised the CPU test suite. The procedural
renderer produced depth and segmentation arrays, and the synthetic evaluator
benchmark exercised ranking code. Both fixtures check software wiring.

The [A100 MuJoCo Warp benchmark](../../S0.2/mujoco_warp.json) separately
recorded 42,640 frames/s for 512 worlds at 128×128 with depth and segmentation.
That timing covers the renderer throughput criterion only. The full G1 gate
also requires locomotion and fall-rate evidence for the current robot.
