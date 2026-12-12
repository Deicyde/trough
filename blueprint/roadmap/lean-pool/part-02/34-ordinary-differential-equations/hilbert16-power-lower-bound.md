---
declaration: theorem
origin: cited
lean: hilbert16_power_lower_bound, Hilbert16.Paper.finite_witnesses, Hilbert16.root_certification
statement: formalized
proof: formalized
---

# A power lower bound for the Hilbert numbers of planar polynomial vector fields

> For every integer degree budget at least 343, a real planar polynomial vector field of that degree or less has at least a constant times the degree raised to 2.221004 in distinct hyperbolic limit cycles. The construction starts from an exact integer certificate for 367 simple roots of an exponential template, amplifies the count by iteration, and realizes the resulting return maps by polynomial vector fields.

*Quoted from the card [LeanPool/projects/hilbert16-power-lower-bound.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/hilbert16-power-lower-bound.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`hilbert16_power_lower_bound`](https://leanpool.github.io/lean-pool/LeanPool/Hilbert16/Main.html#hilbert16_power_lower_bound) (theorem; a main declaration), declared in [LeanPool/Hilbert16/Main.lean, line 33](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hilbert16/Main.lean#L33): “For every sufficiently large natural degree budget, a real planar polynomial vector field of degree at most that budget has at least a positive constant times the budget to the power 2.221004 in distinct hyperbolic limit cycles.”
- [`Hilbert16.Paper.finite_witnesses`](https://leanpool.github.io/lean-pool/LeanPool/Hilbert16/Paper/FiniteWitnesses.html#Hilbert16.Paper.finite_witnesses) (theorem; a main declaration), declared in [LeanPool/Hilbert16/Paper/FiniteWitnesses.lean, line 104](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hilbert16/Paper/FiniteWitnesses.lean#L104): “For each degree budget at least 343 the construction produces a field and a power of 367 distinct hyperbolic limit cycles, with the stronger real exponent from the Perron growth rate of the iteration.”
- [`Hilbert16.root_certification`](https://leanpool.github.io/lean-pool/LeanPool/Hilbert16/Paper/RootCertification.html#Hilbert16.root_certification) (theorem; a main declaration), declared in [LeanPool/Hilbert16/Paper/RootCertification.lean, line 73](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hilbert16/Paper/RootCertification.lean#L73): “There are positive dyadic parameters for a 49-pair exponential template with at least 367 pairwise distinct roots in (-22, 22), each with nonzero derivative. Directed integer interval arithmetic certifies these witnesses.”

## Project

- Authors: Jihao Liu, Chaoyang Qin, Xiaoming Sun.
- Source: [arXiv:2611.37789](https://arxiv.org/abs/2611.37789).
- Project repository: [AscendFoam/hilbert16-power-lower-bound-lean](https://github.com/AscendFoam/hilbert16-power-lower-bound-lean), at commit [45c42d03](https://github.com/AscendFoam/hilbert16-power-lower-bound-lean/tree/45c42d03ac134216ecc9f448831e73edfd129331).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 34C07, 34C05, 37C27.
- In Lean Pool: [LeanPool/Hilbert16](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hilbert16), from the card [LeanPool/projects/hilbert16-power-lower-bound.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/hilbert16-power-lower-bound.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/hilbert16-power-lower-bound.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/hilbert16-power-lower-bound.yaml)
- [Lean Pool at 96955412: LeanPool/Hilbert16](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hilbert16)
