#!/usr/bin/env python3
"""
Reproduce the paper's headline speedup and quality-gate ranges directly
from the sanitized result CSVs in results/. Run from this file's directory.

This script performs no optimization; it only recomputes ratios and
min/max envelopes from already-recorded timings and residuals, so every
number it prints should match the paper's tables and claim-to-evidence
ledger exactly.
"""
import pandas as pd
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "results"


def wholebook_speedup():
    s = pd.read_csv(R / "e1_wholebook_timing_grid.csv")
    rows = []
    for (regime, m), g in s.groupby(["regime", "n_accounts"]):
        p32 = g[g.engine == "prism-di-batch-gpu-float32"]
        gur = g[g.engine == "gurobi-tuned-bar1e-5"]
        cla = g[g.engine == "clarabel-1e-6"]
        if len(p32) and len(gur) and len(cla):
            p_t = p32.e2e_wall_ms.values[0]
            best = min(gur.parallel_book_wall_ms.values[0], cla.parallel_book_wall_ms.values[0])
            rows.append(best / p_t)
    print(f"whole-book cold-lane speedup (best completing incumbent): "
          f"{min(rows):.1f}x to {max(rows):.1f}x over {len(rows)} cells")


def quality_gates():
    q = pd.read_csv(R / "e3_quality_gate_diagnostics.csv")
    for eng in q.engine.unique():
        sub = q[q.engine == eng]
        n = len(sub)
        primary = (sub.rmse_pct_max <= 0.05).sum()
        strict = (sub.te_bps_max <= 1.0).sum()
        print(f"{eng:<32} n={n} primary_gate={primary}/{n} strict_gate={strict}/{n} "
              f"rmse_max=[{sub.rmse_pct_max.min():.5f},{sub.rmse_pct_max.max():.5f}] "
              f"te_max=[{sub.te_bps_max.min():.3f},{sub.te_bps_max.max():.3f}]")


def value_envelope():
    v = pd.read_csv(R / "e5_heldout_aftertax_wealth.csv")
    rows = []
    ctrl_rows = []
    for (sy, prof), g in v.groupby(["start_year", "profile"]):
        bh = g[g.strategy == "buy_and_hold"]
        dp = g[g.strategy == "di_prism"]
        ct = g[g.strategy == "di_control_notax"]
        if len(bh) and len(dp):
            rows.append(dp.terminal_after_tax_wealth.values[0] - bh.terminal_after_tax_wealth.values[0])
        if len(dp) and len(ct):
            ctrl_rows.append(dp.terminal_after_tax_wealth.values[0] - ct.terminal_after_tax_wealth.values[0])
    print(f"edge vs buy-and-hold: ${min(rows)/1000:.1f}k to ${max(rows)/1000:.1f}k "
          f"over {len(rows)} cells, {sum(r > 0 for r in rows)}/{len(rows)} positive")
    print(f"edge vs tax-blind control: ${min(ctrl_rows)/1000:.1f}k to ${max(ctrl_rows)/1000:.1f}k "
          f"over {len(ctrl_rows)} cells, {sum(r > 0 for r in ctrl_rows)}/{len(ctrl_rows)} positive")


if __name__ == "__main__":
    wholebook_speedup()
    print()
    quality_gates()
    print()
    value_envelope()
