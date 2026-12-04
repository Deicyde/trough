---
declaration: theorem
origin: cited
lean: Zarankiewicz.roman, Zarankiewicz.roman_eq_iff, SimpleGraph.zarankiewicz_roman, Zarankiewicz.isGreatest_culik, Configuration.ProjectivePlane.isGreatest_rectangleFree, IncidenceSystem.IsUniform.replication_eq_div
statement: formalized
proof: formalized
---

# Roman's Zarankiewicz bound and extremal incidence designs

> Proves a denominator-cleared form of Roman's forbidden-rectangle inequality for indexed incidence matrices and transfers it to Mathlib's graph-theoretic Zarankiewicz function. For r ≤ k the inequality bounds the count of ones or edges. The development describes equality before rounding, proves the extremal form of Čulík's many-column formula with boundary cases, and extends Reiman's square construction to arbitrary finite projective planes. A separate double count gives replication identities for arbitrary-strength uniform indexed designs.

*Quoted from the card [LeanPool/projects/zarankiewicz.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/zarankiewicz.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Zarankiewicz.roman`](https://leanpool.github.io/lean-pool/LeanPool/Zarankiewicz/Incidence.html#Zarankiewicz.roman) (theorem; a main declaration), declared in [LeanPool/Zarankiewicz/Incidence.lean, line 88](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz/Incidence.lean#L88): “For a matrix with m rows, n columns and e ones, excluding an all-ones rectangle on r + 1 rows and l + 1 columns gives the denominator-cleared binomial inequality for every natural k. When r ≤ k, its coefficient on e is positive and it yields Roman's upper bound.”
- [`Zarankiewicz.roman_eq_iff`](https://leanpool.github.io/lean-pool/LeanPool/Zarankiewicz/Equality.html#Zarankiewicz.roman_eq_iff) (theorem; a main declaration), declared in [LeanPool/Zarankiewicz/Equality.lean, line 62](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz/Equality.lean#L62): “For 1 ≤ r ≤ k, equality in the unrounded inequality holds exactly when each column has degree k or k + 1 and each set of r + 1 rows lies in exactly l columns.”
- [`SimpleGraph.zarankiewicz_roman`](https://leanpool.github.io/lean-pool/LeanPool/Zarankiewicz/Graph.html#SimpleGraph.zarankiewicz_roman) (theorem; a main declaration), declared in [LeanPool/Zarankiewicz/Graph.lean, line 74](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz/Graph.lean#L74): “The denominator-cleared inequality holds for Mathlib's extremal edge count for a complete bipartite forbidden subgraph for every natural k. It gives an upper bound on that count when r ≤ k.”
- [`Zarankiewicz.isGreatest_culik`](https://leanpool.github.io/lean-pool/LeanPool/Zarankiewicz/Culik.html#Zarankiewicz.isGreatest_culik) (theorem; a main declaration), declared in [LeanPool/Zarankiewicz/Culik.lean, line 26](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz/Culik.lean#L26): “For an oriented forbidden rectangle, if r ≤ m and n ≥ l times the number of (r + 1)-subsets of the rows, the maximum is n r plus that threshold. This is the extremal form of Čulík's forcing threshold on admissible sizes and includes cases where the forbidden rectangle cannot fit.”
- [`Configuration.ProjectivePlane.isGreatest_rectangleFree`](https://leanpool.github.io/lean-pool/LeanPool/Zarankiewicz/ProjectivePlane.html#Configuration.ProjectivePlane.isGreatest_rectangleFree) (theorem; a main declaration), declared in [LeanPool/Zarankiewicz/ProjectivePlane.lean, line 27](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz/ProjectivePlane.lean#L27): “On the point and line types of a finite projective plane of order q, the rectangle-free maximum is (q² + q + 1)(q + 1), attained by its incidence matrix. This extends Reiman's finite-field construction to every finite projective plane.”
- [`IncidenceSystem.IsUniform.replication_eq_div`](https://leanpool.github.io/lean-pool/LeanPool/Zarankiewicz/Design.html#IncidenceSystem.IsUniform.replication_eq_div) (theorem; a main declaration), declared in [LeanPool/Zarankiewicz/Design.lean, line 80](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz/Design.lean#L80): “In a t-(v,k,l) indexed design with t ≤ k, the number of blocks containing a fixed u-subset, u ≤ t, is the integer quotient of l times the binomial coefficient (v-u choose t-u) by (k-u choose t-u).”

## Project

- Authors: Bibek Nagpal.
- Source: *Extremal Combinatorics in Lean*.
- Project repository: [bibek-nagpal/extremal-combinatorics-lean](https://github.com/bibek-nagpal/extremal-combinatorics-lean), at commit [a7c639d9](https://github.com/bibek-nagpal/extremal-combinatorics-lean/tree/a7c639d9b083a58e3743c27479ecb1af078c3066).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05D05, 05B05, 05B25.
- In Lean Pool: [LeanPool/Zarankiewicz](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz), from the card [LeanPool/projects/zarankiewicz.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/zarankiewicz.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/zarankiewicz.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/zarankiewicz.yaml)
- [Lean Pool at babbe95b: LeanPool/Zarankiewicz](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Zarankiewicz)
