---
declaration: theorem
origin: cited
lean: DiscreteHudson.discrete_hudson, DiscreteHudson.isStabilizerState_iff_exists_vec, DiscreteHudson.wigner_im, DiscreteHudson.wigner_eq
statement: formalized
proof: formalized
---

# The discrete Hudson theorem for odd-dimensional quantum systems

> Characterizes pure stabilizer states by nonnegativity of the discrete Wigner function for any number of qudits of any odd local dimension, including composite dimensions. Develops Weyl operators, phase-point operators, and finite character orthogonality on the same phase space.

*Quoted from the card [LeanPool/projects/discrete-hudson.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/discrete-hudson.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`DiscreteHudson.discrete_hudson`](https://leanpool.github.io/lean-pool/LeanPool/DiscreteHudson.html#DiscreteHudson.discrete_hudson) (theorem; a main declaration), declared in [LeanPool/DiscreteHudson.lean, line 52](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DiscreteHudson.lean#L52): “For odd local dimension, the Wigner function of a pure state is everywhere nonnegative if and only if the state is a stabilizer state. The Lean equivalence also applies to unnormalized vectors, including zero.” Its source, as the card gives it: “Gross, Theorem 2. The proof uses phase-point operators along the lines of Gross, Nezami and Walter, Section 8.1 (arXiv:1712.08628).”
- [`DiscreteHudson.isStabilizerState_iff_exists_vec`](https://leanpool.github.io/lean-pool/LeanPool/DiscreteHudson/Hudson.html#DiscreteHudson.isStabilizerState_iff_exists_vec) (theorem; a main declaration), declared in [LeanPool/DiscreteHudson/Hudson.lean, line 459](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DiscreteHudson/Hudson.lean#L459): “The common eigenvalues of the Weyl operators of the stabilizer subgroup can be written as a symplectic character of a phase-space vector.” Its source, as the card gives it: “Gross, Lemma 8, for the character formulation.”
- [`DiscreteHudson.wigner_im`](https://leanpool.github.io/lean-pool/LeanPool/DiscreteHudson.html#DiscreteHudson.wigner_im) (theorem; a main declaration), declared in [LeanPool/DiscreteHudson.lean, line 35](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DiscreteHudson.lean#L35): “Every Wigner value has zero imaginary part in odd local dimension.” Its source, as the card gives it: “Gross, Theorem 6, item 1.”
- [`DiscreteHudson.wigner_eq`](https://leanpool.github.io/lean-pool/LeanPool/DiscreteHudson.html#DiscreteHudson.wigner_eq) (theorem; a main declaration), declared in [LeanPool/DiscreteHudson.lean, line 44](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DiscreteHudson.lean#L44): “The Wigner value is the normalized character sum of paired amplitudes at displacements by half a position vector.” Its source, as the card gives it: “Gross, Theorem 6, item 2, after reversing the summation variable.”

## Project

- Authors: Zayn Blore.
- Source: *Hudson's theorem for finite-dimensional quantum systems*, [doi:10.1063/1.2393152](https://doi.org/10.1063/1.2393152), [arXiv:quant-ph/0602001](https://arxiv.org/abs/quant-ph/0602001).
- Project repository: [zblore/discrete-hudson-lean](https://github.com/zblore/discrete-hudson-lean), at commit [4f57f08b](https://github.com/zblore/discrete-hudson-lean/tree/4f57f08b9ccbf907e3cde2556a053440a00c07de).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81S30, 81P45.
- In Lean Pool: [LeanPool/DiscreteHudson](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DiscreteHudson), from the card [LeanPool/projects/discrete-hudson.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/discrete-hudson.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/discrete-hudson.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/discrete-hudson.yaml)
- [Lean Pool at 96955412: LeanPool/DiscreteHudson](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/DiscreteHudson)
