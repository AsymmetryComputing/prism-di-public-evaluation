# Artifact policy

1. Every numerical claim in the paper maps to an evidence artifact listed in
   `evidence_id_manifest.csv`.
2. Timing and quality-gap comparisons are claim-bearing only where a
   reference solver completed on the same public objective, in the same
   declared lane (Section 5 of the paper).
3. Speedups compare rows within a single declared timing lane: cold
   whole-book, re-solve seeded from a prior accepted output, single-account,
   or parallel incumbent pool. No comparison crosses lanes.
4. The single-account result (Table 9 of the paper) is reported as a loss
   for Asymmetry PRISM and is never folded into the whole-book speedup
   claim.
5. Gurobi's two recorded tolerance configurations are both reported: the
   engine's own previously recorded production default
   (`BarConvTol`=$10^{-3}$), which fails the primary quality gate, and the
   tightest setting at which its solve time stops improving materially
   (`BarConvTol`=$10^{-5}$), which passes the primary gate but fails the
   strict tail gate on every recorded cell.
6. After-tax wealth results (`e5`, `e6`) are a held-out backtest, a workflow
   sanity check on deployable outputs, never a live-trading or
   mandate-suitability claim.
7. Hyperparameters governing the tax-aware objective are frozen on a
   2016-2017 training window, disjoint from every evaluation window
   reported in the paper.
8. Comparator rows (Gurobi, Clarabel, OSQP) are run one account at a time
   and then parallelized across ten single-threaded worker processes;
   Asymmetry PRISM rows are measured at its whole-book solver-call
   boundary in the same wall-clock lane. This harness asymmetry is
   disclosed as a threat to validity in the paper.
9. Asymmetry PRISM implementation details remain outside the public
   artifact. The public reproducibility standard is evidence-level:
   external checks on returned weights, quality gates, and after-tax
   wealth outcomes are reproducible from this repository; the engine is
   not.
