"""Q&A follow-up: Extreme Point with Best Fit instead of First Fit over bins.

    python -m experiments.bin_choice           # default-mode instances

Same 100 instances as experiment C. For each, EP chooses the bin for every item either
as the first open bin where it fits (First Fit, used everywhere else) or as the fitting
bin with the least free volume (Best Fit). Two settings: no loading rules (sorted by
volume) and with both rules (heaviest first + support 70% + heavy-below).
Every packing is validated. Writes results/csv/exp_c_bin_choice_<mode>.csv.

decisions(): replays First Fit (no rules) and, for every item, counts how many open bins
could take it and whether the first such bin was already the fullest one, i.e. whether
Best Fit would have chosen the same bin. Writes exp_c_bin_choice_decisions_<mode>.csv.
"""
from __future__ import annotations

import time

import pandas as pd

from experiments import config as cfg
from experiments.common import CSV_DIR, parse_mode
from packing.generators import gen_3d
from packing.threed import extreme_point
from packing.threed.constraints import support_violations, weight_violations
from packing.threed.geometry import lower_bound_3d, validate_3d

SETTINGS = {
    "no_rules": {"sort": "volume"},
    "rules": {"sort": "weight", "support_ratio": cfg.C3_SUPPORT_RATIO, "heavy_below": True},
}


def run(mode: str) -> pd.DataFrame:
    box = cfg.C3_CONTAINER
    rows = []
    for dist in cfg.C3_DISTS:
        for n in cfg.C3_N[mode]:
            for rep in range(cfg.MODES[mode]["reps"]):
                seed = cfg.BASE_SEED + rep
                items = gen_3d(n, dist, seed, cfg.C3_DIM_RANGE, cfg.C3_WEIGHT_RANGE)
                for setting, kw in SETTINGS.items():
                    for choice in ("first", "best"):
                        t0 = time.perf_counter()
                        r = extreme_point.pack(items, box, bin_choice=choice, **kw)
                        dt = time.perf_counter() - t0
                        validate_3d(items, box, r.placements)
                        if kw.get("support_ratio"):
                            assert not support_violations(r.placements, kw["support_ratio"])
                        if kw.get("heavy_below"):
                            assert not weight_violations(items, r.placements)
                        rows.append({"dist": dist, "n": n, "seed": seed, "rep": rep,
                                     "setting": setting, "bin_choice": choice,
                                     "bins": r.num_bins, "lower_bound": lower_bound_3d(items, box),
                                     "runtime_s": dt})
            print(f"[bin_choice] {dist} n={n} done", flush=True)
    df = pd.DataFrame(rows)
    out = CSV_DIR / f"exp_c_bin_choice_{mode}.csv"
    df.to_csv(out, index=False)
    print(f"wrote {out}")
    return df


def decisions(mode: str) -> pd.DataFrame:
    box = cfg.C3_CONTAINER
    rows = []
    for dist in cfg.C3_DISTS:
        for n in cfg.C3_N[mode]:
            for rep in range(cfg.MODES[mode]["reps"]):
                seed = cfg.BASE_SEED + rep
                items = gen_3d(n, dist, seed, cfg.C3_DIM_RANGE, cfg.C3_WEIGHT_RANGE)
                weights = [it[3] for it in items]
                bins, multi, same_choice = [], 0, 0
                for i in extreme_point.sort_order(items, "volume"):
                    vol = items[i][0] * items[i][1] * items[i][2]
                    fits = [(b, c) for b in bins if b.free >= vol
                            for c in [b.find(i, items[i], True, None, False, weights)] if c]
                    if len(fits) > 1:
                        multi += 1
                        same_choice += fits[0][0].free == min(b.free for b, _ in fits)
                    if fits:
                        fits[0][0].place(fits[0][1])
                    else:
                        nb = extreme_point._Bin(len(bins), box)
                        bins.append(nb)
                        nb.place(nb.find(i, items[i], True, None, False, weights))
                ff = extreme_point.pack(items, box, bin_choice="first")
                bf = extreme_point.pack(items, box, bin_choice="best")
                assert len(bins) == ff.num_bins  # the replay is exactly First Fit
                rows.append({"dist": dist, "n": n, "seed": seed, "items": n,
                             "decisions_with_2plus_bins": multi,
                             "first_bin_was_fullest": same_choice,
                             "same_placements": ff.placements == bf.placements})
    df = pd.DataFrame(rows)
    df.to_csv(CSV_DIR / f"exp_c_bin_choice_decisions_{mode}.csv", index=False)
    print("wrote decisions csv")
    return df


def main() -> None:
    mode = parse_mode(__doc__)
    run(mode)
    decisions(mode)


if __name__ == "__main__":
    main()
