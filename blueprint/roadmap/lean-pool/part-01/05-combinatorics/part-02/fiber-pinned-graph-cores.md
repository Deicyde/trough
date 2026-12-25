---
declaration: theorem
origin: cited
lean: OkrasaRzazewski1906.productCoreConjecture_false, OkrasaRzazewski1906.theorem_fiberPinned_counterexample, OkrasaRzazewski1906.corollary_grotzsch_counterexample, OkrasaRzazewski1906.indecomposable_of_core_deg_le_three
statement: formalized
proof: formalized
---

# Fiber-pinned counterexamples to closure of graph cores under direct product

> Disproves Conjecture 3 of Okrasa and Rzążewski. The direct product of two finite, connected, directly indecomposable, homomorphically incomparable graph cores can fail to be a core. The fiber-pinning construction works from any finite connected triangle-free simple graph with no proper three-coloring. Starting from the Grötzsch graph gives factors with 3 and at most 34 vertices.

*Quoted from the card [LeanPool/projects/fiber-pinned-graph-cores.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/fiber-pinned-graph-cores.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OkrasaRzazewski1906.productCoreConjecture_false`](https://leanpool.github.io/lean-pool/LeanPool/FiberPinnedGraphCores/Solution.html#OkrasaRzazewski1906.productCoreConjecture_false) (theorem; a main declaration), declared in [LeanPool/FiberPinnedGraphCores/Solution.lean, line 70](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FiberPinnedGraphCores/Solution.lean#L70): “There exist finite connected directly indecomposable homomorphically incomparable cores whose direct product fails to be a core.” Its source, as the card gives it: “Le, Corollary 2. The conjecture is stated in Okrasa and Rzążewski, arXiv:1906.08371v3, §5.”
- [`OkrasaRzazewski1906.theorem_fiberPinned_counterexample`](https://leanpool.github.io/lean-pool/LeanPool/FiberPinnedGraphCores/FiberPinning.html#OkrasaRzazewski1906.theorem_fiberPinned_counterexample) (theorem; a main declaration), declared in [LeanPool/FiberPinnedGraphCores/FiberPinning.lean, line 391](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FiberPinnedGraphCores/FiberPinning.lean#L391): “From a finite connected triangle-free simple graph without a proper three-coloring and a chosen vertex, the construction gives a counterexample with first factor K₃ and second factor of order at most three times the original order plus one.” Its source, as the card gives it: “Existential consequence of Le's Theorem 1. The proof chooses a core of the specified fiber-pinned extension.”
- [`OkrasaRzazewski1906.corollary_grotzsch_counterexample`](https://leanpool.github.io/lean-pool/LeanPool/FiberPinnedGraphCores/Solution.html#OkrasaRzazewski1906.corollary_grotzsch_counterexample) (theorem; a main declaration), declared in [LeanPool/FiberPinnedGraphCores/Solution.lean, line 48](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FiberPinnedGraphCores/Solution.lean#L48): “The Grötzsch graph gives a counterexample whose factors have 3 and at most 34 vertices.” Its source, as the card gives it: “Le, Corollary 2, for the Grötzsch specialization and the vertex bound.”
- [`OkrasaRzazewski1906.indecomposable_of_core_deg_le_three`](https://leanpool.github.io/lean-pool/LeanPool/FiberPinnedGraphCores/LowDegreeIndecomposable.html#OkrasaRzazewski1906.indecomposable_of_core_deg_le_three) (theorem; a main declaration), declared in [LeanPool/FiberPinnedGraphCores/LowDegreeIndecomposable.lean, line 185](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FiberPinnedGraphCores/LowDegreeIndecomposable.lean#L185): “A finite connected non-2-colorable simple graph core with a vertex of degree at most three is directly indecomposable.” Its source, as the card gives it: “Le, Lemma 3, for the low-degree direct indecomposability criterion.”

## Project

- Authors: Linh V. H. Le.
- Source: *Disproof of Conjecture 3 of Okrasa and Rzążewski via Fiber-Pinned Direct Products*, [https://github.com/linh-math-proofs/okrasa-rzazewski-product-cores/blob/a847b1e9dcbe3a70571a31174a8ac39929babb91/RESEARCH_NOTE.pdf](https://github.com/linh-math-proofs/okrasa-rzazewski-product-cores/blob/a847b1e9dcbe3a70571a31174a8ac39929babb91/RESEARCH_NOTE.pdf).
- Project repository: [linh-math-proofs/okrasa-rzazewski-product-cores](https://github.com/linh-math-proofs/okrasa-rzazewski-product-cores), at commit [a847b1e9](https://github.com/linh-math-proofs/okrasa-rzazewski-product-cores/tree/a847b1e9dcbe3a70571a31174a8ac39929babb91).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C15, 05C60, 05C76.
- In Lean Pool: [LeanPool/FiberPinnedGraphCores](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FiberPinnedGraphCores), from the card [LeanPool/projects/fiber-pinned-graph-cores.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/fiber-pinned-graph-cores.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/fiber-pinned-graph-cores.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/fiber-pinned-graph-cores.yaml)
- [Lean Pool at 51313807: LeanPool/FiberPinnedGraphCores](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/FiberPinnedGraphCores)
