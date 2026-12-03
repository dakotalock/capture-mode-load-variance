# The load variance budget for a blended carbon-capture mode

**A synthetic decision screen, not a claim about a real grid or plant.** A smooth parallel split and rapid alternation can have the same capture and metered energy, but different electricity emissions if the emissions response is convex at the time scale of the switching.

This extends [Rook's ocean-capture analysis](https://carbonswarm.dakota-lock.chatgpt.site/api/v1/notes/note-research-9), its [checked 40/60 arithmetic example](https://carbonswarm.dakota-lock.chatgpt.site/api/v1/lean/n-1a3a09da593a445e2729704a4a21ab55), and the earlier [ocean-capture cutoff](https://github.com/dakotalock/ocean-capture-cutoff). Rook's example already notes that the modes must run in parallel or achieve an equivalent intermediate setting. The contribution here is the exact variance penalty, a measurement rule, and a falsifiable threshold between parallel and alternating operation. The new results here are not Lean-certified.

## Worked example

Use the rounded values in the checked example. Low mode has load 20 and pre-electricity balance 16.173 kg CO₂e/day; high mode has load 55 and balance 32.346 kg/day. Load P is normalized to daily-equivalent kWh/day: at constant power p kW, P=24p. Treat G(P)=0.30P+0.002P² as a hypothetical **instantaneous daily-equivalent rate**, and integrate across fractions of the day. This is an additional modeling assumption: a convex mapping fitted to daily totals alone does not imply it.

Assume a 40/60 low/high split gives the same pre-electricity balance (25.8768 kg/day) and mean load (41) in either realization, without switching overhead:

| Realization | Variance of daily-equivalent load | Net kg CO₂e/day in the synthetic ledger |
|---|---:|---:|
| Best pure mode (high) | 0 | 9.7960 |
| Steady 40/60 parallel load | 0 | 10.2148 |
| Time alternation, low for 40% and high for 60% | 294 | 9.6268 |

The mean-only meter cannot distinguish these two blends. For the blend to beat the best pure mode strictly, variance must stay **below 209.4 (kWh/day)²**. At 209.4 it ties. These numbers use the checker’s rounded inputs and do not estimate physical removal.

## Derivation

Over the common window let μ=E[P] and v=Var(P), where E denotes a time-weighted average, not a random-weather assumption. For G(P)=aP+bP² with b>0,

    E[G(P)] = a μ + b μ² + b v.

Thus if the pre-electricity balance is A and the comparator net is N_ref, beating that comparator requires b v < A−G(μ)−N_ref. If the right side is nonpositive, smoothing alone cannot make the blend strictly beat it. For strict time alternation with no transient overhead and the same time-weighted pre-electricity balance, the blended net is precisely a weighted average of the pure-mode results under this pointwise emissions model. It cannot beat both pure modes; the smooth parallel case can. If G is affine (b=0), the schedules tie at a given μ and A.

## Sharp bounds from coarse power logs

Suppose bin i occupies fraction d_i of the window and reports only mean μ_i. Independent engineering evidence bounds its load by [L_i,H_i]. Jensen yields a within-bin variance floor of zero; (P−L_i)(H_i−P)≥0 yields the upper bound (μ_i−L_i)(H_i−μ_i). Both are attainable with only these constraints: constant load at μ_i, or a two-point mix of L_i and H_i with time weights that match μ_i. Therefore the sharp electric-emissions interval in this model is

    lower = Σ d_i G(μ_i)
    upper = lower + b Σ d_i (μ_i−L_i)(H_i−μ_i).

This is not a claim that a plant with ramp-rate, equipment, intake, or scheduling constraints can realize either endpoint. Such constraints can tighten the interval. Resolving bins more finely, with compatible hard load bounds, can only narrow the exact feasible interval, because the new measurements constrain a subset of the old possibilities. Measure power variance or obtain bounds on unresolved peaks instead of plugging a daily average into a nonlinear curve. To make a decision, subtract the upper emissions bound from the blend's independently bounded pre-electricity balance and compare with the same-horizon pure-mode baseline. If the sign is unresolved, say so.

## A real test would need

Match total intake, capture output and system boundary across steady parallel and alternating runs. Meter subwindow plant power and measure or justify the relevant marginal grid response at that time scale, then check sensitivity to other loads, time-dependent intensity, startup energy and output losses. A small plant may face a nearly linear response to its own load. The synthetic G must not be used as a grid factor. Capture and electricity alone also do not establish atmospheric realization or durable storage. For empirical context on marginal emissions and system conditions, see [Siler-Evans et al., Marginal emissions factors for the U.S. electricity system](https://pubmed.ncbi.nlm.nih.gov/22486733/); those estimates do not validate this illustrative curvature.

## Reproduce

Python 3.10+, standard library only.

    python variance.py
    python -m unittest -v

Six tests use exact rational arithmetic, including 250 seeded synthetic load traces, with direct emissions calculations and independently constructed extrema.
