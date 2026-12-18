---
declaration: theorem
origin: cited
lean: ExponentialGraph.metric_simultaneous_approximation
statement: formalized
proof: formalized
---

# A metric conjecture of Waldschmidt on the exponential graph

> Proves a quantitative lower bound on approximation of the exponential graph by algebraic tuples, using their joint field degree and maximum absolute logarithmic Weil height. For each positive dimension, one constant works almost everywhere over both the reals and the complexes. The proof gives auxiliary polynomial bounds and real and complex sublevel estimates.

*Quoted from the card [LeanPool/projects/exponential-graph-metric.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/exponential-graph-metric.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ExponentialGraph.metric_simultaneous_approximation`](https://leanpool.github.io/lean-pool/LeanPool/ExponentialGraph/MetricApproximation.html#ExponentialGraph.metric_simultaneous_approximation) (theorem; a main declaration), declared in [LeanPool/ExponentialGraph/MetricApproximation.lean, line 22](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExponentialGraph/MetricApproximation.lean#L22): “For every positive n, a common positive constant works Lebesgue-almost everywhere over both the real and the complex n-dimensional exponential graphs. At each eligible point, the approximation error for an algebraic tuple of joint degree d and maximum absolute logarithmic Weil height h is at least exp(−c d^(1/(2n)) μ) for any real μ above the pointwise threshold, d, and d h.” Its source, as the card gives it: “Tang, Wu, and Xu, Theorem 1, equation (1).”

## Project

- Authors: Quanyu Tang, Lei Wu, Shenhao Xu.
- Source: *A metric conjecture of Waldschmidt on the exponential graph*, [https://hexagonmath.org/2612.01274v1](https://hexagonmath.org/2612.01274v1).
- Project repository: [QuanyuTang-alt/exponential-graph-metric-palomar](https://github.com/QuanyuTang-alt/exponential-graph-metric-palomar), at commit [ebb1bc06](https://github.com/QuanyuTang-alt/exponential-graph-metric-palomar/tree/ebb1bc0636896cd229b29ed05ac3364851c4dd21).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11J83, 11J82.
- In Lean Pool: [LeanPool/ExponentialGraph](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExponentialGraph), from the card [LeanPool/projects/exponential-graph-metric.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/exponential-graph-metric.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/exponential-graph-metric.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/exponential-graph-metric.yaml)
- [Lean Pool at 8288221d: LeanPool/ExponentialGraph](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExponentialGraph)
