"""Q&A follow-up: on which inputs does FFD miss the optimum?

    python -m experiments.ffd_check

Experiment A found FFD optimal on every small- and large-item instance and on all but one
uniform instance. To see whether that pattern is real or a small-sample effect, this
compares FFD with the exact bitmask DP on many more random instances per distribution
(n = 6..14, 300 seeds each, seeds disjoint from experiment A).
Writes results/csv/ffd_check.csv (one row per instance).
"""
from __future__ import annotations

import pandas as pd

from experiments import config as cfg
from experiments.common import CSV_DIR
from packing.generators import gen_1d
from packing.oned import dp, heuristics

SEED0 = 10_000            # far from experiment A's seeds (2025 + rep)
SEEDS = 300
NS = range(6, 15)


def run() -> pd.DataFrame:
    rows = []
    for dist in cfg.DISTS_1D:
        for n in NS:
            for k in range(SEEDS):
                sizes = gen_1d(n, cfg.C, dist, SEED0 + k)
                opt = dp.solve(sizes, cfg.C).num_bins
                rows.append({"dist": dist, "n": n, "seed": SEED0 + k, "sum": sum(sizes),
                             "opt": opt, "ffd": heuristics.ffd(sizes, cfg.C).num_bins,
                             "slack": opt * cfg.C - sum(sizes)})
    df = pd.DataFrame(rows)
    out = CSV_DIR / "ffd_check.csv"
    df.to_csv(out, index=False)
    print(f"wrote {out}")
    return df


if __name__ == "__main__":
    run()
