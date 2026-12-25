---
declaration: theorem
origin: cited
lean: GraphProof.numGraphs_fin_eq_sum_partitions, GraphProof.AlgParams.crt_correct_of_crtPrimes, GraphProof.totalBitCost_r2, GraphProof.spaceBits_r2, GraphProof.psi_polylog_upper
statement: formalized
proof: formalized
---

# Counting unlabeled graphs below the partition barrier

> A formal modular dynamic program for counting unlabeled simple graphs on n vertices (OEIS A000088). It derives the Redfield–Pólya sum from Mathlib's SimpleGraph isomorphism classes, rewrites the edge-orbit exponent in terms of divisor counts, and groups cycle lengths by rough part so that only the divisor counts up to A couple the groups. The development proves the modular outputs and uniqueness of reconstruction of n! times the count from the residues at the constructed primes in (n, 2n³+3]. It proves Rankin's smooth-number bound and bounds the defined logarithmic-cost RAM charge and storage formulas by exp(O(√n / log n)). The storage model assumes streamed enumeration. This graph formalization is independent of the pool's general Pólya theorem.

*Quoted from the card [LeanPool/projects/unlabeled-graph-counting.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/unlabeled-graph-counting.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`GraphProof.numGraphs_fin_eq_sum_partitions`](https://leanpool.github.io/lean-pool/LeanPool/GraphCounting/CycleType.html#GraphProof.numGraphs_fin_eq_sum_partitions) (theorem; a main declaration), declared in [LeanPool/GraphCounting/CycleType.lean, line 266](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/GraphCounting/CycleType.lean#L266): “The number of isomorphism classes of simple graphs on n vertices equals the sum over partitions λ of n of 2^{c(λ)} / z_λ, where c(λ) is the number of orbits of a permutation of cycle type λ on vertex pairs and z_λ is the centralizer order.” Its source, as the card gives it: “Equation (1) and Section 7 of the paper.”
- [`GraphProof.AlgParams.crt_correct_of_crtPrimes`](https://leanpool.github.io/lean-pool/LeanPool/GraphCounting/Modular.html#GraphProof.AlgParams.crt_correct_of_crtPrimes) (theorem; a main declaration), declared in [LeanPool/GraphCounting/Modular.lean, line 328](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/GraphCounting/Modular.lean#L328): “For every admissible parameter choice, a natural number below the product of the primes in (n, 2n³+3] that agrees modulo each of those primes with the output of the modular dynamic program equals n! times the number of unlabeled graphs on n vertices.” Its source, as the card gives it: “The CRT uniqueness argument in Theorem 4.3 and the prime-product bound in Lemma 4.2 of the paper. Equation (8) assumes Y ≥ 2. The Lean theorem also covers Y = 1, where the parameter inequalities force U = A.”
- [`GraphProof.totalBitCost_r2`](https://leanpool.github.io/lean-pool/LeanPool/GraphCounting/Asymptotic.html#GraphProof.totalBitCost_r2) (theorem; a main declaration), declared in [LeanPool/GraphCounting/Asymptotic.lean, line 663](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/GraphCounting/Asymptotic.lean#L663): “With A = ⌊⌊√n⌋ / ℓ²⌋, Y = ℓ⁴, U = A·Y and ℓ = ⌊log₂ n⌋, for all sufficiently large n the defined logarithmic-cost RAM charge formula satisfies log(cost) ≤ 25 √n / log n.” Its source, as the card gives it: “Theorem 1.1 and Proposition 5.2 of the paper.”
- [`GraphProof.spaceBits_r2`](https://leanpool.github.io/lean-pool/LeanPool/GraphCounting/Asymptotic.html#GraphProof.spaceBits_r2) (theorem; a main declaration), declared in [LeanPool/GraphCounting/Asymptotic.lean, line 709](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/GraphCounting/Asymptotic.lean#L709): “With the same parameters, for all sufficiently large n the storage formula for the model with streamed enumeration satisfies log(bits) ≤ 3 √n / log n.” Its source, as the card gives it: “Theorem 1.1 and Proposition 5.2 of the paper.”
- [`GraphProof.psi_polylog_upper`](https://leanpool.github.io/lean-pool/LeanPool/GraphCounting/Rankin.html#GraphProof.psi_polylog_upper) (theorem; a main declaration), declared in [LeanPool/GraphCounting/Rankin.lean, line 198](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/GraphCounting/Rankin.lean#L198): “For fixed a > 1 and ε > 0, for all sufficiently large natural numbers x and every natural number y ≤ (log x)^a, the number of y-smooth integers up to x is at most x^{1 − 1/a + ε}.” Its source, as the card gives it: “Natural-number formulation of Lemma 5.3 of the paper (Rankin's method), extended to y = 0. The paper assumes y ≥ 1.”

## Project

- Authors: danil179.
- Source: *Counting Unlabeled Graphs in 2^{o(√n)} Time via Spectral GCD Diagonalization and Rough-Part Decoupling*, [https://danil179.github.io/GraphCounting/](https://danil179.github.io/GraphCounting/), [paper](https://github.com/danil179/GraphCounting/raw/5ea1c401356856b13e14e1dbeb9d4240126af375/paper/unlabeled_graphs_2_o_sqrt_n.pdf).
- Project repository: [danil179/GraphCounting](https://github.com/danil179/GraphCounting), at commit [5ea1c401](https://github.com/danil179/GraphCounting/tree/5ea1c401356856b13e14e1dbeb9d4240126af375).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “Gemini generated the algorithm and initial paper drafts. Claude (Anthropic) performed the Lean formalization, verification, and later paper revisions at danil179's direction. The paper has no human author.”
- License: Apache-2.0.
- MSC2020: 05C30, 05A15, 68W40, 11N25.
- In Lean Pool: [LeanPool/GraphCounting](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/GraphCounting), from the card [LeanPool/projects/unlabeled-graph-counting.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/unlabeled-graph-counting.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/unlabeled-graph-counting.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/unlabeled-graph-counting.yaml)
- [Lean Pool at 51313807: LeanPool/GraphCounting](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/GraphCounting)
