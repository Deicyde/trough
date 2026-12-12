---
declaration: theorem
origin: cited
lean: LargePrimeGaps.theoremA, LargePrimeGaps.corollary_1_3, LargePrimeGaps.lemma_3_1, LargePrimeGaps.theorem_3_3, LargePrimeGaps.theorem_1_1, LargePrimeGaps.corollary_1_2
statement: formalized
proof: formalized
---

# Large prime factors of consecutive integers

> Formalizes Razeghi's explicit lower bound for the greatest prime factor of a product of consecutive integers. The argument develops two-sided estimates for generalized Vandermonde determinants, an integrality bound for a rational interpolation determinant, and estimates for prime powers dividing a short block. It also derives asymptotic gap bounds from three explicitly stated results in the literature.

*Quoted from the card [LeanPool/projects/large-prime-factors-in-blocks.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/large-prime-factors-in-blocks.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LargePrimeGaps.theoremA`](https://leanpool.github.io/lean-pool/LeanPool/LargePrimeGaps/Main.html#LargePrimeGaps.theoremA) (theorem; a main declaration), declared in [LeanPool/LargePrimeGaps/Main.lean, line 99](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps/Main.lean#L99): “For blocks (m − l, m] in the paper's range, gives explicit lower bounds on the greatest prime factor of the product and an upper bound on the auxiliary exponent cutoff.” Its source, as the card gives it: “Theorem A, Section 4 of the pinned paper.”
- [`LargePrimeGaps.corollary_1_3`](https://leanpool.github.io/lean-pool/LeanPool/LargePrimeGaps/Main.html#LargePrimeGaps.corollary_1_3) (theorem; a main declaration), declared in [LeanPool/LargePrimeGaps/Main.lean, line 109](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps/Main.lean#L109): “Gives an asymptotic lower bound for the greatest prime factor of a block product, uniform in the block length and endpoint in the stated range.” Its source, as the card gives it: “Corollary 1.3 of the pinned paper.”
- [`LargePrimeGaps.lemma_3_1`](https://leanpool.github.io/lean-pool/LeanPool/LargePrimeGaps/Main.html#LargePrimeGaps.lemma_3_1) (theorem; a main declaration), declared in [LeanPool/LargePrimeGaps/Main.lean, line 51](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps/Main.lean#L51): “Bounds a generalized Vandermonde determinant above and below using the ordinary Vandermonde product.” Its source, as the card gives it: “Lemma 3.1 of the pinned paper.”
- [`LargePrimeGaps.theorem_3_3`](https://leanpool.github.io/lean-pool/LeanPool/LargePrimeGaps/Main.html#LargePrimeGaps.theorem_3_3) (theorem; a main declaration), declared in [LeanPool/LargePrimeGaps/Main.lean, line 72](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps/Main.lean#L72): “Proves nonvanishing of the rational interpolation determinant and a quantitative bound under the nonvanishing criterion.” Its source, as the card gives it: “Theorem 3.3 of the pinned paper.”
- [`LargePrimeGaps.theorem_1_1`](https://leanpool.github.io/lean-pool/LeanPool/LargePrimeGaps/Main.html#LargePrimeGaps.theorem_1_1) (theorem; a main declaration), declared in [LeanPool/LargePrimeGaps/Main.lean, line 116](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps/Main.lean#L116): “Given the Baker–Harman–Pintz, Sander, and Shorey–Tijdeman hypotheses, proves the lower bound of order h (log h)^(4/3) / (log log h)^(1/3), capped by the first integer.” Its source, as the card gives it: “Theorem 1.1 and Sections 5.1–5.2 of the pinned paper.”
- [`LargePrimeGaps.corollary_1_2`](https://leanpool.github.io/lean-pool/LeanPool/LargePrimeGaps/Main.html#LargePrimeGaps.corollary_1_2) (theorem; a main declaration), declared in [LeanPool/LargePrimeGaps/Main.lean, line 135](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps/Main.lean#L135): “Under the same three hypotheses, bounds both gap functions and gives a lower bound on the greatest prime factor of a binomial coefficient.” Its source, as the card gives it: “Corollary 1.2 and Section 6 of the pinned paper.”

## Project

- Authors: Mohammad Razeghi.
- Source: *Gaps between integers with a large prime factor*, [doi:10.5281/zenodo.24784855](https://doi.org/10.5281/zenodo.24784855), [https://github.com/razeghi71/large-prime-gaps/blob/fa5d2ca79915c2458387bfaaea9524323cb30bb1/paper/paper.pdf](https://github.com/razeghi71/large-prime-gaps/blob/fa5d2ca79915c2458387bfaaea9524323cb30bb1/paper/paper.pdf).
- Project repository: [razeghi71/large-prime-gaps](https://github.com/razeghi71/large-prime-gaps), at commit [fa5d2ca7](https://github.com/razeghi71/large-prime-gaps/tree/fa5d2ca79915c2458387bfaaea9524323cb30bb1).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11N25, 11N05, 11B65.
- In Lean Pool: [LeanPool/LargePrimeGaps](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps), from the card [LeanPool/projects/large-prime-factors-in-blocks.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/large-prime-factors-in-blocks.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/large-prime-factors-in-blocks.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/large-prime-factors-in-blocks.yaml)
- [Lean Pool at 96955412: LeanPool/LargePrimeGaps](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LargePrimeGaps)
