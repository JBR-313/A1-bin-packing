"""Build results/summary.md from the experiment CSVs.

Slides and READMEs must take their numbers from this file only.

    python -m experiments.summary            # newest available mode per experiment
    python -m experiments.summary --mode quick
"""
from __future__ import annotations

import argparse
import json
from datetime import date

import numpy as np
import pandas as pd

from experiments import config as cfg
from experiments.common import CSV_DIR, ROOT
from packing.viz.plots import ROTATION, SUPPORT_SENSITIVITY, constraint_cost, extra_bins


def _load(exp: str, mode: str | None) -> tuple[pd.DataFrame | None, str]:
    for m in ([mode] if mode else ["full", "default", "quick"]):
        p = CSV_DIR / f"exp_{exp}_{m}.csv"
        if p.exists():
            return pd.read_csv(p), m
    return None, ""


def _cell(v) -> str:
    if pd.isna(v):
        return ""
    if isinstance(v, float):  # plain decimals, never 4e-05
        return np.format_float_positional(v, trim="-")
    return str(v)


def table(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join(_cell(v) for v in r) + " |")
    return "\n".join(lines)


def gives_up_table(df: pd.DataFrame) -> pd.DataFrame:
    """Experiment A: per (algorithm, dist), how far each method got (timeout rule applied)."""
    rows = []
    for (alg, dist), g in df.groupby(["algorithm", "dist"], sort=False):
        # timeout rule: an n counts as finished only if NO rep timed out
        per_n = g.groupby("n").status.agg(set)
        all_ok = [n for n, s in per_n.items() if s == {"ok"}]
        answered = [n for n, s in per_n.items() if "timeout" not in s]
        gave_up = [n for n, s in per_n.items() if "timeout" in s]
        last = max(answered) if answered else None
        rows.append({
            "algorithm": alg, "dist": dist,
            "largest n, all reps proven optimal": max(all_ok) if alg != "ffd" and all_ok else "-",
            "largest n, all reps answered": last if last is not None else "-",
            "gave up at n": min(gave_up) if gave_up else "-",
            "largest n tried": int(g.n.max()),
            "median runtime at largest answered n (s)":
                round(g[g.n == last].runtime_s.median(), 4) if last is not None else "-",
        })
    return pd.DataFrame(rows)


def exact_agreement(df: pd.DataFrame) -> dict:
    """Experiment A: instances proven optimal by 2+ exact methods, and disagreements."""
    ex = df[df.algorithm.isin(["exhaustive", "dp", "mip"]) & (df.status == "ok")]
    per = ex.groupby(["dist", "n", "seed"]).agg(methods=("algorithm", "nunique"),
                                                 distinct=("num_bins", "nunique"))
    multi = per[per.methods >= 2]
    ns = multi.index.get_level_values("n")
    return {"instances": len(multi), "disagreements": int((multi.distinct > 1).sum()),
            "n_min": int(ns.min()), "n_max": int(ns.max())}


def ffd_ratio_table(df: pd.DataFrame) -> pd.DataFrame:
    """Experiment A: FFD bins / OPT on instances where OPT is known."""
    f = df[(df.algorithm == "ffd") & df.opt.notna()].copy()
    f["ratio"] = f.num_bins / f.opt
    r = f.groupby("dist").agg(instances=("ratio", "size"),
                              optimal_share=("ratio", lambda s: f"{(s == 1).mean():.1%}"),
                              median=("ratio", "median"), max=("ratio", "max")).reset_index()
    r[["median", "max"]] = r[["median", "max"]].round(3)
    return r


def section_a(df: pd.DataFrame, mode: str) -> list[str]:
    out = [f"## Experiment A — exact vs greedy (`{mode}` mode)", ""]
    out += ["### Where each method gives up", "",
            "An n counts as finished only if every rep finished within the time limit "
            "(one timeout → that n is `gave up`, larger n are not run). "
            "`-` under *gave up* means it never timed out up to *largest n tried*; "
            "DP is capped at n = 24 by memory (2^24 states), not by time.", "",
            table(gives_up_table(df)), ""]
    a = exact_agreement(df)
    out += ["### Do the exact methods agree?", "",
            f"Instances solved to proven optimality by 2+ exact methods: **{a['instances']}**, "
            f"disagreements: **{a['disagreements']}** "
            f"(n range {a['n_min']}–{a['n_max']}).", ""]
    out += ["### FFD / OPT (instances where OPT is known)", "", table(ffd_ratio_table(df)), ""]
    return out


def b_table(df: pd.DataFrame) -> pd.DataFrame:
    """Experiment B: median bins / lower bound and runtime per (dist, algorithm, n)."""
    d = df.copy()
    d["bins/L"] = d.num_bins / d.lower_bound
    g = d.groupby(["dist", "algorithm", "n"], sort=False).agg(
        status=("status", lambda s: ",".join(sorted(set(s)))),
        bins_over_L=("bins/L", "median"), runtime_s=("runtime_s", "median")).reset_index()
    g["bins_over_L"] = g.bins_over_L.round(4)
    g["runtime_s"] = g.runtime_s.round(6)
    return g


def section_b(df: pd.DataFrame, mode: str) -> list[str]:
    out = [f"## Experiment B — heuristics at scale (`{mode}` mode)", ""]
    out += ["Median over reps. `bins/L` = bins used / lower bound ceil(sum/C).", "",
            table(b_table(df)), ""]
    return out


def c_table(df: pd.DataFrame) -> pd.DataFrame:
    """Experiment C: median bins, bins / L, fill rate, runtime per (dist, algorithm, n)."""
    c = df[df.experiment == "C"].copy()
    c["bins_over_L"] = c.num_bins / c.lower_bound
    g = c.groupby(["dist", "algorithm", "n"], sort=False).agg(
        status=("status", lambda s: ",".join(sorted(set(s)))),
        bins=("num_bins", "median"), L=("lower_bound", "median"),
        bins_over_L=("bins_over_L", "median"), fill_rate=("fill_rate", "median"),
        runtime_s=("runtime_s", "median")).reset_index()
    for col, k in [("bins_over_L", 3), ("fill_rate", 3), ("runtime_s", 6)]:
        g[col] = g[col].round(k)
    return g


def box_table(df: pd.DataFrame) -> pd.DataFrame | None:
    """Experiment C-box: void ratio, share within the 50% rule, splits, runtime, tries."""
    b = df[(df.experiment == "C-box") & df.algorithm.isin(["box_recommend", "box_naive"])].copy()
    if not len(b):
        return None
    b["void"] = 1 - b.fill_rate
    r = b.groupby("algorithm", sort=False).agg(
        orders=("rep", "nunique"),
        void_median=("void", "median"), void_mean=("void", "mean"),
        share_void_le_50=("void", lambda s: f"{(s <= cfg.VOID_LIMIT).mean():.1%}"),
        share_split=("num_bins", lambda s: f"{(s > 1).mean():.1%}"),
        runtime_ms_median=("runtime_s", lambda s: s.median() * 1000)).reset_index()
    tries = b.extra_json.map(lambda e: json.loads(e)["tries"])
    r["tries_mean"] = r.algorithm.map(tries.groupby(b.algorithm).mean())
    for col in ("void_median", "void_mean"):
        r[col] = r[col].round(3)
    r["runtime_ms_median"] = r.runtime_ms_median.round(3)
    r["tries_mean"] = r.tries_mean.round(2)
    return r


MULTI = ["box_recommend", "box_recommend_volume", "box_recommend_height", "box_recommend_area"]


def multistart_table(df: pd.DataFrame) -> pd.DataFrame | None:
    """Multi-start (all sort rules) vs the recommendation with ONE sort rule, same orders."""
    b = df[(df.experiment == "C-box") & df.algorithm.isin(MULTI)].copy()
    if b.algorithm.nunique() < 2:
        return None
    b["void"] = 1 - b.fill_rate
    b["box_volume"] = b.extra_json.map(lambda e: json.loads(e)["box_volume"])
    b["tries"] = b.extra_json.map(lambda e: json.loads(e)["tries"])
    multi = b[b.algorithm == "box_recommend"].set_index("rep").box_volume
    rows = []
    for alg in MULTI:
        g = b[b.algorithm == alg].set_index("rep")
        rows.append({
            "method": alg, "sort rules": "all 3" if alg == "box_recommend" else alg.split("_")[-1],
            "void_median": round(g.void.median(), 3),
            "share_void_le_50": f"{(g.void <= cfg.VOID_LIMIT).mean():.1%}",
            "tries_mean": round(g.tries.mean(), 2),
            "orders_multistart_smaller": "-" if alg == "box_recommend"
            else int((multi < g.box_volume.reindex(multi.index)).sum()),
            "orders_multistart_larger": "-" if alg == "box_recommend"
            else int((multi > g.box_volume.reindex(multi.index)).sum()),
        })
    return pd.DataFrame(rows)


LOADED_BOX = ["box_recommend", "box_recommend_support", "box_recommend_support_weight",
              "box_recommend_support_weight_wf"]
RULED_SORTS = ["ep_support_weight", "ep_support_weight_height", "ep_support_weight_area",
               "ep_weight_support_weight"]
TOLERANCE = ["ep_weight_support_weight", "ep_weight_support_weight_tol50",
             "ep_weight_support_weight_tol100"]


def loaded_box_table(df: pd.DataFrame) -> pd.DataFrame | None:
    """Q2: box recommendation with the loading rules switched on (same 200 orders)."""
    b = df[(df.experiment == "C-box") & df.algorithm.isin(LOADED_BOX)].copy()
    if b.algorithm.nunique() < 2:
        return None
    b["void"] = 1 - b.fill_rate
    b["tries"] = b.extra_json.map(lambda e: json.loads(e)["tries"])
    label = {"box_recommend": "none (as presented)", "box_recommend_support": "support 70%",
             "box_recommend_support_weight": "support 70% + heavy-below",
             "box_recommend_support_weight_wf": "support + heavy-below, + heaviest-first start"}
    rows = []
    for alg in LOADED_BOX:
        g = b[b.algorithm == alg]
        if g.empty:
            continue
        rows.append({"method": alg, "loading rules": label[alg],
                     "void_median": round(g.void.median(), 3),
                     "share_void_le_50": f"{(g.void <= cfg.VOID_LIMIT).mean():.1%}",
                     "share_split": f"{(g.num_bins > 1).mean():.1%}",
                     "tries_mean": round(g.tries.mean(), 2),
                     "runtime_ms_median": round(g.runtime_s.median() * 1000, 3)})
    return pd.DataFrame(rows)


def best_ruled_table(df: pd.DataFrame) -> pd.DataFrame | None:
    """Q3: best of the four sort orders under support + heavy-below, per instance, compared
    with heaviest-first alone, plain EP, and the volume lower bound L."""
    c = df[(df.experiment == "C") & (df.status == "ok")]
    key = ["dist", "n", "seed"]
    have = [a for a in RULED_SORTS + ["ep_volume"] if a in set(c.algorithm)]
    if len(have) < len(RULED_SORTS) + 1:
        return None
    w = c[c.algorithm.isin(have)].pivot_table(index=key, columns="algorithm", values="num_bins")
    lb = c[c.algorithm == "ep_volume"].set_index(key).lower_bound
    w = w.dropna().join(lb)
    w["best_of_4"] = w[RULED_SORTS].min(axis=1)
    rows = []
    for dist, g in list(w.groupby(level="dist")) + [("all", w)]:
        base = g.ep_volume.sum()
        rows.append({
            "dist": dist, "instances": len(g), "L": int(g.lower_bound.sum()),
            "EP no rules": int(base),
            "heaviest-first + rules": int(g.ep_weight_support_weight.sum()),
            "best of 4 orders + rules": int(g.best_of_4.sum()),
            "heaviest-first vs EP %": round(100 * (g.ep_weight_support_weight.sum() / base - 1), 1),
            "best of 4 vs EP %": round(100 * (g.best_of_4.sum() / base - 1), 1),
            "best of 4 vs L %": round(100 * (g.best_of_4.sum() / g.lower_bound.sum() - 1), 1),
            "EP no rules vs L %": round(100 * (base / g.lower_bound.sum() - 1), 1),
        })
    return pd.DataFrame(rows)


def section_c(df: pd.DataFrame, mode: str) -> list[str]:
    out = [f"## Experiment C — 3D packing and loading (`{mode}` mode)", ""]
    g = c_table(df)
    out += ["### Bins, fill rate and runtime per n", "",
            f"Container {cfg.C3_CONTAINER}, item sides {cfg.C3_DIM_RANGE}, median over reps. "
            "`fill_rate` = item volume / (bins × container volume). "
            "Naive never rotates; all EP variants allow rotation.", "", table(g), ""]

    out += ["### Cost of loading constraints", "",
            "Same instances, EP sorted by volume with vs without constraints. "
            "`increase_pct` = sum(bins with) / sum(bins without) − 1 over all n and seeds. "
            f"Support threshold {cfg.C3_SUPPORT_RATIO:.0%} is an assumption.", "",
            table(constraint_cost(df)), ""]

    sens = extra_bins(df, SUPPORT_SENSITIVITY)
    if len(sens):
        out += ["### Sensitivity of the support threshold", "",
                "Extra bins vs plain EP for support thresholds 50% / 70% / 90% "
                "(same instances, same method as above).", "",
                table(sens[sens.dist == "all"]), "", table(sens[sens.dist != "all"]), ""]

    rot = extra_bins(df, ROTATION)
    if len(rot):
        out += ["### How much of the Naive → EP gap is rotation?", "",
                "Extra bins vs EP with rotation (sort by volume). `ep_volume_norot` = same EP "
                "without rotation; `naive` = 3D Naive (no rotation). The gap between the two "
                "rows is the algorithm; the gap between `ep_volume_norot` and 0% is rotation.",
                "", table(rot), ""]

    r = box_table(df)
    if r is not None:
        out += ["### Box choice per order", "",
                f"{cfg.NUM_ORDERS} orders of {cfg.ORDER_ITEMS[0]}–{cfg.ORDER_ITEMS[1]} items "
                f"(sides {cfg.ORDER_DIM_RANGE}), catalog {cfg.BOX_CATALOG}. "
                "void = 1 − item volume / box volume used. `share_split` = orders that "
                "needed more than one box. `tries` = packing attempts per order "
                "(multi-start cost; included in runtime).", "", table(r), "",
                "Not comparable with CJ Logistics' published figures (different items and "
                "catalog).", ""]
    ms = multistart_table(df)
    if ms is not None:
        out += ["### Multi-start vs a single sort rule", "",
                "Same orders. The recommendation tries every sort rule in a box before moving to a "
                "bigger box (multi-start); the other rows use only one rule. "
                "`orders_multistart_smaller` = orders where multi-start chose a box with less "
                "volume than that single rule. `_larger` must be 0 by construction (multi-start also "
                "tries that rule in every box, so it stops at the same box or a smaller one); it is "
                "kept as a check.", "", table(ms), ""]
    out += followup_lines(df, mode)
    return out


def naive_rules_table(df: pd.DataFrame, mode: str) -> pd.DataFrame | None:
    """F5: rule violations in the 3D Naive packings (same instances as experiment C), next
    to the bins EP needs while obeying both rules."""
    p = CSV_DIR / f"exp_c_naive_rules_{mode}.csv"
    if not p.exists():
        return None
    v = pd.read_csv(p)
    c = df[(df.experiment == "C") & (df.status == "ok")]
    bins = c[c.algorithm.isin(["ep_support_weight", "ep_weight_support_weight"])] \
        .pivot_table(index=["dist", "n", "seed"], columns="algorithm", values="num_bins")
    v = v.set_index(["dist", "n", "seed"]).join(bins)
    rows = []
    for dist, g in list(v.groupby(level="dist")) + [("all", v)]:
        rows.append({
            "dist": dist, "instances": len(g), "items": int(g["items"].sum()),
            "support_violation_share": f"{g.support_violations.sum() / g['items'].sum():.1%}",
            "heavy_below_violation_share": f"{g.weight_violations.sum() / g['items'].sum():.1%}",
            "instances_with_violation": int(((g.support_violations + g.weight_violations) > 0).sum()),
            "naive_bins (no rules)": int(g.bins.sum()),
            "ep_bins with rules (volume / heaviest-first)":
                f"{int(g.ep_support_weight.sum())} / {int(g.ep_weight_support_weight.sum())}",
        })
    return pd.DataFrame(rows)


def ffd_check_tables():
    """F6: FFD vs exact DP on many random instances; the one experiment-A miss in detail."""
    p = CSV_DIR / "ffd_check.csv"
    if not p.exists():
        return None
    f = pd.read_csv(p)
    f["miss"] = f.ffd > f.opt
    t = f.groupby("dist", sort=False).agg(
        instances=("miss", "size"), ffd_not_optimal=("miss", "sum"),
        share=("miss", lambda s: f"{s.mean():.2%}"),
        median_slack_when_missed=("slack", lambda s: s[f.loc[s.index, "miss"]].median()),
        median_slack_all=("slack", "median")).reset_index()
    return t


def bin_choice_table(mode: str):
    """F7: EP with First Fit vs Best Fit over bins, same 100 instances."""
    p = CSV_DIR / f"exp_c_bin_choice_{mode}.csv"
    if not p.exists():
        return None
    b = pd.read_csv(p)
    w = b.pivot_table(index=["dist", "n", "seed", "setting"], columns="bin_choice",
                      values=["bins", "runtime_s"])
    rows = []
    for setting in ("no_rules", "rules"):
        g = w.xs(setting, level="setting")
        for dist, h in list(g.groupby(level="dist")) + [("all", g)]:
            ff, bf = h[("bins", "first")], h[("bins", "best")]
            rows.append({"setting": setting, "dist": dist, "instances": len(h),
                         "bins_first_fit": int(ff.sum()), "bins_best_fit": int(bf.sum()),
                         "change_pct": round(100 * (bf.sum() / ff.sum() - 1), 1),
                         "best_fewer": int((bf < ff).sum()), "best_more": int((bf > ff).sum()),
                         "runtime_ratio_median": round((h[("runtime_s", "best")]
                                                        / h[("runtime_s", "first")]).median(), 2)})
    return pd.DataFrame(rows)


def bin_choice_decisions(mode: str) -> dict | None:
    p = CSV_DIR / f"exp_c_bin_choice_decisions_{mode}.csv"
    if not p.exists():
        return None
    d = pd.read_csv(p)
    return {"instances": len(d), "items": int(d["items"].sum()),
            "multi": int(d.decisions_with_2plus_bins.sum()),
            "first_fullest": int(d.first_bin_was_fullest.sum()),
            "same_placements": int(d.same_placements.sum())}


def followup_lines(df: pd.DataFrame, mode: str = "default") -> list[str]:
    out = []
    lb = loaded_box_table(df)
    wf = extra_bins(df, ("ep_weight",))
    br = best_ruled_table(df)
    tol = extra_bins(df, tuple(TOLERANCE))
    nr = naive_rules_table(df, mode)
    fc = ffd_check_tables()
    bc = bin_choice_table(mode)
    if lb is None and wf.empty and br is None and tol.empty and nr is None:
        return out
    out += ["## Q&A follow-ups (added after the presentation)", "",
            "Questions from the live Q&A answered with new runs on the same instances. "
            "Earlier numbers are unchanged.", ""]
    if lb is not None:
        out += ["### F1. Box recommendation with the loading rules on (Q: slide 18 ignored them)", "",
                "Same 200 orders. Every chosen packing is checked for support and heavy-below "
                "violations (none).", "", table(lb), ""]
    if not wf.empty:
        out += ["### F2. Heaviest-first alone, without loading rules", "",
                "Extra bins of EP sorted by weight vs EP sorted by volume, no rules.", "",
                table(wf), ""]
    if br is not None:
        out += ["### F3. Can the remaining cost be reduced? Best of four sort orders under the rules", "",
                "Per instance, the fewest bins among the four sort orders (volume, height, base "
                "area, weight) under support 70% + heavy-below. L = volume lower bound; the true "
                "3D optimum is unknown at these sizes, so the gap to L is an upper bound on the "
                "gap to the optimum.", "", table(br), ""]
    if not tol.empty:
        out += ["### F4. Relaxed heavy-below (upper item may be up to 1.5x / 2x heavier)", "",
                "Heaviest-first + support 70% + heavy-below with tolerance 0 / 0.5 / 1.0, extra "
                "bins vs EP without rules.", "", table(tol), ""]
    if nr is not None:
        out += ["### F5. Does 3D Naive obey the loading rules?", "",
                "Naive runs without rules. Share of items in its packings that break support 70% "
                "or heavy-below, on the same instances, next to the bins EP needs while obeying "
                "both rules.", "", table(nr), ""]
    if fc is not None:
        out += ["### F6. When does FFD miss the optimum?", "",
                "FFD vs the exact DP on 300 random instances per n = 6..14 and distribution "
                "(seeds 10000+, disjoint from experiment A). slack = OPT x C - total size, the "
                "empty space an optimal packing must leave.", "", table(fc), ""]
    if bc is not None:
        out += ["### F7. Extreme Point with Best Fit over bins", "",
                "Same 100 instances. First Fit = first open bin where the item fits (used "
                "everywhere else); Best Fit = fitting bin with the least free volume. "
                "rules = heaviest first + support 70% + heavy-below. best_fewer / best_more = "
                "instances where Best Fit used fewer / more bins.", "", table(bc), ""]
        dd = bin_choice_decisions(mode)
        if dd:
            out += [f"Why no difference (First Fit replay, no rules): of {dd['items']:,} item "
                    f"placements, {dd['multi']:,} ({dd['multi'] / dd['items']:.1%}) had two or more "
                    f"open bins that could take the item; in {dd['first_fullest']:,} of those "
                    f"({dd['first_fullest'] / dd['multi']:.1%}) the first such bin was already the "
                    f"fullest, so Best Fit picks the same bin. Placements are identical on "
                    f"{dd['same_placements']} of {dd['instances']} instances.", ""]
    return out


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["quick", "default", "full"])
    mode = p.parse_args().mode
    lines = ["# Results summary (auto-generated — do not edit by hand)", "",
             f"Generated {date.today()} by `python -m experiments.summary`.", ""]
    used = []
    for exp, section in (("a", section_a), ("b", section_b), ("c", section_c)):
        df, m = _load(exp, mode)
        if df is not None:
            lines += section(df, m)
            used.append(m)
    if "quick" in used:
        lines.insert(4, "> **Warning:** contains `quick`-mode numbers (2 reps, 5 s limit). "
                        "Do not put these in slides.\n")
    out = ROOT / "results" / "summary.md"
    out.write_text("\n".join(lines))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
