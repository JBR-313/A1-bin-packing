import pytest

from packing.generators import DISTS_3D, gen_3d
from packing.threed import naive
from packing.threed.geometry import (lower_bound_3d, orientations, overlap_xy, overlaps,
                                     validate_3d)
from packing.types import Placement

BOX = (100, 100, 100)


def P(x, y, z, w, d, h, i=0, b=0):
    return Placement(i, b, x, y, z, w, d, h)


# ---------------------------------------------------------------- geometry
def test_touching_faces_do_not_overlap():
    assert not overlaps(P(0, 0, 0, 10, 10, 10), P(10, 0, 0, 10, 10, 10))
    assert not overlaps(P(0, 0, 0, 10, 10, 10), P(0, 0, 10, 10, 10, 10))
    assert overlaps(P(0, 0, 0, 10, 10, 10), P(9, 9, 9, 10, 10, 10))


def test_overlap_xy_area():
    assert overlap_xy(P(0, 0, 0, 10, 10, 1), P(5, 5, 7, 10, 10, 1)) == 25
    assert overlap_xy(P(0, 0, 0, 10, 10, 1), P(10, 0, 0, 10, 10, 1)) == 0


def test_orientations():
    assert orientations(1, 2, 3, False) == [(1, 2, 3)]
    assert len(orientations(1, 2, 3, True)) == 6
    assert len(orientations(2, 2, 3, True)) == 3
    assert orientations(5, 5, 5, True) == [(5, 5, 5)]


def test_lower_bound_3d():
    assert lower_bound_3d([(50, 50, 50, 1)] * 8, BOX) == 1
    assert lower_bound_3d([(50, 50, 50, 1)] * 9, BOX) == 2


def test_validate_catches_errors():
    items = [(10, 10, 10, 1), (10, 10, 10, 1)]
    with pytest.raises(AssertionError):  # overlap
        validate_3d(items, BOX, [P(0, 0, 0, 10, 10, 10, 0), P(5, 0, 0, 10, 10, 10, 1)])
    with pytest.raises(AssertionError):  # outside
        validate_3d(items, BOX, [P(0, 0, 0, 10, 10, 10, 0), P(95, 0, 0, 10, 10, 10, 1)])
    with pytest.raises(AssertionError):  # missing item
        validate_3d(items, BOX, [P(0, 0, 0, 10, 10, 10, 0)])
    validate_3d(items, BOX, [P(0, 0, 0, 10, 10, 10, 0), P(10, 0, 0, 10, 10, 10, 1)])


# ---------------------------------------------------------------- naive
def test_naive_hand_example():
    box = (10, 10, 10)
    # four 5x5x10 columns fill the box exactly; the fifth needs a new bin
    r = naive.pack([(5, 5, 10, 1)] * 5, box)
    validate_3d([(5, 5, 10, 1)] * 5, box, r.placements, allow_rotation=False)
    assert r.num_bins == 2
    assert [(p.x, p.y, p.z) for p in r.placements[:4]] == [(0, 0, 0), (5, 0, 0), (0, 5, 0), (5, 5, 0)]


def test_naive_layers():
    box = (10, 10, 10)
    items = [(10, 10, 3, 1), (10, 10, 3, 1), (10, 10, 4, 1), (10, 10, 1, 1)]
    r = naive.pack(items, box)
    assert r.num_bins == 2
    assert [p.z for p in r.placements] == [0, 3, 6, 0]


def test_naive_rejects_too_big():
    with pytest.raises(ValueError):
        naive.pack([(10, 20, 5, 1)], (20, 10, 5))


@pytest.mark.parametrize("dist", DISTS_3D)
def test_naive_valid_random(dist):
    for seed in range(3):
        items = gen_3d(80, dist, seed)
        r = naive.pack(items, BOX)
        validate_3d(items, BOX, r.placements, allow_rotation=False)
        assert r.num_bins >= lower_bound_3d(items, BOX)


# ---------------------------------------------------------------- extreme point
from packing.threed import extreme_point as ep  # noqa: E402
from packing.threed.constraints import support_violations, weight_violations  # noqa: E402


def test_ep_eight_cubes_fill_one_bin():
    box = (10, 10, 10)
    items = [(5, 5, 5, 1)] * 8
    r = ep.pack(items, box)
    validate_3d(items, box, r.placements)
    assert r.num_bins == 1
    assert ep.pack(items + [(5, 5, 5, 1)], box).num_bins == 2


def test_ep_lowest_point_first():
    box = (10, 10, 10)
    items = [(10, 5, 5, 1), (10, 5, 5, 1)]  # second goes next to the first, not on top
    r = ep.pack(items, box, allow_rotation=False)
    assert (r.placements[1].x, r.placements[1].y, r.placements[1].z) == (0, 5, 0)


def test_ep_rotation():
    box = (10, 5, 5)
    item = [(5, 10, 5, 1)]
    with pytest.raises(ValueError):
        ep.pack(item, box, allow_rotation=False)
    r = ep.pack(item, box, allow_rotation=True)
    validate_3d(item, box, r.placements)
    assert (r.placements[0].w, r.placements[0].d) == (10, 5)


def test_ep_beats_naive_where_naive_wastes_space():
    box = (10, 10, 10)
    items = [(6, 10, 5, 1), (6, 10, 5, 1), (4, 10, 5, 1), (4, 10, 5, 1)]
    # Naive (arrival order): 6 at z=0; next 6 does not fit beside it -> layer z=5;
    # 4 goes beside it at z=5; last 4 needs layer z=10 -> new bin. Total 2.
    # Exact fit exists: (6 + 4) side by side on each of two layers -> 1 bin.
    assert naive.pack(items, box).num_bins == 2
    r = ep.pack(items, box, allow_rotation=False)
    validate_3d(items, box, r.placements, allow_rotation=False)
    assert r.num_bins == 1


def test_ep_max_bins_infeasible():
    r = ep.pack([(10, 10, 10, 1)] * 2, (10, 10, 10), max_bins=1)
    assert r.status == "infeasible" and r.num_bins is None


@pytest.mark.parametrize("dist", DISTS_3D)
@pytest.mark.parametrize("rule", ep.SORT_RULES)
def test_ep_valid_random(dist, rule):
    for seed in range(2):
        items = gen_3d(80, dist, seed)
        for rot in (True, False):
            r = ep.pack(items, BOX, sort=rule, allow_rotation=rot)
            validate_3d(items, BOX, r.placements, allow_rotation=rot)
            assert r.num_bins >= lower_bound_3d(items, BOX)


# ---------------------------------------------------------------- loading constraints
def test_support_rejects_small_base():
    box = (10, 10, 10)
    items = [(2, 10, 6, 1), (10, 10, 2, 1)]  # flat slab can only go on top of the post
    free = ep.pack(items, box, sort="arrival", allow_rotation=False)
    assert free.num_bins == 1 and len(support_violations(free.placements)) == 1
    sup = ep.pack(items, box, sort="arrival", allow_rotation=False, support_ratio=0.7)
    assert sup.num_bins == 2 and support_violations(sup.placements) == []


def test_heavy_below():
    box = (10, 10, 10)
    items = [(10, 10, 2, 1), (2, 2, 2, 10)]  # heavy cube would sit on a light slab
    assert ep.pack(items, box, allow_rotation=False).num_bins == 1
    r = ep.pack(items, box, allow_rotation=False, support_ratio=0.7, heavy_below=True)
    assert r.num_bins == 2 and weight_violations(items, r.placements) == []


@pytest.mark.parametrize("dist", DISTS_3D)
def test_constraints_never_violated(dist):
    for seed in range(3):
        items = gen_3d(150, dist, seed)
        r = ep.pack(items, BOX, support_ratio=0.7)
        validate_3d(items, BOX, r.placements)
        assert support_violations(r.placements, 0.7) == []
        r = ep.pack(items, BOX, support_ratio=0.7, heavy_below=True)
        validate_3d(items, BOX, r.placements)
        assert support_violations(r.placements, 0.7) == []
        assert weight_violations(items, r.placements) == []


# ---------------------------------------------------------------- viewer
def test_viewer_writes_html(tmp_path):
    from packing.viz.view3d import write_comparison
    items = gen_3d(30, "mixed", 0)
    panels = [("Naive", items, BOX, naive.pack(items, BOX)), ("EP", items, BOX, ep.pack(items, BOX))]
    out = write_comparison(tmp_path / "v.html", panels, "test")
    text = out.read_text()
    assert "Mesh3d" in text or "mesh3d" in text
    assert text.count("scene") >= 2


# ---------------------------------------------------------------- box recommendation
from packing.generators import gen_order  # noqa: E402
from packing.threed import box_recommend as br  # noqa: E402

CATALOG = [(20, 15, 10), (30, 20, 15), (35, 25, 20), (40, 30, 25), (50, 40, 30), (60, 45, 40)]


def test_box_two_cubes_smallest_box():
    items = [(10, 10, 10, 1), (10, 10, 10, 1)]  # 20x10x10 fits in 20x15x10
    for f in (br.recommend, br.naive_box):
        r = f(items, CATALOG)
        validate_3d(items, CATALOG[0], r.placements)
        assert r.extra["box"] == 0 and r.extra["num_boxes"] == 1
        assert abs(r.extra["void_ratio"] - (1 - 2000 / 3000)) < 1e-9


def test_box_rotation_saves_a_size():
    items = [(15, 20, 10, 1)]  # needs a 90-degree turn to fit 20x15x10
    assert br.recommend(items, CATALOG).extra["box"] == 0
    assert br.naive_box(items, CATALOG).extra["box"] == 1


def test_box_split_when_too_big():
    items = [(25, 25, 25, 1)] * 12  # 187,500 > largest box 108,000
    r = br.recommend(items, CATALOG)
    assert r.extra["box"] == 5 and r.extra["num_boxes"] >= 2
    validate_3d(items, CATALOG[5], r.placements)


def test_box_random_orders_valid():
    for oid in range(40):
        items = gen_order(oid, 0)
        rec, nav = br.recommend(items, CATALOG), br.naive_box(items, CATALOG)
        validate_3d(items, CATALOG[rec.extra["box"]], rec.placements)
        validate_3d(items, CATALOG[nav.extra["box"]], nav.placements, allow_rotation=False)
        # Not a theorem (EP is a heuristic too), but holds on these 40 fixed orders;
        # if it ever fails, look at the order before trusting experiment C numbers.
        assert rec.extra["box_volume"] <= nav.extra["box_volume"]


def test_viewer_grid_layout_and_all_bins(tmp_path):
    from packing.viz.view3d import PER_ROW, bin_offset, world_boxes, write_comparison
    assert bin_offset(0, BOX) == (0, 0)
    assert bin_offset(PER_ROW, BOX)[0] == 0 and bin_offset(PER_ROW, BOX)[1] > BOX[1]
    items = gen_3d(120, "mixed", 0)
    r = naive.pack(items, BOX)
    assert r.num_bins > PER_ROW  # needs a second row
    assert len(world_boxes(items, BOX, r.placements, r.num_bins)) == len(items)
    write_comparison(tmp_path / "all.html", [("Naive", items, BOX, r)], "all bins")


# ---------------------------------------------------------------- heaviest-first sort
def test_weight_sort_order():
    items = [(10, 10, 10, 3), (20, 20, 20, 7), (5, 5, 5, 7), (30, 30, 30, 1)]
    # weight 7 first (bigger volume breaks the tie), then 3, then 1
    assert ep.sort_order(items, "weight") == [1, 2, 0, 3]
    assert "weight" not in ep.SORT_RULES  # box recommendation must stay unchanged


def test_weight_first_hand_example():
    # Light but bulky slab (10x10x4, weight 1) and heavy thin slab (10x10x2, weight 9).
    # Volume order: bulky light slab takes the floor; the heavy slab may not rest on a
    # lighter item -> 2 bins. Heaviest-first: heavy slab on the floor, light one on top
    # -> 1 bin. Both runs obey support and heavy-below.
    box = (10, 10, 10)
    items = [(10, 10, 4, 1), (10, 10, 2, 9)]
    kw = dict(allow_rotation=False, support_ratio=0.7, heavy_below=True)
    vol = ep.pack(items, box, sort="volume", **kw)
    wt = ep.pack(items, box, sort="weight", **kw)
    assert vol.num_bins == 2 and wt.num_bins == 1
    for r in (vol, wt):
        validate_3d(items, box, r.placements, allow_rotation=False)
        assert weight_violations(items, r.placements) == []


@pytest.mark.parametrize("dist", DISTS_3D)
def test_weight_first_valid_random(dist):
    for seed in range(3):
        items = gen_3d(150, dist, seed)
        r = ep.pack(items, BOX, sort="weight", support_ratio=0.7, heavy_below=True)
        validate_3d(items, BOX, r.placements)
        assert support_violations(r.placements, 0.7) == []
        assert weight_violations(items, r.placements) == []


# ---------------------------------------------------------------- animation
def _replay(fig, upto=None):
    """Apply frames in order like the browser does; return the trace data afterwards."""
    state = {i: tr for i, tr in enumerate(fig.data)}
    for fr in fig.frames[:upto]:
        for idx, tr in zip(fr.traces, fr.data):
            state[idx] = tr
    return state


def _boxes_from_mesh(mesh):
    xs, ys, zs = list(mesh.x), list(mesh.y), list(mesh.z)
    out = set()
    for b in range(0, len(xs), 8):  # 8 corners per box, corner 0 = min, corner 6 = max
        out.add((xs[b], ys[b], zs[b], xs[b + 6] - xs[b], ys[b + 6] - ys[b], zs[b + 6] - zs[b]))
    return out


def test_animation_last_frame_matches_packing(tmp_path):
    from packing.viz.animate3d import (TRACES_PER_PANEL, build_animation, frame_boxes,
                                       landing_boxes, write_animation)
    items = gen_3d(25, "mixed", 0)
    nv, e = naive.pack(items, BOX), ep.pack(items, BOX)
    panels = [("Naive", items, BOX, nv), ("EP", items, BOX, e)]
    fig = build_animation(panels, "t", drop_steps=3)
    assert len(fig.frames) == 3 * len(items)
    state = _replay(fig)
    for p, (_, _, _, res) in enumerate(panels):
        want = {b[:6] for b in landing_boxes(items, BOX, res)}
        placed = state[p * TRACES_PER_PANEL + 1]
        assert _boxes_from_mesh(placed) == want          # every item in its final spot
        assert len(state[p * TRACES_PER_PANEL + 3].x) == 0  # nothing still falling
        assert {b[:6] for b in frame_boxes(items, BOX, res)[-1]} == want
    out = write_animation(tmp_path / "a.html", panels, "t")
    assert out.stat().st_size < 10e6


def test_animation_slider_steps_are_complete_states():
    from packing.viz.animate3d import TRACES_PER_PANEL, build_animation
    items = gen_3d(10, "uniform", 1)
    fig = build_animation([("EP", items, BOX, ep.pack(items, BOX))], "t", drop_steps=3)
    steps = fig.layout.sliders[0].steps
    assert len(steps) == len(items)
    names = {f.name: f for f in fig.frames}
    for k, st in enumerate(steps):
        fr = names[st.args[0][0]]
        assert 1 in fr.traces  # landing frame carries the full placed set
        assert len(fr.data[list(fr.traces).index(1)].x) == 8 * (k + 1)
        assert TRACES_PER_PANEL == 4


def test_viewer_panel_grid_2x2():
    from packing.viz.view3d import build_comparison, panel_grid
    assert panel_grid(1) == (1, 1) and panel_grid(2) == (1, 2)
    assert panel_grid(3) == (2, 2) and panel_grid(4) == (2, 2) and panel_grid(5) == (3, 2)
    items = gen_3d(20, "mixed", 0)
    r = ep.pack(items, BOX)
    fig = build_comparison([(f"p{k}", items, BOX, r) for k in range(4)], "grid")
    # four scenes: two side by side on top, two below
    d1, d2, d3 = fig.layout.scene.domain, fig.layout.scene2.domain, fig.layout.scene3.domain
    assert d1.y == d2.y and d1.x != d2.x          # same row
    assert d3.x == d1.x and d3.y[1] < d1.y[0]      # next row, same column


# ---------------------------------------------------------------- box search trace
def _orders(k=60):
    return [gen_order(oid, 0) for oid in range(k)]


def test_trace_does_not_change_results():
    for items in _orders(40):
        for f in (br.recommend, br.naive_box):
            a, b = f(items, CATALOG), f(items, CATALOG, trace=True)
            assert a.extra == b.extra and a.placements == b.placements
            assert a.trace is None and b.trace


def test_trace_matches_final_result():
    for items in _orders():
        for f, rot in ((br.recommend, True), (br.naive_box, False)):
            r = f(items, CATALOG, trace=True)
            last = r.trace[-1]
            assert last["outcome"] == "ok" and last["box"] == r.extra["box"]
            assert last["placements"] == r.placements
            assert all(t["outcome"] != "ok" for t in r.trace[:-1])
            # attempts counted in `tries` = non-skipped attempts
            assert sum(t["outcome"] != "skip" for t in r.trace) == r.extra["tries"]
            # boxes are tried from small to large
            vols = [t["dims"][0] * t["dims"][1] * t["dims"][2] for t in r.trace]
            assert vols == sorted(vols)


def test_failed_attempts_are_valid_partial_packings():
    from packing.threed.geometry import fits_empty
    seen = 0
    for items in _orders():
        for f, rot in ((br.recommend, True), (br.naive_box, False)):
            for t in f(items, CATALOG, trace=True).trace:
                if t["outcome"] != "fail":
                    continue
                seen += 1
                part = t["placements"]
                ids = {p.item_id for p in part}
                assert t["failed_item"] not in ids and len(ids) == len(part)
                assert sorted(ids) == sorted(t["order"])        # order = items placed so far
                assert all(p.bin_id == 0 for p in part)          # all in the one box
                for p in part:                                   # inside, no overlap
                    assert p.x + p.w <= t["dims"][0] and p.y + p.d <= t["dims"][1] \
                        and p.z + p.h <= t["dims"][2]
                for i in range(len(part)):
                    for j in range(i + 1, len(part)):
                        assert not overlaps(part[i], part[j])
                assert fits_empty(items[t["failed_item"]], t["dims"], rot)  # fits alone
    assert seen > 0


def test_multistart_hand_example():
    # order 1 of the experiment seed: volume order fails in the 30x20x15 box, height fits
    from experiments import config as cfg
    items = gen_order(1, cfg.BASE_SEED, cfg.ORDER_ITEMS, cfg.ORDER_DIM_RANGE, cfg.C3_WEIGHT_RANGE)
    t = br.recommend(items, CATALOG, trace=True).trace
    assert [(x["dims"], x["rule"], x["outcome"]) for x in t] == [
        ((20, 15, 10), None, "skip"),
        ((30, 20, 15), "volume", "fail"),
        ((30, 20, 15), "height", "ok")]
    assert br.recommend(items, CATALOG, rules=("volume",)).extra["box"] > 1  # one rule: bigger box


def test_box_search_animation_ends_in_final_result(tmp_path):
    from packing.viz.animate_boxes import (TRACES_PER_PANEL, build_box_search, panel_states,
                                           write_box_search)
    from packing.viz.view3d import bin_offset
    from experiments import config as cfg
    items = gen_order(18, cfg.BASE_SEED, cfg.ORDER_ITEMS, cfg.ORDER_DIM_RANGE, cfg.C3_WEIGHT_RANGE)
    nv = br.naive_box(items, CATALOG, trace=True)
    rec = br.recommend(items, CATALOG, trace=True)
    fig = build_box_search([("o", items, nv, rec)], "t")
    last = fig.frames[-1]
    for k, res in enumerate((nv, rec)):
        dims = res.extra["box_dims"]
        want = set()
        for p in res.placements:
            dx, dy = bin_offset(p.bin_id, dims)
            want.add((p.x + dx, p.y + dy, p.z, p.w, p.d, p.h))
        mesh = last.data[k * TRACES_PER_PANEL + 1]
        xs, ys, zs = list(mesh.x), list(mesh.y), list(mesh.z)
        got = {(xs[b], ys[b], zs[b], xs[b + 6] - xs[b], ys[b + 6] - ys[b], zs[b + 6] - zs[b])
               for b in range(0, len(xs), 8)}
        assert got == want
        assert len(last.data[k * TRACES_PER_PANEL + 2].x) == 0  # nothing falling
        assert len(last.data[k * TRACES_PER_PANEL + 3].x) == 0  # no red item at the end
    # every failed attempt shows its red item at some point, with a ✗ status
    states = panel_states(items, rec)
    assert sum(1 for s in states if s["failed"]) > 0
    assert all(s["status"].startswith("✗") for s in states if s["failed"])
    assert states[-1]["status"].startswith("✓")
    out = write_box_search(tmp_path / "b.html", [("o", items, nv, rec)], "t")
    assert out.stat().st_size < 10e6


def test_multistart_never_picks_a_bigger_box():
    for items in _orders(80):
        multi = br.recommend(items, CATALOG).extra["box_volume"]
        for rule in ("volume", "height", "area"):
            assert multi <= br.recommend(items, CATALOG, rules=(rule,)).extra["box_volume"]


# ---------------------------------------------------------------- Q&A follow-ups
def test_weight_tolerance_hand_example():
    # light slab (weight 6) arrives first and takes the floor; heavy slab (weight 9) on top
    box = (10, 10, 10)
    items = [(10, 10, 4, 6), (10, 10, 2, 9)]
    kw = dict(sort="arrival", allow_rotation=False, support_ratio=0.7, heavy_below=True)
    assert ep.pack(items, box, **kw).num_bins == 2                          # 9 > 6: not allowed
    assert ep.pack(items, box, weight_tolerance=0.4, **kw).num_bins == 2    # 9 > 6 * 1.4
    r = ep.pack(items, box, weight_tolerance=0.5, **kw)                     # 9 <= 6 * 1.5
    assert r.num_bins == 1
    assert weight_violations(items, r.placements) != []                    # breaks the strict rule
    assert weight_violations(items, r.placements, tolerance=0.5) == []     # obeys the relaxed one


@pytest.mark.parametrize("tol", [0.5, 1.0])
def test_weight_tolerance_valid_random(tol):
    for dist in DISTS_3D:
        items = gen_3d(120, dist, 0)
        r = ep.pack(items, BOX, sort="weight", support_ratio=0.7, heavy_below=True,
                    weight_tolerance=tol)
        validate_3d(items, BOX, r.placements)
        assert support_violations(r.placements, 0.7) == []
        assert weight_violations(items, r.placements, tolerance=tol) == []
        assert r.num_bins >= lower_bound_3d(items, BOX)


def test_box_recommend_with_loading_rules():
    from packing.threed.constraints import support_violations, weight_violations
    for items in _orders(40):
        free = br.recommend(items, CATALOG)
        ruled = br.recommend(items, CATALOG, support_ratio=0.7, heavy_below=True)
        box = CATALOG[ruled.extra["box"]]
        validate_3d(items, box, ruled.placements)
        assert support_violations(ruled.placements, 0.7) == []
        assert weight_violations(items, ruled.placements) == []
        # same rules, plus the heaviest-first order as a 4th start: never a bigger box
        more = br.recommend(items, CATALOG, rules=("volume", "height", "area", "weight"),
                            support_ratio=0.7, heavy_below=True)
        assert more.extra["box_volume"] <= ruled.extra["box_volume"]
        assert free.extra["tries"] >= 1


def test_naive_rule_violation_count_hand_example():
    from experiments.naive_rules import count_violations
    box = (10, 10, 10)
    # Naive: slab on the floor (layer height 5), small cube starts layer z=5, the next slab
    # cannot share that layer and starts layer z=7 resting on the 2x2 cube only (4% support)
    items = [(10, 10, 5, 1), (2, 2, 2, 1), (10, 10, 3, 1)]
    c = count_violations(items, box, 0.7)
    assert c == {"items": 3, "bins": 1, "support_violations": 1, "weight_violations": 0}


def test_ep_best_fit_bin_choice_hand_example():
    # bin 0 gets a 4-high slab, bin 1 an 8-high slab (4 + 8 > 10). A 2-high slab fits both:
    # First Fit puts it in bin 0 (first, emptier), Best Fit in bin 1 (least free volume).
    box = (10, 10, 10)
    items = [(10, 10, 4, 1), (10, 10, 8, 1), (10, 10, 2, 1)]
    kw = dict(sort="arrival", allow_rotation=False)
    first = ep.pack(items, box, bin_choice="first", **kw)
    best = ep.pack(items, box, bin_choice="best", **kw)
    assert first.placements[2].bin_id == 0 and best.placements[2].bin_id == 1
    for r in (first, best):
        validate_3d(items, box, r.placements, allow_rotation=False)
        assert r.num_bins == 2
    with pytest.raises(ValueError):
        ep.pack(items, box, bin_choice="worst")
