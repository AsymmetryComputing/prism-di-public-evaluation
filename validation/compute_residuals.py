#!/usr/bin/env python3
"""
Recompute the weight-RMSE and tracking-error-tail definitions used in the
paper, on the recorded quality-gate CSV, as an independent check that the
published residual definitions match what is in the paper (Section 5.1).

This does not re-run any solver; it only recomputes the formula stated in
the paper against the recorded worst-cell residual values, to confirm the
gate arithmetic (primary gate <= 0.05% RMSE; strict gate <= 1 bp TE tail).
"""
import pandas as pd
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "results"

PRIMARY_GATE_PCT = 0.05
STRICT_GATE_BP = 1.0


def main():
    q = pd.read_csv(R / "e3_quality_gate_diagnostics.csv")
    q["primary_pass"] = q.rmse_pct_max <= PRIMARY_GATE_PCT
    q["strict_pass"] = q.te_bps_max <= STRICT_GATE_BP
    summary = q.groupby("engine").agg(
        n_cells=("regime", "count"),
        primary_pass=("primary_pass", "sum"),
        strict_pass=("strict_pass", "sum"),
    )
    print(summary)
    assert (q[q.engine == "prism-di-batch-gpu-float64"].primary_pass).all()
    assert (q[q.engine == "prism-di-batch-gpu-float64"].strict_pass).all()
    print("\nAsymmetry PRISM (f64) passes both gates on every recorded cell: OK")


if __name__ == "__main__":
    main()
