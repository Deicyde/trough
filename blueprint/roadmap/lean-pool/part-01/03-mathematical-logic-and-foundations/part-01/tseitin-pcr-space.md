---
declaration: theorem
origin: cited
lean: TseitinPCRSpace.Solution.terminal_separation, TseitinPCRSpace.Solution.bridgeless, TseitinPCRSpace.Solution.three_edge_connected_strong
statement: formalized
proof: formalized
---

# Monomial space lower bounds for Tseitin refutations

> Proves monomial space lower bounds for polynomial calculus resolution of Tseitin formulas on finite simple graphs over arbitrary fields. The proof relates Boolean monomial cells to balanced terminal cuts and their cographic rank, and derives bounds for bridgeless graphs and three-edge-connected expanders. The development includes a semantic refutation model, the reduction from polynomial calculus, and an abstract finite-rank version of Rado's independent transversal theorem.

*Quoted from the card [LeanPool/projects/tseitin-pcr-space.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/tseitin-pcr-space.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`TseitinPCRSpace.Solution.terminal_separation`](https://leanpool.github.io/lean-pool/LeanPool/TseitinPCRSpace/Solution.html#TseitinPCRSpace.Solution.terminal_separation) (theorem; a main declaration), declared in [LeanPool/TseitinPCRSpace/Solution.lean, line 74](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TseitinPCRSpace/Solution.lean#L74): “A monomial-space-s polynomial calculus resolution refutation of a Tseitin formula on a finite connected simple graph with at least two designated terminals gives a cut of cographic rank at most 4s that leaves at most half the terminals, rounded up, in each component.” Its source, as the card gives it: “Theorem A, simple-graph case.”
- [`TseitinPCRSpace.Solution.bridgeless`](https://leanpool.github.io/lean-pool/LeanPool/TseitinPCRSpace/Solution.html#TseitinPCRSpace.Solution.bridgeless) (theorem; a main declaration), declared in [LeanPool/TseitinPCRSpace/Solution.lean, line 85](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TseitinPCRSpace/Solution.lean#L85): “On a finite connected bridgeless simple graph with at least two vertices, the least edge boundary of a vertex set containing between one third and two thirds of the vertices is at most eight times the monomial space of any Tseitin refutation.” Its source, as the card gives it: “Proposition E, simple-graph case.”
- [`TseitinPCRSpace.Solution.three_edge_connected_strong`](https://leanpool.github.io/lean-pool/LeanPool/TseitinPCRSpace/Solution.html#TseitinPCRSpace.Solution.three_edge_connected_strong) (theorem; a main declaration), declared in [LeanPool/TseitinPCRSpace/Solution.lean, line 60](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TseitinPCRSpace/Solution.lean#L60): “For a connected three-edge-connected finite simple graph on N vertices with edge expansion at least h > 0, a refutation of an odd-charge Tseitin formula in monomial space s satisfies N/2 < (12/h + 2)s + 1.” Its source, as the card gives it: “Remark 9.2 with K = 3, strengthening Corollary D(1) to arbitrary maximum degree.”

## Project

- Authors: Yuki Obuchi.
- Source: *Monomial Space Lower Bounds for PCR Refutations of Tseitin Formulas: Terminal Separation and Linear Bounds on Expanders*, [doi:10.5281/zenodo.24968873](https://doi.org/10.5281/zenodo.24968873), [https://github.com/ObuchiYuki/tseitin-pcr-linear-space/blob/da5b2f63754429def3a083642b3d99f80b6da724/PROOF.md](https://github.com/ObuchiYuki/tseitin-pcr-linear-space/blob/da5b2f63754429def3a083642b3d99f80b6da724/PROOF.md).
- Project repository: [ObuchiYuki/tseitin-pcr-linear-space](https://github.com/ObuchiYuki/tseitin-pcr-linear-space), at commit [da5b2f63](https://github.com/ObuchiYuki/tseitin-pcr-linear-space/tree/da5b2f63754429def3a083642b3d99f80b6da724).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 03F20, 68Q17, 05C50.
- In Lean Pool: [LeanPool/TseitinPCRSpace](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TseitinPCRSpace), from the card [LeanPool/projects/tseitin-pcr-space.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/tseitin-pcr-space.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/tseitin-pcr-space.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/tseitin-pcr-space.yaml)
- [Lean Pool at 96955412: LeanPool/TseitinPCRSpace](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/TseitinPCRSpace)
