"""Q&A follow-up: does 3D Naive itself obey the loading rules?

    python -m experiments.naive_rules          # default-mode instances (also run by exp_c)

Experiment C compares EP *with* the support and heavy-below rules against 3D Naive, which
is run without rules. To make that comparison fair, this counts how many items in the
Naive packings break each rule, on the same instances as experiment C. Naive is
deterministic and takes well under a millisecond per instance, so nothing is timed.
Writes results/csv/exp_c_naive_rules_<mode>.csv.
"""
from __future__ import annotations

import pandas as pd

from experiments import config as cfg
from experiments.common import CSV_DIR, parse_mode
from packing.generators import gen_3d
from packing.threed import naive
from packing.threed.constraints import support_violations, weight_violations


def count_violations(items, box, support_ratio: float) -> dict:
    """Pack with 3D Naive and count items breaking each loading rule."""
    res = naive.pack(items, box)
    return {"items": len(items), "bins": res.num_bins,
            "support_violations": len(support_violations(res.placements, support_ratio)),
            "weight_violations": len(weight_violations(items, res.placements))}


def run(mode: str) -> pd.DataFrame:
    reps = cfg.MODES[mode]["reps"]
    rows = []
    for dist in cfg.C3_DISTS:
        for n in cfg.C3_N[mode]:
            for rep in range(reps):
                seed = cfg.BASE_SEED + rep
                items = gen_3d(n, dist, seed, cfg.C3_DIM_RANGE, cfg.C3_WEIGHT_RANGE)
                rows.append({"dist": dist, "n": n, "seed": seed, "rep": rep,
                             **count_violations(items, cfg.C3_CONTAINER, cfg.C3_SUPPORT_RATIO)})
    df = pd.DataFrame(rows)
    out = CSV_DIR / f"exp_c_naive_rules_{mode}.csv"
    df.to_csv(out, index=False)
    print(f"wrote {out}")
    return df


def main() -> None:
    run(parse_mode(__doc__))


if __name__ == "__main__":
    main()
