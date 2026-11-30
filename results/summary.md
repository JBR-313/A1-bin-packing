# Results summary (auto-generated — do not edit by hand)

Generated 2026-11-30 by `python -m experiments.summary`.

## Experiment A — exact vs greedy (`default` mode)

### Where each method gives up

An n counts as finished only if every rep finished within the time limit (one timeout → that n is `gave up`, larger n are not run). `-` under *gave up* means it never timed out up to *largest n tried*; DP is capped at n = 24 by memory (2^24 states), not by time.

| algorithm | dist | largest n, all reps proven optimal | largest n, all reps answered | gave up at n | largest n tried | median runtime at largest answered n (s) |
|---|---|---|---|---|---|---|
| exhaustive | uniform | 10 | 10 | 11 | 11 | 4.5901 |
| dp | uniform | 24 | 24 | - | 24 | 33.0787 |
| mip | uniform | 20 | 50 | 100 | 100 | 58.5147 |
| ffd | uniform | - | 200 | - | 200 | 0.0003 |
| exhaustive | small | 10 | 10 | 11 | 11 | 3.7847 |
| dp | small | 24 | 24 | - | 24 | 30.6221 |
| mip | small | 200 | 200 | - | 200 | 0.3968 |
| ffd | small | - | 200 | - | 200 | 0.0003 |
| exhaustive | large | 10 | 10 | 11 | 11 | 4.893 |
| dp | large | 24 | 24 | - | 24 | 31.0634 |
| mip | large | 22 | 50 | 100 | 100 | 58.3241 |
| ffd | large | - | 200 | - | 200 | 0.0003 |

### Do the exact methods agree?

Instances solved to proven optimality by 2+ exact methods: **302**, disagreements: **0** (n range 4–24).

### FFD / OPT (instances where OPT is known)

| dist | instances | optimal_share | median | max |
|---|---|---|---|---|
| large | 111 | 100.0% | 1 | 1 |
| small | 130 | 100.0% | 1 | 1 |
| uniform | 110 | 99.1% | 1 | 1.1 |

## Experiment B — heuristics at scale (`default` mode)

Median over reps. `bins/L` = bins used / lower bound ceil(sum/C).

| dist | algorithm | n | status | bins_over_L | runtime_s |
|---|---|---|---|---|---|
| uniform | next_fit | 10 | ok | 1.3333 | 0.000002 |
| uniform | next_fit | 100 | ok | 1.2941 | 0.000008 |
| uniform | next_fit | 1000 | ok | 1.3238 | 0.000084 |
| uniform | next_fit | 10000 | ok | 1.325 | 0.001659 |
| uniform | first_fit | 10 | ok | 1.1667 | 0.000011 |
| uniform | first_fit | 100 | ok | 1.0784 | 0.000132 |
| uniform | first_fit | 1000 | ok | 1.0476 | 0.001841 |
| uniform | first_fit | 10000 | ok | 1.0241 | 0.02685 |
| uniform | best_fit | 10 | ok | 1.1667 | 0.000003 |
| uniform | best_fit | 100 | ok | 1.0625 | 0.000029 |
| uniform | best_fit | 1000 | ok | 1.0357 | 0.000434 |
| uniform | best_fit | 10000 | ok | 1.0148 | 0.007767 |
| uniform | ffd | 10 | ok | 1.1667 | 0.000014 |
| uniform | ffd | 100 | ok | 1.0208 | 0.000134 |
| uniform | ffd | 1000 | ok | 1.0081 | 0.001982 |
| uniform | ffd | 10000 | ok | 1.0059 | 0.029724 |
| uniform | mip | 10 | ok | 1.1667 | 0.007542 |
| uniform | mip | 100 | timeout |  | 10.074613 |
| small | next_fit | 10 | ok | 1 | 0.000002 |
| small | next_fit | 100 | ok | 1.0769 | 0.000006 |
| small | next_fit | 1000 | ok | 1.0859 | 0.000059 |
| small | next_fit | 10000 | ok | 1.088 | 0.001012 |
| small | first_fit | 10 | ok | 1 | 0.00001 |
| small | first_fit | 100 | ok | 1 | 0.000121 |
| small | first_fit | 1000 | ok | 1 | 0.001757 |
| small | first_fit | 10000 | ok | 1.0008 | 0.025672 |
| small | best_fit | 10 | ok | 1 | 0.000002 |
| small | best_fit | 100 | ok | 1 | 0.00002 |
| small | best_fit | 1000 | ok | 1 | 0.000267 |
| small | best_fit | 10000 | ok | 1.0008 | 0.004127 |
| small | ffd | 10 | ok | 1 | 0.000011 |
| small | ffd | 100 | ok | 1 | 0.00013 |
| small | ffd | 1000 | ok | 1 | 0.001842 |
| small | ffd | 10000 | ok | 1 | 0.027445 |
| small | mip | 10 | ok | 1 | 0.003001 |
| small | mip | 100 | ok | 1 | 0.064589 |
| small | mip | 1000 | timeout |  | 10.766957 |
| large | next_fit | 10 | ok | 1.2857 | 0.000002 |
| large | next_fit | 100 | ok | 1.3134 | 0.000008 |
| large | next_fit | 1000 | ok | 1.3591 | 0.000111 |
| large | next_fit | 10000 | ok | 1.3549 | 0.001537 |
| large | first_fit | 10 | ok | 1.1429 | 0.000013 |
| large | first_fit | 100 | ok | 1.1918 | 0.000133 |
| large | first_fit | 1000 | ok | 1.1542 | 0.001917 |
| large | first_fit | 10000 | ok | 1.1357 | 0.028396 |
| large | best_fit | 10 | ok | 1.1429 | 0.000003 |
| large | best_fit | 100 | ok | 1.1791 | 0.00003 |
| large | best_fit | 1000 | ok | 1.1452 | 0.000501 |
| large | best_fit | 10000 | ok | 1.1322 | 0.011246 |
| large | ffd | 10 | ok | 1.1429 | 0.000013 |
| large | ffd | 100 | ok | 1.1765 | 0.000137 |
| large | ffd | 1000 | ok | 1.1335 | 0.002152 |
| large | ffd | 10000 | ok | 1.1268 | 0.035181 |
| large | mip | 10 | ok | 1.1429 | 0.010688 |
| large | mip | 100 | feasible,timeout | 1.1884 | 10.129804 |

## Experiment C — 3D packing and loading (`default` mode)

### Bins, fill rate and runtime per n

Container (100, 100, 100), item sides (5, 50), median over reps. `fill_rate` = item volume / (bins × container volume). Naive never rotates; all EP variants allow rotation.

| dist | algorithm | n | status | bins | L | bins_over_L | fill_rate | runtime_s |
|---|---|---|---|---|---|---|---|---|
| uniform | naive | 20 | ok | 2 | 1 | 2 | 0.199 | 0.000048 |
| uniform | naive | 50 | ok | 4 | 1 | 4 | 0.218 | 0.000108 |
| uniform | naive | 100 | ok | 8 | 3 | 2.667 | 0.261 | 0.000289 |
| uniform | naive | 200 | ok | 14 | 5 | 3.2 | 0.279 | 0.000421 |
| uniform | naive | 500 | ok | 37 | 11 | 3.364 | 0.288 | 0.001134 |
| uniform | ep_volume_norot | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002371 |
| uniform | ep_volume_norot | 50 | ok | 2 | 1 | 2 | 0.437 | 0.014226 |
| uniform | ep_volume_norot | 100 | ok | 3 | 3 | 1 | 0.696 | 0.028746 |
| uniform | ep_volume_norot | 200 | ok | 6 | 5 | 1.25 | 0.712 | 0.066985 |
| uniform | ep_volume_norot | 500 | ok | 13 | 11 | 1.182 | 0.822 | 0.246002 |
| uniform | ep_volume | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002336 |
| uniform | ep_volume | 50 | ok | 2 | 1 | 2 | 0.495 | 0.016895 |
| uniform | ep_volume | 100 | ok | 3 | 3 | 1 | 0.696 | 0.048841 |
| uniform | ep_volume | 200 | ok | 5 | 5 | 1.2 | 0.828 | 0.162434 |
| uniform | ep_volume | 500 | ok | 12 | 11 | 1.091 | 0.883 | 1.006645 |
| uniform | ep_height | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002382 |
| uniform | ep_height | 50 | ok | 2 | 1 | 2 | 0.437 | 0.018825 |
| uniform | ep_height | 100 | ok | 3 | 3 | 1 | 0.696 | 0.056709 |
| uniform | ep_height | 200 | ok | 5 | 5 | 1.25 | 0.755 | 0.174067 |
| uniform | ep_height | 500 | ok | 13 | 11 | 1.182 | 0.822 | 0.90555 |
| uniform | ep_area | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002689 |
| uniform | ep_area | 50 | ok | 2 | 1 | 2 | 0.495 | 0.019337 |
| uniform | ep_area | 100 | ok | 3 | 3 | 1 | 0.696 | 0.050438 |
| uniform | ep_area | 200 | ok | 5 | 5 | 1.2 | 0.828 | 0.158162 |
| uniform | ep_area | 500 | ok | 13 | 11 | 1.182 | 0.822 | 0.810379 |
| uniform | ep_support_50 | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002668 |
| uniform | ep_support_50 | 50 | ok | 2 | 1 | 2 | 0.495 | 0.016109 |
| uniform | ep_support_50 | 100 | ok | 3 | 3 | 1 | 0.696 | 0.048053 |
| uniform | ep_support_50 | 200 | ok | 5 | 5 | 1.2 | 0.828 | 0.1787 |
| uniform | ep_support_50 | 500 | ok | 13 | 11 | 1.182 | 0.835 | 1.219471 |
| uniform | ep_support_90 | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002605 |
| uniform | ep_support_90 | 50 | ok | 2 | 1 | 2 | 0.437 | 0.017967 |
| uniform | ep_support_90 | 100 | ok | 3 | 3 | 1 | 0.683 | 0.050207 |
| uniform | ep_support_90 | 200 | ok | 6 | 5 | 1.25 | 0.712 | 0.190598 |
| uniform | ep_support_90 | 500 | ok | 13 | 11 | 1.182 | 0.815 | 1.163869 |
| uniform | ep_support | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002441 |
| uniform | ep_support | 50 | ok | 2 | 1 | 2 | 0.437 | 0.02066 |
| uniform | ep_support | 100 | ok | 3 | 3 | 1 | 0.696 | 0.053446 |
| uniform | ep_support | 200 | ok | 5 | 5 | 1.2 | 0.828 | 0.218646 |
| uniform | ep_support | 500 | ok | 13 | 11 | 1.182 | 0.822 | 1.156784 |
| uniform | ep_support_weight | 20 | ok | 1 | 1 | 1 | 0.326 | 0.003311 |
| uniform | ep_support_weight | 50 | ok | 2 | 1 | 2 | 0.396 | 0.019599 |
| uniform | ep_support_weight | 100 | ok | 4 | 3 | 1.333 | 0.554 | 0.061813 |
| uniform | ep_support_weight | 200 | ok | 6 | 5 | 1.4 | 0.69 | 0.225693 |
| uniform | ep_support_weight | 500 | ok | 14 | 11 | 1.273 | 0.774 | 1.231739 |
| uniform | ep_weight_support_weight | 20 | ok | 1 | 1 | 1 | 0.326 | 0.002271 |
| uniform | ep_weight_support_weight | 50 | ok | 2 | 1 | 2 | 0.437 | 0.023896 |
| uniform | ep_weight_support_weight | 100 | ok | 3 | 3 | 1.333 | 0.603 | 0.067959 |
| uniform | ep_weight_support_weight | 200 | ok | 6 | 5 | 1.4 | 0.69 | 0.218175 |
| uniform | ep_weight_support_weight | 500 | ok | 14 | 11 | 1.273 | 0.763 | 1.151126 |
| uniform | ep_weight | 20 | ok | 1 | 1 | 1 | 0.333 | 0.002052 |
| uniform | ep_weight | 50 | ok | 2 | 1 | 2 | 0.437 | 0.020467 |
| uniform | ep_weight | 100 | ok | 3 | 3 | 1 | 0.683 | 0.066931 |
| uniform | ep_weight | 200 | ok | 6 | 5 | 1.25 | 0.712 | 0.235211 |
| uniform | ep_weight | 500 | ok | 13 | 11 | 1.182 | 0.822 | 1.18814 |
| uniform | ep_support_weight_height | 20 | ok | 2 | 1 | 2 | 0.199 | 0.002954 |
| uniform | ep_support_weight_height | 50 | ok | 3 | 1 | 2 | 0.383 | 0.021545 |
| uniform | ep_support_weight_height | 100 | ok | 4 | 3 | 1.333 | 0.522 | 0.074203 |
| uniform | ep_support_weight_height | 200 | ok | 7 | 5 | 1.5 | 0.623 | 0.23086 |
| uniform | ep_support_weight_height | 500 | ok | 14 | 11 | 1.273 | 0.763 | 1.149668 |
| uniform | ep_support_weight_area | 20 | ok | 2 | 1 | 2 | 0.199 | 0.002835 |
| uniform | ep_support_weight_area | 50 | ok | 2 | 1 | 2 | 0.396 | 0.020524 |
| uniform | ep_support_weight_area | 100 | ok | 4 | 3 | 1.333 | 0.522 | 0.061262 |
| uniform | ep_support_weight_area | 200 | ok | 6 | 5 | 1.4 | 0.69 | 0.188406 |
| uniform | ep_support_weight_area | 500 | ok | 14 | 11 | 1.273 | 0.76 | 1.006446 |
| uniform | ep_weight_support_weight_tol50 | 20 | ok | 1 | 1 | 1 | 0.326 | 0.002202 |
| uniform | ep_weight_support_weight_tol50 | 50 | ok | 2 | 1 | 2 | 0.437 | 0.021505 |
| uniform | ep_weight_support_weight_tol50 | 100 | ok | 3 | 3 | 1.333 | 0.603 | 0.067798 |
| uniform | ep_weight_support_weight_tol50 | 200 | ok | 6 | 5 | 1.25 | 0.704 | 0.207828 |
| uniform | ep_weight_support_weight_tol50 | 500 | ok | 14 | 11 | 1.273 | 0.763 | 1.093118 |
| uniform | ep_weight_support_weight_tol100 | 20 | ok | 1 | 1 | 1 | 0.326 | 0.00207 |
| uniform | ep_weight_support_weight_tol100 | 50 | ok | 2 | 1 | 2 | 0.437 | 0.020833 |
| uniform | ep_weight_support_weight_tol100 | 100 | ok | 3 | 3 | 1.333 | 0.603 | 0.066795 |
| uniform | ep_weight_support_weight_tol100 | 200 | ok | 6 | 5 | 1.25 | 0.704 | 0.212832 |
| uniform | ep_weight_support_weight_tol100 | 500 | ok | 14 | 11 | 1.273 | 0.763 | 1.067565 |
| flat | naive | 20 | ok | 1 | 1 | 1 | 0.288 | 0.000036 |
| flat | naive | 50 | ok | 2 | 1 | 2 | 0.334 | 0.000085 |
| flat | naive | 100 | ok | 4 | 2 | 2 | 0.362 | 0.00016 |
| flat | naive | 200 | ok | 7 | 3 | 2.333 | 0.401 | 0.000314 |
| flat | naive | 500 | ok | 17 | 8 | 2.125 | 0.418 | 0.000773 |
| flat | ep_volume_norot | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002154 |
| flat | ep_volume_norot | 50 | ok | 2 | 1 | 2 | 0.34 | 0.016249 |
| flat | ep_volume_norot | 100 | ok | 3 | 2 | 1.5 | 0.482 | 0.04691 |
| flat | ep_volume_norot | 200 | ok | 4 | 3 | 1.333 | 0.693 | 0.13604 |
| flat | ep_volume_norot | 500 | ok | 10 | 8 | 1.25 | 0.709 | 0.643725 |
| flat | ep_volume | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002259 |
| flat | ep_volume | 50 | ok | 1 | 1 | 1 | 0.668 | 0.029266 |
| flat | ep_volume | 100 | ok | 2 | 2 | 1 | 0.724 | 0.095837 |
| flat | ep_volume | 200 | ok | 4 | 3 | 1.333 | 0.702 | 0.339868 |
| flat | ep_volume | 500 | ok | 9 | 8 | 1.125 | 0.788 | 2.128562 |
| flat | ep_height | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002289 |
| flat | ep_height | 50 | ok | 1 | 1 | 1 | 0.663 | 0.026139 |
| flat | ep_height | 100 | ok | 2 | 2 | 1 | 0.724 | 0.072956 |
| flat | ep_height | 200 | ok | 4 | 3 | 1.333 | 0.702 | 0.302487 |
| flat | ep_height | 500 | ok | 9 | 8 | 1.125 | 0.788 | 1.45064 |
| flat | ep_area | 20 | ok | 1 | 1 | 1 | 0.288 | 0.003362 |
| flat | ep_area | 50 | ok | 1 | 1 | 1 | 0.668 | 0.029223 |
| flat | ep_area | 100 | ok | 2 | 2 | 1 | 0.724 | 0.101392 |
| flat | ep_area | 200 | ok | 4 | 3 | 1.333 | 0.702 | 0.396298 |
| flat | ep_area | 500 | ok | 9 | 8 | 1.25 | 0.763 | 2.180568 |
| flat | ep_support_50 | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002117 |
| flat | ep_support_50 | 50 | ok | 1 | 1 | 1 | 0.668 | 0.026713 |
| flat | ep_support_50 | 100 | ok | 2 | 2 | 1 | 0.712 | 0.105525 |
| flat | ep_support_50 | 200 | ok | 4 | 3 | 1.333 | 0.702 | 0.361426 |
| flat | ep_support_50 | 500 | ok | 10 | 8 | 1.25 | 0.726 | 2.216663 |
| flat | ep_support_90 | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002127 |
| flat | ep_support_90 | 50 | ok | 1 | 1 | 1 | 0.668 | 0.027594 |
| flat | ep_support_90 | 100 | ok | 3 | 2 | 1.5 | 0.484 | 0.10131 |
| flat | ep_support_90 | 200 | ok | 4 | 3 | 1.333 | 0.697 | 0.378407 |
| flat | ep_support_90 | 500 | ok | 10 | 8 | 1.25 | 0.724 | 2.216537 |
| flat | ep_support | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002149 |
| flat | ep_support | 50 | ok | 1 | 1 | 1 | 0.663 | 0.030801 |
| flat | ep_support | 100 | ok | 2 | 2 | 1 | 0.704 | 0.097444 |
| flat | ep_support | 200 | ok | 4 | 3 | 1.333 | 0.702 | 0.370607 |
| flat | ep_support | 500 | ok | 10 | 8 | 1.25 | 0.711 | 2.27425 |
| flat | ep_support_weight | 20 | ok | 2 | 1 | 2 | 0.152 | 0.002845 |
| flat | ep_support_weight | 50 | ok | 2 | 1 | 2 | 0.298 | 0.023707 |
| flat | ep_support_weight | 100 | ok | 3 | 2 | 1.5 | 0.475 | 0.09554 |
| flat | ep_support_weight | 200 | ok | 5 | 3 | 1.667 | 0.562 | 0.379209 |
| flat | ep_support_weight | 500 | ok | 11 | 8 | 1.375 | 0.658 | 2.340622 |
| flat | ep_weight_support_weight | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002652 |
| flat | ep_weight_support_weight | 50 | ok | 2 | 1 | 2 | 0.334 | 0.022901 |
| flat | ep_weight_support_weight | 100 | ok | 3 | 2 | 1.5 | 0.482 | 0.107268 |
| flat | ep_weight_support_weight | 200 | ok | 5 | 3 | 1.667 | 0.564 | 0.456095 |
| flat | ep_weight_support_weight | 500 | ok | 10 | 8 | 1.25 | 0.711 | 2.340609 |
| flat | ep_weight | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002716 |
| flat | ep_weight | 50 | ok | 1 | 1 | 1 | 0.596 | 0.027296 |
| flat | ep_weight | 100 | ok | 3 | 2 | 1.5 | 0.499 | 0.101463 |
| flat | ep_weight | 200 | ok | 4 | 3 | 1.333 | 0.702 | 0.406352 |
| flat | ep_weight | 500 | ok | 10 | 8 | 1.25 | 0.724 | 2.30098 |
| flat | ep_support_weight_height | 20 | ok | 1 | 1 | 1 | 0.234 | 0.003315 |
| flat | ep_support_weight_height | 50 | ok | 2 | 1 | 2 | 0.334 | 0.025946 |
| flat | ep_support_weight_height | 100 | ok | 3 | 2 | 1.5 | 0.475 | 0.083228 |
| flat | ep_support_weight_height | 200 | ok | 5 | 3 | 1.667 | 0.562 | 0.314659 |
| flat | ep_support_weight_height | 500 | ok | 10 | 8 | 1.25 | 0.709 | 2.029004 |
| flat | ep_support_weight_area | 20 | ok | 2 | 1 | 2 | 0.144 | 0.003734 |
| flat | ep_support_weight_area | 50 | ok | 3 | 1 | 3 | 0.227 | 0.028025 |
| flat | ep_support_weight_area | 100 | ok | 3 | 2 | 1.5 | 0.469 | 0.110024 |
| flat | ep_support_weight_area | 200 | ok | 5 | 3 | 1.667 | 0.557 | 0.466693 |
| flat | ep_support_weight_area | 500 | ok | 11 | 8 | 1.375 | 0.658 | 2.348121 |
| flat | ep_weight_support_weight_tol50 | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002511 |
| flat | ep_weight_support_weight_tol50 | 50 | ok | 2 | 1 | 2 | 0.334 | 0.021757 |
| flat | ep_weight_support_weight_tol50 | 100 | ok | 3 | 2 | 1.5 | 0.482 | 0.108431 |
| flat | ep_weight_support_weight_tol50 | 200 | ok | 5 | 3 | 1.667 | 0.564 | 0.409433 |
| flat | ep_weight_support_weight_tol50 | 500 | ok | 10 | 8 | 1.25 | 0.711 | 2.195853 |
| flat | ep_weight_support_weight_tol100 | 20 | ok | 1 | 1 | 1 | 0.288 | 0.002424 |
| flat | ep_weight_support_weight_tol100 | 50 | ok | 2 | 1 | 2 | 0.334 | 0.022071 |
| flat | ep_weight_support_weight_tol100 | 100 | ok | 3 | 2 | 1.5 | 0.482 | 0.089585 |
| flat | ep_weight_support_weight_tol100 | 200 | ok | 5 | 3 | 1.667 | 0.564 | 0.401208 |
| flat | ep_weight_support_weight_tol100 | 500 | ok | 10 | 8 | 1.25 | 0.711 | 2.158611 |
| long | naive | 20 | ok | 2 | 1 | 2 | 0.047 | 0.000036 |
| long | naive | 50 | ok | 2 | 1 | 2 | 0.105 | 0.000089 |
| long | naive | 100 | ok | 4 | 1 | 4 | 0.097 | 0.000156 |
| long | naive | 200 | ok | 9 | 1 | 9 | 0.099 | 0.000308 |
| long | naive | 500 | ok | 21 | 3 | 7 | 0.102 | 0.000788 |
| long | ep_volume_norot | 20 | ok | 1 | 1 | 1 | 0.092 | 0.001707 |
| long | ep_volume_norot | 50 | ok | 1 | 1 | 1 | 0.21 | 0.014196 |
| long | ep_volume_norot | 100 | ok | 1 | 1 | 1 | 0.433 | 0.09154 |
| long | ep_volume_norot | 200 | ok | 2 | 1 | 2 | 0.444 | 0.375453 |
| long | ep_volume_norot | 500 | ok | 4 | 3 | 1.333 | 0.563 | 1.97948 |
| long | ep_volume | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002045 |
| long | ep_volume | 50 | ok | 1 | 1 | 1 | 0.21 | 0.018054 |
| long | ep_volume | 100 | ok | 1 | 1 | 1 | 0.433 | 0.118072 |
| long | ep_volume | 200 | ok | 2 | 1 | 2 | 0.444 | 0.788183 |
| long | ep_volume | 500 | ok | 3 | 3 | 1 | 0.719 | 5.137665 |
| long | ep_height | 20 | ok | 1 | 1 | 1 | 0.092 | 0.00208 |
| long | ep_height | 50 | ok | 1 | 1 | 1 | 0.21 | 0.018281 |
| long | ep_height | 100 | ok | 1 | 1 | 1 | 0.433 | 0.126751 |
| long | ep_height | 200 | ok | 2 | 1 | 2 | 0.444 | 1.137314 |
| long | ep_height | 500 | ok | 3 | 3 | 1 | 0.719 | 6.528815 |
| long | ep_area | 20 | ok | 1 | 1 | 1 | 0.092 | 0.001975 |
| long | ep_area | 50 | ok | 1 | 1 | 1 | 0.21 | 0.017025 |
| long | ep_area | 100 | ok | 1 | 1 | 1 | 0.433 | 0.121646 |
| long | ep_area | 200 | ok | 2 | 1 | 2 | 0.444 | 0.875677 |
| long | ep_area | 500 | ok | 3 | 3 | 1 | 0.719 | 6.066489 |
| long | ep_support_50 | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002091 |
| long | ep_support_50 | 50 | ok | 1 | 1 | 1 | 0.21 | 0.018551 |
| long | ep_support_50 | 100 | ok | 1 | 1 | 1 | 0.433 | 0.12776 |
| long | ep_support_50 | 200 | ok | 2 | 1 | 2 | 0.444 | 0.864724 |
| long | ep_support_50 | 500 | ok | 3 | 3 | 1 | 0.681 | 5.735266 |
| long | ep_support_90 | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002031 |
| long | ep_support_90 | 50 | ok | 1 | 1 | 1 | 0.21 | 0.018473 |
| long | ep_support_90 | 100 | ok | 1 | 1 | 1 | 0.433 | 0.136074 |
| long | ep_support_90 | 200 | ok | 2 | 1 | 2 | 0.444 | 0.87761 |
| long | ep_support_90 | 500 | ok | 4 | 3 | 1.333 | 0.563 | 6.526876 |
| long | ep_support | 20 | ok | 1 | 1 | 1 | 0.092 | 0.00231 |
| long | ep_support | 50 | ok | 1 | 1 | 1 | 0.21 | 0.019731 |
| long | ep_support | 100 | ok | 1 | 1 | 1 | 0.433 | 0.130672 |
| long | ep_support | 200 | ok | 2 | 1 | 2 | 0.444 | 0.819846 |
| long | ep_support | 500 | ok | 3 | 3 | 1 | 0.681 | 6.08187 |
| long | ep_support_weight | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002029 |
| long | ep_support_weight | 50 | ok | 1 | 1 | 1 | 0.207 | 0.020314 |
| long | ep_support_weight | 100 | ok | 2 | 1 | 2 | 0.217 | 0.188513 |
| long | ep_support_weight | 200 | ok | 2 | 1 | 2 | 0.44 | 0.824457 |
| long | ep_support_weight | 500 | ok | 4 | 3 | 1.333 | 0.539 | 6.016442 |
| long | ep_weight_support_weight | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002259 |
| long | ep_weight_support_weight | 50 | ok | 1 | 1 | 1 | 0.21 | 0.017709 |
| long | ep_weight_support_weight | 100 | ok | 1 | 1 | 1 | 0.433 | 0.117562 |
| long | ep_weight_support_weight | 200 | ok | 2 | 1 | 2 | 0.444 | 0.802132 |
| long | ep_weight_support_weight | 500 | ok | 4 | 3 | 1.333 | 0.563 | 6.184741 |
| long | ep_weight | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002186 |
| long | ep_weight | 50 | ok | 1 | 1 | 1 | 0.21 | 0.017439 |
| long | ep_weight | 100 | ok | 1 | 1 | 1 | 0.433 | 0.10814 |
| long | ep_weight | 200 | ok | 2 | 1 | 2 | 0.444 | 0.924044 |
| long | ep_weight | 500 | ok | 3 | 3 | 1 | 0.719 | 5.974492 |
| long | ep_support_weight_height | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002306 |
| long | ep_support_weight_height | 50 | ok | 2 | 1 | 2 | 0.106 | 0.023471 |
| long | ep_support_weight_height | 100 | ok | 2 | 1 | 2 | 0.217 | 0.174029 |
| long | ep_support_weight_height | 200 | ok | 2 | 1 | 2 | 0.44 | 0.952681 |
| long | ep_support_weight_height | 500 | ok | 4 | 3 | 1.333 | 0.539 | 7.125269 |
| long | ep_support_weight_area | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002029 |
| long | ep_support_weight_area | 50 | ok | 2 | 1 | 2 | 0.111 | 0.019782 |
| long | ep_support_weight_area | 100 | ok | 2 | 1 | 2 | 0.217 | 0.17925 |
| long | ep_support_weight_area | 200 | ok | 3 | 1 | 3 | 0.308 | 0.850366 |
| long | ep_support_weight_area | 500 | ok | 4 | 3 | 1.333 | 0.539 | 5.999128 |
| long | ep_weight_support_weight_tol50 | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002245 |
| long | ep_weight_support_weight_tol50 | 50 | ok | 1 | 1 | 1 | 0.21 | 0.017724 |
| long | ep_weight_support_weight_tol50 | 100 | ok | 1 | 1 | 1 | 0.433 | 0.120089 |
| long | ep_weight_support_weight_tol50 | 200 | ok | 2 | 1 | 2 | 0.444 | 0.839459 |
| long | ep_weight_support_weight_tol50 | 500 | ok | 4 | 3 | 1.333 | 0.563 | 7.027765 |
| long | ep_weight_support_weight_tol100 | 20 | ok | 1 | 1 | 1 | 0.092 | 0.002252 |
| long | ep_weight_support_weight_tol100 | 50 | ok | 1 | 1 | 1 | 0.21 | 0.018289 |
| long | ep_weight_support_weight_tol100 | 100 | ok | 1 | 1 | 1 | 0.433 | 0.115174 |
| long | ep_weight_support_weight_tol100 | 200 | ok | 2 | 1 | 2 | 0.444 | 0.783069 |
| long | ep_weight_support_weight_tol100 | 500 | ok | 4 | 3 | 1.333 | 0.563 | 5.925206 |
| mixed | naive | 20 | ok | 2 | 1 | 2 | 0.151 | 0.000034 |
| mixed | naive | 50 | ok | 3 | 1 | 3 | 0.179 | 0.000079 |
| mixed | naive | 100 | ok | 7 | 2 | 3.5 | 0.183 | 0.000153 |
| mixed | naive | 200 | ok | 14 | 3 | 4.667 | 0.198 | 0.000316 |
| mixed | naive | 500 | ok | 34 | 7 | 4.857 | 0.198 | 0.000795 |
| mixed | ep_volume_norot | 20 | ok | 1 | 1 | 1 | 0.301 | 0.001831 |
| mixed | ep_volume_norot | 50 | ok | 1 | 1 | 1 | 0.525 | 0.015421 |
| mixed | ep_volume_norot | 100 | ok | 2 | 2 | 1 | 0.639 | 0.043683 |
| mixed | ep_volume_norot | 200 | ok | 4 | 3 | 1.333 | 0.679 | 0.094715 |
| mixed | ep_volume_norot | 500 | ok | 8 | 7 | 1.143 | 0.78 | 0.433372 |
| mixed | ep_volume | 20 | ok | 1 | 1 | 1 | 0.301 | 0.003122 |
| mixed | ep_volume | 50 | ok | 1 | 1 | 1 | 0.599 | 0.023082 |
| mixed | ep_volume | 100 | ok | 2 | 2 | 1 | 0.639 | 0.06166 |
| mixed | ep_volume | 200 | ok | 4 | 3 | 1.333 | 0.744 | 0.288786 |
| mixed | ep_volume | 500 | ok | 8 | 7 | 1.143 | 0.809 | 1.60583 |
| mixed | ep_height | 20 | ok | 1 | 1 | 1 | 0.301 | 0.002397 |
| mixed | ep_height | 50 | ok | 1 | 1 | 1 | 0.599 | 0.027458 |
| mixed | ep_height | 100 | ok | 2 | 2 | 1 | 0.639 | 0.10366 |
| mixed | ep_height | 200 | ok | 4 | 3 | 1.333 | 0.699 | 0.324925 |
| mixed | ep_height | 500 | ok | 8 | 7 | 1.143 | 0.809 | 1.348903 |
| mixed | ep_area | 20 | ok | 1 | 1 | 1 | 0.301 | 0.002614 |
| mixed | ep_area | 50 | ok | 1 | 1 | 1 | 0.599 | 0.026465 |
| mixed | ep_area | 100 | ok | 2 | 2 | 1 | 0.639 | 0.098364 |
| mixed | ep_area | 200 | ok | 4 | 3 | 1.333 | 0.699 | 0.277249 |
| mixed | ep_area | 500 | ok | 8 | 7 | 1.143 | 0.809 | 1.507302 |
| mixed | ep_support_50 | 20 | ok | 1 | 1 | 1 | 0.301 | 0.002128 |
| mixed | ep_support_50 | 50 | ok | 1 | 1 | 1 | 0.599 | 0.020678 |
| mixed | ep_support_50 | 100 | ok | 2 | 2 | 1 | 0.639 | 0.069393 |
| mixed | ep_support_50 | 200 | ok | 4 | 3 | 1.333 | 0.699 | 0.282581 |
| mixed | ep_support_50 | 500 | ok | 8 | 7 | 1.143 | 0.809 | 1.758835 |
| mixed | ep_support_90 | 20 | ok | 1 | 1 | 1 | 0.301 | 0.002537 |
| mixed | ep_support_90 | 50 | ok | 1 | 1 | 1 | 0.544 | 0.021344 |
| mixed | ep_support_90 | 100 | ok | 2 | 2 | 1 | 0.639 | 0.064506 |
| mixed | ep_support_90 | 200 | ok | 4 | 3 | 1.333 | 0.679 | 0.2817 |
| mixed | ep_support_90 | 500 | ok | 8 | 7 | 1.143 | 0.8 | 1.693374 |
| mixed | ep_support | 20 | ok | 1 | 1 | 1 | 0.301 | 0.002304 |
| mixed | ep_support | 50 | ok | 1 | 1 | 1 | 0.599 | 0.02073 |
| mixed | ep_support | 100 | ok | 2 | 2 | 1 | 0.639 | 0.06792 |
| mixed | ep_support | 200 | ok | 4 | 3 | 1.333 | 0.679 | 0.286844 |
| mixed | ep_support | 500 | ok | 8 | 7 | 1.143 | 0.8 | 1.744093 |
| mixed | ep_support_weight | 20 | ok | 1 | 1 | 1 | 0.301 | 0.003235 |
| mixed | ep_support_weight | 50 | ok | 2 | 1 | 2 | 0.3 | 0.022395 |
| mixed | ep_support_weight | 100 | ok | 3 | 2 | 1.5 | 0.431 | 0.087355 |
| mixed | ep_support_weight | 200 | ok | 4 | 3 | 1.333 | 0.607 | 0.302542 |
| mixed | ep_support_weight | 500 | ok | 9 | 7 | 1.286 | 0.747 | 1.805564 |
| mixed | ep_weight_support_weight | 20 | ok | 1 | 1 | 1 | 0.255 | 0.002297 |
| mixed | ep_weight_support_weight | 50 | ok | 2 | 1 | 2 | 0.342 | 0.020943 |
| mixed | ep_weight_support_weight | 100 | ok | 2 | 2 | 1 | 0.518 | 0.10454 |
| mixed | ep_weight_support_weight | 200 | ok | 4 | 3 | 1.333 | 0.679 | 0.326495 |
| mixed | ep_weight_support_weight | 500 | ok | 9 | 7 | 1.286 | 0.764 | 1.819056 |
| mixed | ep_weight | 20 | ok | 1 | 1 | 1 | 0.301 | 0.002287 |
| mixed | ep_weight | 50 | ok | 1 | 1 | 1 | 0.525 | 0.018935 |
| mixed | ep_weight | 100 | ok | 2 | 2 | 1 | 0.639 | 0.102188 |
| mixed | ep_weight | 200 | ok | 4 | 3 | 1.333 | 0.679 | 0.343392 |
| mixed | ep_weight | 500 | ok | 8 | 7 | 1.143 | 0.78 | 1.857034 |
| mixed | ep_support_weight_height | 20 | ok | 1 | 1 | 1 | 0.301 | 0.002704 |
| mixed | ep_support_weight_height | 50 | ok | 2 | 1 | 2 | 0.3 | 0.020486 |
| mixed | ep_support_weight_height | 100 | ok | 3 | 2 | 1.5 | 0.431 | 0.088883 |
| mixed | ep_support_weight_height | 200 | ok | 5 | 3 | 1.667 | 0.543 | 0.333768 |
| mixed | ep_support_weight_height | 500 | ok | 10 | 7 | 1.429 | 0.673 | 1.86979 |
| mixed | ep_support_weight_area | 20 | ok | 2 | 1 | 2 | 0.216 | 0.002581 |
| mixed | ep_support_weight_area | 50 | ok | 2 | 1 | 2 | 0.3 | 0.021968 |
| mixed | ep_support_weight_area | 100 | ok | 3 | 2 | 1.5 | 0.396 | 0.099236 |
| mixed | ep_support_weight_area | 200 | ok | 5 | 3 | 1.667 | 0.559 | 0.348175 |
| mixed | ep_support_weight_area | 500 | ok | 9 | 7 | 1.286 | 0.711 | 1.743986 |
| mixed | ep_weight_support_weight_tol50 | 20 | ok | 1 | 1 | 1 | 0.255 | 0.00244 |
| mixed | ep_weight_support_weight_tol50 | 50 | ok | 2 | 1 | 2 | 0.342 | 0.020455 |
| mixed | ep_weight_support_weight_tol50 | 100 | ok | 2 | 2 | 1 | 0.518 | 0.107239 |
| mixed | ep_weight_support_weight_tol50 | 200 | ok | 4 | 3 | 1.333 | 0.679 | 0.336056 |
| mixed | ep_weight_support_weight_tol50 | 500 | ok | 9 | 7 | 1.286 | 0.764 | 1.798402 |
| mixed | ep_weight_support_weight_tol100 | 20 | ok | 1 | 1 | 1 | 0.255 | 0.002136 |
| mixed | ep_weight_support_weight_tol100 | 50 | ok | 2 | 1 | 2 | 0.342 | 0.020879 |
| mixed | ep_weight_support_weight_tol100 | 100 | ok | 2 | 2 | 1 | 0.518 | 0.103287 |
| mixed | ep_weight_support_weight_tol100 | 200 | ok | 4 | 3 | 1.333 | 0.679 | 0.324425 |
| mixed | ep_weight_support_weight_tol100 | 500 | ok | 9 | 7 | 1.286 | 0.764 | 1.797755 |

### Cost of loading constraints

Same instances, EP sorted by volume with vs without constraints. `increase_pct` = sum(bins with) / sum(bins without) − 1 over all n and seeds. Support threshold 70% is an assumption.

| variant | dist | instances | bins_ep_volume | bins_variant | increase_pct | share_needing_more_bins |
|---|---|---|---|---|---|---|
| ep_support | flat | 25 | 86 | 93 | 8.1 | 28% |
| ep_support | long | 25 | 40 | 42 | 5 | 8% |
| ep_support | mixed | 25 | 78 | 81 | 3.8 | 12% |
| ep_support | uniform | 25 | 116 | 120 | 3.4 | 16% |
| ep_support | all | 100 | 320 | 336 | 5 | 16% |
| ep_support_weight | flat | 25 | 86 | 115 | 33.7 | 92% |
| ep_support_weight | long | 25 | 40 | 52 | 30 | 48% |
| ep_support_weight | mixed | 25 | 78 | 96 | 23.1 | 72% |
| ep_support_weight | uniform | 25 | 116 | 136 | 17.2 | 72% |
| ep_support_weight | all | 100 | 320 | 399 | 24.7 | 71% |
| ep_weight_support_weight | flat | 25 | 86 | 104 | 20.9 | 72% |
| ep_weight_support_weight | long | 25 | 40 | 44 | 10 | 16% |
| ep_weight_support_weight | mixed | 25 | 78 | 90 | 15.4 | 48% |
| ep_weight_support_weight | uniform | 25 | 116 | 133 | 14.7 | 56% |
| ep_weight_support_weight | all | 100 | 320 | 371 | 15.9 | 48% |

### Sensitivity of the support threshold

Extra bins vs plain EP for support thresholds 50% / 70% / 90% (same instances, same method as above).

| variant | dist | instances | bins_ep_volume | bins_variant | increase_pct | share_needing_more_bins |
|---|---|---|---|---|---|---|
| ep_support_50 | all | 100 | 320 | 328 | 2.5 | 8% |
| ep_support | all | 100 | 320 | 336 | 5 | 16% |
| ep_support_90 | all | 100 | 320 | 346 | 8.1 | 26% |

| variant | dist | instances | bins_ep_volume | bins_variant | increase_pct | share_needing_more_bins |
|---|---|---|---|---|---|---|
| ep_support_50 | flat | 25 | 86 | 89 | 3.5 | 12% |
| ep_support_50 | long | 25 | 40 | 42 | 5 | 8% |
| ep_support_50 | mixed | 25 | 78 | 79 | 1.3 | 4% |
| ep_support_50 | uniform | 25 | 116 | 118 | 1.7 | 8% |
| ep_support | flat | 25 | 86 | 93 | 8.1 | 28% |
| ep_support | long | 25 | 40 | 42 | 5 | 8% |
| ep_support | mixed | 25 | 78 | 81 | 3.8 | 12% |
| ep_support | uniform | 25 | 116 | 120 | 3.4 | 16% |
| ep_support_90 | flat | 25 | 86 | 94 | 9.3 | 32% |
| ep_support_90 | long | 25 | 40 | 44 | 10 | 16% |
| ep_support_90 | mixed | 25 | 78 | 82 | 5.1 | 16% |
| ep_support_90 | uniform | 25 | 116 | 126 | 8.6 | 40% |

### How much of the Naive → EP gap is rotation?

Extra bins vs EP with rotation (sort by volume). `ep_volume_norot` = same EP without rotation; `naive` = 3D Naive (no rotation). The gap between the two rows is the algorithm; the gap between `ep_volume_norot` and 0% is rotation.

| variant | dist | instances | bins_ep_volume | bins_variant | increase_pct | share_needing_more_bins |
|---|---|---|---|---|---|---|
| ep_volume_norot | flat | 25 | 86 | 102 | 18.6 | 64% |
| ep_volume_norot | long | 25 | 40 | 44 | 10 | 16% |
| ep_volume_norot | mixed | 25 | 78 | 84 | 7.7 | 24% |
| ep_volume_norot | uniform | 25 | 116 | 123 | 6 | 28% |
| ep_volume_norot | all | 100 | 320 | 353 | 10.3 | 33% |
| naive | flat | 25 | 86 | 156 | 81.4 | 80% |
| naive | long | 25 | 40 | 192 | 380 | 92% |
| naive | mixed | 25 | 78 | 295 | 278.2 | 96% |
| naive | uniform | 25 | 116 | 325 | 180.2 | 96% |
| naive | all | 100 | 320 | 968 | 202.5 | 91% |

### Box choice per order

200 orders of 3–15 items (sides (3, 25)), catalog [(20, 15, 10), (30, 20, 15), (35, 25, 20), (40, 30, 25), (50, 40, 30), (60, 45, 40)]. void = 1 − item volume / box volume used. `share_split` = orders that needed more than one box. `tries` = packing attempts per order (multi-start cost; included in runtime).

| algorithm | orders | void_median | void_mean | share_void_le_50 | share_split | runtime_ms_median | tries_mean |
|---|---|---|---|---|---|---|---|
| box_recommend | 200 | 0.47 | 0.466 | 55.0% | 0.0% | 0.559 | 2.24 |
| box_naive | 200 | 0.867 | 0.843 | 0.5% | 27.5% | 0.085 | 2.84 |

Not comparable with CJ Logistics' published figures (different items and catalog).

### Multi-start vs a single sort rule

Same orders. The recommendation tries every sort rule in a box before moving to a bigger box (multi-start); the other rows use only one rule. `orders_multistart_smaller` = orders where multi-start chose a box with less volume than that single rule. `_larger` must be 0 by construction (multi-start also tries that rule in every box, so it stops at the same box or a smaller one); it is kept as a check.

| method | sort rules | void_median | share_void_le_50 | tries_mean | orders_multistart_smaller | orders_multistart_larger |
|---|---|---|---|---|---|---|
| box_recommend | all 3 | 0.47 | 55.0% | 2.24 | - | - |
| box_recommend_volume | volume | 0.516 | 48.5% | 1.45 | 14 | 0 |
| box_recommend_height | height | 0.555 | 35.5% | 1.58 | 41 | 0 |
| box_recommend_area | area | 0.541 | 40.5% | 1.54 | 31 | 0 |

## Q&A follow-ups (added after the presentation)

Questions from the live Q&A answered with new runs on the same instances. Earlier numbers are unchanged.

### F1. Box recommendation with the loading rules on (Q: slide 18 ignored them)

Same 200 orders. Every chosen packing is checked for support and heavy-below violations (none).

| method | loading rules | void_median | share_void_le_50 | share_split | tries_mean | runtime_ms_median |
|---|---|---|---|---|---|---|
| box_recommend | none (as presented) | 0.47 | 55.0% | 0.0% | 2.24 | 0.559 |
| box_recommend_support | support 70% | 0.53 | 44.5% | 0.0% | 2.61 | 0.633 |
| box_recommend_support_weight | support 70% + heavy-below | 0.612 | 15.5% | 0.0% | 3.89 | 0.923 |
| box_recommend_support_weight_wf | support + heavy-below, + heaviest-first start | 0.593 | 20.5% | 0.0% | 4.63 | 1.051 |

### F2. Heaviest-first alone, without loading rules

Extra bins of EP sorted by weight vs EP sorted by volume, no rules.

| variant | dist | instances | bins_ep_volume | bins_variant | increase_pct | share_needing_more_bins |
|---|---|---|---|---|---|---|
| ep_weight | flat | 25 | 86 | 94 | 9.3 | 32% |
| ep_weight | long | 25 | 40 | 40 | 0 | 0% |
| ep_weight | mixed | 25 | 78 | 84 | 7.7 | 24% |
| ep_weight | uniform | 25 | 116 | 124 | 6.9 | 32% |
| ep_weight | all | 100 | 320 | 342 | 6.9 | 22% |

### F3. Can the remaining cost be reduced? Best of four sort orders under the rules

Per instance, the fewest bins among the four sort orders (volume, height, base area, weight) under support 70% + heavy-below. L = volume lower bound; the true 3D optimum is unknown at these sizes, so the gap to L is an upper bound on the gap to the optimum.

| dist | instances | L | EP no rules | heaviest-first + rules | best of 4 orders + rules | heaviest-first vs EP % | best of 4 vs EP % | best of 4 vs L % | EP no rules vs L % |
|---|---|---|---|---|---|---|---|---|---|
| flat | 25 | 74 | 86 | 104 | 104 | 20.9 | 20.9 | 40.5 | 16.2 |
| long | 25 | 35 | 40 | 44 | 44 | 10 | 10 | 25.7 | 14.3 |
| mixed | 25 | 70 | 78 | 90 | 89 | 15.4 | 14.1 | 27.1 | 11.4 |
| uniform | 25 | 103 | 116 | 133 | 131 | 14.7 | 12.9 | 27.2 | 12.6 |
| all | 100 | 282 | 320 | 371 | 368 | 15.9 | 15 | 30.5 | 13.5 |

### F4. Relaxed heavy-below (upper item may be up to 1.5x / 2x heavier)

Heaviest-first + support 70% + heavy-below with tolerance 0 / 0.5 / 1.0, extra bins vs EP without rules.

| variant | dist | instances | bins_ep_volume | bins_variant | increase_pct | share_needing_more_bins |
|---|---|---|---|---|---|---|
| ep_weight_support_weight | flat | 25 | 86 | 104 | 20.9 | 72% |
| ep_weight_support_weight | long | 25 | 40 | 44 | 10 | 16% |
| ep_weight_support_weight | mixed | 25 | 78 | 90 | 15.4 | 48% |
| ep_weight_support_weight | uniform | 25 | 116 | 133 | 14.7 | 56% |
| ep_weight_support_weight | all | 100 | 320 | 371 | 15.9 | 48% |
| ep_weight_support_weight_tol50 | flat | 25 | 86 | 104 | 20.9 | 72% |
| ep_weight_support_weight_tol50 | long | 25 | 40 | 44 | 10 | 16% |
| ep_weight_support_weight_tol50 | mixed | 25 | 78 | 90 | 15.4 | 48% |
| ep_weight_support_weight_tol50 | uniform | 25 | 116 | 132 | 13.8 | 52% |
| ep_weight_support_weight_tol50 | all | 100 | 320 | 370 | 15.6 | 47% |
| ep_weight_support_weight_tol100 | flat | 25 | 86 | 104 | 20.9 | 72% |
| ep_weight_support_weight_tol100 | long | 25 | 40 | 44 | 10 | 16% |
| ep_weight_support_weight_tol100 | mixed | 25 | 78 | 90 | 15.4 | 48% |
| ep_weight_support_weight_tol100 | uniform | 25 | 116 | 132 | 13.8 | 52% |
| ep_weight_support_weight_tol100 | all | 100 | 320 | 370 | 15.6 | 47% |

### F5. Does 3D Naive obey the loading rules?

Naive runs without rules. Share of items in its packings that break support 70% or heavy-below, on the same instances, next to the bins EP needs while obeying both rules.

| dist | instances | items | support_violation_share | heavy_below_violation_share | instances_with_violation | naive_bins (no rules) | ep_bins with rules (volume / heaviest-first) |
|---|---|---|---|---|---|---|---|
| flat | 25 | 4350 | 72.5% | 20.4% | 25 | 156 | 115 / 104 |
| long | 25 | 4350 | 49.8% | 3.0% | 25 | 192 | 52 / 44 |
| mixed | 25 | 4350 | 53.3% | 7.4% | 25 | 295 | 96 / 90 |
| uniform | 25 | 4350 | 46.7% | 7.4% | 25 | 325 | 136 / 133 |
| all | 100 | 17400 | 55.6% | 9.5% | 100 | 968 | 399 / 371 |

### F6. When does FFD miss the optimum?

FFD vs the exact DP on 300 random instances per n = 6..14 and distribution (seeds 10000+, disjoint from experiment A). slack = OPT x C - total size, the empty space an optimal packing must leave.

| dist | instances | ffd_not_optimal | share | median_slack_when_missed | median_slack_all |
|---|---|---|---|---|---|
| uniform | 2700 | 13 | 0.48% | 9 | 89 |
| small | 2700 | 13 | 0.48% | 1 | 44 |
| large | 2700 | 0 | 0.00% |  | 159 |

### F7. Extreme Point with Best Fit over bins

Same 100 instances. First Fit = first open bin where the item fits (used everywhere else); Best Fit = fitting bin with the least free volume. rules = heaviest first + support 70% + heavy-below. best_fewer / best_more = instances where Best Fit used fewer / more bins.

| setting | dist | instances | bins_first_fit | bins_best_fit | change_pct | best_fewer | best_more | runtime_ratio_median |
|---|---|---|---|---|---|---|---|---|
| no_rules | flat | 25 | 86 | 86 | 0 | 0 | 0 | 1.03 |
| no_rules | long | 25 | 40 | 40 | 0 | 0 | 0 | 0.99 |
| no_rules | mixed | 25 | 78 | 78 | 0 | 0 | 0 | 1.08 |
| no_rules | uniform | 25 | 116 | 116 | 0 | 0 | 0 | 1.18 |
| no_rules | all | 100 | 320 | 320 | 0 | 0 | 0 | 1.05 |
| rules | flat | 25 | 104 | 104 | 0 | 0 | 0 | 1.01 |
| rules | long | 25 | 44 | 44 | 0 | 0 | 0 | 1 |
| rules | mixed | 25 | 90 | 90 | 0 | 0 | 0 | 1 |
| rules | uniform | 25 | 133 | 133 | 0 | 0 | 0 | 1.01 |
| rules | all | 100 | 371 | 371 | 0 | 0 | 0 | 1.01 |

Why no difference (First Fit replay, no rules): of 17,400 item placements, 4,863 (27.9%) had two or more open bins that could take the item; in 4,735 of those (97.4%) the first such bin was already the fullest, so Best Fit picks the same bin. Placements are identical on 82 of 100 instances.
