---
declaration: theorem
origin: cited
lean: SharpSingularity.singular_prob_cubic, SharpSingularity.singular_twinFree_prob_cubic, SharpSingularity.tendsto_card_regularGraphs
statement: formalized
proof: formalized
---

# The singularity probability of a random cubic graph

> For a uniformly random simple cubic graph on n labelled vertices, along even n tending to infinity, proves that the adjacency matrix is singular with probability (8/9 + o(1))/n. The chance of singularity without a pair of vertices with identical neighbourhoods is o(1/n). The development includes the configuration model, Janson's simplicity asymptotic, and finite Fourier estimates for kernel counts.

*Quoted from the card [LeanPool/projects/cubic-graph-singularity.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/cubic-graph-singularity.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SharpSingularity.singular_prob_cubic`](https://leanpool.github.io/lean-pool/LeanPool/SharpSingularity/Main3.html#SharpSingularity.singular_prob_cubic) (theorem; a main declaration), declared in [LeanPool/SharpSingularity/Main3.lean, line 766](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SharpSingularity/Main3.lean#L766): “The probability of a singular adjacency matrix for the uniform simple cubic graph on n labelled vertices, multiplied by n, tends to 8/9 along even n.” Its source, as the card gives it: “Lei, Theorem 1.1, second limit (Palomar registry statement).”
- [`SharpSingularity.singular_twinFree_prob_cubic`](https://leanpool.github.io/lean-pool/LeanPool/SharpSingularity/Cubic.html#SharpSingularity.singular_twinFree_prob_cubic) (theorem; a main declaration), declared in [LeanPool/SharpSingularity/Cubic.lean, line 40](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SharpSingularity/Cubic.lean#L40): “The probability of a singular adjacency matrix and no pair of vertices with identical neighbourhoods, multiplied by n, tends to zero along even n.” Its source, as the card gives it: “Lei, Theorem 1.1, first limit (Palomar registry statement).”
- [`SharpSingularity.tendsto_card_regularGraphs`](https://leanpool.github.io/lean-pool/LeanPool/SharpSingularity/Janson/GraphCount.html#SharpSingularity.tendsto_card_regularGraphs) (theorem; a main declaration), declared in [LeanPool/SharpSingularity/Janson/GraphCount.lean, line 46](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SharpSingularity/Janson/GraphCount.lean#L46): “For fixed positive degree d, the number of labelled simple d-regular graphs, multiplied by (d!)^n and divided by (nd−1)!!, tends to exp(−(d²−1)/4) as n tends to infinity with nd even.” Its source, as the card gives it: “Janson, Corollary 1.5 in arXiv:math/0609802v1, specialized to constant degree, followed by the pairing count in the upstream GraphCount module.”

## Project

- Authors: Yuhao Lei.
- Source: *The singularity probability of a random cubic graph (Theorem 1.1)*, [https://delphi.science/r/palomar/PALOMAR-2026-12-08-000016](https://delphi.science/r/palomar/PALOMAR-2026-12-08-000016).
- Project repository: [yuhaolei-ctrl/sharp-singularity-lean](https://github.com/yuhaolei-ctrl/sharp-singularity-lean), at commit [ce345173](https://github.com/yuhaolei-ctrl/sharp-singularity-lean/tree/ce34517371cbde3c8ed9909e9590f1961c5f67eb).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C80, 15B52, 60B20.
- In Lean Pool: [LeanPool/SharpSingularity](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SharpSingularity), from the card [LeanPool/projects/cubic-graph-singularity.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/cubic-graph-singularity.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/cubic-graph-singularity.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/cubic-graph-singularity.yaml)
- [Lean Pool at 96955412: LeanPool/SharpSingularity](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SharpSingularity)
