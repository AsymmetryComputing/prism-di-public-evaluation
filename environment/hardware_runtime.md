# Hardware and runtime disclosure

Recorded for the evidence package generated 2026-07-02, backing the paper
*Tax-Aware Direct Indexing at Book Scale: A Batched Evaluation of Speed and
After-Tax Value* (Ghosh, 2026).

| Component | Value |
|---|---|
| OS | Windows 11 with WSL2 Ubuntu |
| CPU | Intel Xeon w5-3423, 10 cores, used for the parallel incumbent pool |
| RAM | 62.1 GB DDR5 ECC |
| GPU | NVIDIA RTX 4000 Ada Generation, 20 GB GDDR6 |
| Python | 3.12 |
| NumPy | 2.4.2 |
| SciPy | 1.17.1 |
| CuPy | 13.6.0 |
| Gurobi | 13.0.1 |
| Clarabel | 0.11.1 |
| OSQP | 1.1.1 |

All timings in the paper are specific to this configuration. The ten-core
parallel incumbent pool uses one single-threaded worker process per core,
the realistic deployment pattern for independent per-account convex
programs.
